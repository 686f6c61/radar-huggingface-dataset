# kingjones777/MiniCPM-V-4.7-35B-A3B-ROCmFP4-GGUF

## Resumen

MiniCPM-V-4.7-35B-A3B-ROCmFP4-GGUF es una colección de cuantizaciones GGUF en formato ROCmFP4 del modelo multimodal openbmb/MiniCPM-V-4.7-35B-A3B, publicada por el usuario kingjones777 y optimizada para GPU AMD Strix Halo (arquitectura gfx1151, Ryzen AI Max+ 395). El modelo base emplea una arquitectura MoE con unos 34.660 millones de parámetros totales, de los cuales solo una fracción se activa por token (el sufijo A3B indica aproximadamente 3.000 millones de parámetros activos), lo que permite inferencia local a velocidades altas en hardware de consumo con memoria unificada.

El repositorio incluye tres ficheros: dos builds cuantizados (LEAN y LEAN-Q6K-trunk, en torno a 19,85 y 20,18 GB) y un drafter DSpark adicional en Q8_0 para decodificación especulativa. Las cuantizaciones se generaron con la herramienta `superroc-quant` y están pensadas para ejecutarse con el motor Super Roc, un fork de llama.cpp especializado en Strix Halo, aunque también funcionan con el fork público ROCmFPX.

La relevancia actual es doble: por un lado, demuestra que un MoE multimodal de ~35B puede ejecutarse con una ventana de contexto de 131.072 tokens en un único chip AMD con 128 GB de memoria unificada, alcanzando 67,93 tok/s de generación y hasta 1.842,4 tok/s de prompt processing; por otro, introduce el formato ROCmFP4 (4,5 bits por peso con dos escalas por cada 32 pesos), que aún no es reconocido por Hugging Face y requiere herramientas específicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con capas recurrentes; modelo base MiniCPM-V-4.7-35B-A3B de openbmb |
| Parametros totales | 34.659.889.792 (~34,66B) |
| Parametros activos | ~3B (según el sufijo A3B del nombre; dato exacto no disponible) |
| Longitud de contexto | 131.072 tokens (contexto cargado en la medición publicada) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso, dos escalas por 32 pesos) combinado con Q6_K (6,56 bits) para ciertas capas; routers en FP32; drafter en Q8_0/BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors solo para el modelo base original) |

Tabla de ficheros publicados:

| Fichero | Cuantizacion | Bits/peso medios | Tamano |
|---|---|---:|---:|
| MiniCPM-V-4.7-35B-A3B-ROCmFP4-LEAN.gguf | ROCmFP4 + Q6_K en output head e input embedding | 4,58 | 19,84 GB |
| MiniCPM-V-4.7-35B-A3B-ROCmFP4-LEAN-Q6K-trunk.gguf | ROCmFP4 + Q6_K en attention, output head, input embedding y capas recurrentes | 4,65 | 20,17 GB |
| dspark-MiniCPM-V-4.7-35B-A3B-Q8_0.gguf | Q8_0/BF16 (drafter DSpark) | No disponible | 0,56 GB |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts multimodal desarrollado por OpenBMB (MiniCPM-V 4.7, variante 35B-A3B). El tag `qwen35moe` de la model card sugiere una base arquitectónica heredada de la familia Qwen para el componente MoE, aunque el detalle completo de la arquitectura no está documentado en la información disponible. El sufijo A3B indica que de los ~34,66B de parámetros totales se activan aproximadamente 3B por token, lo que reduce de forma drástica el coste de inferencia frente a un denso equivalente.

Las capas de atención y recurrentes conviven en este modelo: la build C (LEAN-Q6K-trunk) mantiene en Q6_K precisamente las matrices de atención y de las capas recurrentes, mientras que la build A las comprime a ROCmFP4 con Q6_K solo en la cabeza de salida y el embedding de entrada. Los routers del MoE permanecen en FP32 en ambas builds, un detalle relevante para la estabilidad del enrutamiento en cuantizaciones agresivas.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO del modelo base; esa información no figura en la model card del repositorio cuantizado. La innovación destacable de este repositorio es el formato ROCmFP4, diseñado por el equipo ROCmFPX para GPU AMD, junto con la decodificación especulativa mediante el drafter DSpark (aunque, según el autor, este drafter solo es compatible con Super Roc, no con el fork público, que rechaza el fichero por contener 62 tensores frente a los 58 que espera su cargador).

