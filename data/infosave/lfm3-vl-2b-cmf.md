# infosave/LFM3-VL-2B-cmf

## Resumen

LFM3-VL-2B-cmf es una cuantización en formato CMF del modelo vision-language LFM3-VL-2B de Liquid AI, publicada por el usuario infosave. El modelo original combina un codificador de visión de 14 capas (convolución y atención) que procesa imágenes a resolución nativa con parches de 16×16 píxeles sobre el modelo de texto LFM3-1.7B, que emplea convoluciones cortas junto con atención completa y de ventana deslizante. El resultado es un modelo de 2B parámetros capaz de generar texto a partir de imágenes y texto, con modo de razonamiento activado por defecto.

La relevancia de esta ficha está en el empaquetado: los archivos CMF se ejecutan con `cortiq`, un motor de inferencia escrito en Rust sin dependencias de Python ni de frameworks de ML, con soporte para GPU NVIDIA (CUDA y Vulkan/DX12), AMD e Intel (Vulkan/DX12), Apple Silicon (Metal) y CPU. Se ofrecen dos variantes: una de 8 bits para el modelo de lenguaje con codificador de visión en 16 bits (2,14 GB, casi sin pérdida) y otra de 4 bits (1,31 GB, huella mínima). El modelo soporta 16 idiomas, incluyendo español, y está orientado a despliegue en el borde (edge) y en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: codificador de visión de 14 capas (convolución y atención) + modelo de texto LFM3-1.7B (convoluciones cortas, atención completa y de ventana deslizante) |
| Parametros totales | 2B (modelo base LFM3-VL-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan pruebas con prompts de 4k tokens) |
| Tipos de cuantizacion | q8_2f (8 bits en LM, 16 bits en visión), q4tp (4 bits en LM, 16 bits en visión) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (other) |
| Formato de pesos | CMF (archivos únicos, motor cortiq) |

## Arquitectura y entrenamiento

El modelo base LFM3-VL-2B de Liquid AI integra un codificador de visión de 14 capas que combina convoluciones y atención, procesando imágenes a resolución nativa mediante parches de 16×16 píxeles, donde cada bloque de 2×2 se convierte en un token para el modelo de lenguaje. El componente de texto es LFM3-1.7B, que utiliza convoluciones cortas junto con atención completa y de ventana deslizante. El modo de razonamiento (thinking) está activado por defecto y su consumo cuenta dentro del límite de tokens de salida.

