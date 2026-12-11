# MagmaStudios/VERO-Mini-V3-ONNX

## Resumen

VERO-Mini-V3-ONNX es la compilación en formato ONNX del modelo MagmaStudios/VERO-Mini-V3, publicada por el mismo autor para ejecutarse íntegramente dentro del navegador mediante Transformers.js v3, sobre WebGPU o, en su defecto, sobre WASM en CPU. No requiere servidor, token ni cuota de GPU: el modelo se descarga una vez y queda en la caché del navegador. Resuelve el problema de desplegar un modelo conversacional sin infraestructura de inferencia dedicada, a cambio de un tamaño reducido.

El modelo base es un decoder de arquitectura Qwen2 con 1,54 mil millones de parámetros y ventana de contexto de 32 768 tokens (heredada del checkpoint original Qwen2, aunque la model card de este repositorio no la declara explícitamente). Esta versión ONNX aplica cuantización de 4 bits por peso con `MatMulNBits`, tamaño de bloque 32, escalas fp16 y punto cero simétrico, manteniendo la tabla de embeddings en FP16 y la caché KV en el dtype del modelo.

Es relevante ahora porque demuestra un patrón de distribución de modelos para el navegador: pesos como datos externos troceados, grafo ONNX inferior a 1 MB y dos variantes de cuantización que cubren tanto equipos con GPU como equipos sin ella. El repositorio es aditivo: no modifica el checkpoint PyTorch original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 (RMSNorm, RoPE, grouped-query attention con KV cache, SwiGLU, `lm_head` atado) |
| Parametros totales | 1,54 mil millones (1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no declarada en la model card de este repositorio; el checkpoint base Qwen2 emplea 32 768 tokens |
| Tipos de cuantizacion | 4 bits por peso (`MatMulNBits`, bloque 32, escalas fp16, punto cero simétrico); variantes `q4f16` (cómputo fp16, WebGPU) y `q4` (cómputo fp32, WASM/CPU); embeddings en FP16 |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con datos externos (`model_q4f16.onnx` + 3 fragmentos `_data`; `model_q4.onnx` + 4 fragmentos `_data`) |

## Arquitectura y entrenamiento

La arquitectura es la del checkpoint Qwen2 original, sin cambios estructurales: decoder transformer con RMSNorm, embeddings posicionales rotatorios (RoPE), atención con query agrupada (GQA) y caché KV, activación SwiGLU y cabeza de lenguaje atada a la tabla de embeddings. La conversión reconstruyó el grafo nodo a nodo sobre los tensores originales y se validó numéricamente contra una implementación de referencia en float32, con error relativo máximo de 1,4e-3 para activaciones fp16 y 1e-6 para fp32. La generación se comprobó de extremo a extremo en CPU con `onnxruntime` y en navegador real con Transformers.js.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) no se documentan en la información disponible de este repositorio. La model card indica que se trata de un modelo pequeño ajustado a instrucciones (instruction-tuned). La innovación técnica destacable no está en el entrenamiento sino en el empaquetado: pesos como datos externos troceados para que el grafo `.onnx` quede por debajo de 1 MB y cada fragmento se cachee por separado en el navegador, con `config.json` declarando `transformers.js_config.use_external_data_format` y el dtype de la caché KV.

## Capacidades

