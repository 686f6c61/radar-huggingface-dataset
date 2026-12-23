# amd/Qwen4-35B-A3B-gptq-int4-onnx-hipep

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, disenado para tareas de generacion de texto e imagen-texto. AMD publica esta variante cuantizada en formato ONNX Runtime GenAI, optimizada para su ejecucion en GPU AMD mediante el execution provider HIP, con precision mixta que combina INT4 en los expertos enrutados y en el LM head, INT8 en las proyecciones densas y FP16 en componentes criticos como el encoder de vision y los embeddings.

La relevancia de esta ficha radica en que ofrece una via de despliegue de un MoE de gran tamano en hardware AMD usando ONNX Runtime GenAI, un stack menos habitual que vLLM o llama.cpp para modelos MoE con atencion dispersa. La cuantizacion mixta reduce el peso del repositorio a 43 GB, lo que permite servir el modelo en GPUs con memoria limitada manteniendo los expertos en INT4 con group size 32. El modelo base esta liberado bajo licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa (sparse attention), GDN y hyper-connections; vision-language |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ INT4 (expertos enrutados, group size 32), INT8 RTN (proyecciones densas, group size 32), INT4 activation-weighted (LM head), FP16 (routers, gates, indexers, vision encoder, embeddings), FP8 E4M3 (tabla n-gram Engram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (4 grafos ONNX con datos externos, incluido `text.common.data`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, combinando atencion dispersa (sparse attention), capas GDN (gated delta network) y proyecciones de hyper-conexion por capa. Incluye un encoder de vision para tareas image-text-to-text y una tabla n-gram Engram almacenada en FP8 E4M3. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La conversion de AMD parte del checkpoint GPTQ de palmfuture y reempaqueta los pesos y escalas de los expertos enrutados para el operador ONNX `QMoE` sin recuantizarlos. Las proyecciones densas y el LM head se cuantizan por separado: INT8 RTN para GDN, atencion, experto compartido y proyecciones de hyper-conexion; INT4 con ponderacion por activaciones para el LM head. Los routers, gates del experto compartido, proyecciones GDN A/B, indexers de atencion y proyecciones finales de hyper-conexion permanecen en FP16. Esta variante no incluye la cabeza MTP (multi-token prediction).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagen y texto (pipeline image-text-to-text) mediante encoder de vision en FP16.
- Razonamiento y resolucion de tareas complejas gracias a la arquitectura MoE con 3B parametros activos.
- Soporte de atencion dispersa, lo que reduce el coste computacional en contextos largos.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla o imagenes enviadas por el usuario junto con texto para resolver incidencias, gracias al encoder de vision integrado y a la ventana de contexto (longitud no especificada).
- Analisis de documentos con imagenes: extraccion de informacion de facturas, tickets o formularios escaneados combinando el pipeline image-text-to-text con generacion de texto estructurado.
- Asistentes de accesibilidad: descripcion de imagenes y generacion de respuestas conversacionales en tiempo real en aplicaciones de apoyo a personas con discapacidad visual.
- Despliegue en infraestructura AMD: integracion en servidores con GPU AMD (MI300X, MI250) mediante ONNX Runtime GenAI con el execution provider HIP, aprovechando la cuantizacion mixta para reducir huella de memoria.
- Prototipado de agentes multimodales: uso del modelo como base para pipelines que combinan vision y razonamiento en entornos de investigacion con licencia Apache 2.0.
- Generacion de codigo asistida por capturas: el modelo puede interpretar diagramas o interfaces en imagenes y generar codigo asociado, aunque el soporte de tool calling no esta confirmado.
- Evaluacion comparativa de cuantizacion: este checkpoint sirve como referencia para medir el impacto de la cuantizacion mixta INT4/INT8 frente al modelo base en tareas de vision-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 43 GB en disco; se requiere al menos esa cantidad de memoria de GPU para cargar todos los pesos, mas overhead del runtime ONNX Runtime GenAI y buffers de activaciones.
- GPU recomendadas: AMD Instinct MI300X (192 GB HBM3) y MI250 (128 GB HBM2e) son las opciones naturales para el execution provider HIP; GPUs AMD con menos de 48 GB no podrian cargar el modelo completo.
- Cabe en consumer GPU: no, 43 GB supera la VRAM de cualquier GPU de consumo actual (RTX 4090 con 24 GB, RX 7900 XTX con 24 GB).
- Opciones de despliegue: ONNX Runtime GenAI con execution provider HIP (unico stack soportado segun la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- El runtime debe soportar atencion dispersa de Qwen4, el operador `QMoE` y `MatMulNBits` tanto en INT4 como en INT8.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors (presumible) | Modelo original de Qwen, sin cuantizar |
| palmfuture/Qwen4-35B-A3B-GPTQ-Int4 | 35B totales / 3B activos | no disponible | no disponible | GPTQ INT4 | Checkpoint GPTQ del que parte esta conversion |
| amd/Qwen4-35B-A3B-gptq-int4-onnx-hipep | 35B totales / 3B activos | no disponible | Apache 2.0 | ONNX (INT4/INT8/FP16 mixto) | Variante para GPU AMD con ONNX Runtime GenAI |

No se dispone de datos de benchmarks ni de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion puede alterar las salidas del modelo respecto al checkpoint original; no se han publicado evaluaciones del impacto.
- Es obligatorio mantener juntos los cuatro grafos ONNX y sus datos externos, incluido `text.common.data`, o el modelo no cargara.
- El runtime debe implementar atencion dispersa de Qwen4, `QMoE` y `MatMulNBits` en INT4 e INT8; runtimes que no los soporten fallaran.
- Esta variante no incluye la cabeza MTP (multi-token prediction), lo que puede afectar al rendimiento en decodificacion especulativa.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint GPTQ de origen (palmfuture) por si impone restricciones adicionales.
- El modelo esta orientado exclusivamente al execution provider HIP de AMD; no se garantiza su funcionamiento en GPUs NVIDIA ni en CPU.

## Enlaces

- Hugging Face: https://huggingface.co/amd/Qwen4-35B-A3B-gptq-int4-onnx-hipep
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint GPTQ de origen: https://huggingface.co/palmfuture/Qwen4-35B-A3B-GPTQ-Int4/tree/3da0bf0b92c931c3df4ca48393a4268bf240e9e0
- Licencia Apache 2.0: https://huggingface.co/amd/Qwen4-35B-A3B-gptq-int4-onnx-hipep/blob/main/LICENSE
