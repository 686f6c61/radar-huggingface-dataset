# cguldogan/PaddleOCR-VL-1.8-4bit

## Resumen

PaddleOCR-VL-1.8-4bit es una cuantización de 4 bits en formato MLX del modelo PaddleOCR-VL-1.8, desarrollado originalmente por el equipo PaddlePaddle de Baidu. Se trata de un modelo vision-language de aproximadamente 0,9 mil millones de parámetros (905.601.648 según los safetensors) especializado en el parseo de documentos: reconocimiento óptico de caracteres, tablas, fórmulas LaTeX, gráficos, sellos y detección de texto con coordenadas. Esta versión concreta la publica el usuario cguldogan y está pensada para ejecutarse en Apple silicon mediante la librería mlx-vlm.

El modelo resuelve el problema de extraer estructura y contenido de imágenes de documentos en un único modelo compacto, sustituyendo pipelines tradicionales de OCR con múltiples etapas. Al estar cuantizado a 4 bits (afín, tamaño de grupo 64), reduce el peso de los pesos a 0,70 GB y el pico de RAM a 1,9 GB, con una velocidad de decodificación de 500 tokens por segundo en un Apple M4 Pro con 64 GB.

Es relevante ahora para desarrolladores que quieren desplegar OCR y parseo documental en local sobre Mac, sin GPU dedicada, aceptando una pérdida de fidelidad medible frente al checkpoint original en tareas sensibles a la precisión (fórmulas, cajas de spotting y saltos de línea). La arquitectura base emplea un componente ERNIE4.5 según las etiquetas del repositorio, y la licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (componente ERNIE4.5, segun tags del repo) |
| Parametros totales | 905.601.648 (≈0,9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín, tamaño de grupo 64 (variantes bf16, 8-bit, 6-bit, 5-bit y 4-bit publicadas por el mismo autor) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx, custom_code |

## Arquitectura y entrenamiento

La model card indica que PaddleOCR-VL-1.8 comparte arquitectura con las versiones 1.5 y 1.6, de modo que las versiones actuales de mlx-vlm lo cargan sin cambios; solo varían los pesos. Se trata de un modelo vision-language de tipo image-text-to-text que combina una torre de visión (también cuantizada en esta variante) con un modelo de lenguaje, y que expone tareas mediante prompts específicos: `OCR:`, `Table Recognition:`, `Formula Recognition:`, `Chart Recognition:`, `Spotting:` y `Seal Recognition:`. Las etiquetas del repositorio apuntan a ERNIE4.5 como componente del modelo base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La conversión a MLX se realizó con `mlx_vlm convert` a partir del `model.safetensors` original (sha256 `f81de9c1…21c66b61`); el tokenizer, la plantilla de chat y la configuración del preprocesador son idénticos a los del modelo upstream. La cuantización es afín con tamaño de grupo 64, aplicada tanto al modelo de lenguaje como a la torre de visión.

## Capacidades

- Reconocimiento de texto plano (OCR) sobre imágenes de documentos, con salida de texto estructurado.
- Reconocimiento de tablas con etiquetas OTSL (prompt `Table Recognition:`).
- Reconocimiento de fórmulas y conversión a LaTeX (prompt `Formula Recognition:`).
- Reconocimiento de gráficos y conversión a tabla (prompt `Chart Recognition:`).
- Text spotting: cada línea de texto se emite seguida de ocho tokens `<|LOC_n|>`, que son pares `x, y` de las cuatro esquinas normalizados a 0-1000.
- Reconocimiento de sellos (prompt `Seal Recognition:`).
- Soporte multilingüe con foco en inglés y chino, además de etiqueta genérica multilingual.
- Interfaz conversacional image-text-to-text mediante plantilla de chat.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Digitalización de facturas y albaranes en local sobre Mac: el modelo extrae texto y tablas con el prompt correspondiente y un peso de solo 0,70 GB, lo que permite procesar lotes en un portátil sin GPU dedicada.
- Extracción de tablas de informes financieros o científicos: con `Table Recognition:` y salida en etiquetas OTSL, se puede reconstruir la estructura de la tabla para ingestarla en una base de datos o en una hoja de cálculo.
- Conversión de fórmulas académicas a LaTeX: útil para digitalizar apuntes, papers o libros escaneados; conviene validar la salida porque en 4 bits la forma del LaTeX cambia respecto a la referencia fp32.
- Análisis de gráficos de barras o líneas: con `Chart Recognition:` se obtiene una tabla aproximada de valores; es adecuado para triaje, no para cifras que deban ser exactas, dado que la tarea es sensible a la precisión.
- Detección de texto con coordenadas (spotting): permite localizar líneas en una imagen y recortarlas o resaltarlas en una aplicación de revisión documental; requiere subir el presupuesto de píxeles a `2048 * 28 * 28` y, si ambos lados miden menos de 1500 px, reescalar la imagen 2x.
- Verificación de sellos en documentos administrativos o contractuales: el prompt `Seal Recognition:` permite comprobar la presencia y el contenido de sellos en un flujo de validación documental.
- Preprocesado de corpus para RAG: el modelo puede convertir PDFs escaneados en texto y tablas antes de trocearlos e indexarlos, ejecutándose íntegramente en local por motivos de privacidad.

## Benchmarks y rendimiento

La model card incluye una comparación de fidelidad de las cinco variantes cuantizadas frente al checkpoint original (rev `ca6cbfe`) ejecutado en transformers 5.25.0 con PyTorch, float32 y decodificación greedy, sobre las mismas 10 páginas que cubren las 6 tareas. Las velocidades son medianas medidas en un Apple M4 Pro (64 GB) con mlx 0.32.5 y mlx-vlm 0.8.2.

| Variante | Bits/peso | Pesos | Coincidencia exacta de tokens vs fp32 | Error de caracteres vs referencia | Deriva máxima de cajas de spotting (/1000) | Tokens/s de decodificación | RAM pico |
|---|---|---|---|---|---|---|---|
| bf16 | 16 | 1,81 GB | 9/10 | 0,5% | 0 | 241 | 2,8 GB |
| 8-bit | 9,618 | 1,09 GB | 9/10 | 0,5% | 0 | 385 | 2,2 GB |
| 6-bit | 7,916 | 0,90 GB | 7/10 | 1,3% | 1 | 423 | 2,0 GB |
| 5-bit | 7,065 | 0,80 GB | 6/10 | 2,7% | 1 | 482 | 2,0 GB |
| 4-bit | 6,214 | 0,70 GB | 5/10 | 4,7% | 2 | 500 | 1,9 GB |

Observaciones de la model card: MLX en float32 reproduce token a token la referencia PyTorch fp32 en las 10 páginas, por lo que las diferencias restantes provienen del redondeo de bf16 y de la cuantización. Los fallos de bf16 y 8-bit se concentran en la página de gráfico, que carece de eje y y obliga al modelo a estimar los valores de las barras. En estas páginas, OCR plano, tablas y sellos coinciden exactamente con la referencia desde bf16 hasta 5-bit; a 4-bit el texto de la página densa sigue siendo idéntico, pero dos saltos de línea pasan a ser saltos de párrafo.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1,9 GB de pico de RAM en la variante 4-bit; 2,0 GB en 5-bit y 6-bit; 2,2 GB en 8-bit; 2,8 GB en bf16.
- GPU recomendadas: no se documentan GPU dedicadas; el modelo está empaquetado para MLX y Apple silicon. El rendimiento publicado se midió en un Apple M4 Pro con 64 GB de memoria unificada.
- Cabe en cualquier Mac con Apple silicon y al menos unos pocos GB de memoria libre; no se proporcionan datos para GPU consumer NVIDIA ni para CUDA.
- Opciones de despliegue: mlx-vlm (CLI `mlx_vlm.generate` y API Python `load`/`generate`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: 500 tokens/s de decodificación en 4-bit, 482 en 5-bit, 423 en 6-bit, 385 en 8-bit y 241 en bf16, medidos en Apple M4 Pro (64 GB).
- Nota de compatibilidad: las versiones de mlx-vlm anteriores a la corrección del PR 2894 ignoran `max_pixels` para PaddleOCR-VL y ejecutan spotting con el presupuesto por defecto de `1280 * 28 * 28`, lo que produce cajas ligeramente distintas; hasta que la corrección llegue a una release hay que instalar desde la rama del fix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-4bit (este) | ≈0,9B | no disponible | 5/10 coincidencia exacta vs fp32; 4,7% error de caracteres; 500 tok/s en M4 Pro | Apache-2.0 | MLX, Apple silicon |
| PaddleOCR-VL-1.8-bf16 (misma familia) | ≈0,9B | no disponible | 9/10 coincidencia exacta vs fp32; 0,5% error de caracteres; 241 tok/s | Apache-2.0 | MLX, Apple silicon |
| PaddleOCR-VL-1.8-8bit (misma familia) | ≈0,9B | no disponible | 9/10 coincidencia exacta vs fp32; 0,5% error de caracteres; 385 tok/s | Apache-2.0 | MLX, Apple silicon |
| PaddleOCR-VL-1.8 (upstream) | ≈0,9B | no disponible | referencia fp32 | Apache-2.0 | PyTorch/transformers |

No se dispone de datos de benchmarks frente a otros modelos de OCR de la competencia en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits degrada tareas sensibles a la precisión: la forma del LaTeX de las fórmulas cambia, las cajas de spotting se desplazan hasta 2/1000 y los saltos de línea en texto denso pueden convertirse en saltos de párrafo.
- Solo 5 de 10 páginas coinciden token a token con la referencia fp32; el error de caracteres frente a la referencia es del 4,7%, el más alto de la familia.
- La tarea de reconocimiento de gráficos es especialmente frágil: sin eje y, los valores de las barras son estimaciones y el modelo puede alterarlos (por ejemplo, un beneficio de 2020 de 25 pasa a 20).
- El modelo está empaquetado para MLX y Apple silicon; no hay soporte documentado para CUDA, vLLM, llama.cpp u Ollama en este repositorio.
- Las versiones de mlx-vlm sin la corrección del PR 2894 ignoran `max_pixels` en spotting, lo que produce coordenadas distintas a las esperadas.
- El soporte de idiomas se limita a inglés, chino y una etiqueta genérica multilingual; no se detalla la cobertura real del resto de idiomas.
- No se documentan sesgos conocidos ni tasas de alucinación específicas; como todo modelo generativo, puede producir texto plausible ausente en la imagen, por lo que conviene validar la salida en flujos críticos.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al equipo PaddlePaddle de Baidu.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y omite los `args.json` y `.eval_results` del upstream; los pesos, tokenizer y configuraciones son idénticos a los de mlx-community/PaddleOCR-VL-1.8-4bit, y solo difiere la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-4bit
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Variante bf16: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-bf16
- Variante 8-bit: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-8bit
- Variante 6-bit: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-6bit
- Variante 5-bit: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-5bit
- Pesos idénticos en mlx-community: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-4bit
- Librería mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Corrección de `max_pixels` (PR 2894): https://github.com/Neywa-Labs/mlx-vlm/pull/2894
- Rama con el fix: https://github.com/cguldogan/mlx-vlm/tree/paddleocr-vl-1.8
- Paper de PaddleOCR-VL: https://arxiv.org/abs/2612.04209
- Assets sintéticos de test de transformers: https://huggingface.co/datasets/hf-internal-testing/transformers-synthetic-assets
