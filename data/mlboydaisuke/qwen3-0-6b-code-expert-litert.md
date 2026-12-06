# mlboydaisuke/Qwen3-0.6B-Code-Expert-LiteRT

## Resumen

Qwen3-0.6B-Code-Expert-LiteRT es una conversión al formato `.litertlm` del modelo suayptalha/Qwen3-0.6B-Code-Expert, un ajuste fino completo de Qwen/Qwen3-0.6B entrenado sobre el conjunto nvidia/OpenCodeReasoning. El autor de la conversión es mlboydaisuke, y el objetivo es empaquetar un modelo especializado en código de menos de mil millones de parámetros para que pueda ejecutarse en dispositivos móviles y de borde mediante Google LiteRT-LM.

El modelo resultante es un artefacto único de 613.406.208 bytes con pesos cuantizados a int8, pensado para inferencia local en iPhone, Android y escritorio sin necesidad de GPU dedicada. Es el modelo de referencia de la receta pública que documenta cómo llevar un ajuste fino de Hugging Face a una aplicación iOS mediante swift-litert-lm.

Su relevancia radica en que demuestra un flujo reproducible de conversión y despliegue en el borde para modelos de código pequeños, con métricas medidas de velocidad de decodificación y prellenado en hardware Apple Silicon. La ventana de contexto del KV cache está limitada a 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), exportado con litert-torch |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (KV cache) |
| Tipos de cuantizacion | int8 en pesos (valor por defecto del conversor) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); fichero `model.litertlm` de 613.406.208 bytes |
| sha256 | `7a4ec53564ef677f64dcb2de88017fccd1c00aa610495b24c089493278720fe6` |
| Revision del modelo fuente | `02c021d` (2025-05-11) |
| Plantilla de chat | Plantilla Qwen3 del ajuste fino, embebida; canal de pensamiento con etiquetas think |
| Tokens de parada | `<\|im_end\|>` (151645) y `<\|endoftext\|>` (151643) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso de aproximadamente 600 millones de parámetros. Sobre esa base, el autor original (suayptalha) realizó un ajuste fino completo utilizando el dataset nvidia/OpenCodeReasoning, orientado a razonamiento sobre código. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO.

La conversión a LiteRT-LM se realizó con litert-torch 0.9.3, ai-edge-quantizer 0.8.0, transformers 5.14.1 y litert-lm-builder 0.15.0, en un proceso de 217 segundos en un Mac Studio M4 Max. El conversor ejecuta una comprobación final con 8 preguntas fijas a través del runtime; este paquete respondió correctamente 7 de 8 sin salidas degeneradas, con una decodificación mediana de 138 tok/s en la GPU del Mac durante dicha comprobación. La plantilla de chat del ajuste fino se embebe de forma literal, incluyendo el canal de pensamiento con etiquetas think.

## Capacidades

- Generación de texto y razonamiento sobre código, heredado del ajuste fino sobre OpenCodeReasoning.
- Resolución de problemas aritméticos simples y preguntas de conocimiento general (por ejemplo, sumas y completaciones breves).
- Modo de pensamiento (thinking) configurable mediante el canal de razonamiento de la plantilla Qwen3.
- Generación de código y explicación de fragmentos, orientada a tareas de programación.
- Inferencia en dispositivo sin conexión a red, en iOS, Android y escritorio.
- Ejecución en CPU y GPU (Metal en Apple Silicon) a través del mismo runtime.
- Soporte de streaming token a token mediante la API `LiteRTChat`.
- No dispone de torre de visión ni de audio: la modalidad es únicamente texto.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Asistente de código embebido en una app iOS: el modelo puede cargarse en memoria (1.411 MB de huella en GPU) y responder consultas de programación sin salir del dispositivo, lo que elimina la latencia de red y los costes de API.
- Autocompletado y explicación de fragmentos en editores móviles: con 142,7 tok/s de decodificación en GPU Apple M4 Max, la respuesta llega en pocos segundos para fragmentos cortos.
- Tutor de programación sin conexión: útil en entornos educativos o con conectividad limitada, donde el modelo explica conceptos o resuelve ejercicios básicos en inglés.
- Pruebas de concepto de despliegue en el borde: sirve como referencia reproducible para validar una cadena de conversión de Hugging Face a `.litertlm` antes de invertir en modelos mayores.
- Prototipado de asistentes conversacionales de un solo turno: dado el límite conocido de un mensaje por conversación en LiteRT-LM, encaja en interacciones de pregunta-respuesta aisladas.
- Evaluación de cuantización int8 en hardware móvil: permite medir el equilibrio entre calidad y velocidad en CPU (33,3 tok/s) frente a GPU (142,7 tok/s) con el mismo artefacto.
- Demostraciones en ferias o dispositivos sin infraestructura: el fichero de 613 MB se distribuye y ejecuta localmente sin servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se documentan mediciones de inferencia realizadas el 2026-09-05 en un Mac Studio con Apple M4 Max, 128 GB y macOS 27.0, con el prompt "What is 17 + 25? Answer briefly." y respuesta `17 + 25 = 42` en todas las filas:

