# dofwa/Qwen4-35B-A3B-Tanarchy-Uncensored-Seppia-GGUF

## Resumen

Qwen4-35B-A3B-Tanarchy-Uncensored-Seppia-GGUF es una cuantizacion GGUF publicada por el usuario dofwa sobre el checkpoint sin censura de tanarchy, que a su vez deriva del modelo Qwen4-35B-A3B de Alibaba Qwen. El modelo base emplea una arquitectura Mixture of Experts (MoE) con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token (de ahi el sufijo A3B), e incorpora pesos nativos de decodificacion especulativa multipaso (MTP) y una tabla n-gram de BF16 para la tecnica GSQ-RCO.

Esta variante concreta se ha preparado para ejecutarse en el motor Seppia: se convirtieron 120 tensores de expertos enrutados a Q4_K con llama.cpp b13024, preservando el resto de codificaciones y los pesos MTP. Ademas, el repositorio se distribuye en dos shards, donde el segundo es la tabla n-gram original en BF16 de ISTA-DASLab, compartible entre derivaciones.

Es relevante porque demuestra el ecosistema de cuantizacion y despliegue que rodea a los modelos Qwen de cuarta generacion, con soporte de contexto largo (131 072 tokens segun el comando de ejemplo), entrada de vision mediante proyector multimodal y presupuesto de VRAM automatico. La ficha se basa unicamente en la informacion disponible en Hugging Face y la model card; muchos datos tecnicos no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, con pesos MTP nativos |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | 131 072 tokens (valor usado en el comando de ejemplo de Seppia) |
| Tipos de cuantizacion | IQ3_XXS (checkpoint origen), expertos enrutados en Q4_K, tabla n-gram en BF16, proyector vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards: shard 1 del modelo + shard 2 tabla n-gram BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas MoE, con 35B parametros totales y aproximadamente 3B activos por token. Incorpora pesos MTP (multi-token prediction) que permiten decodificacion especulativa, y en esta derivacion se emplea una tabla n-gram BF16 para la tecnica GSQ-RCO (quantizacion desarrollada por ISTA-DASLab). El checkpoint intermedio de tanarchy aplica un proceso de "uncensoring" sobre el modelo original, aunque la model card no detalla la metodologia ni los datos usados para ello.

Esta variante Seppia modifica 120 tensores de expertos enrutados a Q4_K mediante llama.cpp b13024, manteniendo el resto de codificaciones y los pesos MTP. La model card advierte explicitamente que recuantizar los expertos puede alterar las salidas del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo base, mas alla de lo que pueda publicar el equipo de Qwen en su documentacion original.

## Capacidades

