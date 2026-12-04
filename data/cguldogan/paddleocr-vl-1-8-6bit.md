# cguldogan/PaddleOCR-VL-1.8-6bit

## Resumen

PaddleOCR-VL-1.8-6bit es una cuantizacion de 6 bits en formato MLX del modelo PaddleOCR-VL-1.8, un modelo vision-language de 0,9 mil millones de parametros especializado en parsing de documentos. Lo desarrolla el equipo PaddlePaddle de Baidu, y esta version concreta la publica el usuario cguldogan con el objetivo de ejecutar el modelo en Apple silicon mediante la libreria mlx-vlm.

El modelo resuelve tareas de reconocimiento optico de caracteres y extraccion estructurada de documentos: texto plano, tablas, formulas LaTeX, graficos convertidos a tabla, deteccion de texto con coordenadas (spotting) y reconocimiento de sellos. Cada tarea se invoca con un prompt distinto ("OCR:", "Table Recognition:", "Formula Recognition:", "Chart Recognition:", "Spotting:" y "Seal Recognition:"), lo que simplifica su integracion en pipelines de digitalizacion.

La relevancia de esta variante es practica: reduce el peso de 1,81 GB (bf16) a 0,90 GB manteniendo, segun el autor, coincidencia exacta con la referencia fp32 en OCR plano, tablas y sellos, con una tasa de error de caracteres del 1,3% en el conjunto de 10 paginas de prueba y una deriva maxima de 1/1000 en las cajas de spotting. Ademas, el modelo base emplea la misma arquitectura que las versiones 1.5 y 1.6, por lo que las releases actuales de mlx-vlm lo cargan sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (PaddleOCR-VL, backbone ERNIE4.5) |
| Parametros totales | 905.601.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afina, group size 64 (variantes del autor: bf16, 8bit, 6bit, 5bit, 4bit) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx, custom_code |

## Arquitectura y entrenamiento

El modelo base PaddleOCR-VL-1.8 es un modelo vision-language de aproximadamente 0,9B de parametros construido sobre el backbone ERNIE4.5, con una torre de vision y un decoder de lenguaje que procesan imagenes de documento y generan texto estructurado. La arquitectura es identica a la de las versiones 1.5 y 1.6 del mismo modelo, de modo que solo cambian los pesos. El pipeline declarado es image-text-to-text y admite modo conversacional.

Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo. Los pesos se convirtieron con `mlx_vlm convert` a partir del `model.safetensors` original (sha256 `f81de9c1…21c66b61`), aplicando cuantizacion afina de 6 bits con group size 64, incluida la torre de vision. El tokenizer, la plantilla de chat y la configuracion del preprocesador se mantienen sin cambios respecto al modelo original. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento de texto plano en imagenes de documento (prompt "OCR:").
- Reconocimiento de tablas con etiquetas OTSL (prompt "Table Recognition:").
- Reconocimiento de formulas y conversion a LaTeX (prompt "Formula Recognition:").
- Conversion de graficos a tabla (prompt "Chart Recognition:").
- Text spotting: devuelve cada linea de texto seguida de ocho tokens de localizacion con las coordenadas `x, y` de las cuatro esquinas, normalizadas a 0-1000.
- Reconocimiento de sellos (prompt "Seal Recognition:").
- Capacidades multilingues con soporte declarado de ingles, chino y otros idiomas.
- Modo conversacional segun el pipeline image-text-to-text.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion masiva de documentos escaneados: el modelo procesa paginas con el prompt "OCR:" y devuelve el texto en orden de lectura, con un peso de 0,90 GB que permite ejecutarlo en un portatil Apple sin GPU dedicada.
- Extraccion de tablas de informes financieros: con "Table Recognition:" genera la tabla en formato OTSL, que se puede postprocesar a CSV o JSON para alimentar bases de datos; en las pruebas del autor las tablas coinciden exactamente con la referencia fp32 desde bf16 hasta 5 bits.
- Conversion de formulas cientificas a LaTeX: util para digitalizar articulos y apuntes tecnicos, ya que "Formula Recognition:" produce LaTeX directamente y en las pruebas la salida es identica a la referencia.
- Conversion de graficos de barras a datos tabulares: "Chart Recognition:" transforma un grafico en tabla; conviene validar los valores estimados porque el autor senala que esta tarea es sensible a la precision.
- Anonimizado y analisis de documentos con sellos: "Seal Recognition:" detecta y transcribe sellos, util en tramitacion administrativa y verificacion documental.
- Extraccion de lineas de texto con coordenadas para maquetacion: "Spotting:" devuelve las cajas de cada linea, lo que permite reconstruir el layout de la pagina, recortar regiones o alimentar un OCR de segunda pasada.
- Procesamiento local en macOS para entornos con requisitos de privacidad: al ejecutarse con mlx-vlm sobre Apple silicon, los documentos no salen del equipo, lo que encaja en flujos con datos sensibles.

## Benchmarks y rendimiento

El autor publica una comparacion de fidelidad frente a la referencia fp32 (checkpoint original rev `ca6cbfe` en transformers 5.25.0, PyTorch, greedy decoding) sobre 10 paginas que cubren las 6 tareas. Velocidades medidas como mediana en un Apple M4 Pro de 64 GB con mlx 0.32.5 y mlx-vlm 0.8.2.

