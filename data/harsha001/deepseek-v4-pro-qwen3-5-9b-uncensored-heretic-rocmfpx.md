# Harsha001/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-ROCmFPX

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-ROCmFPX es una cuantización en formato GGUF del modelo de vision-lenguaje y razonamiento de 9B de xtools-at, que a su vez deriva de la versión original de Jackrong, un ajuste fino de Qwen3.5-9B destilado a partir de respuestas de DeepSeek-V4-Pro y orientado a matemáticas y disciplinas STEM. El modelo base ha sido sometido al proceso Heretic, que elimina el comportamiento de rechazo (abliteración), de modo que las respuestas a solicitudes que un modelo con entrenamiento de seguridad rechazaría pasan a ser aceptadas.

El trabajo de Harsha001 consiste en generar archivos GGUF cuantizados con el formato ROCmFPX (8-bit, 6-bit y 4-bit para Strix Halo) junto con el codificador de visión en F16. La relevancia de esta publicación radica en que los archivos ROCmFPX ofrecen una fidelidad frente a BF16 ligeramente superior a la de las cuantizaciones estándar de llama.cpp con un tamaño menor (por ejemplo, el Q8_0 ROCmFPX mide 9,6 GB y presenta KL 0,00018 frente a los 9,9 GB y KL 0,00026 del Q8_0 estándar).

El modelo soporta seis idiomas (inglés, chino, coreano, japonés, español y ruso), tiene una ventana de contexto no especificada en la información disponible y se distribuye bajo licencia Apache-2.0. Es importante señalar que los archivos ROCmFPX requieren un fork específico de llama.cpp (HV3002/ROCmFPX) y que, según el autor, no han sido probados todavía en hardware AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-9B) con cabeza de predicción multi-token (MTP) de una capa y codificador de visión |
| Parametros totales | 9.197.094.144 (aproximadamente 9,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 ROCmFPX (8-bit), Q6_K ROCmFPX / Q6_0_ROCMFPX (6-bit), Q4_0 ROCmFP4_STRIX_O8 (4-bit para Strix Halo); codificador de visión en F16 |
| Idiomas soportados | Inglés, chino, coreano, japonés, español, ruso |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con cuantización ROCmFPX propietaria del fork HV3002/ROCmFPX) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen3.5-9B destilado a partir de respuestas de DeepSeek-V4-Pro, con foco declarado en matemáticas y STEM. La arquitectura subyacente es un transformer denso de aproximadamente 9,2B parámetros, con un codificador de visión separado (archivo `mmproj` en F16 de 0,9 GB) que habilita el pipeline `image-text-to-text`, y una cabeza de predicción multi-token (MTP) de una capa incluida en los archivos GGUF pero no probada por el autor de la cuantización.

Sobre el modelo original de Jackrong se aplicó el proceso Heretic de xtools-at, que elimina el comportamiento de rechazo mediante abliteración. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La cuantización ROCmFPX fue evaluada con `llama-perplexity --kl-divergence` frente a un GGUF BF16 convertido desde los pesos de xtools-at (perplejidad 7,13), usando 40 fragmentos de 512 tokens de Wikipedia en inglés (wikitext-2) sobre una GPU NVIDIA GB10 tras expandir cada archivo a F16. Los resultados muestran que el Q8_0 ROCmFPX (KL 0,00018, 99,3% de mismo token top) supera al Q8_0 estándar (KL 0,00026, 99,2%) con menor tamaño, mientras que el Q6_K ROCmFPX (KL 0,0020, 97,7%) queda prácticamente empatado con el Q6_K estándar (KL 0,0019, 97,8%). El archivo de 4 bits para Strix Halo no tiene métricas KL publicadas.

## Capacidades

- Generación de texto y razonamiento con bloque de pensamiento (etiquetas think) antes de la respuesta final.
- Razonamiento matemático y resolución de problemas STEM, herencia del ajuste fino destilado de DeepSeek-V4-Pro.
- Comprensión de imágenes y texto (vision-language): descripción de imágenes, respuesta a preguntas visuales.
- Capacidades multilingües en inglés, chino, coreano, japonés, español y ruso.
- Predicción multi-token (MTP) de una capa presente en los pesos, aunque no verificada.
- Comportamiento sin rechazos (abliterated): el modelo acepta solicitudes que un modelo con entrenamiento de seguridad rechazaría.
- No se menciona soporte de tool calling, function calling ni capacidades de agente en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de sistemas sin entrenamiento de rechazo en entornos controlados, comparando sus respuestas con las de la versión original con seguridad.
- Evaluación de cuantizaciones ROCmFPX: los archivos permiten medir fidelidad frente a BF16 y rendimiento en hardware AMD Strix Halo, con métricas KL ya publicadas para 8 y 6 bits que sirven de referencia.
- Asistente matemático y STEM en local: el ajuste fino destilado de DeepSeek-V4-Pro está orientado a matemáticas y ciencias, y el tamaño de 9B permite ejecutarlo en equipos de sobremesa con GPU consumer.
- Procesamiento de documentos con imágenes: el codificador de visión en F16 permite extraer información de capturas, diagramas o figuras en flujos de análisis documental.
- Atención multilingüe en seis idiomas: útil para clasificación, resumen o generación en inglés, chino, coreano, japonés, español y ruso sin cambiar de modelo.
- Experimentación con decodificación especulativa: la cabeza MTP incluida en los GGUF puede emplearse para probar técnicas de predicción multi-token, aunque el autor no la ha validado.
- Prototipado en Strix Halo: el archivo de 4 bits ROCmFP4_STRIX_O8 (6,8 GB) está diseñado para maximizar velocidad en equipos AMD Strix Halo con memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares). Los únicos datos cuantitativos son las métricas de fidelidad de cuantización frente a BF16:

