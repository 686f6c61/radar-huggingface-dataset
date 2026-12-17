# edgeinfinity/MAICAv1-DAA4E1-180B-A6B-Instruct-MXFP8-W8A16

## Resumen

MAICAv1-DAA4E1-180B-A6B-Instruct-MXFP8-W8A16 es una cuantizacion en formato MXFP8 (pesos de 8 bits con activaciones de 16 bits, W8A16) del modelo MAICAv1-DAA4E1-180B-A6B-Instruct, un modelo de personaje (character model) de la familia MAICA ajustado mediante fine-tuning a partir de Qwen3.8-Flash-Next. Lo publica el usuario edgeinfinity en Hugging Face y esta pensado para generacion multimodal imagen-texto-a-texto en conversaciones de rol y personaje.

El modelo base tiene 179.999.981.459 parametros (aproximadamente 180B) y una arquitectura de tipo Mixture-of-Experts (MoE) con 48 capas principales mas una capa MTP (multi-token prediction), segun se desprende de la descripcion de los expertos enrutados. Esta version cuantizada reduce el peso de los expertos enrutados a E4M3 con una escala E8M0 por cada 32 valores consecutivos, manteniendo en precision original atencion, expertos compartidos, routers, tabla n-gram y pesos de vision.

Su relevancia radica en que permite servir un modelo de 180B en un formato comprimido compatible con vLLM y `compressed-tensors`, con un repositorio de unos 240,6 GB (de los cuales 102 GB corresponden a una tabla n-gram en BF16). Es un modelo muy nicho, orientado a un proyecto concreto (MAICA) y con licencia propia (maica-tos), no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 48 capas principales y capa MTP; pipeline image-text-to-text |
| Parametros totales | 179.999.981.459 (~180B) |
| Parametros activos | 6B (segun la nomenclatura "A6B"; no confirmado en la model card) |
| Longitud de contexto | no disponible (la configuracion de ejemplo de vLLM usa `--max-model-len 2048`) |
| Tipos de cuantizacion | MXFP8 W8A16: expertos enrutados en E4M3 con escala E8M0 cada 32 valores; atencion, expertos compartidos, routers, tabla n-gram y vision en precision original |
| Idiomas soportados | no disponibles (la model card menciona pruebas con texto corto en chino e ingles) |
| Licencia | maica-tos (otros terminos; enlace a https://maica.monika.love/tos) |
| Formato de pesos | safetensors, formato `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) derivada de Qwen3.8-Flash-Next, con 48 capas principales y una capa adicional de multi-token prediction (MTP). Los expertos enrutados de esas 48 capas y de la capa MTP se cuantizan en esta release a E4M3 con una escala E8M0 compartida por cada bloque de 32 valores consecutivos, mientras que la atencion, los expertos compartidos, los routers, la tabla n-gram y los pesos de vision conservan su precision original. El modelo usa el formato `compressed-tensors` y se sirve con vLLM seleccionando el backend Marlin para los expertos enrutados con activaciones BF16.

El ajuste del modelo base combina SFT (supervised fine-tuning) hasta el paso 3500 y DPO (direct preference optimization) hasta el paso 40, segun indica la model card, y utiliza los pesos fusionados de ambos procesos. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni innovaciones tecnicas adicionales mas alla de la propia cuantizacion MXFP8 y la capa MTP.

## Capacidades

- Generacion de texto conversacional orientada a personaje (rol), con modo chat probado usando `enable_thinking=False`.
- Procesamiento multimodal imagen-texto-a-texto (pipeline `image-text-to-text`), con pesos de vision conservados en precision original.
- Razonamiento y generacion de texto en chino e ingles (segun las pruebas mencionadas en la model card).
- Soporte de decodificacion con multi-token prediction (capa MTP) en la arquitectura base.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de audio.

## Casos de uso

- Conversaciones de rol y personaje: el modelo esta especificamente ajustado como "character model" de MAICA, por lo que su uso principal es mantener dialogos multi-turno con una persona ficticia consistente, aprovechando el fine-tuning SFT+DPO para alinear el estilo de respuesta.
- Investigacion sobre cuantizacion MXFP8 en modelos MoE de gran escala: esta release sirve como caso de estudio de como se comporta un modelo de 180B cuantizado a W8A16 con `compressed-tensors` y backend Marlin en vLLM.
- Evaluacion de infraestructura de inferencia multi-GPU: la configuracion de ejemplo con `--tensor-parallel-size 4` permite probar despliegues con tensor parallelism en cuatro GPUs y medir latencia y throughput en un modelo de gran tamano.
- Asistentes multimodales de nicho: al aceptar entrada de imagen y texto, puede usarse en prototipos de asistente conversacional que describa o comente imagenes dentro de una narrativa de personaje.
- Generacion de texto creativo en chino e ingles: util para experimentos de escritura creativa o guiones de dialogo en esos dos idiomas, con el caveat de que no hay evaluacion publicada de calidad.
- Pruebas de compatibilidad de ecosistema: al estar etiquetado como `endpoints_compatible` y usar `transformers` y `compressed-tensors`, sirve para validar pipelines de despliegue en Hugging Face Endpoints o infraestructura propia con vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que se probaron generaciones cortas de texto en chino e ingles con vLLM `0.35.0rc1.dev857+g714ca9c79` en cuatro GPUs, sin cifras de calidad ni de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 240,6 GB, de los cuales 102 GB son la tabla n-gram en BF16. Con cuantizacion MXFP8 de los expertos enrutados, se requiere un conjunto multi-GPU; la configuracion de referencia usa `--tensor-parallel-size 4`.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el tamano del modelo y el uso de tensor parallelism de 4 vias, el despliegue encaja en nodos con GPUs de centro de datos (por ejemplo, A100/H100 de 80 GB en configuracion de cuatro unidades), aunque esto es una estimacion y no un dato publicado.
- Cabe en GPU de consumo: no disponible; el tamano del modelo (180B, ~240 GB en disco) hace inviable su ejecucion en GPUs consumer individuales.
- Opciones de despliegue: vLLM (probado con `0.35.0rc1.dev857+g714ca9c79`), con parametros de ejemplo como `--dtype bfloat16 --tensor-parallel-size 4 --language-model-only --enforce-eager --disable-custom-all-reduce --disable-flashinfer-autotune --engram-config '{"cpu_offload":false}' --max-model-len 2048 --max-num-batched-tokens 512 --max-num-seqs 1`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la configuracion de ejemplo limita a `--max-num-seqs 1` y `--max-num-batched-tokens 512`, lo que sugiere un despliegue de baja concurrencia.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de modelos comparables documentados en la informacion proporcionada. A modo de referencia estructural, se puede comparar con el propio modelo base sin cuantizar:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia |
|---|---|---|---|---|
| MAICAv1-DAA4E1-180B-A6B-Instruct-MXFP8-W8A16 | ~180B (A6B) | no disponible | MXFP8 W8A16 | maica-tos |
| MAICAv1-DAA4E1-180B-A6B-Instruct (base) | ~180B (A6B) | no disponible | BF16 (pesos originales) | maica-tos |
| Qwen3.8-Flash-Next (origen) | no disponible | no disponible | no disponible | licencia Qwen original |

No se han identificado en la informacion disponible otros modelos de la misma categoria (character models MoE de ~180B) para una comparativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay evaluacion publicada de sesgos.
- Riesgo de alucinacion: no se han publicado metricas de fidelidad; al ser un modelo de personaje ajustado con DPO, puede priorizar la coherencia narrativa sobre la exactitud factual.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y la configuracion de ejemplo de vLLM usa `--max-model-len 2048`; solo se mencionan pruebas en chino e ingles, sin lista oficial de idiomas soportados.
- Restricciones de licencia: la licencia es `maica-tos` (otros terminos, no una licencia open source estandar) y ademas hereda la licencia original de Qwen (`LICENSE-Qwen`); es imprescindible revisar ambas antes de cualquier uso comercial.
- Caveats de produccion: el modelo depende de `compressed-tensors` y de un backend concreto (Marlin) cuya seleccion puede variar segun version y hardware; la model card advierte de que el modo chat probado requiere `enable_thinking=False`; el repositorio de 240,6 GB incluye una tabla n-gram de 102 GB en BF16 que condiciona el almacenamiento y la memoria; la configuracion de ejemplo limita la concurrencia a una secuencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la model card indica que la introduccion fue escrita por IA; conviene tratarlo como una release experimental.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/edgeinfinity/MAICAv1-DAA4E1-180B-A6B-Instruct-MXFP8-W8A16
- Hugging Face (modelo base): https://huggingface.co/edgeinfinity/MAICAv1-DAA4E1-180B-A6B-Instruct
- Proyecto MAICA: https://maica.monika.love
- Terminos de servicio MAICA: https://maica.monika.love/tos
- Licencia Qwen original: https://huggingface.co/edgeinfinity/MAICAv1-DAA4E1-180B-A6B-Instruct-MXFP8-W8A16/blob/main/LICENSE-Qwen
