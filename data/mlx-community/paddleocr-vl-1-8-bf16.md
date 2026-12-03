# mlx-community/PaddleOCR-VL-1.8-bf16

## Resumen

PaddleOCR-VL-1.8 es un modelo vision-lenguaje especializado en analisis y extraccion de contenido de documentos, desarrollado por el equipo PaddlePaddle de Baidu. Con aproximadamente 905 millones de parametros, esta disenado especificamente para tareas de reconocimiento optico de caracteres (OCR), parsing de tablas, formulas matematicas, graficos y sellos, ademas de text spotting con localizacion de coordenadas. La version aqui descrita es la conversion a formato MLX en precision bf16 realizada por la comunidad mlx-community, que permite ejecutar el modelo de forma nativa en Apple Silicon.

El modelo emplea una arquitectura multimodal de tipo image-text-to-text con un vision tower y un componente de lenguaje basado en ERNIE 4.5, segun indican las etiquetas del repositorio. Su relevancia actual radica en que ofrece un rendimiento de parsing documental de alta fidelidad en un tamano muy reducido (menos de 1.000 millones de parametros), lo que lo hace viable en hardware de consumo y en entornos locales sin depender de APIs en la nube.

La version bf16 es la de mayor fidelidad de la familia de conversiones MLX: reproduce token a token la referencia en PyTorch float32 en 9 de cada 10 paginas de prueba, con un error de caracteres del 0,5 % y sin deriva en las cajas de deteccion de text spotting. Esta pensada para casos donde la precision en formulas y localizacion de texto es critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text); vision tower + componente de lenguaje basado en ERNIE 4.5 |
| Parametros totales | 905.601.648 (~0,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta variante); la familia incluye 8-bit, 6-bit, 5-bit y 4-bit |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

PaddleOCR-VL-1.8 sigue la misma arquitectura que las versiones 1.5 y 1.6, de modo que las versiones actuales de mlx-vlm lo cargan sin cambios; unicamente varian los pesos. El modelo combina un vision tower que procesa la imagen de entrada con un componente de lenguaje de tipo image-text-to-text. Las etiquetas del repositorio indican que el backbone linguistico esta basado en ERNIE 4.5. La conversion a MLX se realizo con `mlx_vlm convert` a partir del `model.safetensors` original (sha256 `f81de9c1…21c66b61`), y en las variantes cuantizadas tambien se cuantiza el vision tower. El tokenizer, la plantilla de chat y la configuracion del preprocesador se mantienen sin cambios respecto al modelo original.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO en la informacion proporcionada. El modelo se controla mediante prompts especificos por tarea (`OCR:`, `Table Recognition:`, `Formula Recognition:`, `Chart Recognition:`, `Spotting:`, `Seal Recognition:`), lo que sugiere un entrenamiento orientado a instrucciones por tarea. Para text spotting, la receta original eleva el presupuesto de pixeles a `2048 * 28 * 28` y aplica un reescalado 2x si ambos lados de la imagen son inferiores a 1500 px.

## Capacidades

- Reconocimiento de texto (OCR) en documentos, con salida de texto plano.
- Reconocimiento de tablas con etiquetas OTSL.
- Reconocimiento de formulas matematicas en formato LaTeX.
- Reconocimiento de graficos, convirtiendolos a tabla.
- Text spotting: devuelve cada linea de texto seguida de ocho tokens `<|LOC_n|>` con las coordenadas `x, y` de las cuatro esquinas, normalizadas a 0-1000 (multiplicar por `width / 1000` y `height / 1000` para obtener pixeles).
- Reconocimiento de sellos.
- Capacidades multilingues (ingles, chino y otros idiomas).
- Procesamiento de documentos densos con contenido mixto ingles/chino.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos densos: el modelo procesa paginas con texto mixto en ingles y chino y devuelve el contenido en texto plano, adecuado para pipelines de archivo y busqueda documental.
- Extraccion de tablas a formato estructurado: mediante el prompt `Table Recognition:` genera tablas con etiquetas OTSL, utiles para convertir informes financieros o tecnicos en datos tabulares procesables.
- Conversion de formulas cientificas a LaTeX: con `Formula Recognition:` transforma formulas impresas en documentos academicos o tecnicos a LaTeX editable, con alta fidelidad en bf16.
- Analisis de graficos de barras: con `Chart Recognition:` convierte graficos en tablas de valores, aunque esta tarea es la mas sensible a la precision numerica.
- Localizacion de texto en imagenes (spotting): con `Spotting:` devuelve el texto junto con las coordenadas de sus cuatro esquinas, lo que permite construir visores interactivos o sistemas de resaltado sobre documentos escaneados.
- Verificacion de sellos en documentos oficiales: con `Seal Recognition:` detecta y transcribe sellos, util en validacion de contratos, certificados y tramites administrativos.
- Procesamiento local en Apple Silicon: al ejecutarse con mlx-vlm sobre hardware Apple, permite OCR en local sin enviar documentos sensibles a servicios externos.

## Benchmarks y rendimiento

La model card reporta una comparacion de fidelidad de las variantes MLX frente a la referencia en PyTorch float32 (revision `ca6cbfe`, transformers 5.25.0, decodificacion greedy) sobre 10 paginas que cubren las 6 tareas. Velocidades medidas en un Apple M4 Pro (64 GB) con mlx 0.32.5 y mlx-vlm 0.8.2.

