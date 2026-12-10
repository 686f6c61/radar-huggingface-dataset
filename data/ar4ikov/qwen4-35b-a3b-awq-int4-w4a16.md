# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16

## Resumen

Qwen4-35B-A3B-AWQ-INT4-W4A16 es una cuantizacion INT4 weight-only (W4A16) con AWQ del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Ar4ikov. El checkpoint se guarda en formato `compressed-tensors` `pack-quantized`, que vLLM soporta de forma nativa: los pesos de 4 bits estan fisicamente empaquetados en tensores int32 (`*.weight_packed`), de modo que el repositorio ocupa menos en disco y en memoria de GPU que un checkpoint meramente etiquetado como cuantizado.

El modelo base es un MoE multimodal (image-text-to-text) de la familia Qwen4 con 56.823.261.843 parametros totales segun safetensors, aunque el nombre comercial "35B-A3B" indica aproximadamente 35B parametros con unos 3B activos por token. Incorpora una innovacion poco habitual: una tabla de lookup n-gram PLE de unos 20B parametros que vLLM mantiene en RAM de host (CPU), no en VRAM. El repositorio completo ocupa 45,5 GB, de los cuales 20,5 GB corresponden a esa tabla en FP8 y unos 25,0 GB a la parte residente en GPU.

La relevancia practica es que permite servir un modelo multimodal MoE de gran tamano en hardware de consumo o en nodos modestos, siempre que se disponga de suficiente RAM de host para la tabla n-gram. La licencia es Apache 2.0, heredada del modelo base, y los idiomas declarados son ingles, ruso y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con atencion lineal Gated DeltaNet + atencion completa + indexer QSA, hiper-conexiones, torre de vision) |
| Parametros totales | 56.823.261.843 (segun safetensors); nombre comercial 35B-A3B |
| Parametros activos | aproximadamente 3B por token (segun nomenclatura A3B; dato exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimetrica W4A16 (group_size=128) en expertos enrutados; FP8 e4m3 en tabla PLE; BF16 en atencion, DeltaNet, expertos compartidos, router, vision, MTP y embeddings |
| Idiomas soportados | en, ru, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato `compressed-tensors` `pack-quantized` (tensores `weight_packed` int32); compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con torre de vision (27 bloques mas merger), atencion lineal Gated DeltaNet combinada con atencion completa e indexer QSA, hiper-conexiones que mezclan 4 flujos residuales con pesos sigmoideos dependientes de los datos, expertos compartidos y un cabezal MTP de una capa utilizable para decodificacion especulativa. La cuantizacion se aplico con llm-compressor (main, 0.15.1.dev), transformers 5.26.0 y compressed-tensors 0.20.2a, con esquema `W4A16_ASYM` (int4 asimetrica con zero-points, grupo 128, activaciones BF16).

El proceso combina AWQ (`AWQModifier`, `duo_scaling=True`, `n_grid=20`) seguido de `QuantizationModifier`. Como la hiper-conexion impide plegar escalas en un borde `norm → experts`, AWQ se aplico al borde lineal interno de cada experto enrutado (`experts.{i}.up_proj → experts.{i}.down_proj`), con 10.240 mapeos. Los expertos se calibraron sobre los tokens realmente enrutados a cada uno (`moe_calibrate_all_experts=False`); aquellos sin tokens de calibracion caen a RTN simple. Los datos de calibracion fueron 256 muestras de `HuggingFaceH4/ultrachat_200k` (train_sft, semilla 42), renderizadas con la plantilla de chat del modelo, maximo 1024 tokens cada una (227.782 tokens en total). Solo se cuantizaron las capas `model.language_model.layers.*.mlp.experts.*.{gate,up,down}_proj`; el resto se mantiene en BF16. El proceso se ejecuto en 2x RTX 3090 (24 GB) con 125 GB de RAM, con onloading capa a capa y offload a disco.

## Capacidades

- Generacion de texto y razonamiento multilingue en ingles, ruso y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision completa en BF16.
- Generacion de codigo y matematicas (heredadas del modelo base; sin benchmarks publicados en esta ficha).
- Expertos enrutados MoE con aproximadamente 3B parametros activos, lo que reduce el coste computacional por token frente a un denso de 35B.
- Cabezal MTP (multi-token prediction) copiado sin cambios, utilizable para decodificacion especulativa.
- Tabla de lookup n-gram PLE de unos 20B parametros que actua como memoria de embeddings de gran escala.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada (se heredaria del modelo base, no confirmado aqui).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE multimodal en un nodo con 2x RTX 3090 o similar: la parte residente en GPU es de unos 25,0 GB, por lo que con 48 GB de VRAM agregada cabe con margen para el contexto y el cache KV, usando vLLM con la imagen oficial `vllm/vllm-openai:qwen4`.
- Servicio de chat multimodal de bajo coste por token: al activar solo unos 3B parametros por token, el coste de computo es mucho menor que el de un denso de 35B, adecuado para APIs de atencion al cliente con entrada de imagen y texto.
- Procesamiento de documentos con imagen y texto en ingles, ruso o chino: la torre de vision en BF16 permite extraer y razonar sobre capturas, formularios o diagramas, manteniendo la calidad del modelo base en esa rama.
- Generacion de codigo asistida en pipelines de CI/CD: el checkpoint es compatible con transformers y vLLM, y el cabezal MTP permite decodificacion especulativa para reducir latencia en tareas de autocompletado.
- Investigacion sobre cuantizacion W4A16 en arquitecturas MoE con hiper-conexiones: el repositorio incluye `recipe.yaml` reproducible y variantes simetricas y de precision de la tabla PLE (FP8 y BF16), lo que facilita estudios comparativos de calidad.
- Evaluacion de decodificacion especulativa con MTP: al conservarse el cabezal MTP en BF16, se puede medir la ganancia de throughput frente a decodificacion autoregresiva estandar en vLLM.
- Prototipado en estaciones de trabajo con mucha RAM de host: la tabla n-gram (20,5 GB en FP8) vive en CPU, de modo que un equipo con 64 GB de RAM y una GPU de 24 GB puede ejecutar el modelo con offload parcial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo base (Qwen/Qwen4-35B-A3B) para benchmarks, uso previsto y limitaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 25,0 GB para la parte residente en GPU (expertos INT4 + atencion, DeltaNet, expertos compartidos, vision, MTP y embeddings en BF16), mas el cache KV segun contexto.
- RAM de host: aproximadamente 20,5 GB para la tabla n-gram en FP8 e4m3; unos 41 GB en las variantes BF16.
- GPU recomendadas: 2x RTX 3090 (24 GB) o 2x RTX 4090 para ajustar los 25 GB de pesos; A100 40/80 GB o H100 para mayor contexto y throughput. Una sola GPU de 24 GB no basta para los pesos sin offload.
- Cabe en GPU de consumo: si, en configuracion multi-GPU (por ejemplo, 2x RTX 3090/4090), no en una unica GPU de 24 GB.
- Opciones de despliegue: vLLM con la imagen oficial `vllm/vllm-openai:qwen4` (soporte nativo de `compressed-tensors` pack-quantized y de la ruta FP8 PLE). En `transformers` plano funciona la variante con tabla PLE en BF16; la variante FP8 requiere un runtime que aplique la escala FP8 a la tabla (vLLM), ya que `transformers` no la aplica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16 | 56,8B totales, ~3B activos | no disponible | INT4 W4A16 AWQ + PLE FP8 | apache-2.0 | Hugging Face, 759 descargas |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales, ~3B activos | no disponible | BF16 (113,7 GB) | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B totales, ~3B activos | no disponible | FP8 e4m3 | apache-2.0 | Hugging Face |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16 (bf16-ple) | 56,8B totales, ~3B activos | no disponible | INT4 W4A16 AWQ + PLE BF16 (66,0 GB) | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La variante FP8 de la tabla PLE requiere un runtime que respete `text_config.ple_embedding_dtype = "float8_e4m3fn"`; `transformers` plano no aplica la escala FP8 a esa tabla y la leera mal. En ese caso debe usarse la variante con tabla en BF16.
- La tabla n-gram de unos 20B parametros no se cuantiza a INT4 (es un embedding, no una capa `Linear`) y consume RAM de host, no VRAM; hay que dimensionar el servidor en consecuencia.
- La calibracion AWQ uso solo 256 muestras de ultrachat_200k (227.782 tokens); los expertos sin tokens de calibracion caen a RTN, lo que puede degradar su calidad respecto a una cuantizacion calibrada.
- No hay benchmarks publicados en esta ficha: la calidad real frente al modelo base BF16 no esta cuantificada aqui.
- Idiomas declarados limitados a en, ru y zh; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion y sesgos: heredados del modelo base; no se documentan en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo base para condiciones adicionales de uso aceptable.
- El proceso de cuantizacion se ejecuto en 2x RTX 3090 con 125 GB de RAM; reproducir el `recipe.yaml` requiere hardware similar o superior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16
- Variante tabla PLE BF16 (rama `bf16-ple`): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16/tree/bf16-ple
- Variante n-gram FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-FP8
- Variante n-gram BF16: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-BF16
- Variante simetrica n-gram FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-FP8
- Variante simetrica n-gram BF16: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base en FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Receta oficial de vLLM para Qwen4: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