| Archivo | Tamano | KL a BF16 | Mismo token top |
|---|---:|---:|---:|
| Q8_0 ROCmFPX | 9,6 GB | 0,00018 | 99,3% |
| Q6_K ROCmFPX (Q6_0_ROCMFPX) | 7,6 GB | 0,0020 | 97,7% |
| Q4_0 ROCmFP4_STRIX_O8 | 6,8 GB | no medido | no medido |
| Q6_K estándar (referencia) | 7,6 GB | 0,0019 | 97,8% |
| Q8_0 estándar (referencia) | 9,9 GB | 0,00026 | 99,2% |
| Q4_K_M estándar (referencia) | 5,8 GB | 0,014 | 94,4% |

Las métricas se midieron con `llama-perplexity --kl-divergence` sobre wikitext-2 (40 fragmentos de 512 tokens) en una GPU NVIDIA GB10. El autor advierte que estos datos corresponden a texto general en inglés y no dicen nada directo sobre el rendimiento en matemáticas o razonamiento STEM.

Pruebas cualitativas breves en CPU con decodificación greedy: respuestas correctas a preguntas de cultura general (capital de Francia, 17 × 23 = 391, capital de Australia), descripción correcta de una imagen de una figura de zorro y de un casco de bicicleta, y 0 rechazos en 10 solicitudes que un modelo con seguridad rechazaría y en 8 preguntas inofensivas de apariencia arriesgada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,6 GB para el Q8_0 ROCmFPX, 7,6 GB para el Q6_K ROCmFPX y 6,8 GB para el Q4_0 ROCmFP4_STRIX_O8, más 0,9 GB del codificador de visión F16 si se procesan imágenes.
- GPU recomendadas: el autor orienta los archivos ROCmFPX a hardware AMD Strix Halo; las métricas KL se midieron en una NVIDIA GB10.
- GPU consumer: los archivos de 6,8 a 9,6 GB caben en GPUs consumer con 12 GB o más de VRAM (por ejemplo, RTX 4070 Ti o superiores); el Q4 de Strix Halo está pensado para memoria unificada de ese tipo de APU.
- Opciones de despliegue: exclusivamente el fork HV3002/ROCmFPX de llama.cpp (compilación del 7 de noviembre de 2026 o posterior). llama.cpp estándar, LM Studio, Ollama y versiones antiguas de ROCmFPX no cargan estos archivos según el autor.
- Latencia y throughput: no disponibles para este modelo. El autor menciona como referencia otro modelo distinto (DeepSeek-V4.1-Flash-1214) que alcanza unos 21 tokens por segundo en un Strix Halo de 128 GB.
- Advertencia: los archivos ROCmFPX no han sido probados todavía en hardware AMD; el autor pide a la comunidad que reporte velocidad y calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-ROCmFPX | 9,2B | no disponible | KL 0,00018 (Q8_0) respecto a BF16 | Apache-2.0 | GGUF ROCmFPX, requiere fork HV3002 |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9,2B | no disponible | referencia BF16 (perplejidad 7,13 en wikitext-2) | Apache-2.0 | pesos completos en Hugging Face |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | 9,2B | no disponible | no disponible | Apache-2.0 | pesos completos en Hugging Face |
| Qwen3.5-9B (base) | 9,2B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a la cadena de derivación del propio modelo, ya que no se han proporcionado datos de benchmarks ni de contexto que permitan contrastarlo con alternativas de otros autores.

## Limitaciones y advertencias

- Entrenamiento de seguridad eliminado: el proceso Heretic suprime el comportamiento de rechazo, por lo que el modelo puede cumplir solicitudes dañinas, poco éticas, ofensivas o ilegales. El usuario es plenamente responsable del uso y debe cumplir la legislación aplicable.
- No debe exponerse a usuarios finales sin capas propias de seguridad y moderación.
- Compatibilidad restringida: los archivos ROCmFPX solo cargan en el fork HV3002/ROCmFPX; llama.cpp estándar, LM Studio, Ollama y builds anteriores fallan.
- Sin probar en hardware AMD: el propio autor indica que los archivos no se han validado en AMD y que faltan datos de velocidad y calidad en esa plataforma.
- Cabeza MTP no verificada: los GGUF incluyen la cabeza de predicción multi-token de una capa, pero no se ha probado.
- Métricas de cuantización limitadas a inglés general: los valores KL se midieron sobre wikitext-2 y no reflejan el rendimiento en matemáticas, razonamiento o visión.
- El archivo de 4 bits para Strix Halo solo pasó una prueba breve de respuesta y carece de métricas KL publicadas.
- Longitud de contexto no especificada en la información disponible.
- Sesgos y alucinaciones: no hay documentación específica sobre sesgos conocidos ni tasas de alucinación para este modelo.
- Publicación no oficial: el autor declara que no es un lanzamiento oficial y atribuye todo el crédito a Jackrong, al equipo de Qwen y a xtools-at.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-ROCmFPX
- Modelo base (decensored): https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Modelo original: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Modelo relacionado mencionado en la model card: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
