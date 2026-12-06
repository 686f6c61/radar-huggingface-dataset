# cgb/Qwen3-4B-ONNX-cuda

## Resumen

Qwen3-4B-ONNX-cuda es una reexportacion del modelo Qwen3-4B de Alibaba Qwen, publicada por el usuario cgb, pensada para ejecutarse correctamente en el proveedor CUDA de ONNX Runtime. Parte del export `model_q4f16.onnx` de onnx-community/Qwen3-4B-ONNX y corrige un fallo numerico que provoca que el grafo original genere tokens incorrectos desde el primer paso cuando se ejecuta en CUDA con onnxruntime 1.24-1.26. El problema es de rango: el flujo residual de Qwen3 alcanza valores de unos 15.800 a partir de la capa 6, y su cuadrado no cabe en fp16.

La solucion aplicada mantiene los pesos empaquetados en 4 bits (identicos byte a byte al original), la tabla de embeddings en fp16 y la interfaz de KV-cache en fp16, pero calcula en fp32 el flujo residual, todas las RMS norm (incluidas q_norm y k_norm), la MLP y la proyeccion de salida de la atencion (o_proj). Las proyecciones de atencion, el rotary embedding, GroupQueryAttention y la cabeza LM siguen en fp16. Los nombres de ficheros y las firmas de entrada/salida coinciden con `model_q4f16.onnx`, por lo que transformers.js lo carga con `dtype: "q4f16"`.

