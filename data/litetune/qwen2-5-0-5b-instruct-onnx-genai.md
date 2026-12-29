# litetune/qwen2.5-0.5b-instruct-onnx-genai

## Resumen

`litetune/qwen2.5-0.5b-instruct-onnx-genai` es una conversión a ONNX Runtime GenAI del modelo instructivo Qwen2.5-0.5B-Instruct de Alibaba Qwen, publicada por el proyecto litetune el 26 de diciembre de 2026. El repositorio distribuye cuatro variantes cuantizadas (int4 e int8, para CPU y para WebGPU) listas para ejecutarse en dispositivo, con pesos en formato ONNX y sin dependencia de PyTorch en tiempo de inferencia.

El modelo resuelve un problema concreto: llevar el comportamiento del Qwen2.5-0.5B-Instruct original, un transformer decoder-only de 0,5 mil millones de parámetros con 32.768 tokens de contexto, a entornos donde no hay GPU dedicada ni pila de Python completa, como aplicaciones de escritorio, móviles o navegador. Para ello se cuantiza el checkpoint original (revisión `7ae55760`) y se valida que la conversión no degrade de forma clara las respuestas.

Es relevante ahora porque la inferencia en dispositivo con modelos pequeños de instrucciones se está convirtiendo en la alternativa por defecto para funciones de texto en aplicaciones offline: privacidad sin salida de datos, latencia sin red y despliegue con un único runtime (ONNX Runtime GenAI 0.20.0). El tamaño de las variantes (entre 372 MB y 729 MB) lo hace viable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5; no se detalla más en la información disponible) |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | int4 y int8 (variantes `cpu-int4`, `cpu-int8`, `webgpu-int4`, `webgpu-int8`) |
| Idiomas soportados | No disponible en la ficha; la model card indica que la serie Qwen2.5 soporta más de 29 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (carpetas con `model.onnx` y `model.onnx.data`), para `onnxruntime-genai` 0.20.0 |

Tamaños de cada variante:

| Carpeta | Ejecuta en | Tamaño |
|---|---|---|
| `cpu-int4/` | CPU | 407 MB |
| `cpu-int8/` | CPU | 729 MB |
| `webgpu-int4/` | GPU vía WebGPU | 372 MB |
| `webgpu-int8/` | GPU vía WebGPU | 685 MB |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-0.5B-Instruct: un transformer decoder-only de 0,5B parámetros con ventana de contexto de 32.768 tokens y soporte multilingüe (más de 29 idiomas según la model card de la serie). Esta ficha no aporta detalles adicionales sobre número de capas, dimensión oculta, datos de entrenamiento, número de tokens o si hubo RLHF/DPO en el modelo original; esa información correspondería a la model card de Qwen y no está incluida en la información proporcionada.

La aportación de este repositorio no es el entrenamiento, sino la conversión y cuantización. litetune 0.13.1 (`litetune convert onnx`) convierte el checkpoint de `Qwen/Qwen2.5-0.5B-Instruct` (revisión `7ae55760`) a grafos ONNX con recetas int4 e int8 y los mide con `litetune verify` sobre ONNX Runtime GenAI 0.20.0. Antes de medir, la verificación comprueba que cada fichero responde (sin respuestas vacías, repetidas ni con tokens especiales) y que el runtime y el modelo original renderizan los mismos tokens de prompt. El procedimiento de medición y los intervalos de confianza (test de McNemar sobre respuestas emparejadas) están documentados en el repositorio de litetune.

## Capacidades

- Generación de texto conversacional en modo instructivo, con plantilla de chat (`apply_chat_template`) en el tokenizador.
- Razonamiento y respuesta a instrucciones dentro de la ventana de 32.768 tokens.
- Capacidad multilingüe heredada del modelo base (la serie declara más de 29 idiomas; no se detalla la lista en esta ficha).
- Ejecución en dispositivo con el runtime ONNX Runtime GenAI: generación en streaming token a token, sin PyTorch.
- Soporte de dos backends de ejecución: CPU (nativo) y GPU vía WebGPU mediante `onnxruntime-ep-webgpu` 0.6.0.
- Integración con Flutter a través de `flutter_edge_ai_onnx`, que lee las carpetas `cpu-*`, y guía de uso en aplicaciones Android, iOS, web y Flutter.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Clasificación de texto en el dispositivo: el propio autor valida los ficheros sobre 1.000 frases de `dair-ai/emotion` con una instrucción de responder con una de seis palabras de emoción; es un escenario real de uso para etiquetado o moderación local sin enviar datos a la nube.
- Asistentes offline en aplicaciones de escritorio: el modelo se empaqueta con `cpu-int4` (407 MB) y genera respuestas con el runtime ONNX en equipos sin GPU dedicada, manteniendo la conversación dentro de los 32.768 tokens de contexto.
- Funciones de texto en el navegador: la variante `webgpu-int4` (372 MB) se ejecuta sobre la GPU mediante WebGPU, lo que permite ofrecer resumen o reescritura de texto en una web sin servidor de inferencia.
- Aplicaciones móviles multiplataforma: el paquete `flutter_edge_ai_onnx` consume las carpetas `cpu-*`, de modo que una app Flutter para Android o iOS puede incorporar generación de texto y plantillas de chat sin servicio backend.
- Autocompletado y ayuda a la redacción en herramientas de nota o formularios: la ventana de 32.768 tokens permite pasar un documento corto como contexto y pedir transformaciones concretas (resumir, listar, reformular) con latencia local.
- Prototipado y validación de pipelines: los scripts de `onnxruntime-genai` permiten cargar el modelo y generar en streaming, útil para comparar cuantizaciones int4 frente a int8 o CPU frente a WebGPU antes de fijar una variante en producción.
- Inferencia en el borde con hardware limitado: con 372 MB en `webgpu-int4` y 407 MB en `cpu-int4`, el modelo cabe en dispositivos con poca memoria y sin acceso a red, escenario típico de privacidad por diseño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica una prueba de fidelidad de conversión sobre 1.000 frases de `dair-ai/emotion` (clasificación en seis emociones, con respuesta exacta):

