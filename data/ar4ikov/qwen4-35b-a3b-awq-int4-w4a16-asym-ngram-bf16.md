# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-ngram-BF16

## Resumen

Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-ngram-BF16 es una cuantización de solo pesos en INT4 (esquema W4A16 asimétrico con puntos cero) del modelo multimodal Qwen4-35B-A3B desarrollado por Alibaba Qwen. La publica el usuario Ar4ikov mediante llm-compressor y el formato `compressed-tensors` `pack-quantized`, que vLLM soporta de forma nativa. El objetivo es reducir el peso en disco y en memoria de GPU de un modelo MoE de gran tamaño sin tocar las capas críticas para la calidad.

El modelo base es un transformer MoE con mezcla de atención lineal (Gated DeltaNet) y atención completa, torre de visión y una tabla de búsqueda n-gram PLE de aproximadamente 20.000 millones de parámetros. La cuantización afecta únicamente a los expertos enrutados (40 capas × 256 expertos, proyecciones gate/up/down), que concentran cerca del 92 % de los pesos del transformer. El resto (atención, DeltaNet, expertos compartidos, router, embeddings, torre de visión y cabeza MTP) se mantiene en BF16.

La relevancia de esta ficha es doble: por un lado, muestra cómo cuantizar de forma selectiva un MoE con hiperconexiones, donde AWQ no puede plegar escalas en un camino `norm → experts` convencional; por otro, ilustra el coste real de un modelo "4 bits" cuando una parte sustancial de sus parámetros es una tabla de embedding que la cuantización weight-only no toca y que vLLM mantiene en RAM de host. El resultado son 66 GB en disco, de los cuales solo unos 25 GB residen en VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal Gated DeltaNet, atencion completa con indexador QSA, hiperconexiones, torre de vision y cabeza MTP; tabla de embedding PLE n-gram |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre del modelo indica A3B, es decir, ~3B activos, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimetrico con puntos cero, group_size 128, activaciones BF16 (W4A16); tabla n-gram en BF16 en esta variante |
| Idiomas soportados | en, ru, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors` `pack-quantized` (tensores `*.weight_packed` int32) |

## Arquitectura y entrenamiento

El modelo base combina capas de atencion lineal Gated DeltaNet con capas de atencion completa que incorporan un indexador QSA, sobre un bloque MoE con 40 capas y 256 expertos enrutados por capa. Los expertos compartidos, el router (`mlp.gate`) y el `shared_expert_gate` se mantienen en BF16. El bloque MoE se alimenta a traves de una hiperconexion: los cuatro flujos residuales se mezclan con pesos sigmoideos dependientes de los datos, de modo que no existe una arista simple `norm → experts` donde AWQ pueda plegar escalas. Ademas, el modelo incorpora una tabla de embedding PLE n-gram de unos 20.000 millones de parametros, dividida en 128 fragmentos de 160M × 128, que actua como tabla de busqueda y no como capa `Linear`. La torre de vision consta de 27 bloques mas un merger, y hay una cabeza MTP de una capa copiada sin cambios, utilizable para decodificacion especulativa.

El proceso de cuantizacion se realizo con llm-compressor (rama main, 0.15.1.dev), transformers 5.26.0 y compressed-tensors 0.20.2a, con el esquema `W4A16_ASYM` (int4 asimetrico, group_size 128, activaciones BF16). Se aplico AWQ (`AWQModifier`, `duo_scaling=True`, `n_grid=20`) seguido de `QuantizationModifier`. Dado que la hiperconexion impide plegar escalas en la entrada del bloque, AWQ se aplico a la arista lineal interna de cada experto enrutado (`experts.{i}.up_proj → experts.{i}.down_proj`), con 10.240 mapeos. La calibracion uso 256 muestras de `HuggingFaceH4/ultrachat_200k` (`train_sft`, semilla 42), renderizadas con la plantilla de chat del modelo y truncadas a 1024 tokens (227.782 tokens en total). Los expertos se calibraron con los tokens realmente enrutados a cada uno (`moe_calibrate_all_experts=False`); los que no recibieron tokens de calibracion recurrieron a RTN simple. El proceso se ejecuto en 2× RTX 3090 con 125 GB de RAM, con onloading capa a capa y offload a disco, y la tabla n-gram se sirvio mediante mmap de los safetensors originales sin cargarse en RAM ni VRAM. El repositorio incluye un `recipe.yaml` que reproduce la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento multilingue en ingles, ruso y chino.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) gracias a la torre de vision de 27 bloques mas merger, mantenida en BF16.
- Capacidades del modelo base en codigo y matematicas, heredadas sin cambios por ser una cuantizacion de pesos.
- Decodificacion especulativa mediante la cabeza MTP de una capa, copiada intacta desde el modelo base.
- Tabla de embedding PLE n-gram como mecanismo de recuperacion de patrones, mantenida en BF16 en esta variante para que cualquier loader pueda leerla.
- Compatibilidad con endpoints y despliegue en vLLM a traves del formato `compressed-tensors` `pack-quantized`.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada (se remite a la model card del modelo base).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE multimodal en servidores con VRAM limitada: al mantener solo unos 25 GB en GPU (expertos INT4 mas el resto en BF16), el modelo cabe en una unica GPU de 40-48 GB, lo que permite servir imagen-texto sin recurrir a un cluster.
- Atencion al cliente multimodal: la torre de vision en BF16 permite procesar capturas, facturas o imagenes de producto junto a texto en conversaciones multi-turno, con la ventaja de que la cuantizacion no degrada las capas de atencion ni los expertos compartidos.
- Procesamiento de documentos en ruso y chino: al soportar en, ru y zh, resulta adecuado para pipelines de extraccion y resumen de documentos en esos idiomas, aunque conviene validar la calidad tras la cuantizacion.
- Generacion de codigo en produccion: el modelo base conserva sus capacidades de codigo; la cuantizacion INT4 de los expertos reduce el coste de servicio y el formato `pack-quantized` se integra directamente en vLLM para pipelines de CI/CD.
- Decodificacion especulativa de baja latencia: la cabeza MTP copiada en BF16 permite acelerar la generacion en vLLM sin reentrenar ni recalibrar, util en asistentes interactivos.
- Investigacion sobre cuantizacion selectiva de MoE: el `recipe.yaml` y la separacion entre expertos INT4 y el resto en BF16 sirven de referencia para estudiar el impacto de AWQ en arquitecturas con hiperconexiones y tablas de embedding de gran tamano.
- Experimentacion en hardware de consumo: la variante con tabla n-gram en BF16 necesita unos 41 GB de RAM de host para la tabla, de modo que un equipo con 64 GB de RAM y una GPU de 24-48 GB puede ejecutar el modelo con offload de la tabla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo base para benchmarks, uso previsto y limitaciones.

## Requisitos de hardware

- VRAM estimada: unos 25 GB para la parte residente en GPU (expertos INT4 mas atencion, DeltaNet, expertos compartidos, vision, MTP y embeddings en BF16).
- RAM de host: unos 41 GB para la tabla n-gram en BF16 en esta variante (la variante FP8 requiere unos 20,5 GB).
- GPU recomendadas: A100 40/80 GB, H100, L40S 48 GB; en consumer, RTX 4090 24 GB queda justa para los 25 GB de la parte GPU, por lo que se necesita una GPU de 32-48 GB o particionar con offload.
- Cabe en consumer GPU: parcialmente; con 24 GB hay que recurrir a offload de algunas capas, y la tabla n-gram siempre reside en RAM de host.
- Opciones de despliegue: vLLM con la build de la receta oficial de Qwen4 (`vllm/vllm-openai:qwen4`) y soporte de `compressed-tensors`; transformers solo es fiable con la variante BF16 de la tabla n-gram, ya que no aplica la escala FP8 a esa tabla.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-ngram-BF16 (esta ficha) | 56,8B totales | no disponible | INT4 asimetrico W4A16, tabla n-gram BF16 | apache-2.0 | Hugging Face, 60 descargas |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16 (rama main) | 56,8B totales | no disponible | INT4 asimetrico W4A16, tabla n-gram FP8 | apache-2.0 | Hugging Face |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-BF16 | 56,8B totales | no disponible | INT4 simetrico W4A16, tabla n-gram BF16 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales | no disponible | BF16 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B totales | no disponible | FP8 e4m3 | apache-2.0 | Hugging Face |

Las variantes se diferencian unicamente en la precision de la tabla n-gram (FP8 frente a BF16) y en el uso de puntos cero (asimétrico frente a simétrico); los expertos enrutados se cuantizan de forma identica en todas ellas.

## Limitaciones y advertencias

- La cuantizacion INT4 de los expertos puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones comparativas en la informacion disponible.
- La tabla n-gram en BF16 ocupa 41 GB de RAM de host; en equipos con menos memoria hay que usar la variante FP8, que requiere un runtime que respete `text_config.ple_embedding_dtype = "float8_e4m3fn"`.
- `transformers` no aplica la escala FP8 a la tabla n-gram, por lo que con esa libreria hay que usar la variante BF16; la variante FP8 exige vLLM con la build de la receta oficial de Qwen4.
- Los expertos que no recibieron tokens de calibracion se cuantizaron con RTN simple, lo que puede introducir mayor error en esos expertos.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; se remite a la model card del modelo base.
- Idiomas soportados limitados a en, ru y zh; el rendimiento en castellano no esta documentado.
- Licencia apache-2.0, que permite uso comercial, pero las condiciones completas y las restricciones del modelo base deben consultarse en su model card.
- El modelo tiene solo 60 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Repositorio de esta variante: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-ngram-BF16
- Variante principal (tabla n-gram FP8): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16
- Rama con tabla n-gram BF16 de la variante principal: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16/tree/bf16-ple
- Variante con tabla n-gram FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-FP8
- Variante simetrica con tabla FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-FP8
- Variante simetrica con tabla BF16: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 oficial del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Receta oficial de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