Es relevante para quienes despliegan Qwen3-4B en navegador o Node con transformers.js y quieren aceleracion por GPU via WebGPU/ONNX Runtime CUDA sin obtener salidas corruptas. El modelo base Qwen3-4B es un transformer denso de 4.000 millones de parametros con modo thinking, licencia Apache-2.0 y ventana de contexto nativa de 32.768 tokens (extensible a 131.072 con YaRN, segun la documentacion de Qwen).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Qwen3), exportado a ONNX |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen3-4B; extensible a 131.072 con YaRN (segun documentacion del modelo base) |
| Tipos de cuantizacion | Pesos empaquetados en 4 bits (q4), embeddings y KV-cache en fp16, activaciones criticas en fp32 |
| Idiomas soportados | no disponible en la model card de esta reexportacion (Qwen3-4B base es multilingue, mas de 100 idiomas segun Qwen) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_q4f16.onnx` y ficheros auxiliares), compatible con transformers.js |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer decoder-only denso con atencion por consultas agrupadas (GroupQueryAttention/GQA), RMS norm con q_norm y k_norm por cabeza, y RoPE para codificacion posicional. Incluye un modo thinking que permite alternar entre razonamiento extendido y respuestas directas. Los detalles de entrenamiento (numero de tokens, composicion del dataset, fases de RLHF/DPO) no se detallan en la model card de esta reexportacion; corresponden a la ficha oficial de Qwen/Qwen3-4B.

La innovacion tecnica de esta copia es puramente de inferencia: reescribe el grafo ONNX para mantener en fp32 las operaciones donde fp16 desborda (flujo residual, RMS norm, MLP, o_proj), conservando el resto del grafo en fp16 y los pesos en 4 bits sin reempaquetar. Se valido en CPU contra el original obteniendo los mismos top-5 tokens y la misma decodificacion greedy. El script de construccion es `scripts/qwen3-fp32-activations.py` del repositorio de FreeGen, y el modelo lo consume el worker de comparticion de ShareMyAI.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking (etiquetas think) activable o desactivable.
- Generacion de codigo y resolucion de problemas matematicos (heredado de Qwen3-4B).
- Soporte multilingue amplio segun el modelo base (no verificado en esta reexportacion).
- Inferencia en navegador o Node mediante transformers.js con `dtype: "q4f16"`.
- Ejecucion en GPU via ONNX Runtime CUDA con salidas correctas (objetivo principal de esta copia).
- Tool calling y comportamiento agentico: no documentado en esta model card; depende de las capacidades del Qwen3-4B base y del runtime.

## Casos de uso

- Inferencia en navegador con WebGPU: cargar el modelo con transformers.js y `dtype: "q4f16"` para ofrecer un chatbot local sin backend, aprovechando la correccion numerica en GPU.
- Servicio de comparticion de demos (ShareMyAI): el worker que consume este modelo puede servir Qwen3-4B a usuarios finales con aceleracion CUDA sin generar tokens corruptos.
- Prototipado de asistentes conversacionales en Node.js: integrar el modelo en una aplicacion de escritorio o CLI que requiera razonamiento local sin depender de APIs externas.
- Evaluacion de pipelines ONNX Runtime CUDA: usar esta copia como referencia de export correcto en fp32/fp16 mixto para comparar con otros grafos cuantizados.
- Educacion e investigacion: estudiar el efecto del desbordamiento fp16 en flujos residuales de transformers y validar tecnicas de activaciones en fp32 con pesos en 4 bits.
- Generacion de codigo asistida en entornos con GPU consumer: desplegar el modelo en una estacion de trabajo con CUDA para autocompletado o explicacion de codigo, aprovechando el tamano de 4B y la cuantizacion 4-bit.
- Chat multilingue de bajo coste: usar el modelo base Qwen3-4B para conversaciones en varios idiomas en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una validacion cualitativa: en CPU, esta copia produce los mismos top-5 tokens y la misma decodificacion greedy que el `model_q4f16.onnx` original.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 3,0 GB; con pesos 4-bit y activaciones fp32 parciales, se estima un consumo de VRAM en torno a 3-4 GB para contexto moderado (estimacion, no confirmada en la model card).
- GPU recomendadas: cualquier GPU con soporte CUDA y onnxruntime 1.24-1.26; tarjetas consumer como RTX 3060 (12 GB), RTX 4070/4090 son suficientes por VRAM.
- Cabe en GPU consumer: si, practicamente cualquier GPU con 4 GB o mas de VRAM dedicada.
- Opciones de despliegue: ONNX Runtime (proveedor CUDA), transformers.js (navegador/Node con WebGPU o WASM), integracion en el worker de ShareMyAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cgb/Qwen3-4B-ONNX-cuda | 4B | 32.768 (nativo) | Apache-2.0 | ONNX (q4f16 con activaciones fp32) | Corrige salidas erroneas en CUDA |
| onnx-community/Qwen3-4B-ONNX | 4B | 32.768 (nativo) | Apache-2.0 | ONNX (q4f16 original) | Grafo original; falla en CUDA con onnxruntime 1.24-1.26 |
| Qwen/Qwen3-4B | 4B | 32.768 (nativo) | Apache-2.0 | safetensors | Modelo base oficial, pensado para PyTorch/vLLM |

## Limitaciones y advertencias

- La correccion solo se ha validado en CPU contra el original; el comportamiento en CUDA se describe como objetivo del export, pero no se documentan pruebas exhaustivas en GPU en la model card.
- Depende de versiones concretas de onnxruntime (1.24-1.26); versiones futuras pueden cambiar el comportamiento del proveedor CUDA.
- El modelo hereda los sesgos y riesgos de alucinacion de Qwen3-4B; no se han realizado evaluaciones de seguridad especificas en esta reexportacion.
- Los idiomas soportados no se detallan en esta ficha; conviene consultar la model card oficial de Qwen3-4B.
- El modo thinking puede aumentar la latencia y el consumo de tokens; debe gestionarse en produccion.
- Aunque la licencia es Apache-2.0, el uso comercial debe verificar las condiciones del modelo base y de las dependencias (transformers.js, ONNX Runtime).
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/cgb/Qwen3-4B-ONNX-cuda
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Export ONNX original: https://huggingface.co/onnx-community/Qwen3-4B-ONNX
- Repositorio de FreeGen (script de construccion): no disponible como enlace directo en la informacion proporcionada
- ShareMyAI: no disponible como enlace directo en la informacion proporcionada
