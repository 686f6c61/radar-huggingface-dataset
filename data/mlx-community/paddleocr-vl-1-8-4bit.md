# mlx-community/PaddleOCR-VL-1.8-4bit

## Resumen

PaddleOCR-VL-1.8-4bit es la cuantizacion a 4 bits en formato MLX del modelo PaddleOCR-VL-1.8, un modelo vision-lenguaje de 0,9 mil millones de parametros especializado en el analisis de documentos. Lo desarrolla el equipo PaddlePaddle de Baidu, y esta version concreta la publica la comunidad mlx-community para su ejecucion en Apple Silicon mediante la libreria mlx-vlm. El modelo resuelve tareas de extraccion estructurada de informacion a partir de imagenes de documentos: reconocimiento de texto, tablas, formulas, graficos, sellos y localizacion de texto (spotting).

La relevancia de esta variante es practica: reduce el peso de los pesos de 1,81 GB (bf16) a 0,70 GB, lo que permite ejecutar un modelo de analisis de documentos en un Mac con memoria unificada modesta y con un rendimiento de decodificacion de unas 500 tokens por segundo en un M4 Pro. El precio a pagar es una perdida medible de fidelidad respecto a la referencia en precision float32: solo 5 de 10 paginas de prueba coinciden token a token, con un error de caracteres del 4,7 % y una deriva de hasta 2/1000 en las coordenadas de las cajas de spotting.

La arquitectura es la misma que las versiones 1.5 y 1.6 del modelo base, por lo que las versiones actuales de mlx-vlm lo cargan sin cambios en el codigo; solo han cambiado los pesos. La licencia es Apache-2.0, identica a la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (torre de vision + modelo de lenguaje), familia PaddleOCR-VL; misma arquitectura que PaddleOCR-VL 1.5 y 1.6 |
| Parametros totales | 905.601.648 (aproximadamente 0,9B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (afina, group size 64); la torre de vision tambien esta cuantizada. Existen variantes bf16, 8-bit, 6-bit, 5-bit y 4-bit |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), custom_code |
| Bits por peso | 6,214 (4-bit) |
| Tamano de pesos | 0,70 GB |
| Tamano del repo | 0,7 GB |
| Biblioteca | mlx (mlx-vlm) |
| Modelo base | PaddlePaddle/PaddleOCR-VL-1.8 |

## Arquitectura y entrenamiento

El modelo es un sistema vision-lenguaje compuesto por una torre de vision que procesa la imagen de la pagina y un modelo de lenguaje que genera la salida estructurada condicionada por un prompt de tarea. La model card indica que comparte arquitectura con PaddleOCR-VL 1.5 y 1.6, y que en la version 1.8 unicamente han cambiado los pesos, no la estructura. El tag `ERNIE4.5` sugiere que el componente de lenguaje deriva de la familia ERNIE 4.5 de Baidu, aunque la informacion disponible no detalla la composicion exacta del backbone.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card de esta cuantizacion no los recoge y remite al paper (arXiv:2612.04209) para los detalles del modelo original. La innovacion tecnica destacable de esta variante es la cuantizacion afina de 4 bits con group size 64 aplicada tanto al modelo de lenguaje como a la torre de vision, junto con la interfaz de prompts por tarea que estructura la salida (etiquetas OTSL para tablas, LaTeX para formulas, tokens de localizacion para spotting).

## Capacidades

