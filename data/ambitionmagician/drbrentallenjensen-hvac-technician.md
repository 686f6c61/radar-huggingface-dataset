# ambitionmagician/drbrentallenjensen-hvac-technician

## Resumen

`drbrentallenjensen-hvac-technician` es un modelo especializado en refrigeracion y climatizacion (HVAC) desarrollado por Dr. Brent Allen Jensen (Radical Blueprinting Research) y publicado bajo el identificador `ambitionmagician/drbrentallenjensen-hvac-technician`. Se trata de un ajuste fino del modelo base HuggingFaceTB/SmolLM2-1.7B al que se ha fusionado un adaptador especializado en HVAC y que se distribuye unicamente en formato GGUF cuantizado en Q4_K_M (aproximadamente 1,1 GB).

El modelo aborda un nicho tecnico concreto: el ciclo de refrigeracion, el flujo de aire, los controles, el diagnostico de averias y la seguridad en combustion. Su propuesta principal es ejecutarse completamente en local, sin conexion a la nube ni cuentas de usuario, sobre hardware convencional mediante llama.cpp u Ollama, lo que lo hace adecuado para entornos de estudio o consulta sin conectividad.

Con 1.711.376.384 parametros (heredados de SmolLM2-1.7B) y un enfoque estrictamente monotematico ("un tema por modelo"), la relevancia del modelo reside en su metodologia de evaluacion: el autor publica un "recibo de examen sellado" con una mejora de F1 de 0,0351 a 0,5473 (+0,5122) sobre un conjunto de evaluacion HVAC congelado antes del entrenamiento, aunque el propio autor advierte que el entrenamiento fue sintetico y plantillado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM2-1.7B), con adaptador especializado fusionado |
| Parametros totales | 1.711.376.384 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica version publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB.SmolLM2-1.7B, un transformer decoder-only de 1,7 mil millones de parametros, sobre el que se ha fusionado un adaptador especializado en HVAC (el autor indica "adaptador fusionado", aunque no detalla la tecnica concreta de ajuste, como LoRA o full fine-tuning). Posteriormente el resultado se cuantizo a GGUF Q4_K_M, lo que explica que el repositorio ocupe 1,1 GB frente a los aproximadamente 3,4 GB que ocuparian los pesos en FP16/BF16.

No se detalla el volumen total de tokens de entrenamiento ni la composicion del dataset, aunque el autor declara explicitamente que el entrenamiento fue sintetico y plantillado ("templated synthetic training"). Si se publica un protocolo de evaluacion: un examen HVAC sellado y congelado antes del entrenamiento, con una mejora de F1 de conjunto de tokens de 0,0351 (base) a 0,5473 (ajustado), es decir, +0,5122 de delta, superando el umbral declarado de +0,05. El propio autor matiza que este delta demuestra aprendizaje sobre la distribucion sintetica, no dominio real de la materia.

## Capacidades

- Generacion de texto en ingles orientada a terminos y conceptos de HVAC.
- Trazado del ciclo de refrigeracion a traves de sus cuatro etapas.
- Diagnostico de bajo flujo de aire como paso previo a la carga de refrigerante.
- Lectura e interpretacion de superheat y subcooling.
- Preguntas y respuestas tecnicas de estudio: filtros sucios y congelacion del evaporador, causas frecuentes de fallo de compresores, funcionamiento de bombas de calor por debajo del punto de congelacion.
- Ejecucion completamente offline en hardware convencional.
- Compatible con la API de endpoints (`endpoints_compatible` segun metadatos del Hub).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (etiquetas think).

## Casos de uso

