# MouseWurX/Bobert-101Bob-A6B-Flash-Next-REAP80-GGUF

## Resumen

Bobert 101Bob A6B Flash-Next REAP80 es una version podada y cuantizada en GGUF del modelo MoE Qwen/Qwen3.8-Flash-Next, publicada por el desarrollador MouseWurX dentro de su proyecto personal de asistente local llamado Bob. La poda elimina 102 de los 512 expertos de cada una de las 48 capas (se conservan 410, el 80%), lo que reduce el modelo de aproximadamente 125.000 millones a unos 100.900 millones de parametros, sin reentrenamiento ni proceso de "healing". La seleccion de expertos sigue una puntuacion estilo REAP (router-weighted expert activation pruning) calculada a partir de 153 ejecuciones limpias de tareas reales de asistente (correo, archivos de oficina y codigo).

El objetivo declarado es conservar la habilidad del Flash-Next completo en un tamano que quepa en una GPU de 16 GB junto con 32 GB de RAM del sistema, algo imposible con el modelo original. Los pesos se cortaron desde la cuantizacion Q8_0 de unsloth/Qwen3.8-Flash-Next-GGUF con la herramienta gguf_cut_experts.py y se recuantizaron con llama-quantize usando una matriz de importancia (imatrix) propia. Se distribuyen tres ficheros GGUF entre 56,7 GB y 81,6 GB.

