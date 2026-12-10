# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-ngram-FP8

## Resumen

Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-ngram-FP8 es una cuantizacion de precision mixta del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Ar4ikov. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de tipo Mixture-of-Experts (MoE) con capacidades de vision y lenguaje, y esta disenado para tareas de razonamiento, generacion de codigo y comprension de imagenes. Esta version concreta reduce el peso en disco de 113,7 GB (BF16) a 45,5 GB mediante cuantizacion INT4 de los expertos enrutados, manteniendo el resto de componentes en BF16.

La relevancia de esta ficha radica en que el checkpoint emplea un esquema W4A16 asimetrico (con zero-points) y group_size de 128, generado con llm-compressor y AWQ, y empaquetado en formato `compressed-tensors` pack-quantized, que vLLM soporta de forma nativa. Ademas, la tabla de embeddings PLE n-gram de aproximadamente 20B parametros se almacena en FP8 e4m3, lo que permite que vLLM la mantenga en RAM de host en lugar de VRAM, reduciendo el requisito de memoria de GPU a unos 25 GB para la parte residente.

El modelo conserva la torre de vision, el cabezal MTP (para decodificacion especulativa), la atencion lineal Gated DeltaNet y los expertos compartidos en BF16, por lo que las capacidades del modelo base se mantienen intactas. La licencia es Apache 2.0 y los idiomas declarados son ingles, ruso y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal Gated DeltaNet, atencion completa con indexer QSA, hiper-conexiones y torre de vision |
| Parametros totales | 56.823.261.843 (segun safetensors); el modelo base se denomina 35B-A3B |
| Parametros activos | A3B implica aproximadamente 3B activos por token (dato no desglosado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 asimetrico W4A16 (group_size 128) en expertos enrutados; FP8 e4m3 en tabla PLE n-gram; BF16 en atencion, DeltaNet, expertos compartidos, router, vision y MTP |
| Idiomas soportados | Ingles (en), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` pack-quantized (tensores `*.weight_packed` int32) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE que combina atencion lineal Gated DeltaNet con atencion completa y un indexer QSA, e incorpora hiper-conexiones que mezclan cuatro flujos residuales con pesos sigmoideos dependientes de los datos. Dispone de una tabla de embeddings PLE n-gram de aproximadamente 20B parametros (128 shards de 160M x 128), un cabezal MTP de una capa para decodificacion especulativa y una torre de vision de 27 bloques mas un merger.

Esta version cuantizada no reentrena el modelo: aplica PTQ weight-only sobre los expertos enrutados (40 capas x 256 expertos x gate/up/down_proj). El proceso usa llm-compressor 0.15.1.dev con transformers 5.26.0 y compressed-tensors 0.20.2a, esquema W4A16_ASYM con group_size 128 y activaciones BF16. Se aplica AWQ (duo_scaling=True, n_grid=20) sobre la arista lineal `up_proj → down_proj` dentro de cada experto, ya que las hiper-conexiones impiden plegar escalas en una arista `norm → experts` convencional. La calibracion usa 256 muestras de ultrachat_200k (train_sft, semilla 42, maximo 1024 tokens, 227.782 tokens en total) y los expertos sin tokens de calibracion caen a RTN. La tabla PLE se copia byte a byte desde la release oficial FP8 de Qwen. El proceso se ejecuto en 2x RTX 3090 (24 GB) con 125 GB de RAM y offload a disco.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base.
- Comprension de imagenes y texto (pipeline image-text-to-text) gracias a la torre de vision en BF16.
- Generacion de codigo y matematicas, segun las capacidades declaradas del modelo base.
- Soporte multilingue en ingles, ruso y chino.
- Decodificacion especulativa mediante el cabezal MTP de una capa, copiado sin cambios.
- Compatibilidad con vLLM a traves del formato compressed-tensors pack-quantized.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible, aunque se espera que herede las capacidades del modelo base.
- Capacidades de agente y razonamiento multi-paso: no detalladas en la informacion disponible.

## Casos de uso

- Despliegue de un MoE multimodal en una unica GPU de 24 GB: al mantener la tabla PLE en RAM de host, la parte residente en VRAM es de unos 25 GB, lo que permite servir el modelo con vLLM en una RTX 3090 o 4090 con cuantizacion INT4.
- Atencion al cliente multimodal: el modelo puede procesar imagenes adjuntas junto con texto en conversaciones multi-turno, aprovechando la torre de vision y el contexto del modelo base.
- Generacion de codigo en pipelines de CI/CD: la cuantizacion INT4 reduce el coste de inferencia manteniendo el soporte de tool calling del modelo base, adecuado para tareas de autocompletado y revision.
- Procesamiento de documentos con imagenes en ruso y chino: el soporte nativo de estos idiomas permite extraer y resumir contenido de capturas o escaneos.
- Inferencia de bajo coste con decodificacion especulativa: el cabezal MTP permite acelerar la generacion en vLLM sin sacrificar calidad.
- Investigacion en cuantizacion: el repositorio incluye `recipe.yaml` reproducible y variantes simetricas/asimetricas y FP8/BF16, util para estudiar el impacto de la precision en la tabla PLE.
- Servicio de agentes con contexto largo: si el modelo base soporta ventanas amplias, esta version permite desplegarlo en hardware mas modesto que el BF16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo base para benchmarks, uso previsto y limitaciones.

## Requisitos de hardware

- VRAM estimada: aproximadamente 25 GB para la parte residente en GPU (expertos INT4 + atencion/DeltaNet BF16 + expertos compartidos + vision + MTP + embeddings).
- RAM de host: aproximadamente 20,5 GB para la tabla PLE en FP8 e4m3 (41 GB si se usa la variante BF16).
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 3090 o RTX 4090 de 24 GB con margen ajustado.
- Cabe en GPU consumer de 24 GB, aunque el margen es estrecho y depende del contexto y del batch.
- Opciones de despliegue: vLLM (recomendado, con la build de la receta oficial de Qwen4); transformers no aplica la escala FP8 a la tabla PLE, por lo que en ese runtime debe usarse la variante BF16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (AWQ INT4 W4A16 ASYM) | 56,8B totales | No disponible | INT4 + FP8 PLE | Apache 2.0 | Hugging Face, 45,5 GB |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales | No disponible | BF16 | Apache 2.0 | Hugging Face, 113,7 GB |
| Variante BF16 PLE del mismo autor | 56,8B totales | No disponible | INT4 + BF16 PLE | Apache 2.0 | Hugging Face, 66,0 GB |
| Variante simetrica SYM-ngram-FP8 | 56,8B totales | No disponible | INT4 simetrico + FP8 PLE | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La tabla PLE en FP8 e4m3 solo la interpreta correctamente vLLM con la ruta FP8 PLE; runtimes que ignoren `text_config.ple_embedding_dtype` la leeran mal, incluido transformers plano.
- Los expertos que no reciben tokens de calibracion se cuantizan con RTN, lo que puede degradar su calidad frente a AWQ.
- La cuantizacion INT4 puede introducir perdida de calidad en tareas sensibles; no se publican evaluaciones que lo cuantifiquen.
- Riesgo de alucinacion inherente al modelo base; no se documenta mitigacion especifica.
- Idiomas limitados a ingles, ruso y chino; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no se especifica en la informacion disponible.
- El checkpoint requiere aproximadamente 20,5 GB de RAM de host adicionales para la tabla PLE, lo que puede ser limitante en entornos con poca memoria.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base para condiciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-ngram-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante asimetrica principal: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16
- Variante BF16 PLE: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16/tree/bf16-ple
- Variante ngram-BF16: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-BF16
- Variante simetrica FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-FP8
- Variante simetrica BF16: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-BF16
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Receta oficial de vLLM para Qwen4: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
