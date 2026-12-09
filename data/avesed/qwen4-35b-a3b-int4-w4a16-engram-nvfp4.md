# Avesed/Qwen4-35B-A3B-INT4-W4A16-Engram-NVFP4

## Resumen

Qwen4-35B-A3B-INT4-W4A16-Engram-NVFP4 es una cuantizacion del modelo Qwen4-35B-A3B, desarrollado por Qwen (Alibaba) y publicado como modelo base abierto. Esta version concreta la mantiene el usuario Avesed y combina dos optimizaciones: cuantizacion AWQ con pesos INT4 simetricos (W4A16, group size 32) en los expertos enrutados del bloque MoE, y conversion de la tabla de embeddings n-gram (Engram) de FP8 a NVFP4. El objetivo es reducir el peso del modelo en disco y en memoria para poder servirlo en configuraciones de dos GPU de 24 GB.

El modelo base es un transformer de tipo Mixture of Experts con 56.800 millones de parametros totales segun los safetensors reales (aunque el nombre comercial indica 35B, posiblemente parametros activos o una denominacion de marketing). Soporta entrada de imagen y texto (pipeline image-text-to-text), lo que implica un tower de vision no cuantizado. La ventana de contexto declarada en los ejemplos de despliegue es de 65.536 tokens.

La relevancia de esta ficha radica en que demuestra una ruta practica para servir un MoE multimodal grande en hardware consumer de gama alta (2x RTX 3090) con perdida de calidad medida y acotada: la tabla NVFP4 anade solo 0.003 nats/token de divergencia KL respecto a la version con tabla FP8, manteniendo GSM8K y MMLU-Pro identicos en las pruebas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal con tabla de embeddings n-gram (Engram) y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos, pero no confirmado en la informacion) |
| Longitud de contexto | 65.536 tokens (valor usado en el comando de despliegue de ejemplo) |
| Tipos de cuantizacion | INT4 W4A16 (AWQ, simetrica, group size 32, observador MSE) en expertos enrutados; NVFP4 (E2M1 con escala E4M3 por 16 valores y escala global FP32) en tabla n-gram; resto sin cuantizar |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture of Experts con atencion estandar y capas FFN de expertos enrutados. Incorpora una tabla de embeddings n-gram denominada Engram, que actua como memoria de recuperacion de secuencias y que en el modelo original se distribuye en FP8. Ademas incluye una cabeza MTP (multi-token prediction) que se usa para decodificacion especulativa. Esta version cuantizada no reentrena el modelo: aplica AWQ con observador MSE sobre los expertos enrutados y convierte la tabla n-gram a NVFP4 directamente desde la tabla FP8 oficial, con `ple_embedding_dtype: "nvfp4"` en `config.json`. El resto de pesos se mantiene como se publico.

La actualizacion del 8 de diciembre de 2026 sustituye la cabeza MTP por los pesos actualizados de Qwen del 7 de diciembre (commit e45bb95), que no estan cuantizados: sus 31 tensores bf16 se copian tal cual. El resto de pesos es byte-identico a la subida anterior. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (el autor menciona control de thinking en la model card del modelo base).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text); el tower de vision no esta cuantizado.
- Capacidades de codigo y matematicas evidenciadas por los resultados en GSM8K (98,0%) y MMLU-Pro (83,0%).
- Decodificacion especulativa mediante cabeza MTP, con K=2 tokens especulativos y longitud media de aceptacion de 2,0-2,15 (2,55 con los pesos MTP actualizados).
- Soporte de API compatible con OpenAI a traves de vLLM, con parser de razonamiento `qwen4`.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente multi-paso: no confirmado explicitamente en la informacion disponible.
- Idiomas: ingles y chino.

## Casos de uso

- Despliegue de inferencia en 2x RTX 3090: el modelo ocupa 12,0 GiB de pesos por GPU con tensor parallel 2 y deja espacio para aproximadamente 430.000 tokens de KV cache, lo que permite servir conversaciones largas en hardware consumer de gama alta.
- Razonamiento matematico en produccion: con 98,0% en GSM8K y modo thinking, es adecuado para pipelines de resolucion de problemas numericos y verificacion de calculos donde se requiere alta precision y trazabilidad del razonamiento.
- Analisis de documentos con imagen: al aceptar entrada image-text-to-text, puede procesar capturas, graficos o formularios escaneados junto con instrucciones textuales, aunque el autor no ha evaluado la entrada de imagen.
- Servicio de chat multi-turno con contexto largo: los 65.536 tokens de ventana y la KV cache amplia permiten mantener historiales extensos sin truncar, util para asistentes tecnicos o de soporte.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de NVFP4 frente a FP8 en tablas de embeddings, con metricas de KL y acuerdo top-1 ya publicadas.
- Investigacion en decodificacion especulativa: la cabeza MTP y las cifras de aceptacion (2,0-2,55) lo convierten en un banco de pruebas para estudiar el equilibrio entre velocidad y calidad en vLLM.
- Prototipado de asistentes bilingues ingles-chino: los dos idiomas soportados cubren casos de atencion al cliente o traduccion tecnica en esos mercados.