- Reconocimiento de texto plano (OCR) mediante el prompt `OCR:`.
- Reconocimiento de tablas con salida en etiquetas OTSL mediante `Table Recognition:`.
- Reconocimiento de formulas con salida en LaTeX mediante `Formula Recognition:`.
- Reconversion de graficos a tabla mediante `Chart Recognition:`.
- Localizacion de texto (spotting): cada linea de texto va seguida de ocho tokens de localizacion que codifican las cuatro esquinas del cuadrilatero, normalizadas a 0-1000.
- Reconocimiento de sellos mediante `Seal Recognition:`.
- Procesamiento de documentos multilingues, con soporte declarado de ingles, chino y otros idiomas.
- Entrada image-text-to-text de tipo conversacional.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de documentos escaneados: el modelo extrae texto plano de imagenes de pagina con el prompt `OCR:` y un coste de memoria de 1,9 GB, lo que permite procesar lotes grandes en un solo equipo Apple Silicon sin GPU dedicada.
- Extraccion de tablas financieras o administrativas: con `Table Recognition:` genera la estructura en etiquetas OTSL, apta para convertir facturas, balances o inventarios a formatos tabulares procesables.
- Conversion de formulas cientificas a LaTeX: `Formula Recognition:` permite digitalizar articulos y apuntes tecnicos; conviene usar la variante de 6 u 8 bits porque en 4 bits la forma del LaTeX cambia respecto a la referencia.
- Reconstruccion de datos a partir de graficos de barras o lineas: `Chart Recognition:` devuelve una tabla con los valores estimados, util para informes que solo se publican como imagen; es la tarea mas sensible a la precision, por lo que se recomienda bf16 u 8 bits.
- Verificacion de sellos y firmas en documentos oficiales: `Seal Recognition:` localiza y transcribe los sellos, aplicable a flujos de validacion documental.
- Anotacion y localizacion de texto para pipelines de OCR de dos etapas: `Spotting:` devuelve texto y coordenadas normalizadas, lo que permite recortar regiones y alimentar un OCR de mayor precision o un motor de busqueda sobre documentos.
- Indexacion de archivos PDF escaneados para busqueda semantica: la combinacion de OCR y spotting permite extraer texto con su posicion, util para construir indices con referencias de pagina y coordenadas.

## Benchmarks y rendimiento

La model card publica una comparacion de fidelidad de las cinco variantes cuantizadas frente a la referencia en PyTorch float32, sobre 10 paginas que cubren las 6 tareas, con decodificacion greedy y temperatura 0. Las velocidades son medianas medidas en un Apple M4 Pro de 64 GB con mlx 0.32.5 y mlx-vlm 0.8.2.

| Variante | Bits/peso | Pesos | Coincidencia token exacta vs fp32 | Error de caracteres | Deriva de cajas de spotting (max, /1000) | Tokens/s de decodificacion | RAM pico |
|---|---|---|---|---|---|---|---|
| bf16 | 16 | 1,81 GB | 9/10 | 0,5 % | 0 | 241 | 2,8 GB |
| 8-bit | 9,618 | 1,09 GB | 9/10 | 0,5 % | 0 | 385 | 2,2 GB |
| 6-bit | 7,916 | 0,90 GB | 7/10 | 1,3 % | 1 | 423 | 2,0 GB |
| 5-bit | 7,065 | 0,80 GB | 6/10 | 2,7 % | 1 | 482 | 2,0 GB |
| 4-bit | 6,214 | 0,70 GB | 5/10 | 4,7 % | 2 | 500 | 1,9 GB |

Observaciones de la model card: MLX en float32 reproduce la referencia PyTorch fp32 token a token en las 10 paginas, por lo que las diferencias restantes provienen del redondeo de bf16 y de la cuantizacion. Todos los fallos de bf16 y 8-bit se concentran en la pagina de graficos, donde el modelo estima los valores de las barras y cambia sus estimaciones a partir de 2019 (por ejemplo, beneficio de 2020 de 25 a 20). El OCR plano, las tablas y los sellos coinciden exactamente con la referencia desde bf16 hasta 5 bits; en 4 bits el texto de la pagina densa sigue siendo identico, pero dos saltos de linea se convierten en saltos de parrafo.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 1,9 GB de RAM pico en la variante 4-bit; 2,0 GB en 5 y 6 bits; 2,2 GB en 8 bits; 2,8 GB en bf16.
- Hardware de referencia: Apple M4 Pro con 64 GB de memoria unificada. El modelo esta pensado para Apple Silicon mediante MLX.
- Cabe holgadamente en cualquier Mac con chip de la serie M y 8 GB o mas de memoria unificada; no requiere GPU dedicada.
- Opciones de despliegue: mlx-vlm (CLI `mlx_vlm.generate` o API de Python `load`/`generate`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Rendimiento medido en M4 Pro: 500 tokens/s en 4 bits, 482 en 5 bits, 423 en 6 bits, 385 en 8 bits y 241 en bf16.
- Para la tarea de spotting se recomienda elevar el presupuesto de pixeles a `2048 * 28 * 28` y reescalar la imagen 2x si ambos lados miden menos de 1500 px; las versiones de mlx-vlm anteriores al PR 2894 ignoran `max_pixels` y producen cajas ligeramente distintas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-4bit (esta ficha) | 0,9B | no disponible | MLX, Apple Silicon | Apache-2.0 | 0,70 GB, 500 tok/s en M4 Pro, 4,7 % de error de caracteres |
| PaddleOCR-VL-1.8-8bit | 0,9B | no disponible | MLX, Apple Silicon | Apache-2.0 | 1,09 GB, 385 tok/s, 0,5 % de error, spotting sin deriva |
| PaddleOCR-VL-1.8-bf16 | 0,9B | no disponible | MLX, Apple Silicon | Apache-2.0 | 1,81 GB, 241 tok/s, maxima fidelidad de la familia |
| PaddlePaddle/PaddleOCR-VL-1.8 (original) | 0,9B | no disponible | PyTorch / transformers | Apache-2.0 | Referencia fp32; requiere GPU o CPU x86, no optimizado para Apple Silicon |

No se dispone de datos de benchmarks comparativos con otros modelos de OCR (por ejemplo, familias basadas en Qwen-VL o Donut) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada la fidelidad: solo 5 de 10 paginas coinciden token a token con la referencia fp32, con un 4,7 % de error de caracteres.
- La forma del LaTeX generado cambia respecto a la referencia en la variante de 4 bits; no es adecuada si se requiere reproducibilidad exacta de formulas.
- Las coordenadas de las cajas de spotting se desplazan hasta 2/1000 respecto a la referencia; para tareas de localizacion precisa conviene usar 6 u 8 bits.
- En texto denso, dos saltos de linea se convierten en saltos de parrafo, lo que altera la estructura del documento extraido.
- La tarea de reconocimiento de graficos es sensible a la precision: incluso bf16 y 8-bit fallan en la pagina de prueba con grafico, porque los valores de las barras son estimaciones.
- Riesgo de alucinacion en la estimacion de valores numericos a partir de graficos y en la transcripcion de texto poco legible; no se documentan sesgos especificos.
- Soporte linguistico declarado limitado a ingles, chino y multilingue generico; no hay evaluacion publicada por idioma.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base PaddleOCR-VL; conviene revisar el aviso de licencia del repositorio original.
- Dependencia de mlx-vlm: las versiones anteriores al PR 2894 ignoran `max_pixels` para este modelo, lo que afecta a la tarea de spotting; hasta que el arreglo se publique en una release hay que instalar desde la rama del fix.
- El modelo esta orientado exclusivamente a Apple Silicon; no hay pesos GGUF ni soporte documentado para CUDA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-4bit
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Variante bf16: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-bf16
- Variante 8-bit: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-8bit
- Variante 6-bit: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-6bit
- Variante 5-bit: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-5bit
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Pull request con el arreglo de `max_pixels`: https://github.com/Neywa-Labs/mlx-vlm/pull/2894
- Paper de PaddleOCR-VL: https://arxiv.org/abs/2612.04209
- Assets sinteticos de prueba de transformers: https://huggingface.co/datasets/hf-internal-testing/transformers-synthetic-assets