- Generacion de texto en modo conversacional y completado.
- Razonamiento y generacion de codigo (heredado del modelo Qwen4 base, aunque no se detalla en la model card).
- Entrada de vision: la model card indica que el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` habilita la entrada de imagenes.
- Decodificacion especulativa mediante pesos MTP (`--drafter mtp`), que acelera la inferencia.
- Contexto largo: el comando de ejemplo usa `--ctx 131072`.
- Cuantizacion de KV cache con `--quant kv=seal2`.
- Presupuesto de VRAM automatico (`--vram-budget auto`) y offload de embeddings (`--embed-host`).
- Modelo "uncensored": el checkpoint de origen ha sido modificado para reducir rechazos, aunque no se documenta el metodo.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware modesto con Seppia: gracias a la cuantizacion Q4_K de los expertos y al presupuesto de VRAM automatico, el modelo puede ejecutarse en una NVIDIA L4 (24 GB) como se probo en Google Colab, lo que lo hace adecuado para prototipado en la nube con GPUs de gama media.
- Procesamiento de documentos largos: con 131 072 tokens de contexto, se puede usar para resumir o analizar contratos, informes o bases de codigo extensas en una sola pasada.
- Analisis de imagenes con texto: el proyector de vision permite tareas como descripcion de capturas, extraccion de datos de graficos o respuesta a preguntas sobre imagenes.
- Generacion de texto creativo sin restricciones: al tratarse de una variante "uncensored", encaja en escenarios de escritura creativa o roleplay donde los filtros estandar resultan limitativos, asumiendo la responsabilidad de moderacion por parte del usuario.
- Investigacion sobre cuantizacion: util para estudiar el impacto de recuantizar expertos MoE (IQ3_XXS a Q4_K) en la calidad de salida, comparando con el checkpoint original.
- Decodificacion especulativa en produccion: los pesos MTP permiten acelerar la generacion en entornos con latencia critica, como asistentes interactivos o pipelines de generacion masiva.
- Experimentacion con tecnicas GSQ-RCO: la tabla n-gram BF16 compartida permite reproducir el esquema de cuantizacion en otras derivaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo se probo en una NVIDIA L4 (24 GB) con `--vram-budget auto` y `--embed-host`, lo que sugiere que cabe en 24 GB con la cuantizacion IQ3_XXS/Q4_K y KV cache cuantizada.
- GPU recomendadas: NVIDIA L4 (probada), y por capacidad similar cabria esperar A10G, RTX 4090 (24 GB), A100 40/80 GB y H100 para mayor throughput, aunque no se confirma en la model card.
- Consumer GPU: probablemente cabe en GPUs de 24 GB (RTX 3090/4090) con la configuracion de cuantizacion indicada; no confirmado para GPUs de 16 GB o menos.
- Opciones de despliegue: Seppia v0.6.4 (unico motor documentado y probado). No se menciona compatibilidad con llama.cpp, Ollama, vLLM o TGI, aunque el formato GGUF sugiere posible uso con llama.cpp.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP deberia reducir la latencia frente a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| dofwa/Qwen4-35B-A3B-Tanarchy-Uncensored-Seppia-GGUF | 35B totales / ~3B activos | 131 072 (segun ejemplo) | apache-2.0 | GGUF (2 shards) | Variante Seppia con expertos Q4_K |
| tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF | 35B totales / ~3B activos | no disponible | no disponible | GGUF (IQ3_XXS) | Checkpoint origen de esta derivacion |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / ~3B activos | no disponible | no disponible | GGUF | Cuantizacion GSQ-RCO original con tabla n-gram BF16 |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible en esta ficha | no disponible en esta ficha | safetensors (presumible) | Modelo original de Alibaba Qwen |

## Limitaciones y advertencias

- La recuantizacion de los 120 tensores de expertos a Q4_K puede alterar las salidas respecto al checkpoint IQ3_XXS original; la model card lo advierte explicitamente.
- El proceso de "uncensoring" del checkpoint de tanarchy no esta documentado: se desconoce que datos o tecnicas se emplearon, lo que implica riesgos de sesgos, contenido inapropiado o degradacion de capacidades.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se aportan evaluaciones que lo cuantifiquen.
- Idiomas soportados no confirmados; el rendimiento fuera del ingles y chino (idiomas habituales de la familia Qwen) es incierto.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen4 puede tener terminos adicionales no reflejados en esta ficha; conviene verificar la licencia del modelo original.
- Dependencia del motor Seppia: el formato de dos shards y el symlink requerido limitan la portabilidad a otros motores sin conversion adicional.
- Solo probado en Seppia v0.6.4 sobre NVIDIA L4; no hay garantias de funcionamiento en otras configuraciones.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- La fecha de creacion (2026-12-11) es futura respecto a la mayoria de referencias conocidas; verificar la autenticidad y procedencia antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/dofwa/Qwen4-35B-A3B-Tanarchy-Uncensored-Seppia-GGUF
- Modelo base (tanarchy): https://huggingface.co/tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Checkpoint IQ3_XXS referenciado: https://huggingface.co/tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF/tree/26df5ebf9e55cadc171426085f9344b3d7e6939d
- Cuantizacion GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Tabla n-gram BF16: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/blob/5ad37d0645bfce69cab202c1077fad1243e25bed/ngram/Qwen4-35B-A3B-ngram-BF16.gguf
- Motor Seppia: https://github.com/sfumato-ai/seppia
