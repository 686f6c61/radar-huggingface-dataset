# 13fragments/kurrent-transcriber-1b-GGUF

## Resumen

Kurrent Transcriber 1B GGUF es la versión cuantizada en formato GGUF del modelo Kurrent Transcriber 1B v1.1, desarrollado por 13fragments. Se trata de un modelo multimodal de tipo imagen-a-texto especializado en el reconocimiento de escritura manuscrita histórica alemana (Handwritten Text Recognition, HTR), concretamente en las grafías Kurrent y Sütterlin, así como en manos alemanas relacionadas. Su propósito es transcribir páginas completas de documentos históricos línea a línea, tal como fueron escritas, sin modernizar el texto de forma silenciosa.

El modelo está construido sobre LightOnOCR-3-1B y cuenta con aproximadamente 596 millones de parámetros totales (el identificador comercial lo denomina "1B"). La versión GGUF permite ejecutar la transcripción de forma totalmente offline en CPU o en Apple Silicon sin necesidad de GPU NVIDIA ni de PyTorch, mediante `llama.cpp`. El paquete por defecto ocupa 1,09 GB (modelo de lenguaje en q8_0 más proyector de visión en q8_0) y existe una variante opcional con proyector en bf16 de 1,47 GB.

Es relevante ahora porque democratiza el acceso a la transcripción de archivos históricos alemanes en hardware de consumo: en un Apple M1 Pro procesa una página en unos 8,2 segundos, y en CPU x86 de 8 núcleos en torno a 21,9 segundos por página. La versión 1.1 se ha reconvertido por completo desde los pesos safetensors del modelo base v1.1, actualizando 469 de los 532 tensores respecto a la versión 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal imagen-a-texto (encoder de visión + modelo de lenguaje transformer), basada en LightOnOCR-3-1B |
| Parametros totales | 596.049.920 (dato safetensors del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q8_0 (modelo de lenguaje y proyector de visión), bf16 (proyector de visión opcional) |
| Idiomas soportados | Alemán (de) |
| Licencia | CC BY-SA 4.0 (pesos); Apache 2.0 (modelo base LightOnOCR-3-1B y script `transcribe.py`) |
| Formato de pesos | GGUF (`text-q8_0.gguf`, `mmproj-q8_0.gguf`, `mmproj-bf16.gguf`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal compuesta por un encoder de visión y un modelo de lenguaje, heredada de LightOnOCR-3-1B. En la conversión a GGUF se distinguen 532 tensores: 222 corresponden al encoder y proyección de visión, y 310 al modelo de lenguaje. La versión 1.1 entrena los 532 tensores y actualiza 469 respecto a la versión 1.0 a precisión bfloat16 (202 de 222 tensores de visión y 267 de 310 del modelo de lenguaje; 63 permanecen idénticos).

Los archivos GGUF se generaron con `convert_hf_to_gguf.py` de `llama.cpp` (build b12651) a partir de los `model.safetensors` del modelo base v1.1. El modelo de lenguaje se cuantiza a 8 bits (`--outtype q8_0`, 639 MB) y el proyector de visión también a 8 bits (`--mmproj --outtype q8_0`, 449 MB), lo que reduce la descarga de 1,47 GB a 1,09 GB y disminuye el pico de memoria en CPU. El proyector sin cuantizar se distribuye en bf16 (829 MB) porque, según la model card de LightOnOCR-HGH, el encoder de visión desborda en f16 sobre CUDA. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Transcripción de páginas completas de escritura manuscrita alemana histórica (Kurrent, Sütterlin y manos relacionadas) línea a línea.
- Salida diplomática opcional mediante `--raw` / `raw_text`, que preserva la ſ larga y las marcas originales sin modernización silenciosa.
- Salida de texto de lectura mapeado por defecto.
- Procesamiento de imágenes sueltas, carpetas de imágenes y archivos PDF a través del script `transcribe.py`.
- Ejecución offline en CPU o Apple Silicon sin PyTorch ni GPU NVIDIA, mediante `llama.cpp`.
- Arranque automático de un `llama-server` local y apagado al finalizar cuando no hay servidor en ejecución.
- Soporte de `--ngl 0` para forzar ejecución en CPU pura.
- Capacidad conversacional según los tags del repositorio (pipeline `image-text-to-text`).

## Casos de uso

- Digitalización de archivos históricos alemanes: el modelo transcribe páginas completas de registros parroquiales, actas y documentos administrativos en Kurrent, lo que permite convertir colecciones escaneadas en texto consultable sin depender de servicios en la nube.
- Investigación histórica y genealógica: investigadores pueden procesar lotes de imágenes o PDF en local y obtener borradores de transcripción que luego revisan manualmente contra el escaneo, agilizando el trabajo sobre corpus como el censo médico bávaro de 26.325 páginas.
- Despliegue en estaciones de trabajo sin GPU: al funcionar con `llama.cpp` en CPU x86 (21,9 s/página con 8 núcleos) o Apple Silicon (8,2 s/página en M1 Pro), encaja en entornos de archivo con hardware modesto.
- Preservación de grafías originales: mediante la salida `raw_text` se conservan la ſ larga y las marcas diplomáticas, útil para ediciones filológicas y estudios lingüísticos que requieren fidelidad al original.
- Procesamiento por lotes de PDF: el script acepta un PDF de entrada y aplica los pasos de imagen y salida publicados, lo que facilita la transcripción masiva de digitalizaciones archivísticas.
- Prototipado de pipelines HTR: al integrarse con `llama-server` y ofrecer pesos GGUF verificables con `SHA256SUMS`, sirve para construir y validar flujos de reconocimiento de escritura antes de escalar a infraestructura GPU con vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks sellados para estos archivos GGUF. La model card indica explícitamente que la puntuación de `0.070` de `cer_norm` mediano del modelo principal proviene únicamente del motor vLLM BF16 sobre GPU, y que los archivos GGUF no tienen puntuación de benchmark sellada.

| Metrica | Valor | Contexto |
|---|---|---|
| CER normalizado mediano | 0.070 | Solo modelo base v1.1 con vLLM BF16 en GPU; no aplica a GGUF |
| Similitud de texto media | 0.92 | GGUF v1.1 frente a vLLM v1.1, prueba de humo de 8 páginas |
| Velocidad Apple M1 Pro | 8,2 s/página | Prueba de humo de 8 páginas, par por defecto de 1,09 GB |
| Velocidad CPU x86 8 nucleos | 21,9 s/página | Mediana sobre 3 páginas grandes (>2044 px), llama.cpp b12651 |
| Velocidad CPU x86 4 nucleos | 37,9 s/página | Mediana sobre 3 páginas grandes |
| Velocidad Vulkan | 3,4 s/página | Mediana sobre 3 páginas grandes |
| Memoria RSS en CPU | 2,99 GB | Medición sobre páginas grandes |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el par por defecto de 1,09 GB puede ejecutarse en CPU con un pico de memoria RSS de aproximadamente 2,99 GB en las pruebas realizadas.
- GPU recomendadas: no se especifican GPU dedicadas; el modelo está pensado para CPU y Apple Silicon. El proyector en bf16 se justifica porque el encoder de visión desborda en f16 sobre CUDA.
- Cabe en GPU de consumo: sí, en el sentido de que el par de 1,09 GB es muy reducido, aunque la model card no publica requisitos de VRAM para GPU.
- Opciones de despliegue: `llama.cpp` (con `llama-server`), script `transcribe.py` ejecutable con `uv run` sin instalar PyTorch; el modelo base admite vLLM en BF16 sobre GPU.
- Latencia y throughput: 8,2 s/página en Apple M1 Pro; 21,9 s/página en CPU x86 de 8 núcleos; 37,9 s/página en CPU de 4 núcleos; 3,4 s/página con Vulkan.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos alternativos comparables, por lo que la comparación cuantitativa no está disponible. A continuación se recogen los datos estructurales conocidos del modelo y de su base.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kurrent Transcriber 1B GGUF (este) | 596.049.920 | No disponible | CC BY-SA 4.0 (pesos), Apache 2.0 (script) | GGUF en Hugging Face |
| Kurrent Transcriber 1B v1.1 (base) | No disponible | No disponible | CC BY-SA 4.0 | Safetensors en Hugging Face |
| LightOnOCR-3-1B (base del anterior) | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La salida es un borrador: la model card exige comprobar cada línea contra el escaneo antes de usarla.
- Fuera de alcance: recortes de una sola línea, dobles páginas sin separar, texto no alemán y decisiones archivísticas o legales no revisadas.
- Solo soporta alemán; no está entrenado para otras lenguas.
- No hay puntuación de benchmark sellada para los archivos GGUF; el `0.070` de `cer_norm` corresponde al modelo base en vLLM BF16 sobre GPU y no debe atribuirse a esta conversión.
- La licencia de los pesos es CC BY-SA 4.0, lo que impone obligaciones de compartir igual para obras derivadas; el script `transcribe.py` y el modelo base LightOnOCR-3-1B son Apache 2.0.
- El encoder de visión desborda en f16 sobre CUDA según la model card de LightOnOCR-HGH, de ahí que el proyector sin cuantizar se distribuya en bf16.
- Riesgo de alucinación y de modernización no deseada si no se usa el modo `raw_text`; la salida por defecto aplica un mapeo de texto de lectura.
- Las mediciones de velocidad son pruebas de humo y medianas no selladas, no benchmarks reproducibles formalmente.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF
- Modelo base v1.1: https://huggingface.co/13fragments/kurrent-transcriber-1b
- Script de transcripción: https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF/blob/main/transcribe.py
- Hashes de archivos: https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF/blob/main/SHA256SUMS
- Colección de escritura manuscrita alemana: https://huggingface.co/collections/13fragments/german-handwriting-kurrent-and-sutterlin-6afdcf54bc1c33e08c19ac1b
- Corpus del censo médico bávaro: https://huggingface.co/datasets/13fragments/bavarian-physikatsberichte
- Archivo de la versión 1.0 en Zenodo: https://doi.org/10.5281/zenodo.24342061
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
