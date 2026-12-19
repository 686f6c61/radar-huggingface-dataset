# infosave/d1-2B-cmf

## Resumen

d1-2B-cmf es una versión cuantizada del modelo LiquidAI/d1-2B, un modelo de decisión de 2.000 millones de parámetros desarrollado por Liquid AI sobre la base LFM3-VL-2B. A diferencia de un modelo generativo convencional, d1-2B responde preguntas tipadas sobre un estado (texto, JSON o imágenes) en un único forward pass y devuelve respuestas estructuradas con probabilidades calibradas, sin generar tokens de salida.

La versión publicada por el usuario infosave empaqueta los pesos en el formato CMF (Cortiq Model File) para ejecutarse con `cortiq`, un motor de inferencia en Rust sin dependencias de Python ni de frameworks de machine learning. Está pensada para despliegues ligeros en GPU NVIDIA (CUDA o Vulkan), AMD e Intel (Vulkan/DX12), Apple Silicon (Metal) y CPU.

Su relevancia actual radica en el paradigma "System One": tareas de clasificación, extracción y decisión que normalmente se resuelven con prompts generativos y decodificación autoregresiva se resuelven aquí con una sola pasada y latencias de decenas de milisegundos (19 ms en A100 para una pregunta), lo que lo hace adecuado para enrutamiento de tickets, extracción de campos y moderación en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base LiquidAI/d1-2B, familia LFM3-VL-2B con codificador de visión) |
| Parametros totales | 2B (según nombre del modelo y modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q8_2f (pesos 8-bit, encoder de visión 16-bit) y q4tp (pesos 4-bit, encoder de visión 16-bit) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (17 idiomas) |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | CMF (Cortiq Model File), con calibración embebida (`calibration.json`) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-2B se describe como un "decision model (System One)" construido sobre LFM3-VL-2B, una arquitectura de la familia Liquid Foundation Models con capacidad de visión (pipeline `image-text-to-text`). El modelo no genera texto: formula preguntas tipadas (`noul` para sí/no, `choice` para selección entre opciones con criterios, y otros tipos como `level`, `span`, `box` o `value` según la model card) y produce respuestas con probabilidades calibradas en un único forward pass.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La versión CMF añade una calibración específica (`calibration.json`) que se aplica a cada respuesta y que reproduce las salidas del checkpoint bf16 original ejecutado en float32 con Transformers: la diferencia máxima de probabilidad es de 0,014 en `q8_2f` y de 0,07 en `q4tp`, con coincidencia en 19 de 19 respuestas de cuatro peticiones de prueba (ticket de soporte, factura, registro JSON e imagen con conteos y cajas).

## Capacidades

- Decisión y clasificación tipada: preguntas de sí/no (`noul`), elección entre opciones con criterios descritos (`choice`), y otros tipos como nivel, span, caja delimitadora o valor.
- Extracción de información estructurada a partir de texto, JSON o imágenes.
- Procesamiento de imagen: el pipeline es `image-text-to-text` e incluye un codificador de visión que se ejecuta en GPU junto con el resto de capas.
- Respuestas con probabilidades calibradas por pregunta, lo que permite umbrales de confianza y enrutamiento.
- Modo "System One": sin generación de tokens, una sola pasada por petición.
- Multilingüe en 17 idiomas (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl).
- No se menciona soporte de tool calling, agentes ni razonamiento multi-paso; el modelo no está diseñado para generación abierta.

## Casos de uso

- Enrutamiento de tickets de soporte: con preguntas `choice` y criterios por equipo (facturación, envíos, técnico) el modelo clasifica el ticket en una sola pasada, con confianza por categoría (ejemplo de la model card: 0,7028 para billing). La latencia de 19 ms en A100 permite integrarlo en la ruta crítica de atención al cliente.
- Extracción de campos de facturas o documentos JSON: las preguntas tipadas (`span`, `value`, `noul`) recuperan valores concretos con probabilidad asociada, útil para pipelines de contabilidad o ERP.
- Moderación y filtrado de contenido: preguntas de sí/no calibradas (`noul` con P(yes) = 0,9972 en el ejemplo) permiten aplicar umbrales de decisión sin coste de decodificación.
- Análisis de imágenes con conteo y localización: el modelo responde preguntas `box` y `choice` sobre una imagen (640×360 con cuatro preguntas en 91 ms en A100), apto para inspección visual en línea de producción.
- Clasificación de correos o mensajes entrantes en bandejas compartidas: al admitir estado en texto o JSON y múltiples preguntas por petición, se pueden evaluar varias etiquetas en un único forward pass.
- Despliegue en dispositivos sin Python: `cortiq` es un binario Rust con soporte Metal, Vulkan, DX12 y CUDA, por lo que el modelo puede ejecutarse en MacBook Air M4 (80 ms por pregunta) o en GPUs AMD/Intel sin stack de ML.
- Sistemas de decisión en tiempo real con presupuesto de latencia estricto: al no generar tokens, el coste es predecible y proporcional al número de preguntas y al tamaño del estado.

## Benchmarks y rendimiento

La model card no publica benchmarks académicos (MMLU, HumanEval, GSM8K, etc.), pero sí mediciones de latencia y fidelidad de cuantización:

| Plataforma | Archivo | 1 pregunta (43 tokens) | 3 preguntas (123 tokens) | 5 preguntas (228 tokens) | Imagen + 4 preguntas (580 tokens) |
|---|---|---:|---:|---:|---:|
| NVIDIA A100 40 GB, CUDA | q8_2f | 19 ms | 32 ms | 63 ms | 91 ms |
| NVIDIA A100 40 GB, CUDA | q4tp | 19 ms | 32 ms | 64 ms | 90 ms |
| NVIDIA A40 48 GB, Vulkan | q4tp | 45 ms | 64 ms | 100-115 ms | 151 ms |
| NVIDIA A40 48 GB, Vulkan | q8_2f | 56-75 ms | 70 ms | 102-128 ms | 149 ms |
| MacBook Air M4 (Metal) | q4tp | 80 ms | 151 ms | 290 ms | 0,86-0,90 s |
| MacBook Air M4 (Metal) | q8_2f | 83 ms | 153 ms | 310 ms | 0,86-0,90 s |

Fidelidad frente al checkpoint bf16 en float32 con Transformers: coincidencia en 19 de 19 respuestas en cuatro peticiones de prueba; diferencia máxima de probabilidad de 0,014 (`q8_2f`) y 0,07 (`q4tp`). La conversión a f16 coincide con Transformers float32 en torno a 1e-6 en todas las probabilidades.

Coste del codificador de visión en una petición con imagen (cortiq 0.9.41):

| Imagen | A100, CUDA | A100, Vulkan | MacBook Air M4, Metal |
|---|---:|---:|---:|
| 640×360 | 33 ms | 57 ms | 0,15 s |
| 640×480 | 45 ms | 66 ms | 0,20 s |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,4 GB; el archivo `d1-2b-q8_2f.cmf` pesa 2,14 GB y `d1-2b-q4tp.cmf` 1,31 GB, por lo que la VRAM necesaria para los pesos ronda esos valores más el margen de activaciones y del codificador de visión (16-bit en ambos casos).
- GPU recomendadas: NVIDIA A100 40 GB (referencia de rendimiento), RTX A5000 24 GB (39-41 ms con dos preguntas sobre 88 tokens en `q4tp`), A40 48 GB vía Vulkan. También funciona en GPUs AMD e Intel mediante Vulkan/DX12.
- Consumer GPU: no se publican mediciones en GPUs de consumo; por tamaño de pesos (1,31-2,14 GB) cabría en GPUs con 4-8 GB de VRAM, pero no hay datos confirmados en la información disponible.
- Apple Silicon: MacBook Air M4 (GPU de 10 núcleos, sin ventilador) con Metal, 80 ms por pregunta y 0,86-0,90 s para imagen con cuatro preguntas.
- Opciones de despliegue: `cortiq` (motor Rust, CLI `cortiq-cli` y servidor `cortiq serve`); CUDA se activa como feature de compilación (`cargo install cortiq-cli --features cuda`) y se selecciona con `CMF_GPU=cuda`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: un request a la vez en `cortiq serve` tras warm-up, medianas de 30 ejecuciones. En RTX A5000 la primera llamada sube los pesos en 1,7 s.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base LiquidAI/d1-2B (mismo tamaño, misma tarea) sería el comparable directo, pero no se han publicado métricas comparativas en la model card.

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| infosave/d1-2B-cmf | 2B | No disponible | Decisión/clasificación tipada con visión | lfm1.0 | CMF (q8_2f, q4tp) |
| LiquidAI/d1-2B | 2B | No disponible | Decisión/clasificación tipada con visión | lfm1.0 | Pesos originales (bf16) |
| Alternativas de clasificación generativa | No disponible | No disponible | Clasificación vía generación | Variable | Variable |

## Limitaciones y advertencias

- El modelo no es generativo: no produce texto libre ni mantiene conversaciones; solo responde preguntas tipadas predefinidas. No sirve para chat, resumen ni generación de código.
- Riesgo de alucinación en el sentido de respuestas mal calibradas: aunque las probabilidades están calibradas, la cuantización `q4tp` introduce desviaciones de hasta 0,07 en probabilidad y una estimación con dos pasos de diferencia en las pruebas.
- La longitud de contexto no está documentada; no se recomienda asumir ventanas largas sin verificación.
- Licencia lfm1.0 (etiquetada como "other"): es necesario revisar los términos del archivo LICENSE antes de uso comercial; no se garantiza uso comercial libre.
- El ecosistema de ejecución es exclusivo de `cortiq` (Rust); no hay soporte documentado en Transformers, vLLM ni llama.cpp para estos archivos CMF.
- Requiere `cortiq` 0.9.41 o superior; versiones anteriores pueden no leer correctamente la calibración embebida.
- El modelo base es LFM3-VL-2B con 17 idiomas declarados, pero no se documenta el rendimiento por idioma ni sesgos conocidos.
- La primera llamada en GPU incluye la carga de pesos (1,7 s en RTX A5000), lo que afecta a arranques en frío.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/d1-2B-cmf
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de cortiq (binarios precompilados): https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