- Generación de texto conversacional multi-turno en español e inglés, con plantilla de chat idéntica a la del modelo original (`apply_chat_template` produce el mismo prompt).
- Ajuste a instrucciones: responde a peticiones directas en formato de roles usuario/asistente.
- Inferencia en navegador sobre WebGPU (variante `q4f16`, cómputo fp16) o WASM en CPU (variante `q4`, cómputo fp32).
- Ejecución sin servidor, sin token y sin cuota de GPU; el modelo queda cacheado en el navegador tras la primera descarga.
- Compatibilidad con `onnxruntime-web` y `onnxruntime` en crudo: el grafo acepta `input_ids`, `attention_mask`, `position_ids` y `past_key_values.{i}.key/.value`, y devuelve `logits` y `present.{i}.key/.value`.
- No dispone de visión ni generación de imágenes: esas capacidades viven en el Space VERO 3.0 MODELS del autor, que requiere token de Hugging Face.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Asistente conversacional embebido en una web estática: se carga la variante `q4f16` con WebGPU y el modelo atiende diálogos multi-turno sin backend, con la caché KV gestionada por Transformers.js. Adecuado para demos, documentación interactiva y widgets de soporte sin coste de servidor.
- Aplicaciones de escritorio o extensiones de navegador con privacidad por diseño: al ejecutarse en el cliente, el texto del usuario no sale del dispositivo, lo que encaja en entornos con requisitos de confidencialidad.
- Prototipado rápido de interfaces de chat: permite validar flujos de conversación y plantillas de prompt antes de invertir en infraestructura de inferencia en servidor.
- Evaluación de modelos en el navegador para investigación: sirve como referencia para medir latencia y calidad de un Qwen2 de 1,5B cuantizado a 4 bits frente a alternativas, con la ventaja de que la comparación se hace en el mismo hardware del usuario final.
- Formación y docencia: permite mostrar el funcionamiento de un transformer generativo sin instalar dependencias ni disponer de GPU, usando la ruta WASM en equipos modestos.
- Fallback offline en aplicaciones web progresivas: una vez cacheado, el modelo puede responder consultas básicas sin conexión, útil en escenarios de conectividad intermitente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de validación numérica de la conversión (error relativo máximo 1,4e-3 en fp16 y 1e-6 en fp32) y los recuentos de descarga de cada variante (1337 para `q4f16` y 1432 para `q4`), que no constituyen una evaluación de calidad.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 2,8 GB; la variante `q4f16` requiere aproximadamente 1,3 GB de descarga y la `q4` unos 1,4 GB. En ejecución, la memoria necesaria depende del contexto y de la caché KV, no cuantificada en la información disponible.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (integrada o dedicada); no se especifican modelos concretos como A100, H100 o RTX 4090 porque el destino es el navegador, no servidores.
- Cabe en GPU de consumo: sí, siempre que el navegador exponga WebGPU; en equipos sin GPU compatible se usa la variante `q4` sobre WASM en CPU, más lenta pero con las mismas respuestas.
- Opciones de despliegue: Transformers.js v3 (`@huggingface/transformers`) con `device: "webgpu"` y `dtype: "q4f16"`, o `device: "wasm"` y `dtype: "q4"`; también `onnxruntime-web` u `onnxruntime` en crudo.
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo advierte de que la variante `q4` es más lenta que `q4f16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| VERO-Mini-V3-ONNX | 1,54B | no declarado (base Qwen2: 32 768) | ONNX 4 bits, navegador (WebGPU/WASM) | Apache 2.0 | Enfoque exclusivo en inferencia cliente |
| MagmaStudios/VERO-Mini-V3 | 1,54B | no disponible | PyTorch (checkpoint original) | Apache 2.0 | Modelo base; requiere stack de servidor o GPU local |
| Qwen2-1.5B-Instruct | 1,54B | 32 768 | safetensors, GGUF, múltiples runtimes | Apache 2.0 | Referencia de la arquitectura; ecosistema de cuantizaciones más amplio |

No se dispone de datos de rendimiento comparado entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Modelo pequeño ajustado a instrucciones: puede ser verboso, flojo en aritmética y propenso a alucinaciones; hay que validar respuestas factuales y de código.
- Solo texto: no procesa imágenes ni genera imágenes; esas funciones están en otro Space del autor y requieren token.
- La variante `q4f16` exige un navegador con WebGPU; sin ella hay que usar `q4`, con mayor latencia pero mismas respuestas.
- Idiomas limitados a español e inglés; no se documenta cobertura adicional.
- No se documentan sesgos concretos ni evaluaciones de seguridad en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- El repositorio es aditivo y no altera el checkpoint original; cualquier incidencia de calidad debe contrastarse contra el modelo base.

## Enlaces

- Repositorio ONNX: https://huggingface.co/MagmaStudios/VERO-Mini-V3-ONNX
- Modelo base: https://huggingface.co/MagmaStudios/VERO-Mini-V3
- Transformers.js v3: https://github.com/huggingface/transformers.js
