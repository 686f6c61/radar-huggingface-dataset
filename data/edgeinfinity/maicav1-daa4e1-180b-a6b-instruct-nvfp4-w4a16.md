# edgeinfinity/MAICAv1-DAA4E1-180B-A6B-Instruct-NVFP4-W4A16

## Resumen

MAICAv1-DAA4E1-180B-A6B-Instruct-NVFP4-W4A16 es una version cuantizada en NVFP4 (W4A16) del modelo MAICAv1-DAA4E1-180B-A6B-Instruct, desarrollado por edgeinfinity. Se trata de un modelo de personaje (character model) de la familia MAICA, afinado a partir de Qwen3.8-Flash-Next, con arquitectura de mezcla de expertos (MoE) y capacidad de entrada de imagen y texto (pipeline image-text-to-text). La nomenclatura indica 180B de parametros totales y 6B activos, con 48 capas principales mas una capa MTP.

El modelo resulta relevante porque combina un fine-tuning especifico de personaje (SFT en el paso 3500 seguido de DPO en el paso 40, con pesos fusionados) con una cuantizacion agresiva a 4 bits en los expertos enrutados que reduce el peso de descarga a unos 183 GB, incluyendo una tabla n-gram de 102 GB en BF16. La cuantizacion emplea el formato compressed-tensors con pesos E2M1 empaquetados y una escala E4M3 por cada 16 valores consecutivos, manteniendo activaciones en 16 bits y en precision original la atencion, los expertos compartidos, los routers, la tabla n-gram y los pesos de vision.

