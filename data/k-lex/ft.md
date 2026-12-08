# k-lex/ft

## Resumen

`k-lex/ft` es un repositorio de distribución de artefactos para Pocketline, una aplicación móvil que ejecuta modelos de lenguaje en el propio dispositivo. No contiene pesos de entrenamiento ni checkpoints en sentido estricto: aloja dos ficheros binarios que la app descarga, verifica por tamaño y SHA-256, y carga en el teléfono. El modelo subyacente es Qwen3-0.6B de Alibaba, un transformer denso de 0,6 mil millones de parámetros, adaptado mediante LoRA de rango 32 sobre las proyecciones de atención (q, k, v, o) y cuantizado a int8 para el motor LiteRT-LM de Google.

El caso de uso declarado es concreto: el adaptador `push-2026-12-08.lora.tflite` está entrenado para el parseo de notificaciones bancarias, es decir, convertir texto libre de avisos push en campos estructurados. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto personal o interno en fase temprana, sin validación comunitaria.

La relevancia técnica está en el formato: LiteRT-LM (antes TensorFlow Lite) con pesos int8 y adaptadores LoRA separados permite actualizar el comportamiento del modelo sin redistribuir los 636 MB del modelo base, algo útil en despliegues móviles con ancho de banda limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), adaptado con LoRA sobre atencion |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 (pesos del modelo base); LoRA en formato TFLite |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) y `.lora.tflite` (adaptador) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B, un transformer decoder-only denso de la familia Qwen3. Sobre él se aplica un adaptador LoRA de rango 32 limitado a las matrices de atención (query, key, value y output), lo que reduce el número de parámetros entrenables y mantiene el adaptador en 36,7 MB frente a los 636,3 MB del modelo cuantizado. La cuantización a int8 se realiza para el runtime LiteRT-LM v0.20.1, orientado a inferencia en dispositivos móviles.

No se dispone de información sobre el dataset de entrenamiento del adaptador, el número de tokens utilizados, la composición de los datos ni si hubo RLHF o DPO. La model card indica explícitamente que el repositorio no contiene datos de entrenamiento ni checkpoints, solo los artefactos de despliegue.

## Capacidades

- Generación de texto y razonamiento básico heredados de Qwen3-0.6B.
- Parseo de notificaciones bancarias: el adaptador LoRA está especializado en extraer campos estructurados de avisos push.
- Ejecución en dispositivo (on-device) mediante LiteRT-LM, sin necesidad de conexión a un servidor.
- Carga de adaptadores LoRA separados, lo que permite intercambiar comportamientos sin descargar de nuevo el modelo base.
- Verificación de integridad por tamaño y SHA-256 antes de la carga.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Parseo de notificaciones bancarias en el móvil: el adaptador `push-2026-12-08.lora.tflite` convierte el texto de un aviso push (importe, comercio, fecha) en campos estructurados sin enviar datos a un servidor, lo que reduce la exposición de información financiera.
- Clasificación local de alertas: el modelo puede etiquetar notificaciones entrantes por categoría (transacción, seguridad, promoción) directamente en el dispositivo, con latencia de milisegundos y sin coste de API.
- Extracción de entidades en texto corto: dado el tamaño de 0,6B, es adecuado para tareas de extracción de campos en cadenas de menos de un párrafo, como confirmaciones de pago o recibos.
- Actualización incremental de comportamiento: al separar el modelo base del adaptador LoRA, un equipo puede reentrenar solo el adaptador (36,7 MB) para nuevas categorías de notificación y desplegarlo por OTA sin redistribuir los 636 MB del modelo.
- Prototipado de asistentes móviles offline: sirve como base para experimentar con LiteRT-LM en Android o iOS antes de escalar a modelos mayores.
- Verificación de integridad en pipelines de distribución: el patrón de fijar commit, tamaño y SHA-256 es reutilizable en cualquier app que distribuya modelos desde Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en sentido estricto (ejecución en dispositivo); el fichero del modelo ocupa 636,3 MB y el adaptador 36,7 MB.
- GPU recomendadas: no disponible; el runtime objetivo es LiteRT-LM en móvil (CPU, GPU o NPU del dispositivo según el backend).
- ¿Cabe en GPU de consumo? El tamaño de 0,6B en int8 es compatible con cualquier GPU de consumo moderna, pero el formato `.litertlm` está pensado para LiteRT-LM, no para llama.cpp o vLLM.
- Opciones de despliegue: LiteRT-LM v0.20.1 (motor declarado). Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| k-lex/ft | 0,6B | no disponible | Apache-2.0 | LiteRT-LM + LoRA TFLite | Adaptador especializado en notificaciones bancarias |
| Qwen/Qwen3-0.6B | 0,6B | no disponible | Apache-2.0 | safetensors, GGUF | Modelo base sin adaptador; ecosistema amplio |
| Gemma 3 270M | 0,27B | no disponible | Gemma Terms | safetensors, GGUF | Alternativa pequeña para on-device, licencia más restrictiva |
| Llama 3.2 1B | 1,2B | 128k | Llama 3.2 Community | safetensors, GGUF | Mayor tamaño y contexto, licencia con restricciones |

## Limitaciones y advertencias

- El repositorio no contiene el modelo en formato estándar (safetensors o GGUF); solo artefactos `.litertlm` y `.lora.tflite`, por lo que no es cargable directamente en vLLM, llama.cpp u Ollama.
- 0 descargas y 0 likes: sin validación comunitaria ni evidencia de calidad fuera del caso de uso declarado.
- El adaptador está entrenado exclusivamente para parseo de notificaciones bancarias; su rendimiento en otras tareas no está documentado.
- Un modelo de 0,6B tiene capacidad limitada de razonamiento y alta propensión a alucinaciones en tareas abiertas; no es adecuado para generación de código complejo ni matemáticas.
- No se documentan sesgos, composición del dataset de entrenamiento ni evaluación de seguridad.
- Idiomas soportados no disponibles; el adaptador parece orientado a un dominio concreto, posiblemente en un solo idioma.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero conviene verificar los términos del runtime LiteRT-LM y de la app Pocketline por separado.
- La fecha de creación (2026-12-08) y el nombre del adaptador (`push-2026-12-08`) sugieren un proyecto en desarrollo activo; los artefactos pueden cambiar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/k-lex/ft
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Motor LiteRT-LM: no disponible en la información proporcionada