## Capacidades

- Generación de texto multimodal (MiniCPM-V es una familia vision-language: el modelo base integra visión y lenguaje).
- Razonamiento con modo thinking: el autor indica que las etiquetas think se activan por petición con `chat_template_kwargs.enable_thinking` (por defecto desactivado en el comando de ejemplo).
- Tool calling: la medición publicada registra 7/8 llamadas correctas en modo required y 7/8 en modo auto.
- Conversaciones multi-turno con contexto largo: ventana de 131.072 tokens, con caché de prompt (en la medición, 6.962 de 6.986 tokens del segundo turno se sirvieron desde caché).
- Generación de código: incluida en las métricas medidas por el autor (68,2 tok/s de media en dos prompts de código).
- Decodificación especulativa mediante drafter DSpark (solo en Super Roc; no compatible con el fork público ROCmFPX).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente multimodal local para análisis de documentos e imágenes: MiniCPM-V es una familia vision-language; con ~20 GB de GGUF y 128 GB de memoria unificada de un Strix Halo se puede mantener en memoria junto con el sistema y otros procesos, procesando entradas con imágenes en un equipo personal sin GPU dedicada.
- Atención al cliente automatizada multi-turno: la ventana de 131.072 tokens y la caché de prompt medida (6.962/6.986 tokens reutilizados en el segundo turno) permiten mantener historiales de conversación largos sin recomputar el preámbulo en cada turno, lo que reduce la latencia percibida.
- Generación de código asistida en IDE o CLI local: el modelo alcanza ~68 tok/s de generación de código en Ryzen AI Max+ 395, una velocidad que permite escribir código interactivamente sin conexión a la nube y sin coste por token.
- Agentes con tool calling: con 7/8 llamadas correctas en ambas modalidades, puede integrarse en pipelines de agentes que invocan funciones externas y encadenan varios pasos de razonamiento (activando el modo thinking por petición).
- Procesamiento batch de prompts largos (RAG, resúmenes): el prompt processing medido (1.768,3 tok/s a 1K de contexto y 1.842,4 tok/s a 8K) indica buen throughput para prellenar contextos extensos antes de una respuesta corta, típico de RAG y resumen documental.
- Evaluación e investigación en hardware AMD: el repositorio sirve como artefacto de referencia de ROCmFP4 y de Strix Halo, permitiendo a investigadores comparar perplejidad y velocidad frente a cuantizaciones estándar (Q4_K_M) y reproducir el estudio de calidad publicado por el autor.
- Despliegue en entornos con restricciones de red o datos sensibles: al ejecutarse localmente con licencia Apache-2.0 y sin dependencias de servicios externos, encaja en casos como sanidad, legal o defensa donde los datos no pueden salir del equipo.

## Benchmarks y rendimiento

El autor no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandarizados del modelo. Los datos disponibles son de velocidad y de perplejidad relativa:

| Metrica | Valor | Entorno |
|---|---:|---|
| Tiempo de carga | 13 s | Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0 |
| Prompt tok/s (p1K) | 1.768,3 | Mismo entorno |
| Prompt tok/s (p8K) | 1.842,4 | Mismo entorno |
| Generacion tok/s (p1K) | 67,93 | Mismo entorno |
| Generacion tok/s (p8K) | 62,48 | Mismo entorno |
| Generacion de codigo tok/s | 68,2 (media de 2 prompts) | Mismo entorno |
| Tool calls (required / auto) | 7/8 / 7/8 | Mismo entorno |
| Caché de prompt turno 2 | 6.962 / 6.986 tokens | Mismo entorno |
| Perplejidad relativa build C vs stock | 1,0130 [1,0091; 1,0169] | `llama-perplexity`, `wiki.test.raw`, n_ctx 512, 320 chunks |
| Perplejidad relativa build A vs stock | 1,0317 [1,0274; 1,0360] | Mismo protocolo |

Comparativa de velocidad en el fork público ROCmFPX: build A decodifica 55,5 tok/s de código frente a 55,4 de stock Q4_K_M (y en Super Roc, 1,15–1,20x respecto a stock: 66,53/63,36/60,73/56,61 tok/s a 1,6K/6,3K/13,4K/26,8K). La build C es un 3,5–4,9% más lenta que A en Super Roc y pretende bajar de la barra de perplejidad de 1,02.

