# abou-haroun/makhtouta-ocr-e2

## Resumen

`abou-haroun/makhtouta-ocr-e2` es un adaptador LoRA de solo decodificador entrenado para mejorar el reconocimiento de líneas de manuscritos árabes clásicos sobre el modelo base `rakansuliman/arabic-htr-v2`. Lo publica el usuario abou-haroun en Hugging Face y se distribuye con licencia Apache 2.0, con el pipeline `image-to-text` y soporte exclusivo para árabe (`ar`).

El modelo base combina un codificador visual SigLIP2 NaFlex con un decodificador TrOCR y un tokenizador árabe, con 698 millones de parámetros totales. El adaptador añade 5.111.808 parámetros entrenables en 120 módulos LoRA aplicados únicamente a las proyecciones del decodificador (`q_proj`, `k_proj`, `v_proj`, `out_proj`, `fc1`, `fc2`), manteniendo congelado el codificador visual y sin modificar los pesos base. El objetivo declarado es limpiar la transcripción eliminando harakat y puntuación editorial.

Su relevancia radica en que el adaptador se acompaña de un pipeline completo de segmentación de líneas HAFITH (detector RTMDet y modelo de regiones) y de una interfaz Gradio, lo que permite leer una página completa de manuscrito de principio a fin. Los resultados publicados por el autor muestran una reducción del CER micro del 21,07 % al 19,41 % sobre 325 líneas de cuatro libros no vistos durante el entrenamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre decodificador TrOCR (solo decodificador) con codificador visual SigLIP2 NaFlex congelado |
| Parametros totales | 5.111.808 parámetros entrenables en el adaptador (120 módulos LoRA); 698M en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Árabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_lora.safetensors`) con configuración PEFT/LoRA |

Hiperparámetros del adaptador: rango `r=16`, `alpha=32`, dropout 0.05 (escalado `alpha/r = 2.0`), con los módulos LoRA inyectados en tiempo de carga por `inference.py` sin alterar los pesos base en disco.

## Arquitectura y entrenamiento

El adaptador actúa exclusivamente sobre las proyecciones de atención y de feed-forward del decodificador TrOCR del modelo `rakansuliman/arabic-htr-v2`, que usa un codificador visual SigLIP2 NaFlex y un tokenizador árabe. El codificador visual permanece congelado durante el entrenamiento (`vision_encoder_frozen: true`). Los pesos base no se redistribuyen: el repositorio contiene solo el adaptador y el código de inferencia, que descarga el modelo base y los recursos de layout de HAFITH en tiempo de ejecución.

El entrenamiento se realizó sobre 3.698 líneas limpiadas, con 69 líneas de validación. El texto objetivo se normaliza sin harakat ni puntuación editorial. La selección del checkpoint se hizo por el mejor CER normalizado por proyecto en validación, con la época 0 correspondiente al modelo base incluido; la mejor métrica se obtuvo en la época 2. No hay información sobre número de tokens, composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito árabe a partir de recortes de línea (image-to-text).
- Transcripción de líneas de manuscritos árabes clásicos en texto sin diacríticos ni puntuación.
- Segmentación de página completa mediante el detector de líneas RTMDet y el modelo de regiones de HAFITH.
- Filtrado de layout con modos `main`, `all` y `adaptive` para distinguir líneas principales de marginalia.
- Salida en texto plano (RTL) y en JSON por línea, con índices y anotación de imagen.
- Integración mediante CLI Python (`inference.py`), importación como módulo (`PageReader`, `run_page`) y demo Gradio (`app.py` con `api_predict`).
- Inferencia en `cuda`, `mps`, `cpu` o selección automática de dispositivo.
- No dispone de tool calling, modo de razonamiento, visión general ni capacidades multilingües fuera del árabe.

## Casos de uso

- Digitalización de manuscritos árabes clásicos: se pasa una página escaneada a `run_page()` y se obtiene la transcripción línea a línea en orden de lectura; el modelo está entrenado específicamente sobre este tipo de texto.
- Catálogo de bibliotecas y archivos: permite generar transcripciones preliminares de fondos manuscritos para búsqueda y catalogación, con la ventaja de que el modo `main` descarta marginalia.
- Humanidades digitales e investigación en HTR árabe: sirve como línea base reproducible o adaptación específica de escritura para comparar enfoques de reconocimiento.
- Integración en pipelines de OCR a gran escala: el CLI y la API programática permiten procesar lotes de páginas con salida JSON estructurada por línea.
- Corrección asistida de transcripciones: el JSON por línea con índices y la anotación visual (verde para líneas principales, naranja para filtradas) facilitan la revisión humana.
- Demostraciones e interfaces de usuario: la aplicación Gradio con subida de página, selector de layout y salida anotada permite construir prototipos o espacios de Hugging Face sin desarrollo adicional.

## Benchmarks y rendimiento

Validación multicorpus sobre 325 líneas de cuatro libros árabes clásicos no vistos, evaluadas sobre los mismos recortes de línea:

| Modelo | CER micro | WER micro | CER mediana |
|---|---:|---:|---:|
| Base (`rakansuliman/arabic-htr-v2`) | 21,07 % | 33,71 % | 11,11 % |
| `e2` (este adaptador) | 19,41 % | 29,56 % | 9,30 % |
| Diferencia frente al base | −1,659 pp | no disponible | no disponible |

La diferencia de CER micro frente al base es de −1,659 puntos porcentuales, con intervalo de confianza bootstrap apareado del 95 % de [−2,596, −0,889], que excluye el cero. Estas métricas corresponden a recortes de línea de manuscrito y no incluyen el error de segmentación de página completa. No hay datos de benchmarks generales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base tiene 698M de parámetros más 5,1M del adaptador, lo que suele permitir inferencia en GPU consumer, aunque no se ofrecen cifras oficiales por cuantización.
- GPU recomendadas: no disponible. El CLI admite `cuda`, `mps` y `cpu` mediante `--device`, por lo que puede ejecutarse en tarjetas NVIDIA, Apple Silicon y CPU.
- Opciones de despliegue: CLI Python (`inference.py`), importación como módulo (`PageReader`, `run_page`) y aplicación Gradio (`app.py`), incluida su exposición como `api_predict`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (CER micro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `abou-haroun/makhtouta-ocr-e2` | 5,1M entrenables (base 698M) | no disponible | 19,41 % sobre 325 líneas | Apache 2.0 | Hugging Face |
| `rakansuliman/arabic-htr-v2` | 698M | no disponible | 21,07 % sobre 325 líneas | Apache 2.0 | Hugging Face |
| `mdnaseif/hafith-models` | no disponible | no disponible | no disponible | Apache 2.0 (pesos) / MIT (código) | Hugging Face |

El único comparable directo con datos es el modelo base, frente al que el adaptador reduce el CER micro en 1,659 puntos porcentuales y el WER micro en 4,15 puntos porcentuales.

## Limitaciones y advertencias

- Entrenado con solo 3.698 líneas, por lo que el rendimiento puede degradarse en manos distintas a la distribución de entrenamiento, especialmente en escritura magrebí difícil y en texto muy vocalizado o con puntuación editorial.
- La salida no incluye diacríticos ni puntuación editorial; es una transcripción de mejor esfuerzo y no una edición crítica.
- En página completa, el error de segmentación se acumula; dobles páginas o capturas inclinadas pueden partir mal las líneas. Se recomienda usar escaneos de una sola cara y con iluminación uniforme.
- No sustituye la colación humana: conviene verificar contra la imagen antes de citar.
- Solo soporta árabe; no hay datos de sesgos ni de riesgo de alucinación más allá de las advertencias de transcripción.
- Licencia Apache 2.0 para el adaptador y el código de inferencia; los proyectos upstream (`arabic-htr-v2` Apache 2.0 con código MIT, HAFITH Apache 2.0 para pesos y MIT para código, ultralytics) no se redistribuyen aquí y se descargan en tiempo de ejecución, por lo que sus licencias propias aplican.

## Enlaces

- Hugging Face: https://huggingface.co/abou-haroun/makhtouta-ocr-e2
- Modelo base: https://huggingface.co/rakansuliman/arabic-htr-v2
- Modelos de layout HAFITH: https://huggingface.co/mdnaseif/hafith-models
- Ultralytics: https://github.com/ultralytics
