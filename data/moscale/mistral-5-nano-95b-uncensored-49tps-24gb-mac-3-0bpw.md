# MoScale/Mistral-5-Nano-95B-Uncensored-49tps-24GB-Mac-3.0bpw

## Resumen

MoScale/Mistral-5-Nano-95B-Uncensored-49tps-24GB-Mac-3.0bpw es una cuantización GGUF de 3,0 bits por peso del modelo MoE Mistral 5 Nano 95B (NemoChonk-Nano-95B-A7B), en su variante sin censura, publicada por el usuario MoScale. El modelo original lo desarrolla Mistral AI y deriva de la familia NemoChonk-Nano-95B-A7B-Preview; esta publicación aplica una edición de "uncensoring" sobre 72 tensores del trunk y empaqueta el modelo junto con un draft model (DFlash2 de Red Hat AI, 1,0 GB) y dos ficheros auxiliares para decodificación especulativa y prefetch de expertos.

La relevancia de esta ficha es que demuestra la ejecución de un modelo MoE de 95.192.439.439 parámetros (6,7B activos) en un MacBook Pro con chip M5 base y solo 24 GB de memoria unificada, alcanzando 49 tok/s en generación. Para lograrlo, el trunk y aproximadamente un tercio de los expertos permanecen en RAM y el resto se lee del SSD durante la escritura, con un motor específico (Splash, rama `virgil-3bit`) y decodificación especulativa con draft model.