| Variante | Bits/peso | Pesos | Coincidencia exacta vs referencia fp32 | Error de caracteres | Deriva de cajas (max, /1000) | Tokens/s (decodificacion) | RAM pico |
|---|---|---|---|---|---|---|---|
| -bf16 | 16 | 1,81 GB | 9/10 | 0,5 % | 0 | 241 | 2,8 GB |
| -8bit | 9,618 | 1,09 GB | 9/10 | 0,5 % | 0 | 385 | 2,2 GB |
| -6bit | 7,916 | 0,90 GB | 7/10 | 1,3 % | 1 | 423 | 2,0 GB |
| -5bit | 7,065 | 0,80 GB | 6/10 | 2,7 % | 1 | 482 | 2,0 GB |
| -4bit | 6,214 | 0,70 GB | 5/10 | 4,7 % | 2 | 500 | 1,9 GB |

Observaciones de la model card: MLX en float32 reproduce la referencia PyTorch fp32 token a token en las 10 paginas; las diferencias restantes provienen del redondeo de bf16 y de la cuantizacion. Todos los fallos de `-bf16` y `-8bit` se producen en la pagina de graficos sin eje y, donde los valores de las barras son estimaciones y el modelo altera las estimaciones a partir de 2019 (por ejemplo, beneficio de 2020 de 25 a 20). OCR simple, tablas y sellos coinciden exactamente con la referencia desde bf16 hasta 5-bit; en 4-bit el texto de la pagina densa sigue siendo identico, pero dos saltos de linea se convierten en saltos de parrafo.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 2,8 GB de RAM pico en bf16; 1,9-2,2 GB en las variantes cuantizadas (datos medidos en Apple M4 Pro).
- Hardware objetivo: Apple Silicon (la libreria es MLX); las mediciones se realizaron en un M4 Pro de 64 GB.
- No se dispone de datos de rendimiento en GPU NVIDIA (A100, H100, RTX 4090) para esta conversion MLX.
- Cabe en hardware de consumo Apple Silicon gracias a su reducido tamano (menos de 1 GB de pesos en 4-bit).
- Opciones de despliegue: mlx-vlm (CLI `mlx_vlm.generate` y API Python `load`/`generate`). Para el modelo original en PyTorch, la model card cita transformers 5.25.0.
- Throughput medido (Apple M4 Pro): 241 tok/s en bf16, 385 tok/s en 8-bit, 500 tok/s en 4-bit.
- Nota de compatibilidad: las versiones de mlx-vlm anteriores al fix del PR 2894 ignoran `max_pixels` para PaddleOCR-VL; hasta que el fix llegue a una release, instalar desde la rama `paddleocr-vl-1.8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/ecosistema | Notas |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8 (bf16 MLX) | ~0,9 B | no disponible | Apache-2.0 | MLX safetensors | Especializado en parsing documental; 6 tareas via prompt |
| PaddleOCR-VL-1.8-8bit (MLX) | ~0,9 B | no disponible | Apache-2.0 | MLX safetensors | Misma fidelidad que bf16 en las pruebas, menor peso y mayor velocidad |
| PaddleOCR-VL-1.8-4bit (MLX) | ~0,9 B | no disponible | Apache-2.0 | MLX safetensors | Menor huella (0,70 GB), pero 4,7 % de error de caracteres y 5/10 coincidencias exactas |

No se dispone en la informacion proporcionada de datos de otros modelos de OCR comparables (parametros, contexto, rendimiento) para establecer una comparativa externa.

## Limitaciones y advertencias

- La tarea de reconocimiento de graficos es sensible a la precision: en paginas sin eje y, los valores de las barras son estimaciones y pueden variar entre precisiones (se observaron cambios en valores a partir de 2019).
- En cuantizacion 4-bit se degrada la fidelidad: 5/10 coincidencias exactas, 4,7 % de error de caracteres y cambios de saltos de linea por saltos de parrafo en documentos densos.
- El modelo esta especializado en parsing documental; no se documentan capacidades de razonamiento general, codigo o matematicas fuera del reconocimiento de formulas.
- Idiomas documentados: ingles, chino y multilingue; no se detalla la cobertura por idioma ni la calidad en castellano.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni limitaciones de contexto.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia; el modelo original es de PaddlePaddle (Baidu).
- Para text spotting es necesario ajustar `max_pixels` y, en versiones antiguas de mlx-vlm, aplicar el fix del PR 2894 para obtener las cajas correctas.
- Esta conversion MLX esta pensada para Apple Silicon; no se garantiza su funcionamiento en otros entornos sin conversion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-bf16
- Modelo original: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Paper: https://arxiv.org/abs/2612.04209
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Fix de `max_pixels` (PR 2894): https://github.com/Neywa-Labs/mlx-vlm/pull/2894
- Rama con el fix: `git+https://github.com/cguldogan/mlx-vlm.git@paddleocr-vl-1.8`
- Assets de prueba sinteticos de transformers: https://huggingface.co/datasets/hf-internal-testing/transformers-synthetic-assets
- Variante 8-bit: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-8bit
- Variante 6-bit: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-6bit
- Variante 5-bit: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-5bit
- Variante 4-bit: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-4bit
