# cguldogan/PaddleOCR-VL-1.8-bf16

## Resumen

PaddleOCR-VL-1.8-bf16 es la conversión a formato MLX en precisión bf16 del modelo PaddleOCR-VL-1.8, un modelo visión-lenguaje de 0,9 mil millones de parámetros especializado en análisis de documentos, desarrollado originalmente por el equipo PaddlePaddle de Baidu. Esta versión concreta la publica el usuario cguldogan y su único valor añadido es el formato: pesos idénticos a los de mlx-community/PaddleOCR-VL-1.8-bf16, pero empaquetados para ejecutarse sobre Apple Silicon mediante la librería mlx-vlm.

El modelo resuelve un problema muy acotado: extraer estructura y contenido de imágenes de documentos. No es un asistente generalista, sino un OCR multimodal con tareas discretas, cada una activada por un prompt específico: texto plano, tablas en formato OTSL, fórmulas en LaTeX, gráficos convertidos a tabla, detección de texto con coordenadas (spotting) y reconocimiento de sellos. Su arquitectura combina una torre de visión con un modelo de lenguaje de la familia ERNIE 4.5, y mantiene compatibilidad a nivel de arquitectura con las versiones 1.5 y 1.6, de modo que las versiones actuales de mlx-vlm lo cargan sin cambios.

Es relevante ahora porque demuestra que tareas de document AI de calidad pueden ejecutarse en hardware de consumo: el modelo completo pesa 1,81 GB en bf16 y alcanza 241 tokens por segundo de decodificación en un Apple M4 Pro, con un pico de 2,8 GB de RAM. Para desarrolladores que procesan documentos en local, sin enviar datos a la nube, es una opción práctica y verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (torre de visión + LLM ERNIE 4.5); arquitectura idéntica a PaddleOCR-VL 1.5 y 1.6 |
| Parametros totales | 905.601.648 (≈0,9 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (esta variante); el autor publica además 8-bit, 6-bit, 5-bit y 4-bit |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx, custom_code) |

## Arquitectura y entrenamiento

El modelo sigue un diseño de visión-lenguaje con dos componentes: una torre de visión que procesa la imagen de la página y un modelo de lenguaje de la familia ERNIE 4.5 que genera la salida estructurada. La conversión a MLX cuantiza también la torre de visión en las variantes de baja precisión. El autor indica que la arquitectura es la misma que la de PaddleOCR-VL 1.5 y 1.6, por lo que las versiones actuales de mlx-vlm cargan el modelo sin modificaciones; solo cambian los pesos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card de esta conversión tampoco detalla innovaciones de decodificación. El dato técnico más relevante es la receta de preprocesado para la tarea de spotting: se eleva el presupuesto de píxeles a 2048 × 28 × 28 y, si ambos lados de la imagen miden menos de 1500 px, se reescala ×2 antes de la inferencia. El autor documenta además una discrepancia en mlx-vlm: las versiones anteriores a un parche concreto ignoran el parámetro `max_pixels` para este modelo y usan el presupuesto por defecto de 1280 × 28 × 28, lo que produce cajas ligeramente distintas.

## Capacidades

- Reconocimiento de texto (OCR) sobre imágenes de páginas, activado con el prompt `OCR:`.
- Reconocimiento de tablas con salida en etiquetas OTSL, mediante `Table Recognition:`.
- Reconocimiento de fórmulas matemáticas con salida en LaTeX, mediante `Formula Recognition:`.
- Conversión de gráficos a tabla, mediante `Chart Recognition:`.
- Detección de texto con coordenadas (spotting): cada línea de texto va seguida de ocho tokens `<|LOC_n|>` que codifican las coordenadas x, y de las cuatro esquinas, normalizadas a 0-1000. Se convierten a píxeles multiplicando por ancho/1000 y alto/1000.
- Reconocimiento de sellos, mediante `Seal Recognition:`.
- Procesamiento multilingüe, con soporte declarado de inglés, chino y otros idiomas.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso; el modelo está diseñado para tareas de extracción de un solo paso.

## Casos de uso

- Digitalización de archivos administrativos en local: el modelo procesa páginas escaneadas con el prompt `OCR:` y devuelve el texto en orden de lectura, sin salir del equipo. Es adecuado para organismos con requisitos de confidencialidad que no pueden enviar documentos a APIs externas.
- Extracción de tablas financieras: con `Table Recognition:` el modelo emite la tabla en formato OTSL, que puede parsearse a CSV o a una hoja de cálculo. Útil para informes anuales y balances con estructura repetitiva.
- Conversión de fórmulas académicas a LaTeX: con `Formula Recognition:` se pueden digitalizar artículos y apuntes con ecuaciones, integrándolo en un pipeline de publicación científica o de generación de material docente.
- Recuperación de datos de gráficos en informes: con `Chart Recognition:` el modelo convierte un gráfico de barras o líneas en una tabla de valores. Conviene validar la salida, porque el propio autor documenta que las estimaciones de barras sin eje y son sensibles a la precisión.
- Anotación de datos para entrenamiento de OCR: la tarea de spotting devuelve el texto junto con las coordenadas de cada línea, lo que permite generar pares imagen-etiqueta para datasets de detección de texto sin etiquetado manual.
- Verificación de documentos sellados: con `Seal Recognition:` se pueden localizar y leer sellos en contratos y certificados, útil en procesos de validación documental automatizada.
- Procesamiento por lotes en un Mac: con 241 tok/s de decodificación y 2,8 GB de pico de RAM en un M4 Pro, un solo equipo puede procesar volúmenes moderados de páginas en paralelo, sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica una comparación de fidelidad de las cinco variantes cuantizadas frente a la referencia original en PyTorch float32, sobre 10 páginas que cubren las seis tareas. Las velocidades son medianas medidas en un Apple M4 Pro de 64 GB con mlx 0.32.5 y mlx-vlm 0.8.2.