| Modelo | Precisión | Cambio frente al original |
|---|---|---|
| Original (Transformers, float32) | 41,7 % | — |
| `cpu-int4/` | 44,5 % | +2,8 puntos, claramente superior |
| `cpu-int8/` | 43,6 % | +1,9 puntos, claramente superior |
| `webgpu-int4/` | 43,8 % | sin diferencia clara (+2,1 puntos) |
| `webgpu-int8/` | 43,8 % | +2,1 puntos, claramente superior |

Detalle estadístico por carpeta (diferencia "original − fichero" con intervalo de confianza del 95 %):

| Carpeta | Receta | Bytes | sha256 de `model.onnx.data` | Original − fichero, IC 95 % | Claro | Filas |
|---|---|---|---|---|---|---|
| `cpu-int4/` | int4 | 406.955.045 | `28eb4a00` | −0,0280 ±0,0266 | sí | 1000 |
| `cpu-int8/` | int8 | 729.150.626 | `2cddc833` | −0,0190 ±0,0134 | sí | 1000 |
| `webgpu-int4/` | int4 | 371.745.255 | `bf475c11` | −0,0210 ±0,0259 | no | 1000 |
| `webgpu-int8/` | int8 | 685.432.449 | `3434275a` | −0,0210 ±0,0116 | sí | 1000 |

La prueba mide si la conversión altera las respuestas del modelo, no la calidad absoluta del Qwen2.5-0.5B-Instruct.

## Requisitos de hardware

- VRAM/almacenamiento: no disponible como cifra de VRAM publicada; el tamaño en disco de cada variante es de 407 MB (`cpu-int4`), 729 MB (`cpu-int8`), 372 MB (`webgpu-int4`) y 685 MB (`webgpu-int8`), más el overhead del runtime.
- Cabe en GPU de consumo: la variante `webgpu-int4` (372 MB) está pensada para GPUs vía WebGPU; en la información disponible no se listan modelos concretos de GPU (RTX, A100, H100) probados.
- CPU: probado en un Apple M5 Pro Mac con ONNX Runtime GenAI 0.20.0.
- GPU: probado en la GPU del mismo Apple M5 Pro Mac con `onnxruntime-ep-webgpu` 0.6.0.
- Opciones de despliegue: ONNX Runtime GenAI 0.20.0 (Python), `onnxruntime-ep-webgpu` 0.6.0 para WebGPU, Flutter con `flutter_edge_ai_onnx` y aplicaciones Android, iOS, web o Flutter siguiendo la guía del repositorio de litetune. No se menciona vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (`litetune/qwen2.5-0.5b-instruct-onnx-genai`) | 0,5B | 32.768 tokens | ONNX (int4/int8), ONNX Runtime GenAI | Apache 2.0 | Hugging Face, 104 descargas, 0 likes, 2,2 GB de repo |
| `Qwen/Qwen2.5-0.5B-Instruct` (original) | 0,5B | 32.768 tokens | Safetensors | Apache 2.0 | Hugging Face; es la referencia sobre la que se valida la conversión (41,7 % en la prueba de emociones) |
| Alternativas comparables de formato ONNX u otros modelos de 0,5B | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos de rendimiento ni de ficha de otros modelos convertidos a ONNX Runtime GenAI en la información disponible, por lo que la comparativa cuantitativa se limita al modelo original frente a sus cuatro variantes cuantizadas.

## Limitaciones y advertencias

- Es un modelo de 0,5B parámetros: su precisión en tareas de razonamiento o conocimiento será inferior a la de modelos de mayor tamaño; no hay benchmarks estándar publicados para esta ficha.
- Riesgo de alucinación inherente a un modelo instructivo pequeño, agravado en dominios especializados.
- La prueba de calidad publicada mide únicamente fidelidad de la conversión en una tarea de clasificación de emociones (respuesta exacta), no la calidad general del modelo.
- La cuantización int4 puede introducir degradaciones no detectadas por esa prueba; el propio autor marca `webgpu-int4` como "sin diferencia clara" en la medición, lo que indica que las diferencias están dentro de la incertidumbre del test.
- La ficha no lista los idiomas efectivamente soportados ni datos de sesgo; la afirmación de más de 29 idiomas procede de la descripción de la serie Qwen2.5.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base y del runtime ONNX Runtime GenAI usados.
- La compatibilidad declarada se limita a ONNX Runtime GenAI 0.20.0 (CPU, Apple M5 Pro Mac) y `onnxruntime-ep-webgpu` 0.6.0; no se documentan pruebas en otras GPUs, sistemas operativos ni versiones de runtime.
- En producción hay que descargar la carpeta completa (no ficheros sueltos) y fijar la revisión del modelo; el procedimiento de verificación del autor está publicado y es recomendable repetirlo con datos propios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litetune/qwen2.5-0.5b-instruct-onnx-genai
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Página del modelo en litetune: https://litetune.dev/models/qwen2-5-0-5b-instruct
- Mediciones de litetune: https://litetune.dev/measurements
- Repositorio de litetune en GitHub: https://github.com/DenisovAV/litetune
- Documentación de verificación: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Guía de uso en aplicaciones: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Paquete Flutter `flutter_edge_ai_onnx`: https://pub.dev/packages/flutter_edge_ai_onnx
- Dataset de la prueba de calidad: `dair-ai/emotion` (referenciado en la model card)