- Apoyo al estudio de tecnicas de refrigeracion: el modelo puede explicar paso a paso el ciclo de refrigeracion y responder preguntas tipo examen sobre etapas, presiones y temperaturas, gracias a su ajuste especifico y a su ejecucion local sin coste por consulta.
- Material docente para formacion tecnica: instructores pueden generar explicaciones de conceptos como superheat, subcooling o congelacion de evaporadores por filtro sucio, usando el modelo como generador de borradores revisables.
- Consulta de campo sin conectividad: tecnicos en instalaciones sin cobertura pueden ejecutar el modely en una maquina local mediante Ollama o llama.cpp para repasar procedimientos de diagnostico.
- Prototipado de asistentes de nicho: desarrolladores interesados en construir un asistente de HVAC pueden partir de este GGUF y integrarlo con llama.cpp u otros runners compatibles como ejemplo de especializacion de bajo coste sobre SmolLM2.
- Evaluacion de metodologia de ajuste: investigadores pueden reproducir el protocolo de "examen sellado" del autor (conjunto congelado antes del entrenamiento) como referencia para medir ajustes finos sinteticos.
- Privacidad de datos tecnicos: al no requerir nube ni cuenta, el modelo permite procesar consultas o notas de propietarios de instalaciones sin enviar informacion a servicios externos.
- Educacion en seguridad de combustion: puede usarse como recordatorio de principios generales sobre combusion y refrigerantes, siempre como apoyo de estudio y no como sustituto de personal cualificado.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son el resultado del examen HVAC sellado del autor:

| Metrica | SmolLM2-1.7B (base) | hvac-technician (ajustado) | Delta |
|---|---|---|---|
| F1 de conjunto de tokens (examen HVAC sellado) | 0,0351 | 0,5473 | +0,5122 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB de pesos en Q4_K_M; con la KV cache y overhead de llama.cpp, cabe holgadamente en menos de 2,5 GB de memoria en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) es suficiente; en GPU de datacenter (A100, H100, L4) el modelo estaria muy desaprovechado pero funcionaria.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer con al menos 4 GB de VRAM; tambien es viable en CPU sola, dado el tamano reducido.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-hvac-technician`), llama.cpp y cualquier runner compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con APIs tipo servidor de endpoints.
- Latencia y throughput estimados: no disponibles; por el tamano (1,7B en Q4_K_M) se espera generacion en tiempo interactivo en GPU consumer, pero no hay cifras publicadas.
- Almacenamiento: aproximadamente 1,1 GB para el archivo GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|---|
| hvac-technician (este modelo) | 1,711 mil millones | GGUF Q4_K_M | No disponible | Apache-2.0 | Especialista HVAC, ingles | Hugging Face y Ollama |
| HuggingFaceTB/SmolLM2-1.7B | 1,7 mil millones (aprox.) | safetensors y GGUF (variantes) | No disponible en la informacion | Apache-2.0 | Modelo generalista base | Hugging Face |
| SmolLM2-360M | 360 millones (aprox.) | safetensors y GGUF | No disponible en la informacion | Apache-2.0 | Generalista ligero | Hugging Face |

Comparativa de rendimiento entre ellos: solo existe la metrica F1 de 0,0351 del SmolLM2-1.7B base frente a 0,5473 del modelo ajustado sobre el examen HVAC sellado; no hay datos comparativos adicionales disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento sintetico y plantillado: el propio autor advierte que el delta de F1 prueba aprendizaje sobre la distribucion sintetica de evaluacion, no dominio real de la materia HVAC.
- Riesgo de alucinacion: un modelo de 1,7B puede ser fluido y a la vez incorrecto ("fluent and wrong"); cualquier dato critico debe verificarse en fuentes primarias.
- Uso previsto solo educativo o de apoyo al estudio; el trabajo con refrigerantes, electricidad y combustion exige tecnicos cualificados y normativa aplicable.
- Solo ingles: el modelo esta entrenado y etiquetado unicamente en idioma ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada: no se publica la ventana de contexto efectiva del modelo ajustado, lo que limita planificar conversaciones largas o documentos extensos.
- Cuantizacion unica: solo se ofrece Q4_K_M, sin variantes de mayor o menor precision que permitan ajustar calidad frente a recursos.
- Tras el ajuste sobre un nicho muy estrecho, el modelo puede perder calidad en tareas generales en comparacion con el base SmolLM2-1.7B (no hay datos publicados sobre este punto).
- Licencia Apache-2.0: permite uso comercial, pero persisten las obligaciones habituales de atribucion y de conservacion del aviso de licencia; conviene revisar el modelo base y las condiciones de terceros citadas en la model card.
- La model card incluye solicitudes de donacion en criptomonedas (Bitcoin y Ethereum); son contenido del autor y no afectan al uso tecnico, pero conviene tratarlas con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-hvac-technician
- Modelo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-hvac-technician
- Modelo base HuggingFaceTB/SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Packs de pago del autor (Gumroad): https://drbrentallenjensen.gumroad.com
- Perfil del autor en Hugging Face: https://huggingface.co/ambitionmagician