"No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible."

## Requisitos de hardware

- VRAM/memoria: los ficheros pesan 19,84 GB (build A) y 20,17 GB (build C); se requiere al menos esa memoria, más overhead de contexto (la ventana de 131.072 tokens consume memoria adicional no cuantificada en la información disponible).
- GPU objetivo: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151), donde se midieron todas las cifras publicadas.
- Previsualización en otras AMD: el autor indica que existe un build AMD Preview 1 para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, algunas capas van a memoria de sistema a menor velocidad.
- Cabe en GPU de consumo: sí, en Strix Halo con 128 GB de memoria unificada; en dGPU convencionales cabría solo en modelos con 24 GB o más, siempre que se implemente ROCmFP4 (no disponible información de soporte en NVIDIA).
- Opciones de despliegue: Super Roc (motor principal, con `superroc serve`), integración con Lemonade (`lemonade pull/chat`), fork público ROCmFPX, y llama.cpp/ggml como base (MIT). vLLM, Ollama y TGI no se mencionan como soportados para este formato.
- Latencia/throughput: ver tabla de benchmarks (67,93 tok/s de generación, 1.768,3 tok/s de prompt a 1K, 13 s de carga, una petición a la vez).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B-ROCmFP4 (este repo) | ~34,66B totales, ~3B activos | 131.072 tokens | 67,93 tok/s gen, 1.768,3 tok/s prompt (Strix Halo); perplejidad relativa 1,013–1,032 | Apache-2.0 | GGUF en HF; motor Super Roc/ROCmFPX |
| openbmb/MiniCPM-V-4.7-35B-A3B (base) | ~34,66B totales, ~3B activos | No disponible en la información | Referencia de stock; Q4_K_M ~55,4 tok/s de código en ROCmFPX | Apache-2.0 (según este repo) | Modelo base en HF |
| Qwen MoE equivalente (tag `qwen35moe`) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Stock Q4_K_M del mismo modelo | ~34,66B totales, ~3B activos | 131.072 (según ejemplo de ejecución) | 55,4 tok/s de código (ROCmFPX público) | Apache-2.0 | Cuantizaciones GGUF estándar |

La comparativa con terceros modelos de la misma categoría (p. ej. otros vision-language MoE de ~30-40B) no está disponible en la información proporcionada. El cotejo más informativo es frente a su propio modelo base y a la cuantización estándar Q4_K_M, que el autor presenta como referencia.

## Limitaciones y advertencias

- Los tensores ROCmFP4 no son reconocidos por Hugging Face; la etiqueta de cuantización que muestra el Hub puede diferir de la real (leerla del propio fichero).
- Las cuantizaciones ROCmFP4 requieren herramientas y motores específicos (Super Roc o el fork ROCmFPX); no son GGUF estándar y no funcionan en llama.cpp canónico ni en Ollama/vLLM sin soporte añadido.
- El drafter DSpark no es compatible con el fork público ROCmFPX ni, según el autor, tampoco con el drafter F16 de openbmb (error de tensores esperados: 62 vs 58); solo funciona en Super Roc.
- La build A supera la barra de perplejidad relativa de 1,02 (1,0317 [1,0274; 1,0360]), lo que implica degradación medible de calidad frente al stock; la build C la cumple (1,0130) pero es un 3,5–4,9% más lenta.
- No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni evaluación de sesgos o alucinaciones en la información disponible.
- No hay información sobre idiomas soportados; el comportamiento multilingüe no está documentado.
- Las cifras de velocidad se obtuvieron con una sola petición concurrente; el throughput con batching o concurrencia no está medido.
- Las velocidades solo están verificadas en Ryzen AI Max+ 395 (gfx1151); en otras AMD el soporte es de previsualización y sin datos de rendimiento.
- Licencia Apache-2.0 según el repositorio; no se incluye el texto completo de la licencia ni comprobación de condiciones del modelo base más allá del campo `license`. Cualquier uso comercial debería verificar la licencia del modelo base openbmb/MiniCPM-V-4.7-35B-A3B directamente en su card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/MiniCPM-V-4.7-35B-A3B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de integración con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