## Benchmarks y rendimiento

Resultados publicados por el autor en 2x RTX 3090, tensor parallel 2, vLLM sobre API OpenAI, thinking activado, muestreo (temperatura 1.0, top-p 0.95, top-k 20):

| Metrica | Tabla FP8 (INT4-W4A16) | Este modelo (NVFP4) |
|---|---:|---:|
| GSM8K (200) | 98,0% | 98,0% |
| MMLU-Pro (500) | 83,0% | 83,0% |
| KL a BF16, nats/token (acuerdo top-1) | 0,114 (90,6%) | 0,117 (90,5%) |
| GPQA-Diamond | 86,1% (vs 86,6% BF16) | no medido en esta version |

Rendimiento de decodificacion en 2x RTX 3090: aproximadamente 128 tok/s en un solo stream sin MTP y 178-189 tok/s con MTP K=2 (longitud media de aceptacion 2,0-2,15). Con los pesos MTP actualizados, una prueba corta con las primeras 5 preguntas de GPQA-Diamond dio 247 tok/s frente a 233 tok/s (+6%) y aceptacion media de 2,55 frente a 2,40.

## Requisitos de hardware

- VRAM estimada: 12,0 GiB de pesos por GPU en 2x RTX 3090 con tensor parallel 2; el repo completo pesa 42,8 GB.
- La tabla n-gram permanece en RAM del host (~24 GB para el servidor). La opcion `--engram-config '{"cpu_offload": false}'` la mueve a las GPU (+5,4 GiB por GPU) pero no resulto mas rapida en las pruebas del autor.
- GPU recomendadas: 2x RTX 3090 (sm_86, probado); cabe en 2x 24 GB en general. Para una sola GPU se necesitaria al menos 24 GB solo para pesos mas KV cache, lo que es ajustado.
- Cabe en GPU consumer: si, en configuracion de dos RTX 3090 o similar.
- Opciones de despliegue: vLLM con soporte Qwen4 (main posterior a v0.35.0rc1 o imagen `vllm/vllm-openai:qwen4`); el autor mantiene un fork `vllm-ampere-optimized` 0.5.1-beta.2. No se menciona soporte en llama.cpp, Ollama ni TGI.
- Throughput: 128 tok/s sin MTP y 178-247 tok/s con MTP K=2 segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Avesed/Qwen4-35B-A3B-INT4-W4A16-Engram-NVFP4) | 56,8B totales | 65.536 | INT4 W4A16 + NVFP4 | Apache 2.0 | Hugging Face, 121 descargas |
| Avesed/Qwen4-35B-A3B-INT4-W4A16 | 56,8B totales | 65.536 | INT4 W4A16 + tabla FP8 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales | no disponible | BF16/FP8 | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La entrada de imagen no fue evaluada por el autor; el tower de vision esta sin cuantizar, pero no hay garantias de calidad en tareas visuales.
- La cuantizacion INT4 de los expertos introduce una divergencia KL de 0,114 nats/token respecto a BF16, y la tabla NVFP4 anade 0,003 adicionales; en tareas sensibles a la precision puede haber degradacion no medida.
- Solo se soportan ingles y chino; no hay soporte declarado de castellano.
- El modelo base puede alucinar y arrastrar sesgos de sus datos de entrenamiento; no se han publicado evaluaciones de sesgo en la informacion disponible.
- Requiere una version especifica de vLLM con soporte Qwen4 y el flag `--trust-remote-code`; el soporte en otros motores de inferencia no esta confirmado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B por si anaden restricciones adicionales.
- El consumo de RAM del host (~24 GB para la tabla n-gram) es un requisito operativo relevante en servidores con poca memoria.
- Las cifras de rendimiento proceden de pruebas del autor en hardware concreto (2x RTX 3090) y pueden no reproducirse en otras configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avesed/Qwen4-35B-A3B-INT4-W4A16-Engram-NVFP4
- Version con tabla FP8: https://huggingface.co/Avesed/Qwen4-35B-A3B-INT4-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- PR de soporte Qwen4 en vLLM: https://github.com/vllm-project/vllm/pull/71659
- Fork de vLLM optimizado para Ampere: https://github.com/avesed/vllm-ampere-optimized