| Variante | Bits/peso | Pesos | Coincidencia exacta vs fp32 | Error de caracteres | Deriva de cajas (max, /1000) | Tokens/s decodificacion | RAM pico |
|---|---|---|---|---|---|---|---|
| -bf16 | 16 | 1,81 GB | 9/10 | 0,5% | 0 | 241 | 2,8 GB |
| -8bit | 9,618 | 1,09 GB | 9/10 | 0,5% | 0 | 385 | 2,2 GB |
| -6bit | 7,916 | 0,90 GB | 7/10 | 1,3% | 1 | 423 | 2,0 GB |
| -5bit | 7,065 | 0,80 GB | 6/10 | 2,7% | 1 | 482 | 2,0 GB |
| -4bit | 6,214 | 0,70 GB | 5/10 | 4,7% | 2 | 500 | 1,9 GB |

Segun el autor, MLX en float32 reproduce la referencia PyTorch fp32 token a token en las 10 paginas, por lo que las diferencias restantes provienen del redondeo de bf16 y de la cuantizacion. Todos los fallos de -bf16 y -8bit se concentran en la pagina de grafico, donde el modelo estima valores de barras al no haber eje y. En OCR plano, tablas y sellos la coincidencia es exacta desde bf16 hasta 5 bits; a 4 bits el texto de la pagina densa sigue siendo identico pero dos saltos de linea pasan a ser saltos de parrafo.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 2,0 GB de pico para la variante de 6 bits segun la medicion del autor en un M4 Pro; 2,8 GB para bf16 y 1,9 GB para 4 bits.
- GPU recomendadas: Apple silicon con memoria unificada (el autor mide en un M4 Pro de 64 GB). No hay datos de rendimiento en GPU NVIDIA u otras plataformas.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple silicon con al menos 4 GB de memoria disponible; no se dispone de datos para GPUs de consumo NVIDIA porque el formato es MLX.
- Opciones de despliegue: mlx-vlm (CLI y API de Python). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que los pesos estan en formato MLX.
- Throughput: 423 tokens/s de decodificacion y 2,0 GB de RAM pico en la variante de 6 bits sobre M4 Pro, con temperature 0 y max-tokens 1024.
- Para text spotting con el presupuesto de pixeles completo se recomienda `max_pixels` de 1605632 (2048 * 28 * 28); las releases de mlx-vlm anteriores al fix PR 2894 ignoran este parametro y usan 1280 * 28 * 28, lo que produce cajas ligeramente distintas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| cguldogan/PaddleOCR-VL-1.8-6bit | 0,9B | no disponible | safetensors MLX, 6 bits | apache-2.0 | 0,90 GB, 423 tok/s en M4 Pro, error de caracteres 1,3% |
| cguldogan/PaddleOCR-VL-1.8-8bit | 0,9B | no disponible | safetensors MLX, 8 bits | apache-2.0 | 1,09 GB, 385 tok/s, error de caracteres 0,5% |
| cguldogan/PaddleOCR-VL-1.8-4bit | 0,9B | no disponible | safetensors MLX, 4 bits | apache-2.0 | 0,70 GB, 500 tok/s, error de caracteres 4,7% |
| PaddlePaddle/PaddleOCR-VL-1.8 | 0,9B | no disponible | safetensors (PyTorch) | apache-2.0 | Modelo base sin cuantizar, referencia fp32 |

No se dispone de datos de otros modelos OCR comparables (por ejemplo, variantes de Qwen-VL o Donut) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce un error de caracteres del 1,3% frente a la referencia fp32 y reduce la coincidencia exacta a 7 de 10 paginas en el conjunto de prueba del autor.
- La tarea de reconocimiento de graficos es sensible a la precision: el modelo estima valores de barras cuando no hay eje y, y esos valores cambian entre variantes cuantizadas (por ejemplo, un beneficio de 2020 pasa de 25 a 20).
- El text spotting requiere configurar `max_pixels` correctamente; con releases antiguas de mlx-vlm las cajas se calculan con un presupuesto de pixeles menor y difieren de la receta original.
- El modelo esta pensado para documentos; no se dispone de informacion sobre su comportamiento en otros dominios visuales.
- Idiomas: soporte declarado de ingles, chino y multilingue, sin detalle de la lista completa ni de la calidad por idioma.
- Riesgo de alucinacion en campos no visibles o degradados (por ejemplo, valores de graficos sin eje o sellos parcialmente ilegibles); conviene validar la salida en produccion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia apache-2.0, la misma que el modelo original, sin restricciones adicionales conocidas para uso comercial; consultar el fichero LICENSE del repositorio.
- Dependencia de la libreria mlx-vlm y del ecosistema Apple silicon; no hay pesos GGUF ni soporte documentado para otras plataformas de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-6bit
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Variante equivalente en mlx-community: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-6bit
- Variante bf16: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-bf16
- Variante 8bit: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-8bit
- Variante 5bit: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-5bit
- Variante 4bit: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-4bit
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Fix de max_pixels para PaddleOCR-VL: https://github.com/Neywa-Labs/mlx-vlm/pull/2894
- Rama con el fix: https://github.com/cguldogan/mlx-vlm/tree/paddleocr-vl-1.8
- Paper de PaddleOCR-VL: https://arxiv.org/abs/2612.04209
- Assets sinteticos de prueba de transformers: https://huggingface.co/datasets/hf-internal-testing/transformers-synthetic-assets
