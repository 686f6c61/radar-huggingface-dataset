# kingjones777/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-Heretic-ROCmFP4-FAST-imatrix-GGUF

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-Heretic-ROCmFP4-FAST-imatrix-GGUF es una cuantización en formato GGUF con tipos de tensor ROCmFP4 del modelo denso Qwen3.8-27B, en la variante fusionada y "uncensored" de DavidAU. Lo publica el usuario kingjones777 y está pensado específicamente para aceleradores AMD con arquitectura gfx1151 (Ryzen AI Max+ 395, Strix Halo), donde requiere un fork de llama.cpp denominado ROCmFPX para cargar los tipos ROCmFP4.

El paquete es multimodal: incluye la torre de visión completa de Qwen3.5-VL (encoder deepstack de 27 capas) en un fichero `mmproj` BF16, y soporta decodificación especulativa mediante cabezas MTP (multi-token prediction) de 1,68 GB en Q4. Con MTP activado el rendimiento pasa de unos 13 tok/s en decodificación plana a 27-33 tok/s en código, razonamiento y JSON sobre Strix Halo.

Es relevante ahora porque demuestra una vía práctica de inferencia de un modelo de 27B con visión y decodificación especulativa sobre hardware AMD de consumo con memoria unificada, un terreno donde las cuantizaciones estándar y los runtimes habituales tienen menos soporte que en NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso `qwen3_5`, con capas de atención estándar y de atención lineal; torre de visión Qwen3.5-VL (encoder deepstack de 27 capas); cabeza MTP para decodificación especulativa |
| Parámetros totales | 27B (según el nombre del modelo base; el recuento de parámetros del repo no está verificado) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32.768 tokens en la configuración de referencia (`-c 32768`) |
| Tipos de cuantización | ROCmFP4 (FAST, calibrado con importance matrix); cabezas MTP en Q4_0; torre de visión en BF16; caché KV en q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tipos de tensor ROCmFP4, requiere el fork ROCmFPX de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un `qwen3_5` denso de 27B que combina capas de atención clásica con capas de atención lineal, lo que reduce el coste de atención en contextos largos. Sobre el modelo original, DavidAU aplicó una fusión ("TURBO-Fable-Cold-Fusion-735-882-Heretic") que elimina el comportamiento de rechazo y produce una variante sin censura. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La contribución de esta publicación es la cuantización: un build ROCmFP4 calibrado con importance matrix (imatrix) y optimizado para velocidad ("FAST"). Según el autor, la imatrix aporta una mejora modesta de perplejidad (−0,57% en WikiText-2 raw, de 6,6959 a 6,6577), mucho menor que en modelos MoE, porque este 27B fusionado es poco sensible a la imatrix. Se incluyen además dos cabezas MTP Q4_0 (la propia de DavidAU y la del Qwen3.8-27B base) que proponen hasta 4 tokens por paso y son verificadas por el modelo principal en una sola pasada.

## Capacidades

- Generación de texto y razonamiento en modo denso con hasta 32.768 tokens de contexto.
- Comprensión de imágenes mediante la torre de visión Qwen3.5-VL incluida (`mmproj` BF16), con entrada en formato chat `image_url` compatible con la API de OpenAI.
- Decodificación especulativa MTP con cabezas dedicadas de 1,68 GB, que duplican o triplican el throughput en código, razonamiento y JSON.
- Modo de razonamiento opcional: la configuración de referencia lo desactiva con `--reasoning off`, pero puede activarse para permitir el "thinking".
- Salida estructurada JSON y soporte de plantillas Jinja (`--jinja`).
- Variante sin censura: el merge de DavidAU elimina las negativas a responder.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y uso como agente: no documentados explícitamente en la model card; el modo de razonamiento y la salida JSON son compatibles con flujos agénticos, pero no hay confirmación del autor.

## Casos de uso

- Inferencia local en Ryzen AI Max+ 395: el paquete está calibrado para gfx1151 con offload completo y ofrece 27-33 tok/s con MTP, lo que hace viable un 27B denso en un equipo de escritorio con memoria unificada.
- Asistencia de código en local: con la cabeza MTP del modelo base se alcanzan 28,31 tok/s en cargas de código, suficiente para autocompletado y generación de funciones en un IDE sin depender de la nube.
- Generación de JSON estructurado: es la carga con mejor rendimiento (32,5-33,1 tok/s con MTP), adecuada para extracción de datos, clasificación y pipelines de integración con APIs.
- Análisis de imágenes con preguntas en lenguaje natural: la torre de visión permite describir, clasificar o extraer información de imágenes; el autor verificó que una imagen roja devuelve "Red" con unos 1.024 tokens de imagen.
- Razonamiento multi-paso con modo thinking: activando el razonamiento y usando la cabeza MTP propia de DavidAU (aceptación de borrador 0,667) se obtienen 28,24 tok/s, útil para tareas de análisis que requieren cadenas de pensamiento.
- Investigación sobre cuantización y decodificación especulativa: el repositorio documenta comparativas controladas de cabezas MTP, profundidades de borrador y calibración imatrix, útil como referencia reproducible para estudiar el impacto de estas técnicas en hardware AMD.
- Despliegue de servidor local con `llama-server`: la configuración recomendada con `-np 1`, flash attention y caché KV q8_0 permite servir un único usuario con contexto de 32K en hardware de consumo.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4, offload completo), 4 cargas fijas, greedy, 256 tokens, mediana de 3 ejecuciones (tok/s):

