# mlx-community/PaddleOCR-VL-1.8-8bit

## Resumen

PaddleOCR-VL-1.8-8bit es una cuantizacion de 8 bits (afin, tamano de grupo 64) del modelo PaddleOCR-VL-1.8, un modelo vision-lenguaje de 0,9 mil millones de parametros especializado en el parseo de documentos. Lo publica la comunidad mlx-community y deriva del checkpoint original de PaddlePaddle (equipo Baidu). Su proposito es ejecutar tareas de OCR y reconocimiento documental sobre silicio de Apple mediante la libreria mlx-vlm, sin necesidad de GPU dedicada.

La relevancia de esta variante esta en su relacion tamano-fidelidad: reproduce las salidas del checkpoint original en bf16 en 9 de cada 10 paginas de prueba, con un 60 % del tamano (1,09 GB frente a 1,81 GB) y una decodificacion mas rapida (385 tokens/s frente a 241 tokens/s en un Apple M4 Pro). La model card la senala explicitamente como la opcion por defecto recomendada.

El modelo cubre seis tareas con un prompt distinto para cada una: OCR de texto, reconocimiento de tablas (con etiquetas OTSL), formulas en LaTeX, graficos a tabla, deteccion de texto con coordenadas (spotting) y reconocimiento de sellos. Comparte arquitectura con las versiones 1.5 y 1.6, por lo que las versiones actuales de mlx-vlm lo cargan sin cambios en el codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-lenguaje (tower de vision + modelo de lenguaje; familia PaddleOCR-VL, misma arquitectura que 1.5 y 1.6) |
| Parametros totales | 905.601.648 (0,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afin, tamano de grupo 64 (variantes publicadas: bf16, 8-bit, 6-bit, 5-bit, 4-bit) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con codigo personalizado (`custom_code`) |

## Arquitectura y entrenamiento

PaddleOCR-VL-1.8 es un modelo vision-lenguaje compuesto por un tower de vision y un modelo de lenguaje, orientado a la transcripcion estructurada de documentos. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados; unicamente indica que la arquitectura es identica a la de las versiones 1.5 y 1.6 y que solo cambiaron los pesos. El tag `ERNIE4.5` sugiere vinculacion con la familia ERNIE 4.5 de Baidu, aunque no se especifica el rol exacto en la arquitectura.

La innovacion tecnica destacable de esta publicacion es la cuantizacion MLX: pesos convertidos con `mlx_vlm convert` desde el `model.safetensors` original (sha256 `f81de9c1…21c66b61`), con el tower de vision tambien cuantizado. El tokenizador, la plantilla de chat y la configuracion del preprocesador se mantienen sin cambios respecto al modelo original. La model card documenta que la implementacion MLX en float32 reproduce token a token la referencia de PyTorch en float32 en las 10 paginas de prueba, de modo que las diferencias restantes provienen del redondeo de bf16 y de la propia cuantizacion. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- OCR de texto completo a partir de imagenes de documentos, con el prompt `OCR:`.
- Reconocimiento de tablas con salida en etiquetas OTSL, mediante `Table Recognition:`.
- Reconocimiento de formulas matematicas con salida en LaTeX, mediante `Formula Recognition:`.
- Conversion de graficos a tabla, mediante `Chart Recognition:`.
- Deteccion de texto con geometria (spotting): cada linea se acompana de ocho tokens `<|LOC_n|>` que codifican las cuatro esquinas en pares `x, y` normalizados a 0-1000.
- Reconocimiento de sellos, mediante `Seal Recognition:`.
- Procesamiento multilingue de documentos, con soporte declarado de ingles, chino y otros idiomas.
- Generacion de texto conversacional en el pipeline image-text-to-text.
- No se documenta soporte de tool calling, function calling ni razonamiento agentico multi-paso.

## Casos de uso

- Digitalizacion masiva de archivos en macOS: el modelo procesa lotes de paginas escaneadas en un Apple M4 Pro con un consumo pico de 2,2 GB de RAM, lo que permite ejecutarlo en segundo plano mientras se trabaja con otras aplicaciones.
- Extraccion de tablas financieras a formato estructurado: con el prompt `Table Recognition:` y salida en OTSL, se pueden convertir balances o informes trimestrales en tablas manipulables por un pipeline de analisis de datos.
- Conversion de formulas cientificas a LaTeX: articulos y apuntes escaneados se transforman en formulas editables, utiles para repositorios academicos o sistemas de publicacion.
- Lectura de graficos en informes corporativos: `Chart Recognition:` genera una tabla con los valores estimados de las barras, aprovechable para resumenes automaticos, aunque con la advertencia de que los valores son estimaciones cuando el grafico carece de eje y.
- Deteccion de texto con coordenadas para sistemas de indexacion: el modo `Spotting:` devuelve la posicion de cada linea, lo que permite recortar regiones de una pagina y enlazar texto con su ubicacion en visores de documentos o interfaces de anotacion.
- Verificacion de sellos en documentos oficiales: `Seal Recognition:` identifica y transcribe sellos en contratos, certificados o facturas, como paso previo a una validacion manual.
- Aplicaciones de escritorio y prototipos locales: al ejecutarse con mlx-vlm sobre silicio de Apple, encaja en herramientas de escritorio que requieren privacidad de datos y no pueden enviar documentos a la nube.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si incluye una tabla de fidelidad medida sobre 10 paginas de prueba que cubren las seis tareas, comparando cada variante con el checkpoint original (rev `ca6cbfe`) en transformers 5.25.0, PyTorch, float32 y decodificacion voraz, en un Apple M4 Pro (64 GB) con mlx 0.32.5 y mlx-vlm 0.8.2:

| Variante | Bits/peso | Pesos | Coincidencia exacta de tokens vs referencia fp32 | Error de caracteres vs referencia | Deriva de cajas en spotting (max, /1000) | Decodificacion (tok/s) | RAM pico |
|---|---|---|---|---|---|---|---|
| bf16 | 16 | 1,81 GB | 9/10 | 0,5 % | 0 | 241 | 2,8 GB |
| 8-bit | 9,618 | 1,09 GB | 9/10 | 0,5 % | 0 | 385 | 2,2 GB |
| 6-bit | 7,916 | 0,90 GB | 7/10 | 1,3 % | 1 | 423 | 2,0 GB |
| 5-bit | 7,065 | 0,80 GB | 6/10 | 2,7 % | 1 | 482 | 2,0 GB |
| 4-bit | 6,214 | 0,70 GB | 5/10 | 4,7 % | 2 | 500 | 1,9 GB |

Observaciones de la model card: todos los fallos de bf16 y 8-bit se concentran en la pagina de graficos, cuya tarea es sensible a la precision porque los valores de las barras son estimaciones cuando no hay eje y. En OCR simple, tablas y sellos, la coincidencia con la referencia es exacta desde bf16 hasta 5 bits; en 4 bits el texto de la pagina densa sigue siendo identico, pero dos saltos de linea se convierten en saltos de parrafo.

## Requisitos de hardware

- VRAM/RAM unificada estimada para inferencia: 2,2 GB de pico con la variante 8-bit; 2,8 GB con bf16; 1,9 GB con 4-bit.
- Plataforma objetivo: Apple silicon mediante MLX y mlx-vlm (la model card cita un Apple M4 Pro de 64 GB como equipo de medida).
- GPU dedicadas (A100, H100, RTX 4090): no se documenta soporte en la informacion disponible; el formato es MLX, no GGUF ni safetensors de PyTorch listo para vLLM o TGI.
- Cabe holgadamente en cualquier Mac con silicio de Apple y memoria unificada de 8 GB o superior.
- Opciones de despliegue: CLI `mlx_vlm.generate` y API de Python de mlx-vlm (`load`, `generate`, `apply_chat_template`).
- Throughput medido: 385 tokens/s de decodificacion en 8-bit sobre M4 Pro. La latencia por pagina no se detalla.
- Para la tarea de spotting se recomienda elevar el presupuesto de pixeles a `2048 * 28 * 28` (max_pixels 1.605.632) y reescalar la imagen x2 si ambos lados miden menos de 1500 px. Las versiones de mlx-vlm anteriores al PR 2894 ignoran `max_pixels` con PaddleOCR-VL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-8bit (esta ficha) | 0,9 B | no disponible | OCR y parseo documental, MLX 8-bit | Apache-2.0 | Hugging Face (mlx-community) |
| PaddleOCR-VL-1.8-bf16 | 0,9 B | no disponible | misma tarea, sin cuantizar, MLX | Apache-2.0 | Hugging Face (mlx-community) |
| PaddleOCR-VL-1.8-4bit | 0,9 B | no disponible | misma tarea, cuantizacion agresiva, MLX | Apache-2.0 | Hugging Face (mlx-community) |
| PaddleOCR-VL-1.8 (original) | 0,9 B | no disponible | misma tarea, pesos PyTorch | Apache-2.0 | Hugging Face (PaddlePaddle) |

No se dispone en la informacion proporcionada de datos de benchmarks frente a modelos de OCR de otros fabricantes, por lo que la comparacion se limita a las variantes de cuantizacion de la misma familia.

## Limitaciones y advertencias

- La tarea de conversion de graficos a tabla es sensible a la precision: los valores de las barras son estimaciones cuando el grafico no tiene eje y, y el modelo puede variar sus estimaciones entre ejecuciones o variantes.
- En 4 bits se observan diferencias de formato (saltos de linea convertidos en saltos de parrafo) y una coincidencia exacta de solo 5 de 10 paginas frente a la referencia fp32.
- El soporte de spotting requiere una version de mlx-vlm que incluya el PR 2894; hasta entonces hay que instalar desde la rama de correccion y las cajas obtenidas difieren ligeramente.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo de transcripcion, el riesgo principal es la omision o alteracion de contenido en documentos densos o de baja calidad.
- La longitud de contexto no esta disponible en la informacion proporcionada, lo que impide planificar documentos de muchas paginas en una sola pasada.
- El modelo esta pensado para ejecutarse en Apple silicon con MLX; no se documenta un camino de despliegue en GPU NVIDIA con vLLM, TGI o llama.cpp.
- Licencia Apache-2.0, que permite uso comercial con las obligaciones habituales de atribucion y conservacion del aviso de licencia.
- La model card omite los `args.json` de entrenamiento y los `.eval_results` del repositorio original, por lo que no hay trazabilidad del proceso de entrenamiento en esta publicacion.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-8bit
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Variante bf16: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-bf16
- Variante 6-bit: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-6bit
- Variante 5-bit: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-5bit
- Variante 4-bit: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-4bit
- Paper: https://arxiv.org/abs/2612.04209
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Correccion de `max_pixels` (PR 2894): https://github.com/Neywa-Labs/mlx-vlm/pull/2894
- Rama de correccion: https://github.com/cguldogan/mlx-vlm/tree/paddleocr-vl-1.8
- Assets de prueba sinteticos: https://huggingface.co/datasets/hf-internal-testing/transformers-synthetic-assets