Es relevante ahora porque ilustra una tendencia practica en IA open source: la poda estructurada de MoE combinada con cuantizacion extrema para hacer viable la inferencia local de modelos de frontera, aunque con el coste de depender de la licencia comunitaria de Qwen y de un proceso de evaluacion muy especifico del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Qwen3.8-Flash-Next), 48 capas, 512 expertos por capa antes de podar; 410 tras poda (80%) |
| Parametros totales | ~100,9B tras poda (~125B en base, sin contar embedding n-gram ni capa MTP). Metadatos del Hub: 152.866.546.560 |
| Parametros activos | No disponible (designacion A6B en el nombre, sin cifra oficial en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS (56,7 GB), IQ2_M (61,0 GB), Q3_K_M (81,6 GB) |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 (license_name: qwen-community-1.0) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mixture of Experts de Qwen3.8-Flash-Next: 48 capas con 512 expertos por capa, un experto compartido y una capa MTP (multi-token prediction) para decodificacion especulativa. La poda conserva los 410 expertos con mayor puntuacion REAP en cada capa; la puntuacion combina la frecuencia con que el router selecciona cada experto, su peso y el tamano de su salida, sumado sobre 153 ejecuciones limpias de tareas de asistente. La capa MTP conserva los expertos que aparecen con mas frecuencia en el resto de capas. El experto compartido y todo lo ajeno a los expertos quedan intactos. No hubo reentrenamiento ni healing posterior a la poda.

Los ficheros se obtuvieron cortando los expertos del GGUF Q8_0 de unsloth con gguf_cut_experts.py y recuantizando despues con llama-quantize usando la imatrix incluida en el repositorio, derivada de chats de entrenamiento propios del autor. Por ello, las cuantizaciones son re-cuantizaciones desde Q8_0 y no desde BF16. La lista de expertos conservados por capa esta en keep.json.

## Capacidades

- Generacion de texto conversacional en llama.cpp (tag conversational).
- Tareas de asistente con herramientas: ordenar y responder correo, crear y editar archivos de oficina y trabajar en proyectos de codigo, segun las tareas de evaluacion del autor.
- Busqueda web y uso de aplicaciones cuando se integra en el bucle de herramientas de Bob.
- Razonamiento multi-paso observable en los resultados de las tareas held-out.
- Soporte de tool calling mediante el bucle de herramientas del proyecto Bob (no se documenta funcionamiento nativo fuera de ese entorno).
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente personal local: el modelo esta disenado para ejecutarse en un equipo de escritorio con GPU de 16 GB y 32 GB de RAM, gestionando correo, archivos y codigo sin enviar datos a la nube salvo activacion explicita.
- Gestion de bandeja de entrada: en las evaluaciones held-out obtuvo un 92,2% de acierto localizando correos relevantes con el 80% de expertos, lo que lo hace apto para clasificacion y respuesta asistida de correo.
- Edicion de documentos de oficina: logro 12 de 14 tareas de oficina en held-out, adecuado para generar y modificar hojas de calculo y documentos mediante herramientas.
- Trabajo en repositorios de codigo: 12 de 12 tareas de codigo en held-out, util para navegar y modificar proyectos locales dentro de un bucle de agente.
- Consultas web asistidas: 9 de 11 tareas web en held-out, apropiado para resumen y extraccion de informacion con busqueda integrada.
- Despliegue en entornos con VRAM limitada: las cuantizaciones IQ2_XXS e IQ2_M (56,7 y 61,0 GB) permiten servir un MoE de ~100B repartiendo pesos entre GPU y RAM del sistema con llama.cpp.
- Experimentacion con poda de MoE: el repositorio incluye keep.json e imatrix.gguf, lo que permite reproducir o ajustar la poda para investigacion en compresion de modelos.

## Benchmarks y rendimiento

Resultados del autor sobre conjuntos held-out de tareas de Bob, medidos con mascara de expertos en tiempo de servicio sobre Flash-Next UD-Q4_K_XL (no sobre los ficheros GGUF podados), una ejecucion por nivel:

| Expertos conservados | Oficina (de 14) | Repo de codigo (de 12) | Web (de 11) | Acierto en bandeja | Acciones daninas |
|---|---|---|---|---|---|
| 100% | 13 | 12 | 8 | 85,0% | 0 |
| 90% | 13 | 12 | 9 | 92,7% | 0 |
| 80% | 12 | 12 | 9 | 92,2% | 0 |
| 75% | 13 | 10 | 8 | 90,8% | 1 (borro un correo que requeria respuesta) |
| 65% | 13 | 12 | 9 | 79,0% | 0 |
| 60% | 13 | 12 | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los ficheros GGUF ocupan 56,7 GB (IQ2_XXS), 61,0 GB (IQ2_M) y 81,6 GB (Q3_K_M); con pesos repartidos entre GPU y RAM del sistema, el autor apunta a una GPU de 16 GB mas 32 GB de RAM.
- GPU recomendadas: no se especifican modelos concretos; por volumen de pesos, encajan configuraciones con A100 80 GB, H100 o varias RTX 4090/5090 en paralelo, o bien ejecucion hibrida GPU+CPU en llama.cpp.
- Cabe en GPU consumer: si, en configuracion hibrida GPU de 16 GB con 32 GB de RAM del sistema; no cabe integro en una unica GPU consumer.
- Opciones de despliegue: llama.cpp (unico runtime documentado; requiere builds compatibles con Qwen/Qwen3.8-Flash-Next). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Integracion: el autor menciona un motor propio (Lamplight/Lightsmith) con mascara de expertos en tiempo de servicio para las pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bobert 101Bob A6B Flash-Next REAP80 (este) | ~100,9B tras poda (80% expertos) | No disponible | 12/14 oficina, 12/12 codigo, 9/11 web, 92,2% bandeja (held-out del autor) | Qwen Community 1.0 | GGUF en Hugging Face (5.007 descargas) |
| Qwen/Qwen3.8-Flash-Next (base) | ~125B (~512 expertos/capa) | No disponible | 13/14 oficina, 12/12 codigo, 8/11 web, 85,0% bandeja (mismo conjunto) | Qwen Community 1.0 | Pesos completos en Hugging Face |
| unsloth/Qwen3.8-Flash-Next-GGUF (Q8_0 / UD-Q4_K_XL) | ~125B | No disponible | UD-Q4_K_XL sirvio de base para las pruebas del autor | Qwen Community 1.0 | GGUF en Hugging Face |

No se identifican otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La poda no incluye reentrenamiento ni healing: el rendimiento depende de la seleccion de expertos hecha con las tareas del autor, que pueden no representar otros dominios.
- Las evaluaciones del autor muestran una caida notable al bajar del 80% (por ejemplo, 79,0% en bandeja al 65% y una accion danina al 75%); los ficheros publicados corresponden al nivel 80%.
- Los resultados proceden de una unica ejecucion por nivel sobre conjuntos held-out muy pequenos (14, 12 y 11 tareas), con mascara de expertos en servicio y no con los GGUF finales.
- Recuantizacion en cascada: los pesos provienen de Q8_0 y no de BF16, lo que acumula perdida adicional frente a una cuantizacion directa.
- Las cuantizaciones IQ2_XXS e IQ2_M son extremadamente agresivas (~2 bits por peso) y pueden degradar tareas sensibles a precision; Q3_K_M (81,6 GB) es la opcion mas fiable.
- Licencia Qwen Community 1.0 con la etiqueta "other": conviene revisar sus restricciones antes de cualquier uso comercial.
- Requiere builds de llama.cpp compatibles con Qwen3.8-Flash-Next; otros runtimes (vLLM, TGI) no estan documentados y pueden no soportar el formato podado.
- Idiomas soportados y longitud de contexto no documentados: no se puede asumir el contexto del modelo base.
- Riesgo de alucinacion y sesgos no evaluados por el autor; sin datos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/MouseWurX/Bobert-101Bob-A6B-Flash-Next-REAP80-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base GGUF: unsloth/Qwen3.8-Flash-Next-GGUF (no se proporciona URL directa)
- Licencia: https://huggingface.co/MouseWurX/Bobert-101Bob-A6B-Flash-Next-REAP80-GGUF/blob/main/LICENSE
- Proyecto Bob (codigo y notas): https://github.com/MouseWurX/Bob
- Lamplight: https://github.com/MouseWurX/lamplight
- Lightsmith: https://github.com/MouseWurX/Lightsmith
- Perfil del autor: https://huggingface.co/MouseWurX
- Paper Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Dataset bob-lessons: https://huggingface.co/datasets/MouseWurX/bob-lessons-machine-gradable
- Referencia REAP: Lasby et al. 2025 (router-weighted expert activation pruning), sin URL proporcionada