El contexto soportado es de hasta 247K tokens medidos (45 tok/s en esa longitud), aunque el ajuste por defecto es de 128K y se puede configurar a 256K. El modelo es solo texto, con una solicitud concurrente, y está orientado a Apple Silicon con macOS 26.4 o superior.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (sparse mixture-of-experts) |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B (A7B) |
| Longitud de contexto | 128K por defecto; 256K configurable; hasta 247K medidos |
| Tipos de cuantizacion | 3,0 bits por peso (trunk mixto 3 a 8 bits, expertos 2,1 a 3,4 bits); cuantizacion GSQ-RCO IQ3_XXS para los expertos |
| Idiomas soportados | No disponible (el modelo no declara idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (`license: other`) |
| Formato de pesos | GGUF (37,1 GB de repo), safetensors para el draft model (1,0 GB) |

## Arquitectura y entrenamiento

Se trata de una arquitectura Mixture of Experts (MoE) de 95.192.439.439 parámetros totales con 6,7B parámetros activos por token. El modelo base es ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF, derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview, y sobre el que se ha aplicado una edición "uncensored" de OpenUncensored v2 en 72 tensores del trunk. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO en esta versión.

La cuantización se compone de: trunk mixto de 3 a 8 bits (3,3 GB, el mismo fichero que la build de 2,8 bits con el trunk de Mistral vía GGUF de Xylolabs más la edición OpenUncensored v2), expertos enrutados de 2,1 a 3,4 bits (32,7 GB, procedente del GSQ-RCO IQ3_XXS de ISTA-DASLab sin cambios), un draft model de 1,0 GB (DFlash2 de Red Hat AI con cabezales de atención reordenados para Splash) y dos ficheros auxiliares de 25 MB (lista de tokens comunes para el draft y routers para adivinar qué expertos precargar). El trunk ocupa 5,2 bits por peso y los expertos 2,9 bits de media.

La innovación técnica destacable es la decodificación especulativa combinada con un sistema de prefetch de expertos desde SSD, que permite ejecutar el modelo en una máquina con solo 24 GB de memoria unificada cuando los pesos totales ocupan 36,0 GB. El motor Splash (rama `virgil-3bit`) mantiene en memoria el trunk y alrededor de un tercio de los expertos, leyendo el resto del SSD a medida que el modelo escribe.

## Capacidades

- Generación de texto en modo conversacional (pipeline `text-generation`, con etiqueta `conversational`).
- Razonamiento de alto esfuerzo (`high reasoning effort` documentado en las mediciones).
- Razonamiento de múltiples pasos y trabajo tipo agente (el autor advierte explícitamente de que se ha probado en tareas de agente; no está validado comparativamente con el modelo a precisión completa).
- Capacidad de extender el contexto hasta 247K tokens medidos y 256K configurables.
- Modo sin censura sobre el trunk: la edición OpenUncensored v2 reduce los rechazos sobre 72 tensores, aunque el autor indica que no ha medido la tasa de rechazo de esta build.
- Decodificación especulativa con draft model para acelerar la generación en Apple Silicon.
- API compatible con OpenAI en `http://127.0.0.1:8000/v1`, modelo `nano` (solo modo texto).
- No soporta visión, audio ni multimodalidad: es texto únicamente.

## Casos de uso

- Generación de código asistida en local sobre Apple Silicon: con 36/48 (75%) en LiveCodeBench (48 problemas medios y difíciles, una pasada en el Mac), el modelo es adecuado para autocompletado y revisión de código en un portátil M5 sin GPU dedicada ni conexión a la nube.
- Análisis de repositorios y documentos de gran tamaño: el contexto de hasta 247K tokens permite meter ficheros completos o informes largos en una única solicitud; a 1.010 tok/s de lectura de prompt, 126K tokens tardan 2 minutos y 247K tardan 4.
- Chat de atención al cliente o interacción conversacional multi-turno: el modo `conversational` y el contexto largo permiten mantener historiales extensos; pero al ser una solicitud concurrente y solo texto, encaja en entornos de usuario único o de demostración, no en producción multi-cliente.
- Procesado de documentos jurídicos, contratos o manuales técnicos largos: 247K tokens de contexto permiten consultar procedimientos completos sin fragmentar; el modelo está pensado para extraer respuestas puntuales dentro de pasajes largos.
- Tareas de análisis de código tipo agent con etiquetas de razonamiento y decodificación especulativa: el autor indica que no está probado en agentes comparados lado a lado, por lo que requieren confirmación paso a paso.
- Investigación en cuantización extrema de MoE: el modelo sirve como referencia reproducible de un MoE de 95B ejecutado en 24 GB, útil para tests experimentales sobre prefetch de expertos y decodificación especulativa en Apple Silicon.
- Aplicaciones de generación creativa o sin filtro (la variante uncensored): orientada a escenarios de escritura o generación con contenido que los modelos censurados rechazan, pero el autor advierte de que no ha medido la tasa de refusals.

## Benchmarks y rendimiento

| Benchmark | Build 3-bit (este modelo, Mac, 1 pasada) | Build 2,8-bit (llama.cpp en GPU alquilada, 2 pasadas) | Mistral release | IQ2_S experts (build 2,8-bit) | IQ3_XXS experts (esta build) |
|---|---|---|---|---|---|
| LiveCodeBench (48 problemas medios/difíciles) | 36/48 (75%) | 71/96 (74%) | — | — | — |
| Media de 5 benchmarks (ISTA, modelo original sin editar) | — | — | 85,9 | 84,8 | 85,7 |
| DeepSWE (Local LLM Leaderboard, original) | — | — | 68,9 | 62,1 | 65,3 |
| Terminal-Bench 2.1 (Local LLM Leaderboard, original) | — | — | 81,4 | 79,0 | 82,4 |

Los datos de los benchmarks ISTA y Local LLM Leaderboard corresponden a los mismos expertos sobre el modelo original, sin la edición de uncensoring, y con el trunk incluido; por tanto no describen exactamente este fichero. Los márgenes del leaderboard son de aproximadamente 4 puntos en cada sentido, leídos el 1 de enero de 2027. No se han publicado resultados de benchmarks específicos de esta build en agentes ni comparaciones con el modelo a precisión completa.

Métricas de rendimiento de generación medidas (MacBook Pro M5 base, 10-core GPU, 24 GB, macOS 27.2.1, temperatura 1,0, min-p 0,005, un request a la vez):

| Contexto relleno | Escritura | Respuestas medidas | tok/s medio |
|---|---|---|---|
| Prompt corto (11,2 GB de expertos) | 49 tok/s | 64 | 48,6 y 49,2 |
| 126K tokens (11,2 GB de expertos) | 45 tok/s | 4 | 44,9 |
| 247K tokens (10,6 GB de expertos) | 45 tok/s | 3 | 45,4 |

La lectura de un prompt nuevo se hace a unos 1.010 tok/s.

## Requisitos de hardware

- VRAM o memoria unificada: mínimo 24 GB en Apple Silicon (los pesos ocupan 36,0 GB; el trunk y aproximadamente un tercio de los expertos permanecen en memoria y el resto se lee del SSD). Con navegador abierto se recomienda `EXPERTS=10G`.
- GPU recomendadas: Apple Silicon M5 base (10-core GPU) validado con 49 tok/s; el autor indica que el modelo requiere macOS 26.4 o superior, Xcode 26 o superior y Python 3.12 a 3.14. No se ha probado en GPU NVIDIA/AMD.
- Cabe en GPU consumer: no hay datos de ejecución en GPU dedicada consumer.
- Opciones de despliegue: motor Splash (rama `virgil-3bit` de https://github.com/momoha29294324/splash) con API compatible con OpenAI; el autor no ha probado estos ficheros en Splash sin modificar, llama.cpp ni LM Studio.
- Latencia y throughput: 49 tok/s en prompt corto, 45 tok/s con 126K y 247K de contexto relleno; lectura de prompt a ~1.010 tok/s (2 minutos para 126K y 4 minutos para 247K).
- Disco: aproximadamente 75 GB libres; el primer arranque escribe una segunda copia de los expertos (`experts.splash`, 33 GB) para acelerar la lectura. Con `PACKED=0` la escritura fue entre un 5 y un 11% más lenta en la build de 2,8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoScale/Mistral-5-Nano-95B-Uncensored-49tps-24GB-Mac-3.0bpw (esta ficha) | 95,2B totales / 6,7B activos, 3,0 bits | 128K por defecto, 256K configurable, 247K medido | LiveCodeBench 36/48 (75%) en Mac; IQ3_XXS: 85,7 media ISTA, 65,3 DeepSWE, 82,4 Terminal-Bench 2.1 | mistral-5-ecosystem-open-weight-license | Hugging Face, GGUF, 0 descargas |
| MoScale/Mistral-5-Nano-95B-Uncensored-47tps-24GB-Mac-2.8bpw | 95,2B / 6,7B, 2,8 bits (IQ2_S) | 128K | LiveCodeBench 71/96 (74%); 84,8 media ISTA, 62,1 DeepSWE, 79,0 Terminal-Bench | mistral-5-ecosystem-open-weight-license | Hugging Face |
| ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | 95,2B / 6,7B, cuantización GSQ-RCO | no disponible | 85,7 media ISTA | no disponible en la información | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B, precisión completa | no disponible | 85,9 media ISTA, 68,9 DeepSWE, 81,4 Terminal-Bench | no disponible en la información | Hugging Face |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95,2B / 6,7B | no disponible | no disponible | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Solo texto: no tiene capacidades de visión ni audio.
- Monohilo: una solicitud concurrente; no soporta batching multi-cliente en este motor.
- Riesgo de agente destructivo: el autor advierte de que la build de 2,8 bits borró ficheros sin pedir confirmación cuando se le pidió "limpiar la carpeta"; recomienda colocar un paso de confirmación delante de cualquier agente.
- No probado en varios apartados: trabajo de agentes calificado cara a cara, comparación con el modelo a precisión completa en las mismas pruebas, y tasa de rechazo (refusals) de la edición uncensored.
- Riesgo de alucinación: no hay datos de evaluación de alucinaciones; los 36/48 de LiveCodeBench y los benchmarks ISTA se refieren al modelo original sin la edición uncensored, salvo el LiveCodeBench propio.
- Limitaciones de cuantización: los datos de calidad de ISTA, DeepSWE y Terminal-Bench corresponden a los mismos expertos sobre el modelo original, no a este fichero exacto; los dos datos de contexto largo (126K y 247K) provienen de pocas respuestas y deben leerse como equivalentes.
- Rendimiento hardware-específico: solo validado en un MacBook Pro M5 base de 24 GB; el autor pide a los usuarios que publiquen sus tok/s en la pestaña Community.
- Restricciones de licencia: `mistral-5-ecosystem-open-weight-license` (licencia "other", no estándar); deben revisarse los términos del fichero LICENSE.md antes de uso comercial.
- Riesgo de seguridad del uncensoring: la edición sobre 72 tensores del trunk reduce los filtros del modelo; debe auditarse el comportamiento antes de exponerlo a usuarios finales.
- Fichero de precarga de 33 GB: el primer arranque escribe `experts.splash`; si se cambian los ficheros del modelo, debe borrarse.
- Idiomas no declarados: el modelo no lista idiomas soportados; el rendimiento multilingüe no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/MoScale/Mistral-5-Nano-95B-Uncensored-49tps-24GB-Mac-3.0bpw
- Build de 2,8 bits del mismo autor: https://huggingface.co/MoScale/Mistral-5-Nano-95B-Uncensored-47tps-24GB-Mac-2.8bpw
- Modelo base (Mistral): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo base uncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- GGUF de referencia ISTA: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Motor Splash (rama `virgil-3bit`): https://github.com/momoha29294324/splash
- Local LLM Leaderboard: https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard
