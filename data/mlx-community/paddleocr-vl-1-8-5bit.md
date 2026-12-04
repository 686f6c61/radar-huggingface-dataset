# mlx-community/PaddleOCR-VL-1.8-5bit

## Resumen

PaddleOCR-VL-1.8-5bit es una cuantizacion de 5 bits en formato MLX del modelo PaddleOCR-VL-1.8, un modelo vision-lenguaje de 0,9 mil millones de parametros especializado en analisis de documentos. Lo publica la comunidad mlx-community y deriva del checkpoint original de PaddlePaddle (equipo Baidu), manteniendo la licencia Apache-2.0. Su proposito es ejecutar tareas de OCR y extraccion estructurada de documentos sobre silicio de Apple mediante la libreria mlx-vlm, con un consumo de memoria reducido.

El modelo cubre seis tareas de parsing documental, cada una con un prompt propio: reconocimiento de texto plano, tablas (con etiquetas OTSL), formulas (LaTeX), graficos (convertidos a tabla), deteccion de texto con coordenadas (spotting) y reconocimiento de sellos. Esta cuantizacion concreta ocupa 0,80 GB de pesos y alcanza unos 482 tokens por segundo en decodificacion sobre un Apple M4 Pro, con un pico de RAM de 2,0 GB.

Es relevante porque demuestra que un modelo de OCR documental de casi mil millones de parametros puede ejecutarse localmente en un portatil Apple sin GPU dedicada, manteniendo coincidencia exacta con la referencia fp32 en OCR plano, tablas y sellos, a costa de una deriva medible en formulas y valores de graficos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (torre de vision + LLM ERNIE4.5); misma arquitectura que las versiones 1.5 y 1.6 |
| Parametros totales | 905.601.648 (0,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit afina, group size 64 (variantes disponibles: bf16, 8-bit, 6-bit, 5-bit, 4-bit) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx, custom_code |

## Arquitectura y entrenamiento

El modelo es un sistema vision-lenguaje compuesto por una torre de vision y un modelo de lenguaje ERNIE4.5, segun las etiquetas del repositorio. Comparte arquitectura con las versiones 1.5 y 1.6 de PaddleOCR-VL, por lo que las versiones actuales de mlx-vlm lo cargan sin cambios; solo varian los pesos. En esta cuantizacion la torre de vision tambien esta cuantizada.

Los pesos se convirtieron con `mlx_vlm convert` a partir del `model.safetensors` original (sha256 `f81de9c1…21c66b61`). El tokenizer, la plantilla de chat y la configuracion del preprocesador son identicos a los del modelo original. Se omitieron el `args.json` (argumentos de entrenamiento) y el directorio `.eval_results`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Reconocimiento de texto plano (OCR) mediante el prompt `OCR:`.
- Reconocimiento de tablas con etiquetas OTSL mediante `Table Recognition:`.
- Reconocimiento de formulas y conversion a LaTeX mediante `Formula Recognition:`.
- Extraccion de graficos a tabla mediante `Chart Recognition:`.
- Text spotting: cada linea de texto seguida de ocho tokens `<|LOC_n|>` con las cuatro esquinas en pares `x, y` normalizados a 0-1000.
- Reconocimiento de sellos mediante `Seal Recognition:`.
- Procesamiento multilingue (ingles, chino y otros idiomas).
- Entrada imagen-texto con salida conversacional (pipeline image-text-to-text).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Digitalizacion masiva de documentos escaneados: el modelo convierte paginas en texto plano con el prompt `OCR:`, adecuado para ingesta de archivos en pipelines de archivo digital.
- Extraccion de tablas financieras o tecnicas: con `Table Recognition:` genera tablas en formato OTSL que pueden parsearse a CSV o JSON para su carga en bases de datos.
- Conversion de formulas cientificas a LaTeX: util para editoriales y repositorios academicos que necesitan formulas editables a partir de PDFs o imagenes.
- Deteccion de texto con coordenadas (spotting): los tokens de localizacion normalizados permiten recortar regiones o superponer cajas sobre la imagen original, util en anotacion y verificacion.
- Reconocimiento de sellos en documentos oficiales: identifica y transcribe sellos en facturas, certificados o contratos, tarea frecuente en tramitacion administrativa.
- Procesamiento local en portatiles Apple: con 0,80 GB de pesos y 2,0 GB de pico de RAM, permite OCR en el dispositivo sin enviar documentos sensibles a servicios en la nube.
- Extraccion de datos de graficos de barras o lineas: convierte graficos a tabla, aunque la precision en valores estimados es limitada y requiere revision.

## Benchmarks y rendimiento

Resultados medidos por el autor de la cuantizacion sobre 10 paginas que cubren las 6 tareas, comparados con el checkpoint original en transformers 5.25.0, PyTorch, float32 y decodificacion greedy. Velocidades medianas en Apple M4 Pro (64 GB) con mlx 0.32.5 y mlx-vlm 0.8.2.

| Variante | Bits/peso | Pesos | Coincidencia exacta vs fp32 | Error de caracteres | Deriva de cajas (max, /1000) | Tokens/s decodificacion | RAM pico |
|---|---|---|---|---|---|---|---|
| bf16 | 16 | 1,81 GB | 9/10 | 0,5% | 0 | 241 | 2,8 GB |
| 8-bit | 9,618 | 1,09 GB | 9/10 | 0,5% | 0 | 385 | 2,2 GB |
| 6-bit | 7,916 | 0,90 GB | 7/10 | 1,3% | 1 | 423 | 2,0 GB |
| 5-bit | 7,065 | 0,80 GB | 6/10 | 2,7% | 1 | 482 | 2,0 GB |
| 4-bit | 6,214 | 0,70 GB | 5/10 | 4,7% | 2 | 500 | 1,9 GB |

En OCR plano, tablas y sellos la coincidencia con la referencia es exacta desde bf16 hasta 5-bit. Todos los fallos de bf16 y 8-bit corresponden a la pagina de graficos sin eje y, donde el modelo modifica sus estimaciones de barras a partir de 2019 (por ejemplo, beneficio de 2020 de 25 a 20). A 4-bit el texto de la pagina densa sigue siendo identico, pero dos saltos de linea pasan a ser saltos de parrafo.

## Requisitos de hardware

- VRAM/RAM estimada: 2,0 GB de pico en la variante 5-bit (1,9 GB en 4-bit, 2,8 GB en bf16).
- Hardware objetivo: Apple silicon; las pruebas se realizaron en un Apple M4 Pro de 64 GB.
- Cabe en cualquier Mac con Apple silicon y memoria unificada suficiente; no requiere GPU dedicada.
- Despliegue mediante la libreria mlx-vlm (`mlx_vlm.generate` o API Python `load`/`generate`).
- Rendimiento medido: 482 tokens/s en decodificacion con un pico de 2,0 GB de RAM.
- Para spotting con el presupuesto de pixeles completo se necesita mlx-vlm con el fix del PR 2894; hasta su publicacion en release, instalar desde la rama `paddleocr-vl-1.8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-5bit (este) | 0,9B | no disponible | Apache-2.0 | MLX, Apple silicon | Cuantizacion 5-bit, 0,80 GB |
| PaddleOCR-VL-1.8-8bit | 0,9B | no disponible | Apache-2.0 | MLX, Apple silicon | 1,09 GB, 9/10 exacto, 385 tok/s |
| PaddleOCR-VL-1.8-4bit | 0,9B | no disponible | Apache-2.0 | MLX, Apple silicon | 0,70 GB, 5/10 exacto, 500 tok/s |
| PaddleOCR-VL-1.8 (original) | 0,9B | no disponible | Apache-2.0 | PyTorch/transformers | Referencia fp32 para las mediciones |

No se dispone de datos de benchmarks frente a otros modelos de OCR en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 5 bits introduce deriva en formulas y valores de graficos; el OCR plano, tablas y sellos se mantienen exactos en las pruebas realizadas.
- La pagina de graficos sin eje y es sensible a la precision: las estimaciones de barras pueden variar (por ejemplo, de 25 a 20) incluso en bf16.
- El spotting desplaza las cajas hasta 1/1000 respecto a la referencia; requiere el presupuesto de pixeles `2048 * 28 * 28` y, si ambos lados de la imagen son menores de 1500 px, un reescalado 2x previo.
- Las versiones de mlx-vlm anteriores al fix del PR 2894 ignoran `max_pixels` para este modelo y producen cajas ligeramente distintas.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo de OCR, el riesgo principal es la transcripcion incorrecta, no la generacion libre.
- La cobertura de idiomas documentada es limitada (en, zh, multilingual); no se especifica la lista completa.
- Licencia Apache-2.0, que permite uso comercial; se debe conservar el aviso de licencia.
- No se dispone de informacion sobre longitud de contexto ni sobre el proceso de entrenamiento, lo que limita la evaluacion de robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-5bit
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Variante bf16: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-bf16
- Variante 8-bit: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-8bit
- Variante 6-bit: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-6bit
- Variante 4-bit: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-4bit
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Fix para `max_pixels` (PR 2894): https://github.com/Neywa-Labs/mlx-vlm/pull/2894
- Paper de PaddleOCR-VL: https://arxiv.org/abs/2612.04209
- Assets de prueba sinteticos de transformers: https://huggingface.co/datasets/hf-internal-testing/transformers-synthetic-assets
