# lackonendes/PAW-56B-X3.1-GGUF

## Resumen

PAW-56B-X3.1 es una cuantización en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario lackonendes. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.500 millones de parámetros activos y 56.000 millones de parámetros totales empaquetados, incluyendo una tabla de n-gramas PLE de 20.500 millones de filas. El objetivo declarado es ejecutar el modelo completo con su ventana de contexto de 262.144 tokens en una única GPU RTX 3090 de 24 GB, manteniendo todos los expertos enrutados residentes en la GPU.

La contribución técnica principal es el uso de un códec de cuantización propio denominado trellis-codec, que codifica los tensores de expertos con tasas de bits por peso (bpw) que van desde 2,0 hasta 8,0, y que requiere un motor de inferencia específico llamado TRUSS (rama `q4lite`), ya que llama.cpp estándar no puede leer los tensores de expertos `m3_trellis`. El autor reporta 155 tok/s de generación con el borrador especulativo MTP acoplado y unos 3.900 tok/s de prefill en una RTX 3090.

El modelo se distribuye en varios archivos que se abren conjuntamente: una base fija (tronco denso más tabla PLE) y un overlay de expertos que se puede intercambiar según el compromiso deseado entre calidad y tamaño. La licencia es Apache 2.0 y el repositorio ocupa 275,2 GB, con 1.688 descargas registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con bloque MTP (multi-token prediction) y tabla de n-gramas PLE |
| Parametros totales | 56.000 millones (incluye tabla PLE de 20.500 millones de filas); metadatos del Hub: 4.105.236.480 |
| Parametros activos | 35.500 millones (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Trellis-codec a 2.0, 2.5, 3.0, 3.5, 3.725, 4.0, 6.0 y 8.0 bpw; base en Q8_0 con tabla PLE int8; borrador MTP a 4.0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (base, overlays de expertos y borrador MTP separados) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa y selección top-8, según se deduce de la descripción del enrutamiento incluida en la model card. La distribución PAW separa el modelo en dos componentes: una base que contiene el tronco denso cuantizado en Q8_0 más la tabla PLE de n-gramas en int8, y un overlay que contiene únicamente los expertos enrutados, codificados con el códec trellis a la tasa bpw elegida. La base nunca cambia; solo se intercambia el overlay para mover el punto de calidad/tamaño.

El autor no documenta los datos de entrenamiento del modelo base ni si hubo RLHF o DPO, ya que esta ficha describe una cuantización, no un entrenamiento desde cero. La innovación técnica destacable es el propio códec trellis y el motor TRUSS, que permite mantener todos los expertos residentes en la GPU a 4,0 bpw con 1,2 GiB de VRAM libre a contexto completo. El borrador especulativo MTP es un bloque propio del modelo codificado a 4,0 bpw que acelera la decodificación entre un 1,3 y un 1,5 veces, con verificación exacta por parte del modelo objetivo (salida byte a byte idéntica en 8 de 8 prompts voraces). El autor reporta tasas de aceptación del 24 al 41 por ciento con 3 a 5 borradores y del 65 al 71 por ciento con un solo borrador.

La calibración de los overlays se realizó contra el modelo BF16 oficial, verificado por sha256. El 13 de diciembre de 2026 se corrigió un defecto que afectaba a los expertos enrutados de la capa 10 en todas las versiones anteriores, y se recalibraron las capas 11 a 39 en varios tamaños.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Generación de código, incluyendo escenas three.js/WebGL completas generadas en un solo paso a partir de un prompt textual, según las demos del autor.
- Decodificación especulativa mediante el bloque MTP opcional, con salida exacta verificada por el modelo objetivo.
- Contexto largo de 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el autor menciona tráfico de agente real en las mediciones de latencia.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local con contexto largo: el modelo puede mantener 262.144 tokens de contexto en una sola RTX 3090 a 4,0 bpw, lo que permite cargar repositorios completos o archivos extensos y generar código con coherencia global, sin depender de servicios en la nube.
- Generación de escenas 3D y gráficos WebGL: las demos del autor muestran escenas de 100.000 y 200.000 vóxeles generadas en un solo paso desde un prompt de texto, un caso adecuado para prototipado rápido de entornos three.js.
- Procesamiento de documentación técnica extensa: con 262.144 tokens de ventana, se pueden resumir o extraer información de manuales, contratos o bases de código de gran tamaño en una sola pasada, sin trocear el contexto.
- Despliegue en estación de trabajo con una sola GPU: al caber en 24 GB a 4,0 bpw con 1,2 GiB libres, es adecuado para entornos de desarrollo individuales donde no hay clúster multi-GPU disponible.
- Experimentación con cuantización extrema: los overlays de 2,0 a 3,0 bpw permiten probar el modelo en GPUs con 8 a 12 GB de VRAM, con la contrapartida de un KL mayor (0,2954 a 2,0 bpw frente a 0,0527 a 4,0 bpw).
- Servicio de inferencia con decodificación especulativa: el borrador MTP eleva la generación de 100,9 a 155,3 tok/s en decodificación voraz, lo que resulta útil para aplicaciones interactivas que requieren baja latencia por token.
- Evaluación comparativa de códecs de cuantización: investigadores que estudien técnicas de compresión de modelos MoE pueden usar los distintos overlays y las métricas KL publicadas como referencia reproducible.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (KL divergencia media contra el modelo BF16 en wikitext-2 test, 32 ventanas de 1.024 tokens, segunda mitad puntuada, 16.352 tokens) y de rendimiento en una RTX 3090 con TRUSS.

| Overlay | Tasa (bpw) | Tamano | KL medio | Top-1 |
|---|---:|---:|---:|---:|
| 8.0 bpw | 8.000 | 30,15 GiB | 0,0289 | 93,25 % |
| 6.0 bpw | 6.000 | 22,65 GiB | 0,0294 | 93,11 % |
| 4.0 bpw (recomendado) | 4.000 | 15,15 GiB | 0,0527 | 90,86 % |
| 3.7 bpw (K4fit) | 3,725 | 13,97 GiB | 0,0743 | 89,26 % |
| 3.5 bpw | 3,500 | 13,27 GiB | 0,0893 | 88,36 % |
| 3.0 bpw | 3,000 | 11,40 GiB | 0,1097 | 87,22 % |
| 2.5 bpw | 2,500 | 9,52 GiB | 0,2356 | 81,47 % |
| 2.0 bpw | 2,000 | 7,65 GiB | 0,2954 | 79,29 % |

La perplejidad BF16 en esos mismos tokens es 6,86. El autor señala que entre el 90 y el 99 por ciento del KL restante corresponde a desempates casi idénticos en el enrutamiento top-8 de 256, por lo que el KL extremo a extremo se reduce lentamente al subir la tasa de expertos.

Rendimiento de decodificación en una RTX 3090 con TRUSS:

| Escenario | Sin borrador | Con borrador MTP (3 borradores, min-p 0,5) |
|---|---:|---:|
| Decodificación voraz, 4,0 bpw | 100,9 tok/s | 155,3 tok/s |
| Respuestas de 100 a 2.000 tokens | 83,4 tok/s | 134,8 tok/s |
| Respuestas de 2.000 tokens o más | 72,3 tok/s | 94,8 tok/s |
| Exactitud | — | byte a byte idéntica en 8 de 8 prompts |

Prefill: unos 3.900 tok/s. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 15,15 GiB para el overlay de 4,0 bpw más la base de 22,24 GiB compartida; el autor reporta 1,2 GiB de VRAM libre a 262.144 tokens a 4,0 bpw en una RTX 3090.
- GPU recomendadas: RTX 3090 (24 GB) para el overlay de 4,0 bpw y menores; los overlays de 6,0 y 8,0 bpw no caben en 24 GB y requieren una GPU más memoria de host, con una compilación del motor K5–K8.
- Cabe en GPU de consumo: sí, en RTX 3090 a 4,0 bpw; los overlays de 2,0 a 3,5 bpw caben en GPUs de 8 a 16 GB, aunque el autor no detalla estos escenarios.
- Opciones de despliegue: exclusivamente TRUSS (rama `q4lite`, compilación con CUDA, por ejemplo `-DCMAKE_CUDA_ARCHITECTURES=86`); llama.cpp estándar no puede leer los tensores `m3_trellis`. El autor menciona dependencias de servicio como FastAPI, uvicorn, anyio y numpy.
- Latencia y throughput: 155 tok/s de generación con borrador MTP y 101 tok/s sin él en decodificación voraz; 3.900 tok/s de prefill; el prefill es el coste principal porque los expertos no residentes cruzan PCIe en cada fragmento de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PAW-56B-X3.1 (esta ficha) | 56.000 M totales, 35.500 M activos | 262.144 | Apache 2.0 | GGUF en Hugging Face, requiere TRUSS | Cuantización trellis con overlays de 2,0 a 8,0 bpw |
| Qwen/Qwen4-35B-A3B (modelo base) | 35.500 M activos | no disponible | no disponible | Hugging Face | Modelo original en BF16; referencia de calidad |
| Otras cuantizaciones GGUF del mismo base | 35.500 M activos | no disponible | Apache 2.0 (presumible) | llama.cpp estándar | No disponibles en la información proporcionada |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables en la información proporcionada, por lo que la comparación se limita al modelo base y a la propia familia de overlays.

## Limitaciones y advertencias

- Requiere un motor de inferencia no estándar (TRUSS, rama `q4lite`); no funciona con llama.cpp estándar ni, presumiblemente, con vLLM, Ollama o TGI sin adaptación.
- El prefill es lento en comparación con la decodificación porque los expertos no residentes cruzan PCIe en cada fragmento de prompt.
- Los overlays de 6,0 y 8,0 bpw no caben en 24 GB y necesitan una GPU más memoria de host con una compilación específica del motor (K5–K8).
- Riesgo de alucinación: no evaluado en la información disponible; es una cuantización, por lo que hereda los sesgos y limitaciones del modelo base Qwen4-35B-A3B.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero el autor no detalla restricciones adicionales sobre el códec trellis ni sobre el motor TRUSS.
- Historial de defectos: todas las versiones anteriores al 13 de diciembre de 2026 tenían expertos enrutados corruptos en la capa 10; conviene verificar el sha256 de cada archivo (`<file>.sha256`) antes de usarlo.
- El KL medio entre overlays de 6,0 y 8,0 bpw está dentro del ruido (±0,003), por lo que subir de tasa no garantiza mejoras proporcionales en uso real.
- La tabla de n-gramas PLE de 20.500 millones de filas infla el recuento de parámetros totales; el rendimiento efectivo depende de los 35.500 millones activos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lackonendes/PAW-56B-X3.1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor TRUSS: https://github.com/irawanw/truss
- Demos (vídeo pagoda, 100k vóxeles): https://huggingface.co/lackonendes/PAW-56B-X3.1-GGUF/resolve/main/assets/pagoda_100k.webm
- Demos (vídeo jardín Eiffel, 200k vóxeles): https://huggingface.co/lackonendes/PAW-56B-X3.1-GGUF/resolve/main/assets/eiffel_200k.mp4
