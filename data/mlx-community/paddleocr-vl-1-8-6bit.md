# mlx-community/PaddleOCR-VL-1.8-6bit

## Resumen

PaddleOCR-VL-1.8-6bit es una cuantizacion de 6 bits en formato MLX del modelo PaddleOCR-VL-1.8, un modelo de vision-lenguaje de 0,9 mil millones de parametros especializado en analisis de documentos (document parsing). Lo desarrolla el equipo PaddlePaddle de Baidu, y esta version concreta la publica la comunidad mlx-community para ejecucion en Apple silicon mediante la libreria mlx-vlm. El modelo resuelve tareas de extraccion estructurada de informacion a partir de imagenes de paginas: OCR de texto plano, reconocimiento de tablas, formulas en LaTeX, graficos convertidos a tabla, deteccion de texto con coordenadas (spotting) y reconocimiento de sellos.

La relevancia de esta variante es practica: reduce el checkpoint original de 1,81 GB en bf16 a 0,90 GB, permitiendo ejecutar un modelo de analisis documental en un portatil con Apple silicon con un consumo de RAM de unos 2,0 GB y una velocidad de decodificacion de 423 tokens por segundo en un Apple M4 Pro. La fidelidad respecto a la referencia en float32 se mantiene alta: coincidencia exacta de tokens en 7 de 10 paginas de prueba y un error de caracteres del 1,3 por ciento.

