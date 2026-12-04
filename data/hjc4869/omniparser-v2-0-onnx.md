# hjc4869/OmniParser-v2.0-ONNX

## Resumen

OmniParser v2.0-ONNX es una conversión a ONNX Runtime del pipeline de análisis de pantalla OmniParser v2 de Microsoft, publicada por el usuario hjc4869. El paquete sustituye el detector de texto EasyOCR original por PP-OCRv6 small de PaddlePaddle y exporta todos los grafos a ONNX (opset 17) para su ejecución en CPU y WebGPU sin dependencia de PyTorch. El objetivo es permitir que agentes de interfaz gráfica (GUI agents) localicen regiones interactivas y describan iconos directamente en el navegador o en entornos sin GPU NVIDIA.

El pipeline combina tres componentes: un detector de regiones interactivas basado en YOLOv9-E (una sola clase, "interactable region"), un captioner de iconos derivado de Florence-2-base fine-tuneado, y un motor OCR de PaddleOCR. Los pesos de detección y captioning están en float16 con cómputo en float32 en los bordes del grafo; el OCR permanece en float32. El repositorio ocupa 1,0 GB y la licencia es mixta MIT (OmniParser) y Apache-2.0 (PP-OCRv6).

La relevancia de esta ficha reside en que elimina la dependencia del detector Ultralytics con licencia AGPL presente en OmniParser original, ofreciendo un pipeline completamente MIT para la parte de visión y captioning, lo que facilita su integración en productos comerciales. Está pensado para pipelines de automatización de escritorio, testing de interfaces y agentes autónomos que necesitan "ver" la pantalla.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline multi-modelo: YOLOv9-E (detección), Florence-2-base fine-tune (captioning, prefill + step con KV cache), PP-OCRv6 small (detección DB + reconocimiento CTC) |
| Parámetros totales | No disponible (pesos: detector 116 MB, prefill 544 MB, step 259 MB, OCR det 9,9 MB, OCR rec 21,2 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (captioning limitado a 20 tokens nuevos por icono) |
| Tipos de cuantización | Float16 en `icon_detect` e `icon_caption`; float32 en OCR; export float32 disponible como referencia |
| Idiomas soportados | No disponible (OCR con diccionario de 18.708 caracteres; cobertura idiomática no declarada) |
| Licencia | MIT (OmniParser) + Apache-2.0 (PP-OCRv6); licencia compuesta `mit-and-apache-2.0` |
| Formato de pesos | ONNX (opset 17), JSON (vocab, dict, manifest) |

## Arquitectura y entrenamiento

El pipeline es una orquestación de tres modelos independientes, no un transformer único. La detección de regiones interactivas usa `icon_detect_v3`, un YOLOv9-E de una sola clase exportado a ONNX con altura y anchura dinámicas (múltiplos de 32). El captioning usa `icon_caption`, un fine-tune de Florence-2-base dividido en dos grafos: `prefill.onnx` (torre de visión, prompt fijo `<CAPTION>`, encoder de texto y decoder sobre los tokens iniciales) y `step.onnx` (un paso de decoder con caché KV de autoatención). El OCR emplea PP-OCRv6 small con detección DB y reconocimiento CTC a altura 48.

No se dispone de información sobre el dataset de entrenamiento, número de tokens ni proceso de alineación (RLHF/DPO) en la información proporcionada; estos detalles pertenecen a los modelos originales de Microsoft y PaddlePaddle. La innovación técnica de esta conversión es la separación prefill/step para permitir decodificación incremental en ONNX Runtime, el uso de float16 con casts en los bordes para mantener compatibilidad de E/S en float32, y la sustitución de EasyOCR por PP-OCRv6 para eliminar dependencias pesadas. El `manifest.json` documenta parámetros de preprocesado, layouts de salida y reglas de decodificación (BOS forzado 0, sin 3-gramas repetidos, EOS 2, 20 tokens nuevos).

## Capacidades

- Detección de regiones interactivas en capturas de pantalla (botones, campos, iconos, menús) con una sola clase de salida.
- Reconocimiento de texto en pantalla mediante PP-OCRv6 (detección DB + CTC) con diccionario de 18.708 caracteres.
- Generación de leyendas cortas para iconos sin texto a partir de recortes 64x64.
- Fusión de resultados OCR y detección mediante `remove_overlap_new` (solapamiento 0,7; texto dentro de icono por encima del 80 % de su área).
- Ejecución en CPU y WebGPU vía ONNX Runtime, sin PyTorch en tiempo de inferencia.
- Soporte de resolución dinámica en el detector (múltiplos de 32), lo que permite procesar pantallas de distintos tamaños.
- No soporta tool calling, agentes multi-paso ni razonamiento: es un componente perceptivo, no un modelo generativo de propósito general.
- Capacidades multilingües no declaradas explícitamente; dependen del diccionario OCR de PP-OCRv6.

## Casos de uso

- Agentes de automatización de escritorio: el pipeline detecta regiones interactivas y su texto en una captura, permitiendo a un LLM orquestador decidir dónde hacer clic; encaja porque devuelve cajas y etiquetas estructuradas en JSON.
- Testing de interfaces gráficas: comparar las regiones detectadas y sus leyendas entre versiones de una app para detectar regresiones visuales o cambios de layout no intencionados.
- RPA en entornos sin GPU: al ejecutarse en CPU con ONNX Runtime, permite desplegar percepción de pantalla en servidores modestos o contenedores sin CUDA.
- Automatización en el navegador: con WebGPU, el pipeline puede correr del lado del cliente para asistentes que guían al usuario sobre la interfaz web sin enviar capturas al servidor.
- Extracción de texto de capturas: el OCR de PP-OCRv6 permite digitalizar texto de pantallas para indexación o búsqueda en herramientas de soporte.
- Accesibilidad: generar descripciones de iconos y etiquetas de controles para lectores de pantalla o asistentes que verbalizan la interfaz.
- Análisis de capturas de soporte técnico: identificar qué elementos ve el usuario en una incidencia y adjuntar metadatos estructurados al ticket.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible. La model card reporta métricas de fidelidad de la conversión frente al export float32 sobre cuatro capturas de escritorio 1920x1080 (LibreOffice Writer, GIMP, VS Code x2):

| Métrica | Resultado |
|---|---|
| Regiones interactivas detectadas | Idénticas al export float32 |
| Leyendas idénticas en CPU | 99 % |
| Leyendas idénticas en WebGPU | 91 % (el resto, paráfrasis) |
| Concordancia con nombres accesibles de la app (fp16) | 59 % |
| Concordancia con nombres accesibles de la app (float32) | 58 % |
| Reproducción exacta de `generate()` de PyTorch (float32) | 286 de 286 leyendas |

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo pesa 1,0 GB; en inferencia, los pesos fp16 de `icon_caption` (prefill ~544 MB + step ~259 MB) dominan el consumo, con el detector (~116 MB) y OCR (~31 MB) como componentes menores. Se puede ejecutar íntegramente en CPU.
- GPU recomendadas: cualquier GPU compatible con WebGPU (integrada o dedicada) para el modo acelerado; para CPU, procesadores modernos con AVX2.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual, dado el reducido tamaño del pipeline.
- Opciones de despliegue: ONNX Runtime (CPU y WebGPU) como librería principal; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput: no disponibles en la información proporcionada; la model card no reporta tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Contexto/tamaño | Disponibilidad |
|---|---|---|---|---|
| OmniParser v2.0-ONNX (este) | Pipeline percepción GUI en ONNX | MIT + Apache-2.0 | 1,0 GB repo; detección dinámica | Hugging Face |
| microsoft/OmniParser-v2.0 | Pipeline percepción GUI en PyTorch | MIT (con detector Ultralytics AGPL) | Pesos PyTorch | Hugging Face |
| Florence-2-base-ft | Modelo visión-lenguaje | MIT | ~0,23 B parámetros | Hugging Face |
| PP-OCRv6 small | OCR detección + reconocimiento | Apache-2.0 | ~31 MB pesos | Hugging Face |

La diferencia clave frente a OmniParser v2.0 original es la ausencia del detector Ultralytics AGPL y la ejecución sin PyTorch, a costa de una fidelidad de leyendas del 91-99 % frente al export float32. Frente a Florence-2-base-ft, este pipeline está especializado en pantallas y no es un modelo generativo general.

## Limitaciones y advertencias

- El OCR puede leer un icono con forma de glifo como símbolos, generando texto espurio.
- Elementos de menú adyacentes pueden fusionarse en una sola línea de texto.
- Las leyendas de iconos son conjeturas cortas a partir de recortes 64x64 y pueden ser incorrectas; regiones vacías pueden recibir leyendas sin sentido (p. ej. `M0,0L0,5 4.5,5z`).
- La leyenda de un widget con texto puede repetir el propio texto del widget.
- La concordancia con los nombres accesibles de las aplicaciones es del 59 % (fp16) frente al 58 % (float32), lo que indica un margen de error relevante en la semántica de las leyendas.
- Licencia compuesta: la parte OmniParser es MIT, pero el OCR es Apache-2.0; es necesario respetar ambas al redistribuir. El detector Ultralytics AGPL no está incluido, lo que evita esa restricción.
- No es un modelo de lenguaje: no razona, no hace tool calling ni mantiene conversaciones; su función es exclusivamente perceptiva.
- Cobertura idiomática del OCR no declarada; el rendimiento en idiomas distintos del inglés o chino no está documentado.
- Riesgo de alucinación en las leyendas de iconos, inherente al captioner de 64x64.

## Enlaces

- Hugging Face: https://huggingface.co/hjc4869/OmniParser-v2.0-ONNX
- Modelo base OmniParser v2.0: https://huggingface.co/microsoft/OmniParser-v2.0
- Florence-2-base-ft: https://huggingface.co/microsoft/Florence-2-base-ft
- Florence-2-base: https://huggingface.co/microsoft/Florence-2-base
- PP-OCRv6 small det: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx
- PP-OCRv6 small rec: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