La cuantización CMF mantiene el codificador de visión y el proyector en 16 bits (ejecutados en float32) en ambas variantes, mientras que el modelo de lenguaje se cuantiza a 8 o 4 bits. Según la model card, en imágenes PNG el preprocesamiento reproduce exactamente el de Transformers y las filas entregadas al modelo de lenguaje coinciden con el checkpoint bf16 ejecutado en float32 (coseno superior a 0,9999 en todas las filas). En JPEG la decodificación difiere ligeramente de PIL. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto a partir de imágenes y texto (pipeline image-text-to-text).
- Procesamiento de múltiples imágenes en una misma consulta (comparación entre imágenes).
- Procesamiento de vídeo: frames muestreados a 2 por segundo (entre 4 y 768 frames), dos frames consecutivos por paso de visión, con marca temporal previa a cada paso.
- Modo de razonamiento (thinking) activado por defecto, desactivable con `--no-think`.
- Generación de texto sin imagen (modo solo texto).
- Soporte multilingüe en 16 idiomas, incluido español.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`) con partes de imagen y vídeo.
- Control de resolución mediante `--image-max-pixels` para reducir tokens y acelerar el codificador.
- No se menciona soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Descripción y análisis de imágenes en el borde: el modelo puede ejecutarse en portátiles con Apple Silicon o en GPUs de consumo gracias a su huella de 1,31-2,14 GB, describiendo fotografías o capturas sin depender de servicios en la nube.
- Comparación de imágenes: con `--image a.png --image b.png` y una pregunta sobre diferencias, es adecuado para control de calidad visual, detección de cambios en documentos o seguimiento de estados.
- Lectura de gráficos y tablas: con `--no-think` y una instrucción como "lee los valores del gráfico", el modelo responde de forma directa, útil para extracción de datos de visualizaciones.
- Análisis de vídeo de vigilancia o conteo: el soporte de `--video` con frames a 2 fps y marcas temporales permite preguntas como "cuenta las personas que entran" en clips cortos, con presupuesto de píxeles compartido entre frames.
- Asistente multimodal en aplicaciones de escritorio: el servidor compatible con OpenAI permite integrar el modelo en aplicaciones existentes que ya consumen la API de chat completions, enviando imágenes por URL, data URL o ruta local.
- Procesamiento por lotes en CPU o GPU modesta: el motor cortiq no requiere Python ni frameworks de ML, lo que simplifica el despliegue en entornos embebidos o contenedores ligeros para clasificación y etiquetado de imágenes.
- Generación de texto multilingüe: con soporte para 16 idiomas, puede usarse para redacción o resumen en español, árabe, chino, etc., en modo solo texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se incluyen mediciones de rendimiento del motor cortiq:

| Prueba | Hardware | Resultado |
|---|---|---|
| Codificador de visión, imagen 640×480 (300 tokens) | A100, CUDA | 45 ms |
| Codificador de visión, imagen 640×480 (300 tokens) | A100, Vulkan | 66 ms |
| Codificador de visión, imagen 640×480 (300 tokens) | MacBook Air M4, Metal | 0,20 s |
| Codificador de visión, imagen 1296×864 (1080 tokens) | A100, CUDA | 270 ms |
| Codificador de visión, imagen 1296×864 (1080 tokens) | A100, Vulkan | 303 ms |
| Codificador de visión, imagen 1296×864 (1080 tokens) | MacBook Air M4, Metal | 0,91 s |
| Decodificación q8_2f | NVIDIA A40 (48 GB), Vulkan | 167 tok/s (127 tok/s a 4k) |
| Decodificación q4tp | NVIDIA A40 (48 GB), Vulkan | 213 tok/s (162 tok/s a 4k) |
| Prompt de 4k tokens | NVIDIA A40, Vulkan | 670 tok/s (q8_2f), 598 tok/s (q4tp) |
| Decodificación q4tp | Apple M4, Metal | 82 tok/s |
| Decodificación q4tp | RTX A5000 (24 GB), CUDA | 278,4-280,1 tok/s |
| Decodificación q4tp | RTX A5000 (24 GB), Vulkan | 263,0-273,3 tok/s |

Fidelidad: en 48 tokens greedy de una descripción de una frase sobre cuatro imágenes de prueba, `q8_2f` reproduce el texto original en 3 de 4 imágenes y `q4tp` en 0 de 4 (mismo contenido, otras palabras).

## Requisitos de hardware

- VRAM estimada: 2,14 GB para `q8_2f` y 1,31 GB para `q4tp` (tamaño de los archivos CMF).
- GPU recomendadas: NVIDIA A100, A40, RTX A5000 (probadas); cualquier GPU NVIDIA con CUDA 12.x o Vulkan/DX12; AMD e Intel mediante Vulkan/DX12.
- Apple Silicon mediante Metal (probado en MacBook Air M4 y M4).
- Cabe en GPU de consumo: sí, con 1,31-2,14 GB de pesos más overhead de contexto; cualquier GPU con 4 GB o más de VRAM es suficiente en principio.
- Opciones de despliegue: motor `cortiq` (CLI `cortiq run` y servidor `cortiq serve` compatible con OpenAI); binarios precompilados para Linux, macOS y Windows; instalación vía `cargo install cortiq-cli` (con `--features cuda` para el backend CUDA).
- Latencia y throughput: ver tabla de benchmarks; el codificador de visión tarda 45-270 ms en A100 y la decodificación alcanza 167-280 tok/s según cuantización y GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-cmf (q8_2f / q4tp) | 2B | no disponible | lfm1.0 | CMF / cortiq (Rust, sin Python) | Cuantización de LFM3-VL-2B; visión en 16 bits |
| LiquidAI/LFM3-VL-2B (original) | 2B | no disponible | lfm1.0 | safetensors / Transformers | Modelo base sin cuantizar |
| LFM3-1.7B | 1,7B | no disponible | lfm1.0 | no disponible | Solo texto; misma familia LFM3 |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La licencia lfm1.0 es de tipo "other"; deben revisarse sus términos antes de cualquier uso comercial.
- Riesgo de alucinación inherente a modelos de 2B parámetros; no se han publicado evaluaciones de fiabilidad.
- La cuantización `q4tp` no reproduce el texto greedy original en las pruebas realizadas (0 de 4 imágenes), aunque el contenido sea equivalente.
- En imágenes JPEG la decodificación difiere ligeramente de PIL, lo que puede alterar filas individuales de la entrada al modelo de lenguaje.
- El modo de razonamiento está activado por defecto y consume tokens del límite `--max-tokens` (256 por defecto); en respuestas directas conviene usar `--no-think`.
- El procesamiento de vídeo limita el número de frames (4 a 768) y comparte un presupuesto de píxeles entre todos ellos, reduciendo la resolución en clips largos.
- Longitud de contexto máxima no documentada; solo se reportan pruebas con prompts de 4k tokens.
- El ecosistema es específico: requiere el motor cortiq (versión 0.9.41 o posterior) y no es directamente compatible con Transformers, vLLM o llama.cpp.
- No se menciona soporte de tool calling ni de agentes multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/LFM3-VL-2B-cmf
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