| Cabeza de borrador | Código | Prosa | Razonamiento | JSON |
|---|---|---|---|---|
| Ninguna (decodificación plana) | 12,99 | 12,83 | 12,83 | 12,84 |
| Cabeza propia de DavidAU (Q4_0) | 27,06 | 16,53 | 28,24 | 32,50 |
| Cabeza de Qwen3.8-27B base (Q4_0) | 28,31 | 18,65 | 26,96 | 33,13 |
| Referencia: Qwen3.8-27B base + su cabeza | 30,54 | 18,45 | 32,25 | 34,98 |

Calidad (WikiText-2 raw, `-c 512`):

| Build | Perplejidad |
|---|---|
| FAST sin imatrix (control) | 6,6959 ± 0,042 |
| FAST con imatrix (este) | 6,6577 ± 0,042 (−0,57%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el autor indica que los pesos ocupan aproximadamente 15 GB en este build ROCmFP4; el repo completo pesa 19,2 GB (incluye `mmproj` BF16 y cabezas MTP). Con contexto de 32K y caché KV q8_0 se necesita margen adicional.
- GPU recomendadas: Ryzen AI Max+ 395 (gfx1151, Strix Halo) es el objetivo declarado; no hay datos de rendimiento en A100, H100 ni RTX 4090.
- GPU de consumo: cabe en hardware con 16 GB o más de memoria unificada o dedicada, pero los tipos ROCmFP4 solo se cargan con el fork ROCmFPX compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`.
- Despliegue: `llama-server` del fork ROCmFPX (no funciona con llama.cpp estándar); no hay soporte documentado para vLLM, Ollama ni TGI.
- Latencia y throughput: 12,8-13,0 tok/s en decodificación plana; 27-33 tok/s con MTP en código, razonamiento y JSON; 16-19 tok/s en prosa libre incluso con MTP.
- Requisitos de configuración: `-np 1` obligatorio para MTP en gfx1151, `--spec-draft-p-min 0.0` para no limitar el borrador, `--image-min-tokens 1024` para visión (por debajo de ese valor Qwen-VL degrada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este build (Qwen3.8-27B TURBO-Fable-Cold-Fusion-Heretic ROCmFP4) | 27B denso | 32K | Apache 2.0 | Sin censura, visión y MTP, solo ROCmFPX en gfx1151 |
| Qwen3.8-27B base | 27B denso | No disponible | Apache 2.0 | Mismo rendimiento plano (13,0-13,2 tok/s); con MTP supera a este build ~9% global y ~12% en razonamiento |
| DavidAU Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU | 27B denso | No disponible | No disponible en la información | Modelo base sin cuantizar de este repo; misma fusión sin censura |

No se dispone de comparativas con otras familias de modelos del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación sin censura: el merge elimina el comportamiento de rechazo; el autor advierte que debe usarse de forma deliberada y asumiendo la responsabilidad sobre la salida.
- Dependencia de runtime: no carga en llama.cpp estándar; requiere compilar el fork ROCmFPX. Los tipos ROCmFP4 están orientados a gfx1151, por lo que la portabilidad a otras GPU es incierta.
- Rendimiento inferior al modelo base con MTP: los pesos fusionados son más difíciles de predecir para el borrador (aceptación 0,59-0,67 frente a 0,75 en el base), lo que supone ~9% menos de velocidad global y ~12% menos en razonamiento.
- Prosa libre: MTP apenas ayuda en texto libre (16-19 tok/s), por lo que la ganancia se concentra en código, razonamiento y JSON.
- Visión degradada con pocos tokens de imagen: por debajo de ~1.024 tokens de imagen la calidad cae; es obligatorio configurar `--image-min-tokens 1024`.
- Contexto limitado a 32K en la configuración de referencia, aunque el modelo base pueda soportar más.
- Idiomas soportados no documentados; no hay garantías de calidad multilingüe.
- Riesgo de alucinación: no hay evaluaciones publicadas de fiabilidad ni de benchmarks estándar.
- Licencia Apache 2.0 en el repo, pero la procedencia del merge sin censura y sus implicaciones de uso comercial no están detalladas por el autor.
- La imatrix aporta una mejora mínima (−0,57% de perplejidad), por lo que no debe esperarse un salto de calidad frente al build sin imatrix.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-Heretic-ROCmFP4-FAST-imatrix-GGUF
- Modelo base (DavidAU): https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Fork ROCmFPX (kingjones30): https://github.com/kingjones30/ROCmFPX
- Fork ROCmFPX original (charlie12345): https://github.com/charlie12345/ROCmFPX