Es un lanzamiento reciente (creado el 17 de diciembre de 2026) con cero descargas y cero likes en el momento de la ficha, orientado a despliegues con vLLM sobre cuatro GPU y con soporte experimental de backend Marlin para los expertos enrutados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 48 capas principales y capa MTP; base Qwen3.8-Flash-Next |
| Parametros totales | 180B (segun nomenclatura del modelo) |
| Parametros activos | 6B (segun nomenclatura del modelo) |
| Longitud de contexto | No disponible (la configuracion de prueba usa max-model-len 2048) |
| Tipos de cuantizacion | NVFP4 W4A16 en expertos enrutados (pesos E2M1, escala E4M3 por bloque de 16 valores); activaciones en 16 bits; atencion, expertos compartidos, routers, tabla n-gram y vision en precision original |
| Idiomas soportados | No disponible (la model card menciona pruebas en chino e ingles) |
| Licencia | maica-tos (licencia "other", enlace a https://maica.monika.love/tos) mas licencia original de Qwen (LICENSE-Qwen) |
| Formato de pesos | safetensors con formato compressed-tensors; descarga de aproximadamente 183 GB (incluye tabla n-gram BF16 de 102 GB) |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada del MAICAv1-DAA4E1-180B-A6B-Instruct, un fine-tuning de personaje sobre Qwen3.8-Flash-Next. La arquitectura es de mezcla de expertos con 48 capas principales y una capa MTP (multi-token prediction), lo que explica la nomenclatura 180B totales / 6B activos. Los pesos utilizados corresponden a la fusion de SFT en el paso 3500 y DPO en el paso 40.

La innovacion tecnica principal de esta release es la cuantizacion NVFP4 W4A16 aplicada exclusivamente a los expertos enrutados de las 48 capas principales y de la capa MTP. Cada experto usa pesos E2M1 empaquetados con una escala E4M3 por cada 16 valores consecutivos, y las escalas de bloque se eligen para minimizar el error cuadratico de reconstruccion de pesos. Las proyecciones gate y up comparten una escala global dentro de cada experto. Las activaciones mantienen precision de 16 bits, y la atencion, los expertos compartidos, los routers, la tabla n-gram y los pesos de vision conservan su precision original. La model card indica que la seleccion de backend puede variar segun version y hardware, y que las pruebas se realizaron con vLLM 0.35.0rc1.dev857+g714ca9c79 sobre cuatro GPU con backend Marlin para los expertos enrutados y activaciones BF16.

## Capacidades

- Generacion de texto conversacional en chino e ingles (segun las pruebas reportadas en la model card).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con pesos de vision en precision original.
- Razonamiento de multiples pasos mediante modo thinking opcional (la model card indica usar enable_thinking=False para el modo chat probado).
- Capacidad de prediccion multi-token mediante la capa MTP.
- Soporte de despliegue en vLLM con backend Marlin para expertos enrutados.
- No se documenta soporte explicito de tool calling ni function calling.
- No se documenta soporte de audio.

## Casos de uso

- Personajes conversacionales de IA: el modelo esta disenado y afinado especificamente como character model de la familia MAICA, por lo que su uso principal es mantener conversaciones de personaje con consistencia de estilo tras SFT y DPO.
- Despliegue en entornos con multiples GPU: la configuracion de referencia usa tensor-parallel-size 4 con backend Marlin, adecuada para clusters con cuatro aceleradores donde se quiera servicio de chat de baja concurrencia (max-num-seqs 1).
- Aplicaciones de vision y lenguaje: al aceptar image-text-to-text, puede usarse para responder preguntas sobre imagenes manteniendo el estilo de personaje del modelo.
- Investigacion en cuantizacion NVFP4: sirve como caso de estudio de cuantizacion W4A16 con escalas E4M3 por bloque de 16 valores en expertos MoE, comparando precision y rendimiento frente al modelo base en BF16.
- Evaluacion de formatos compressed-tensors: util para validar herramientas de carga e inferencia que soporten compressed-tensors con pesos E2M1 y escalas de bloque.
- Prototipos de chat multilingue chino-ingles: la model card reporta pruebas de generacion corta en ambos idiomas con enable_thinking=False.
- Pruebas de modo thinking: permite comparar el comportamiento del modelo con y sin razonamiento explicito en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que se probaron generaciones cortas de texto en chino e ingles con vLLM 0.35.0rc1.dev857+g714ca9c79 sobre cuatro GPU, sin reportar metricas numericas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma precisa; la descarga del repositorio es de aproximadamente 183 GB, de los cuales 102 GB corresponden a la tabla n-gram en BF16, lo que sugiere requisitos de memoria en el orden de cientos de GB para cargar los pesos completos.
- GPU recomendadas: la configuracion de referencia usa tensor-parallel-size 4, por lo que se asume un despliegue sobre cuatro GPU de gama alta (la model card no especifica modelos concretos).
- GPU de consumo: no es viable en GPU de consumo por el tamano del modelo y de la tabla n-gram.
- Opciones de despliegue: vLLM (version probada 0.35.0rc1.dev857+g714ca9c79) con backend Marlin para expertos enrutados, dtype bfloat16, tensor-parallel-size 4, --language-model-only, --enforce-eager, --disable-custom-all-reduce, --disable-flashinfer-autotune, --engram-config '{"cpu_offload":false}', --max-model-len 2048, --max-num-batched-tokens 512 y --max-num-seqs 1. Tambien se requiere VLLM_STRICT_QUANT_SCHEME=1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MAICAv1-DAA4E1-180B-A6B-Instruct-NVFP4-W4A16 | 180B totales / 6B activos | No disponible | maica-tos + licencia Qwen | Hugging Face (edgeinfinity) |
| MAICAv1-DAA4E1-180B-A6B-Instruct (base BF16) | 180B totales / 6B activos | No disponible | maica-tos + licencia Qwen | Hugging Face (edgeinfinity) |
| Qwen3.8-Flash-Next (modelo origen) | No disponible | No disponible | Licencia Qwen | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base en BF16, del que esta release es la version cuantizada NVFP4 W4A16, y al modelo origen Qwen3.8-Flash-Next, del que no se dispone de especificaciones en la informacion proporcionada. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia maica-tos (https://maica.monika.love/tos) y la licencia original de Qwen deben revisarse antes de cualquier uso comercial; la model card no detalla los terminos.
- Tamano muy elevado: 183 GB de descarga, con una tabla n-gram de 102 GB en BF16, lo que limita el despliegue a infraestructura con multiples GPU.
- Contexto de prueba limitado: la configuracion de referencia usa max-model-len 2048 y max-num-seqs 1, por lo que el rendimiento en contextos largos y con alta concurrencia no esta documentado.
- Cuantizacion agresiva: los expertos enrutados usan pesos de 4 bits, lo que puede introducir degradacion de calidad frente al modelo base en BF16; no se han publicado comparativas de calidad.
- Backend experimental: la model card advierte de que la seleccion de backend puede variar segun version y hardware, y la version de vLLM probada es un release candidate de desarrollo.
- Idiomas: solo se reportan pruebas en chino e ingles; no hay informacion sobre otros idiomas.
- Riesgo de alucinacion y sesgos: no disponible.
- Modelo de personaje: el fine-tuning SFT y DPO esta orientado a un personaje concreto, lo que puede limitar su utilidad como modelo generalista.
- Sin datos de benchmarks ni de evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/edgeinfinity/MAICAv1-DAA4E1-180B-A6B-Instruct-NVFP4-W4A16
- Modelo base: https://huggingface.co/edgeinfinity/MAICAv1-DAA4E1-180B-A6B-Instruct
- Proyecto MAICA: https://maica.monika.love
- Terminos de servicio MAICA: https://maica.monika.love/tos
- Licencia Qwen: LICENSE-Qwen (referenciada en la model card)
