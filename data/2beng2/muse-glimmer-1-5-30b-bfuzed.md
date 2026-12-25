# 2beng2/Muse-Glimmer-1.5-30B-BFuzed

## Resumen

Muse-Glimmer-1.5-30B-BFuzed es un empaquetado del modelo denso Muse-Glimmer-1.5-30B de Meta para el motor de inferencia BFuzed. El repositorio, publicado por el usuario 2beng2, ofrece siete ficheros: un nivel sin pérdida que reproduce bit a bit los pesos oficiales en BF16 y seis niveles con cuantización con pérdida en formato trellis EXL3 de ExLlamaV3. Los ficheros incluyen además un modelo borrador para decodificación especulativa (DFlash2) y el tokenizador.

Con 30.000 millones de parámetros en arquitectura densa, la relevancia de este empaquetado está en la gestión de memoria: cada nivel indica qué parte se lee por token desde la VRAM de una única GPU y qué parte (embeddings del tokenizador y codificador de imagen) permanece en RAM del sistema. El nivel más comprimido, BFuzed4.46, ocupa 16,6 GB en disco y 12,1 GB en GPU, lo que permite ejecutar un modelo de 30B en tarjetas de consumo de gama alta.

El repositorio tiene 201,9 GB, no registra descargas ni likes y fue creado el 24 de diciembre de 2026. Todas las capacidades multimodales (imagen y vídeo) se mantienen en todos los niveles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (dense), sin mezcla de expertos |
| Parametros totales | 30B (segun nombre y modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (la model card cita un prompt de 32K tokens en sus pruebas de velocidad) |
| Tipos de cuantizacion | BFuzed16 (sin perdida, 16 bits comprimidos), BFuzed8.73, BFuzed8.19, BFuzed7.87, BFuzed7.33, BFuzed6.42 y BFuzed4.46 (cuantizacion trellis EXL3, bits por peso medios) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (se aplica tambien la politica de uso de Meta) |
| Formato de pesos | `.bfuzed` (formato propietario del motor BFuzed), con `tokenizer.json` y `config.json` aparte |
| Tamano del repositorio | 201,9 GB (siete niveles) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Modelo borrador | Muse-Glimmer-1.5-30B-assistant (DFlash2, 1,2 GB, cuantizado y reempaquetado) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B con soporte multimodal de imagen y vídeo. La model card del empaquetado no detalla el número de capas, cabezas de atención ni la composición del dataset de entrenamiento; solo indica que el modelo procede de Meta bajo licencia Apache 2.0 y que existe un modelo asistente (Muse-Glimmer-1.5-30B-assistant) destinado a decodificación especulativa.

La innovación técnica de este repositorio no está en el modelo sino en el empaquetado. BFuzed16 almacena los pesos BF16 comprimidos sin pérdida (40,6 GB en disco, 36,1 GB en GPU) y permite verificar checksums al cargar y durante la ejecución. Los niveles con pérdida emplean el formato de cuantización trellis EXL3 de ExLlamaV3: el nivel BFuzed8.73 obtiene una divergencia KL media de 0,00007 frente a BFuzed16 sobre 33.482 tokens de sesiones de agente, código, matemáticas y WikiText, con un 99,8 % de coincidencia en el token de mayor probabilidad. La decodificación especulativa con DFlash2 no altera la salida: el texto es bit a bit idéntico al de decodificación simple.

## Capacidades

- Generación de texto en modo conversación, prosa y salida estructurada (JSON o formatos restringidos), con velocidades diferenciadas en la model card.
- Procesamiento multimodal de imagen y vídeo en todos los niveles del empaquetado.
- Razonamiento y generación de código y matemáticas, inferido de las categorías de evaluación del KLD (sesiones de agente, código y matemáticas).
- Carga y verificación de integridad de pesos con checksums embebidos en cada fichero y comprobación continua en memoria.
- Decodificación especulativa opcional mediante el modelo borrador DFlash2, con salida idéntica a la decodificación estándar.
- Estrategia de memoria híbrida: los pesos leídos en cada token residen en VRAM y el resto (embeddings e imagen) en RAM.
- Selección entre varios niveles de calidad dentro de la misma carpeta de modelos mediante `--model <nivel>`.
- Tool calling, agentes, modo de razonamiento extendido y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un modelo de 30B en una única GPU de consumo: el nivel BFuzed4.46 requiere 12,1 GB de VRAM para los pesos activos, lo que permite ejecutar el modelo en tarjetas de 16 GB o más sin cuantización adicional por parte del usuario.
- Aplicaciones con entrada de imagen o vídeo: todos los niveles conservan el codificador de imagen sin pérdida, así que un sistema de extracción de información de documentos escaneados o de análisis de vídeo puede usar el nivel más grande que quepa en la GPU.
- Generación de salida estructurada de alta velocidad: en una RTX 5090, el nivel BFuzed6.42 alcanza 850 tokens/s y el BFuzed4.46 llega a 1.015 tokens/s en salida estructurada, adecuado para pipelines de extracción de datos con formato fijo.
- Chat conversacional de baja latencia: los niveles 8.73 y 8.19 superan los 170 tokens/s en conversación con DFlash2, con calidad prácticamente indistinguible del nivel sin pérdida (KLD 0,00007 y 0,00010).
- Verificación de reproducibilidad en investigación: BFuzed16 reproduce bit a bit los pesos oficiales de Meta, por lo que sirve como referencia para comparar resultados experimentales con la versión original.
- Procesamiento de prompts largos: con un prompt de 32K tokens el nivel BFuzed4.46 procesa a 6.270 tokens/s, útil en resumen de documentos extensos o análisis de repositorios de código.
- Integración en entornos Windows y Linux con GPU NVIDIA: el motor BFuzed cubre ambos sistemas operativos y gestiona la mezcla de VRAM y RAM sin configuración manual de rutas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo incluye métricas de fidelidad de cuantización y velocidad.

Fidelidad frente a BFuzed16:

| Nivel | KLD media | Coincidencia token top | Tamaño en disco | En GPU |
|---|---|---|---|---|
| BFuzed16 | referencia | 100 % | 40,6 GB | 36,1 GB |
| BFuzed8.73 | 0,00007 | 99,8 % | 32,5 GB | 28,0 GB |
| BFuzed8.19 | 0,00010 | 99,7 % | 30,5 GB | 26,0 GB |
| BFuzed7.87 | 0,00017 | 99,7 % | 29,3 GB | 24,8 GB |
| BFuzed7.33 | 0,00025 | 99,6 % | 27,3 GB | 22,8 GB |
| BFuzed6.42 | 0,00078 | 99,3 % | 23,9 GB | 19,4 GB |
| BFuzed4.46 | 0,0122 | 97,0 % | 16,6 GB | 12,1 GB |

Velocidad en RTX 5090 (tokens/s, DFlash2, una petición, respuestas de 1.200 tokens, temperatura 0,6, top-p 0,95, top-k 20):

| Nivel | Conversacion | Prosa | Salida estructurada | Prompt de 32K |
|---|---|---|---|---|
| BFuzed16 | 86 | 71 | 325 | 3.560 |
| BFuzed8.73 | 174 | 118 | 598 | 4.010 |
| BFuzed8.19 | 178 | 128 | 638 | 4.040 |
| BFuzed7.87 | 185 | 127 | 626 | 3.970 |
| BFuzed7.33 | 198 | 140 | 674 | 4.080 |
| BFuzed6.42 | 208 | 162 | 850 | 4.200 |
| BFuzed4.46 | 260 | 212 | 1.015 | 6.270 |

## Requisitos de hardware

- VRAM mínima para los pesos activos: 12,1 GB (BFuzed4.46) hasta 36,1 GB (BFuzed16); el resto (embeddings y codificador de imagen) se lee desde RAM del sistema.
- BFuzed16 supera la memoria de una RTX 5090: en las pruebas, 7,7 GB se leyeron desde RAM.
- GPU de consumo: el nivel BFuzed4.46 cabe en tarjetas de 16 GB o más (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090, RTX 5080, RTX 5090). Los niveles 6.42 y 7.33 encajan en tarjetas de 24 GB como la RTX 4090; por encima de 28 GB se necesita hardware profesional.
- GPU profesionales: A100 de 40/80 GB, H100 y L40S pueden alojar el nivel BFuzed8.73 (28,0 GB en GPU) o incluso BFuzed16 en el caso de 40 GB o más.
- Motor de despliegue: únicamente el motor BFuzed (Windows y Linux, GPU NVIDIA), todavía pendiente de enlace de versión que soporte Muse Glimmer. No se ofrecen pesos GGUF, safetensors, vLLM, llama.cpp ni Ollama en este repositorio.
- Borrador DFlash2: 1,2 GB adicionales, opcional, para decodificación especulativa con salida idéntica.
- Latencia y throughput: los datos de la tabla anterior corresponden a una RTX 5090 con una petición concurrente; no hay cifras de concurrencia múltiple ni de otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-BFuzed (nivel 8.19) | 30B denso | no disponible | 178 tok/s en conversación (RTX 5090) | Apache 2.0 | Hugging Face, motor BFuzed |
| Muse-Glimmer-1.5-30B original | 30B denso | no disponible | no disponible | Apache 2.0 | Hugging Face, pesos BF16 |
| Muse-Glimmer-1.5-30B-assistant (DFlash2) | modelo borrador | no disponible | no aplica (decodificación especulativa) | Apache 2.0 | Hugging Face, modificado para BFuzed |

No se han encontrado en la información proporcionada alternativas externas de la misma categoría con datos comparables de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- El repositorio exige el motor BFuzed, cuya versión compatible con Muse Glimmer aún no tiene enlace publicado; los pesos `.bfuzed` no son utilizables en vLLM, llama.cpp, Ollama, TGI ni ExLlamaV3 convencional.
- Los niveles con pérdida introducen deriva: en BFuzed4.46 la KLD sube a 0,0122 y la coincidencia del token top baja al 97,0 %, con posible impacto en tareas sensibles a la precisión.
- La comprobación continua de checksums en memoria añade sobrecarga de cómputo y de memoria no cuantificada en la model card.
- El tamaño del repositorio (201,9 GB) y el fichero BFuzed16 (40,6 GB) requieren espacio en disco y ancho de banda de descarga considerables; se recomienda descargar solo el nivel necesario con `--include`.
- Sin datos de idiomas, sesgos, alucinación ni evaluación de seguridad en la información disponible.
- La licencia es Apache 2.0, pero se aplica además la política de uso de Meta del modelo base; conviene revisar sus restricciones antes de uso comercial.
- No hay datos de throughput con múltiples peticiones concurrentes ni de latencia en GPU distintas de la RTX 5090.
- El modelo soporta imagen y vídeo, pero no hay información sobre audio ni sobre el formato de entrada esperado.
- El autor del empaquetado (2beng2) no es Meta; el repositorio no tiene descargas ni validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/2beng2/Muse-Glimmer-1.5-30B-BFuzed
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- ExLlamaV3 (formato de cuantización EXL3): https://github.com/turboderp-org/exllamav3
- Motor BFuzed: no disponible (enlace pendiente según la model card)
- Paper, blog o demo: no disponible