| Ruta | Backend | Decodificacion | Prellenado | Primer turno tras carga | Nota |
|---|---|---:|---:|---:|---|
| swift-litert-lm `LiteRTChat` (LiteRT-LM v0.15.0) | GPU | 142,7 tok/s | 469,2 tok/s | 2,2 s | huella 1.411 MB; `prewarm: false` |
| swift-litert-lm `LiteRTChat` (LiteRT-LM v0.15.0) | CPU | 33,3 tok/s | 95,2 tok/s | 11,4 s | huella 1.107 MB |
| litert-lm CLI 0.17.0, `--thinking false`, greedy | por defecto | no disponible | no disponible | 1,1 s de tiempo total | |
| litert-lm CLI 0.16.0, `--thinking false`, greedy | por defecto | no disponible | no disponible | 1,0 s de tiempo total | |

En la comprobación del conversor, la decodificación mediana fue de 138 tok/s en la GPU del Mac.

## Requisitos de hardware

- Huella en memoria: 1.411 MB en GPU y 1.107 MB en CPU según las mediciones del autor.
- Cabe en cualquier iPhone o iPad moderno con suficiente memoria libre, así como en Android y escritorio, al tratarse de un modelo de 0,6 mil millones de parámetros en int8.
- GPU recomendadas: no requiere GPU dedicada; se ejecuta en la GPU integrada de Apple Silicon mediante Metal.
- En escritorio, funciona en macOS, Linux y Windows a través de la CLI de LiteRT-LM.
- Opciones de despliegue: CLI `litert-lm`, `swift-litert-lm` para iOS, Google AI Edge Gallery para Android (formato importable, no probado en Android por el autor).
- Latencia: primer turno tras carga de 2,2 s en GPU y 11,4 s en CPU; tiempo total de 1,0-1,1 s con la CLI en modo greedy sin pensamiento.
- Throughput: 142,7 tok/s de decodificación y 469,2 tok/s de prellenado en GPU; 33,3 tok/s y 95,2 tok/s respectivamente en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Code-Expert-LiteRT | 0,6 B | 4096 tokens | `.litertlm` int8 | Apache-2.0 | Hugging Face, 79 descargas |
| suayptalha/Qwen3-0.6B-Code-Expert | 0,6 B | no disponible en la informacion | safetensors (modelo base) | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3-0.6B | 0,6 B | no disponible en la informacion | safetensors y otras | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Una sola interacción por conversación en LiteRT-LM: un segundo mensaje en la misma conversación falla con `INTERNAL: The new rendered template string does not start with the previous rendered template string`. El autor lo atribuye a la plantilla de chat, no a los pesos, y lo reprodujo en 6 de 6 conversaciones con litert-lm 0.18.0 en CPU.
- El modo de pensamiento con muestreo greedy (`--temperature 0 --top-k 1`) provoca bucles: el modelo repitió "17 + 25." durante 128 segundos sin responder. La model card de Qwen3 desaconseja el decodificado greedy en modo pensamiento; debe usarse el muestreador por defecto o desactivar el pensamiento.
- Descargas incompletas: la CLI puede conservar un fichero parcial en la caché y reutilizarlo sin verificar el tamaño, lo que produce un bus error o el mensaje `too large for file size`. Debe borrarse el fichero y repetir la descarga.
- Idioma limitado al inglés, lo que restringe su uso en aplicaciones en castellano.
- Contexto efectivo de 4096 tokens, insuficiente para bases de código extensas o conversaciones largas.
- Riesgo de alucinación inherente a un modelo de 0,6 mil millones de parámetros; no es adecuado para tareas de alta precisión sin verificación.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo base y el ajuste fino intermedios deben verificarse por separado.
- No probado en Android por el autor; el soporte en esa plataforma es teórico.
- Sin torre de visión ni audio: solo texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3-0.6B-Code-Expert-LiteRT
- Modelo base del ajuste fino: https://huggingface.co/suayptalha/Qwen3-0.6B-Code-Expert
- Modelo original Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Receta de conversión y despliegue en iPhone: https://github.com/john-rocky/swift-litert-lm/blob/main/docs/recipe-hf-finetune-to-iphone.md
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Dataset de entrenamiento: nvidia/OpenCodeReasoning