| Variante | Bits/peso | Pesos | Coincidencia exacta de tokens vs fp32 | Error de caracteres | Deriva de cajas (máx., /1000) | tok/s decodificación | RAM pico |
|---|---|---|---|---|---|---|---|
| bf16 | 16 | 1,81 GB | 9/10 | 0,5 % | 0 | 241 | 2,8 GB |
| 8-bit | 9,618 | 1,09 GB | 9/10 | 0,5 % | 0 | 385 | 2,2 GB |
| 6-bit | 7,916 | 0,90 GB | 7/10 | 1,3 % | 1 | 423 | 2,0 GB |
| 5-bit | 7,065 | 0,80 GB | 6/10 | 2,7 % | 1 | 482 | 2,0 GB |
| 4-bit | 6,214 | 0,70 GB | 5/10 | 4,7 % | 2 | 500 | 1,9 GB |

El autor señala que MLX en float32 reproduce token a token la referencia de PyTorch en las 10 páginas, por lo que las diferencias restantes provienen del redondeo de bf16 y de la cuantización. Todos los fallos de bf16 y 8-bit se concentran en la página de gráfico sin eje y, donde los valores de las barras son estimaciones y el modelo las altera a partir de 2019 (por ejemplo, beneficio de 2020 de 25 a 20). En OCR, tablas y sellos, la coincidencia es exacta desde bf16 hasta 5-bit; en 4-bit el texto de la página densa sigue siendo idéntico, pero dos saltos de línea se convierten en saltos de párrafo.

## Requisitos de hardware

- VRAM/RAM estimada: 2,8 GB de pico en bf16; 2,2 GB en 8-bit; 1,9-2,0 GB en las variantes de 4 a 6 bits.
- Hardware validado: Apple Silicon. Las pruebas del autor se hicieron en un Apple M4 Pro de 64 GB; el modelo está empaquetado para MLX, no para CUDA.
- GPU dedicadas: no hay datos de ejecución en A100, H100 ni RTX 4090 para esta conversión; al ser formato MLX, el despliegue esperado es en Mac.
- Cabe en cualquier Mac con Apple Silicon y al menos 4 GB de memoria unificada disponible; en la práctica, equipos con 8 GB o más lo ejecutan con holgura.
- Despliegue: mlx-vlm, con CLI (`mlx_vlm.generate`) o API de Python (`mlx_vlm.load` y `mlx_vlm.generate`). El autor recomienda instalar desde la rama con el parche de `max_pixels` si se va a usar spotting: `pip install -U "git+https://github.com/cguldogan/mlx-vlm.git@paddleocr-vl-1.8"`.
- Latencia y throughput: 241 tok/s en bf16 y hasta 500 tok/s en 4-bit, con decodificación greedy y temperatura 0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-bf16 (esta ficha) | ≈0,9 B | No disponible | MLX safetensors | Apache-2.0 | Hugging Face |
| PaddleOCR-VL-1.8 (original) | ≈0,9 B | No disponible | safetensors (PyTorch) | Apache-2.0 | Hugging Face |
| PaddleOCR-VL 1.5 / 1.6 | No disponible | No disponible | safetensors | Apache-2.0 | Hugging Face |
| mlx-community/PaddleOCR-VL-1.8-bf16 | ≈0,9 B | No disponible | MLX safetensors | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks frente a modelos de OCR de otros fabricantes en la información proporcionada. Las alternativas comparables más directas son las otras variantes del mismo modelo y las versiones anteriores de la familia, que comparten arquitectura y licencia.

## Limitaciones y advertencias

- Es una conversión de pesos, no un modelo nuevo: funcionalmente equivale a PaddleOCR-VL-1.8 y hereda sus sesgos, que no se detallan en la información disponible.
- Riesgo de alucinación en tareas de estimación: en gráficos sin eje y, el modelo inventa valores de barras y los modifica con cambios mínimos de precisión (documentado en la comparativa de variantes).
- El formato MLX limita el despliegue a Apple Silicon; no hay soporte documentado para CUDA, vLLM, TGI ni llama.cpp en esta conversión.
- La tarea de spotting requiere una versión de mlx-vlm con el parche de `max_pixels`; sin él, las cajas devueltas difieren ligeramente de las de referencia.
- La longitud de contexto no está documentada, lo que dificulta planificar el procesamiento de páginas muy densas o de documentos de varias páginas en una sola pasada.
- El soporte de idiomas declarado se limita a inglés, chino y multilingüe genérico; no hay evaluación publicada de calidad por idioma.
- Licencia Apache-2.0, que permite uso comercial sin restricciones adicionales, igual que el modelo original.
- En producción conviene validar la salida de tablas y fórmulas, y usar bf16 u 8-bit para spotting y fórmulas, según recomienda el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-bf16
- Modelo base original: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Pesos equivalentes de mlx-community: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-bf16
- Variante 8-bit: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-8bit
- Variante 6-bit: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-6bit
- Variante 5-bit: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-5bit
- Variante 4-bit: https://huggingface.co/cguldogan/PaddleOCR-VL-1.8-4bit
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Parche de `max_pixels` para spotting: https://github.com/Neywa-Labs/mlx-vlm/pull/2894
- Rama con el parche: https://github.com/cguldogan/mlx-vlm.git
- Paper de PaddleOCR-VL: https://arxiv.org/abs/2612.04209
- Imágenes de test sintéticas de transformers: https://huggingface.co/datasets/hf-internal-testing/transformers-synthetic-assets