La arquitectura subyacente combina una torre de vision con un modelo de lenguaje de la familia ERNIE 4.5, segun indican las etiquetas del repositorio, y emplea un esquema de prompts por tarea en lugar de instrucciones en lenguaje natural libre. La licencia es Apache-2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (torre de vision + LLM basado en ERNIE 4.5); misma arquitectura que las versiones 1.5 y 1.6 |
| Parametros totales | 905.601.648 (aproximadamente 0,9 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits con cuantizacion afina (affine), tamano de grupo 64; existen variantes bf16, 8 bits, 5 bits y 4 bits del mismo autor |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx; torre de vision tambien cuantizada |
| Tamano del repositorio | 0,9 GB |
| Pesos efectivos | 7,916 bits por peso; 0,90 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un sistema de dos componentes: una torre de vision que procesa la imagen de la pagina y un modelo de lenguaje que genera la salida estructurada. Segun las etiquetas del repositorio, el componente de lenguaje se basa en ERNIE 4.5. La version 1.8 comparte arquitectura con las versiones 1.5 y 1.6, de modo que las versiones actuales de mlx-vlm la cargan sin cambios; unicamente varian los pesos. El modelo se controla mediante prompts fijos por tarea (OCR, Table Recognition, Formula Recognition, Chart Recognition, Spotting y Seal Recognition), lo que simplifica la integracion al eliminar la necesidad de instrucciones en lenguaje natural.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card indica que el checkpoint se convirtio con mlx_vlm convert desde el model.safetensors original (sha256 f81de9c1...21c66b61) y que el tokenizador, la plantilla de chat y la configuracion del preprocesador son identicos a los del modelo original. La cuantizacion es afina con grupo de 64, aplicada tanto al LLM como a la torre de vision.

## Capacidades

- OCR de texto plano en imagenes de documentos, con prompt `OCR:`.
- Reconocimiento de tablas con etiquetas OTSL, con prompt `Table Recognition:`.
- Reconocimiento de formulas matematicas y su conversion a LaTeX, con prompt `Formula Recognition:`.
- Conversion de graficos a tabla, con prompt `Chart Recognition:`.
- Deteccion de texto con coordenadas (text spotting): cada linea de texto va seguida de ocho tokens de localizacion que codifican las cuatro esquinas del cuadrilatero, normalizadas a 0-1000.
- Reconocimiento de sellos, con prompt `Seal Recognition:`.
- Soporte multilingue limitado a ingles, chino y otros idiomas agrupados como multilingue.
- Capacidad de conversacion multimodal (pipeline image-text-to-text, etiqueta conversational).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de archivos administrativos: el modelo extrae el texto de paginas escaneadas con el prompt `OCR:`, adecuado para pipelines de ingestion documental en los que se necesita un modelo pequeno que quepa en memoria de un portatil.
- Extraccion de tablas financieras o tecnicas: con `Table Recognition:` genera la tabla en formato OTSL, lo que permite reconstruir la estructura de filas y columnas sin postprocesado geometrico complejo.
- Conversion de formulas cientificas a LaTeX: con `Formula Recognition:` se pueden procesar articulos y apuntes escaneados para reutilizar las formulas en editores o repositorios academicos.
- Lectura de graficos en informes: con `Chart Recognition:` convierte un grafico de barras o lineas en una tabla de valores, util para automatizar la extraccion de series temporales de informes en PDF. Conviene validar la salida porque esta tarea es sensible a la precision.
- Anonimizado y localizacion de texto en imagenes: con `Spotting:` obtiene el texto y sus coordenadas normalizadas, lo que permite recortar regiones, aplicar censura o superponer traducciones.
- Verificacion de documentos sellados: con `Seal Recognition:` detecta y describe sellos en facturas, certificados o contratos, util en flujos de validacion documental.
- Procesamiento local en portatiles Apple: al ocupar 0,90 GB de pesos y unos 2,0 GB de RAM en pico, permite ejecutar el analisis documental en el propio dispositivo sin enviar documentos sensibles a la nube.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (MMLU, HumanEval, GSM8K). Incluye, en cambio, una comparacion de fidelidad y velocidad entre variantes de cuantizacion sobre 10 paginas de prueba, con decodificacion voraz y referencia en float32 con transformers 5.25.0 y PyTorch. Las velocidades son medianas medidas en un Apple M4 Pro de 64 GB con mlx 0.32.5 y mlx-vlm 0.8.2.

| Variante | Bits/peso | Pesos | Coincidencia exacta de tokens vs fp32 | Error de caracteres | Deriva de cajas en spotting (max, /1000) | Tokens/s de decodificacion | RAM pico |
|---|---|---|---|---|---|---|---|
| bf16 | 16 | 1,81 GB | 9/10 | 0,5 % | 0 | 241 | 2,8 GB |
| 8 bits | 9,618 | 1,09 GB | 9/10 | 0,5 % | 0 | 385 | 2,2 GB |
| 6 bits | 7,916 | 0,90 GB | 7/10 | 1,3 % | 1 | 423 | 2,0 GB |
| 5 bits | 7,065 | 0,80 GB | 6/10 | 2,7 % | 1 | 482 | 2,0 GB |
| 4 bits | 6,214 | 0,70 GB | 5/10 | 4,7 % | 2 | 500 | 1,9 GB |

Segun la model card, MLX en float32 reproduce la referencia de PyTorch en float32 token a token en las 10 paginas, de modo que las diferencias restantes provienen del redondeo de bf16 y de la cuantizacion. Los fallos de bf16 y 8 bits se concentran en la pagina de graficos, donde el modelo estima valores de barras sin eje y cambia sus estimaciones (por ejemplo, beneficio de 2020 de 25 a 20). En OCR plano, tablas y sellos, la coincidencia es exacta desde bf16 hasta 5 bits; a 4 bits el texto de la pagina densa sigue siendo identico, pero dos saltos de linea se convierten en saltos de parrafo.

## Requisitos de hardware

- VRAM/RAM estimada: unos 2,0 GB de RAM en pico para la variante de 6 bits; 1,9 GB para 4 bits y 2,8 GB para bf16.
- Plataforma: exclusivamente Apple silicon, ya que los pesos estan en formato MLX y requieren la libreria mlx-vlm.
- GPU recomendadas: no aplica a GPU NVIDIA; el modelo esta pensado para chips Apple M1, M2, M3 y M4. Las cifras de referencia se midieron en un Apple M4 Pro de 64 GB.
- Cabe en cualquier Mac con Apple silicon con al menos 8 GB de memoria unificada, dado el bajo consumo de RAM.
- Despliegue: mlx-vlm mediante CLI (`mlx_vlm.generate`) o API de Python (`load`, `generate`, `apply_chat_template`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 423 tokens/s de decodificacion en M4 Pro para 6 bits; 241 tokens/s en bf16 y 500 tokens/s en 4 bits.
- Para la tarea de spotting con el presupuesto de pixeles ampliado se recomienda `max_pixels` de 1.605.632 (2048 x 28 x 28) y escalar la imagen 2x si ambos lados miden menos de 1500 px. Las versiones de mlx-vlm anteriores a la correccion del PR 2894 ignoran `max_pixels` para PaddleOCR-VL y usan el presupuesto por defecto de 1280 x 28 x 28.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables con otros modelos de OCR en la informacion proporcionada. La comparacion mas directa disponible es interna, entre las variantes de cuantizacion del mismo modelo:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-6bit (este) | 0,9 B | no disponible | Apache-2.0 | MLX, Apple silicon | 0,90 GB, 423 tok/s, 1,3 % error de caracteres |
| PaddleOCR-VL-1.8-8bit | 0,9 B | no disponible | Apache-2.0 | MLX, Apple silicon | 1,09 GB, 385 tok/s, 0,5 % error de caracteres |
| PaddleOCR-VL-1.8-bf16 | 0,9 B | no disponible | Apache-2.0 | MLX, Apple silicon | 1,81 GB, 241 tok/s, 0,5 % error de caracteres |
| PaddlePaddle/PaddleOCR-VL-1.8 (original) | 0,9 B | no disponible | Apache-2.0 | PyTorch/transformers | Referencia en float32 |

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce diferencias respecto a la referencia: coincidencia exacta de tokens en 7 de 10 paginas y error de caracteres del 1,3 por ciento; las cajas de spotting pueden desplazarse hasta 1/1000.
- La tarea de reconocimiento de graficos es especialmente sensible a la precision: el modelo estima valores de barras cuando no hay eje y puede variar esas estimaciones entre ejecuciones o variantes.
- El modelo esta disenado para prompts fijos por tarea; no se documenta un modo de instrucciones libres ni razonamiento multi-paso.
- Cobertura linguistica limitada a ingles, chino y un conjunto no detallado de idiomas multilingues; no se garantiza calidad en castellano.
- Requiere Apple silicon y mlx-vlm; no es desplegable en GPU NVIDIA ni en entornos x86 con los formatos documentados.
- Para la tarea de spotting, las versiones de mlx-vlm anteriores al PR 2894 ignoran `max_pixels` y producen cajas ligeramente distintas; hasta que la correccion este en una release hay que instalar desde la rama indicada.
- Riesgo de alucinacion en la conversion de graficos a tabla y en la interpretacion de sellos, donde la salida es descriptiva y no verificable de forma exacta.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y atribuir al equipo PaddlePaddle de Baidu.
- No se han publicado datos sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de robustez en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-6bit
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Variante bf16: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-bf16
- Variante 8 bits: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-8bit
- Variante 5 bits: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-5bit
- Variante 4 bits: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-4bit
- Libreria mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Correccion de `max_pixels` para PaddleOCR-VL (PR 2894): https://github.com/Neywa-Labs/mlx-vlm/pull/2894
- Rama con la correccion: https://github.com/cguldogan/mlx-vlm/tree/paddleocr-vl-1.8
- Paper de PaddleOCR-VL: https://arxiv.org/abs/2612.04209
- Imagenes de prueba sinteticas de transformers: https://huggingface.co/datasets/hf-internal-testing/transformers-synthetic-assets
