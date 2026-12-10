# fzkun/mini-qwen4-vl-moe-160m

## Resumen

Mini-Qwen4-VL-MoE-160M es un modelo multimodal vision-lenguaje de muy pequeno tamano desarrollado por el usuario fzkun, construido como extension del modelo de texto `fzkun/mini-qwen4-moe-160m`. Combina un codificador visual SigLIP-Base con un backbone de lenguaje de arquitectura MoE (mezcla de expertos) de 179,89 M de parametros totales y 76,67 M activos, disenado para tareas de image-text-to-text con un coste computacional minimo.

El modelo resuelve el problema de disponer de capacidades vision-lenguaje en entornos con recursos muy limitados: con un repositorio de solo 0,4 GB y un backbone por debajo de los 200 M de parametros, es viable en CPU y en GPUs de consumo basicas. La integracion visual se realiza mediante un proyector MLP que comprime cada imagen a 49 tokens, lo que reduce drasticamente el coste de atencion sobre la entrada visual.

Es relevante ahora como ejemplo de pipeline completo de alineamiento multimodal (etapas 5 y 6 de entrenamiento) sobre una arquitectura MoE de escala mini, con licencia Apache 2.0 y pesos en safetensors. No obstante, se trata de un modelo experimental sin descargas ni validacion externa en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4MoeForCausalLM) + codificador visual SigLIP-Base con proyector MLP |
| Parametros totales | 179,89 M (backbone LLM); codificador visual SigLIP-Base adicional |
| Parametros activos | 76,67 M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone de lenguaje es un transformer con mezcla de expertos (`Qwen4MoeForCausalLM`) de 179,89 M de parametros totales y 76,67 M activos, con aislamiento PLE de los tokens visuales. La parte visual emplea `google/siglip-base-patch16-224` como codificador, seguido de un pixel shuffle 2x2 y un proyector MLP de 2 capas que produce 49 tokens de imagen por cada imagen de entrada, reduciendo la secuencia visual respecto a un parcheado directo.

El entrenamiento se articula en dos etapas documentadas. La etapa 5 (alineamiento VL) usa 180.000 pares del dataset `jingyaogong/minimind-v_dataset` (fichero `pretrain_i2t.parquet`), con una perdida final de 2,7226. La etapa 6 (SFT visual) emplea 120.000 dialogos visuales (`sft_i2t.parquet`) mas un 20 % de SFT de texto puro como replay anti-olvido, alcanzando una perdida final de 2,1170. El autor reporta que 6 de 6 imagenes de evaluacion oficiales fueron reconocidas limpiamente, con `caption_distinct_4` de 0,934 y `text_retention_distinct_4` de 0,930. No se detalla el numero total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto e interaccion conversacional multi-turno (pipeline image-text-to-text).
- Descripcion de imagenes y generacion de captions a partir de entrada visual.
- Dialogo sobre imagenes (visual question answering) segun el SFT visual realizado.
- Capacidades de texto puro preservadas parcialmente mediante replay anti-olvido (20 % del SFT).
- Soporte bilingue chino e ingles.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito.
- No se documenta soporte de audio ni de video.

## Casos de uso

- Descripcion automatica de imagenes en catalogos pequenos: el modelo genera captions a partir de la entrada visual con solo 49 tokens por imagen, adecuado para etiquetado masivo en entornos con CPU.
- Moderacion o triaje visual en el borde: al caber en recursos minimos, puede ejecutarse localmente para clasificar o describir imagenes antes de enviarlas a un modelo mayor.
- Asistente de accesibilidad: generacion de descripciones breves de imagenes para lectores de pantalla en aplicaciones de bajo consumo.
- Prototipado e investigacion educativa: sirve como banco de pruebas reproducible de un pipeline completo de alineamiento vision-lenguaje sobre una arquitectura MoE mini.
- Extraccion de texto en imagenes (OCR ligero): el SFT incluye dialogos visuales y el autor reporta buena retencion de texto, util para tareas simples de lectura de capturas.
- Chat multimodal en dispositivos con GPU de gama baja o CPU: el reducido numero de parametros activos permite inferencia interactiva sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta metricas internas de entrenamiento y evaluacion:

| Metrica | Valor |
|---|---|
| Perdida final etapa 5 (alineamiento VL) | 2,7226 |
| Perdida final etapa 6 (SFT visual) | 2,1170 |
| Imagenes de evaluacion reconocidas | 6/6 |
| caption_distinct_4 | 0,934 |
| text_retention_distinct_4 | 0,930 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para el backbone (179,89 M de parametros), mas el codificador SigLIP-Base; el repositorio completo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es sobredimensionada; el modelo esta pensado para entornos muy limitados.
- Cabe en GPU de consumo y previsiblemente en CPU, dado su tamano.
- Opciones de despliegue: el autor proporciona un script de inferencia (`scripts/eval_vl.py`) en el repositorio de GitHub; no se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables publicados para este modelo. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (vision-lenguaje de escala mini):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mini-Qwen4-VL-MoE-160M | 179,89 M totales / 76,67 M activos | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| SmolVLM-256M | ~256 M | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Moondream2 | ~1,9 B | no disponible en esta ficha | Apache 2.0 | Hugging Face |

Los datos de SmolVLM y Moondream2 se incluyen solo como referencia de categoria; no se han verificado sus especificaciones en la informacion proporcionada y no se dispone de comparacion de rendimiento.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes: no ha sido validado por la comunidad.
- Capacidades limitadas por el reducido tamano (76,67 M de parametros activos); no es adecuado para razonamiento complejo, matematicas o codigo.
- Riesgo elevado de alucinacion en descripciones visuales y en texto generado.
- Soporte unicamente de chino e ingles; no se documenta castellano.
- Longitud de contexto no documentada, lo que dificulta planificar su uso en produccion.
- Solo se evaluo con 6 imagenes oficiales, una muestra demasiado pequena para extraer conclusiones robustas.
- No se documenta soporte de tool calling ni de agentes.
- La licencia Apache 2.0 permite uso comercial, pero la falta de validacion externa desaconseja su uso en produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fzkun/mini-qwen4-vl-moe-160m
- Modelo base de texto: https://huggingface.co/fzkun/mini-qwen4-moe-160m
- Repositorio de codigo e inferencia: https://github.com/fzkun/mini-qwen4
- Codificador visual: https://huggingface.co/google/siglip-base-patch16-224
- Dataset de entrenamiento: https://huggingface.co/datasets/jingyaogong/minimind-v_dataset
