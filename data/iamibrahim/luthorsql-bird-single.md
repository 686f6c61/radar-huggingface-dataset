# IAMIbrahim/luthorsql-bird-single

## Resumen

LuthorSQL (variante de adaptador único) es un modelo de text-to-SQL desarrollado por IAMIbrahim que se presenta como un sistema de "una pasada" para generar consultas SQL, evitando la generación token a token convencional. Se implementa como adaptadores LoRA y cabezales sobre el modelo base seeklhy/OmniSQL-7B, por lo que hereda su arquitectura de transformer con hasta 7.000 millones de parámetros.

El modelo resuelve el problema de la conversión de preguntas en lenguaje natural a SQL en el contexto del benchmark BIRD, compitiendo con enfoques de agentes LLM más lentos mediante un esquema de planificación con cabezales de slots y posterior reordenamiento de candidatos ejecutados. Su relevancia radica en el bajo coste de cómputo (0,84 s de mediana por pregunta en una H100 PCIe) frente a aproximaciones iterativas.

Estado actual: prelanzamiento privado. El repositorio de código en GitHub (IAMIbrahimmemon/luthorsql) es privado, la licencia está sin decidir y se espera uso únicamente en investigación. El repositorio de Hugging Face ocupa 1,1 GB y no registra descargas ni interactuaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base seeklhy/OmniSQL-7B con adaptadores LoRA y cabezales de planificación/reranking) |
| Parametros totales | No disponible (modelo base de 7.000 millones; adaptadores LoRA adicionales de tamano no especificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles |
| Licencia | other (sin decidir; se espera solo uso en investigacion) |
| Formato de pesos | safetensors (adaptadores PEFT; biblioteca peft) |

## Arquitectura y entrenamiento

La arquitectura se construye sobre seeklhy/OmniSQL-7B mediante PEFT/LoRA. El modelo no escribe SQL de forma autorregresiva token a token: en una sola pasada produce una planificación (plans) mediante cabezales de slots y, en paralelo, puntúa candidatos ejecutados mediante un cabezal de reranking. La variante documentada aquí (`single/`) unifica ambos usos en un único adaptador, mientras que la variante de dos adaptadores obtiene valores ligeramente superiores en algunas métricas.

Los datos de entrenamiento incluyen BIRD train, Spider train y una muestra de SynSQL-2.5M. El validador utilizó además etiquetas de BIRD-Platinum, para las que no se encontró licencia. La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. Una limitación explícita es que la gramática de planes cubre el 84,6% de las consultas gold de BIRD dev, lo que acota el espacio de consultas representables.

## Capacidades

- Generacion de SQL en una pasada mediante planificacion con cabezales de slots, sin decodificacion token a token.
- Reranking de consultas candidatas ya ejecutadas, mediante un cabezal de puntuacion.
- Soporte de un esquema de planificacion para consultas con uniones por clave foranea.
- Capacidad multilingue: solo ingles (limitacion declarada).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (el modelo se describe como "system 1" rapido que complementaria a un agente LLM mas lento, pero no se detallan capacidades de agente).
- Modo de razonamiento (`thinking mode`): no disponible.
- Vision, audio: no disponible.

## Casos de uso

- Evaluacion reproducible en BIRD: el modelo puede reproducir los resultados reportados (EX 68,19 en BIRD hidden test) y servir como referencia para investigacion comparada en text-to-SQL.
- Pipeline de investigacion para comparar metodos de una pasada frente a agentes LLM iterativos, aprovechando la medicion de latencia de 0,84 s por pregunta en H100 PCIe.
- Generacion rapida de SQL sobre bases de datos con esquemas tabulares en ingles, cuando el esquema encaja con uniones por clave foranea y la consulta cabe en la gramatica de planes (cobertura del 84,6% en BIRD dev).
- Prototipado de sistemas de consulta donde se prioriza latencia baja frente a calidad maxima, usando el modelo como primera fase y un agente mas lento como validador posterior.
- Estudio de reranking de candidatos SQL ejecutados, analizando el impacto del cabezal de score sobre la precision final.
- Escenarios de evaluacion interna restringidos a investigacion, dado que la licencia esperada es solo para uso investigador y el codigo es privado.
- No es adecuado para produccion comercial mientras la licencia no se confirme ni exista soporte publico de codigo.

## Benchmarks y rendimiento

| Benchmark | Variante single (este modelo) | Variante two-adapter |
|---|---|---|
| DECISION (796 preguntas BIRD-train held-out), EX | 58,54 | 59,05 |
| BIRD dev (gold original, 1.534), EX | 59,84 | 59,39 |
| BIRD hidden test (BIRD team, 1.789), EX | 68,19 | 68,03 |

En el conjunto hidden test: Soft F1 69,35; R-VES 64,58; EX por dificultad simple / moderate / challenging: 77,03 / 65,77 / 43,51. Velocidad: mediana de 0,84 s por pregunta en una H100 PCIe.

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K) en la informacion disponible, y no se aportan comparaciones con modelos externos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un modelo base de 7.000 millones en precision fp16 se requeririan aproximadamente 14-16 GB, mas la memoria de los cabezales; esta cifra es una estimacion general y no proviene de la informacion proporcionada.
- GPU recomendadas: la model card referencia una H100 PCIe para la medicion de latencia (0,84 s por pregunta).
- Cabida en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el repositorio usa la biblioteca `peft`, por lo que requiere cargar el modelo base seeklhy/OmniSQL-7B y luego los adaptadores. No se documentan soportes especificos de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 0,84 s por pregunta en H100 PCIe; throughput no disponible.
- El codigo de inferencia esta en un repositorio GitHub privado, por lo que el despliegue no es replicable publicamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LuthorSQL (este modelo) | Base 7B + LoRA | No disponible | BIRD hidden EX 68,19 | other (sin decidir) | PEFT en HF; codigo privado |
| seeklhy/OmniSQL-7B (base) | 7B | No disponible | No disponible en la informacion | No disponible | Publico en Hugging Face |
| Otros modelos text-to-SQL de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos suficientes en la informacion proporcionada para comparar con alternativas externas del mismo tamano o de la misma tarea.

## Limitaciones y advertencias

- Licencia sin decidir y orientada a uso solo en investigacion; no se recomienda uso comercial sin aclaracion legal.
- El codigo de inferencia esta en un repositorio GitHub privado, lo que impide verificar y reproducir los resultados.
- Cobertura de la gramatica de planes limitada al 84,6% de las consultas gold de BIRD dev; las consultas fuera de esa gramatica no se pueden representar.
- Solo ingles y solo uniones por clave foranea.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion en SQL generado: no cuantificado en la informacion disponible.
- Dependencia de etiquetas de BIRD-Platinum para el validador sin licencia encontrada, lo que plantea una advertencia legal adicional.
- Estado prelanzamiento privado, sin descargas ni validacion externa; cualquier resultado debe considerarse provisional.
- Valores de la variante single inferiores a la variante two-adapter en DECISION (58,54 frente a 59,05), aunque superiores en BIRD dev y hidden test.

## Enlaces

- Hugging Face: https://huggingface.co/IAMIbrahim/luthorsql-bird-single
- Modelo base: https://huggingface.co/seeklhy/OmniSQL-7B
- Repositorio de codigo y datos (privado): https://github.com/IAMIbrahimmemon/luthorsql
- Cita: Ibrahim Memon, Armin Karamzade, Hanif Jhaveri y Roy Fox. 2026. LuthorSQL: A One-Pass Text-to-SQL Model as System 1 for a Slower LLM Agent. Preprint.
