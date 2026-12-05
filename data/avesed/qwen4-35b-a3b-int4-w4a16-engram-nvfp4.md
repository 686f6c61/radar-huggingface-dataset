# Avesed/Qwen4-35B-A3B-INT4-W4A16-Engram-NVFP4

## Resumen

Qwen4-35B-A3B-INT4-W4A16-Engram-NVFP4 es una cuantizacion de terceros del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Avesed en Hugging Face. Se trata de una variante de precision reducida orientada a despliegue en servidores con GPUs de gama consumer, que combina expertos enrutados en INT4 (AWQ, W4A16) con una tabla de embeddings n-gram en NVFP4. El resultado reduce el peso del repositorio a 37,9 GB frente a los 46,9 GB de la variante con tabla FP8, y libera aproximadamente 11 GB de RAM de host por servidor.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales de imagen a texto, disenado por el equipo Qwen. Esta cuantizacion mantiene intacto el tower de vision y el resto de componentes, y solo altera los FFN de los expertos enrutados y la tabla de embeddings n-gram. La configuracion recomendada por el autor es de 2 GPUs de 24 GB en tensor parallel 2, lo que la hace atractiva para entornos con RTX 3090 o RTX 4090.

La relevancia de esta ficha radica en que demuestra que es posible ejecutar un MoE de gran tamano con contexto largo en hardware de consumo, manteniendo una calidad muy cercana al modelo en BF16. El autor reporta una divergencia KL de 0,117 nats/token frente a BF16 y una tasa de acuerdo top-1 del 90,5%, con resultados de benchmark practicamente identicos a la variante con tabla FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con tower de vision y tabla de embeddings n-gram |
| Parametros totales | 56.823.261.843 |
| Parametros activos | No disponible (el nombre indica 3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | 65.536 tokens en la configuracion de ejemplo (max-model-len 65536); el maximo del modelo base no se detalla |
| Tipos de cuantizacion | INT4 W4A16 con AWQ para expertos enrutados; NVFP4 (E2M1, escala E4M3 por cada 16 valores) para la tabla n-gram |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors; compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con un tower de vision para entrada de imagen y texto. Esta cuantizacion no reentrena el modelo: parte de los pesos oficiales y aplica cuantizacion post-entrenamiento. Los FFN de los expertos enrutados se cuantizan con AWQ, pesos INT4 simetricos con grupo de tamano 32 y observador MSE, en un esquema W4A16 (pesos de 4 bits, activaciones de 16 bits). La tabla de embeddings n-gram se convierte de FP8 a NVFP4 con valores E2M1, una escala E4M3 por cada 16 valores y una escala global FP32 equivalente a la escala FP8 dividida por 6, reflejada como `ple_embedding_dtype: "nvfp4"` en el `config.json`.

El resto de componentes se mantiene tal como se publico, incluido el tower de vision sin cuantizar. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta variante es la conversion de la tabla n-gram a NVFP4, que reduce su peso de 20,5 GB a 11,5 GB y funciona en GPUs Ampere (probado en sm_86) sin necesidad de flags adicionales en vLLM. Ademas, el autor documenta el uso de decodificacion especulativa con MTP (multi-token prediction) K=2, con una longitud media de aceptacion de 2,0 a 2,15.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable, controlado mediante el parser `qwen4` de vLLM.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con tower de vision sin cuantizar.
- Razonamiento matematico: GSM8K del 98,0% en la evaluacion del autor.
- Razonamiento de nivel avanzado: MMLU-Pro del 83,0% y GPQA-Diamond del 86,1% (medido en la variante con tabla FP8).
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con la API OpenAI a traves de vLLM, incluido el parser de razonamiento.
- Decodificacion especulativa mediante MTP para acelerar la generacion.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Despliegue en servidores de 2 GPUs de 24 GB: la configuracion recomendada por el autor permite servir el modelo con 12,0 GiB de pesos por GPU y aproximadamente 430k tokens de KV en cache, adecuado para equipos con RTX 3090 o RTX 4090.
- Atencion al cliente multirround con contexto largo: la ventana de 65.536 tokens permite mantener historiales extensos y documentacion de referencia en la misma conversacion.
- Asistentes con entrada de imagen: el tower de vision sin cuantizar permite procesar capturas, diagramas o documentos escaneados junto con texto.
- Razonamiento matematico y analisis tecnico: el 98,0% en GSM8K y el 83,0% en MMLU-Pro lo hacen util para tareas de calculo y resolucion de problemas estructurados.
- Generacion de codigo y soporte a desarrollo: aunque no se documenta tool calling, el modelo puede integrarse en pipelines de revision o generacion de codigo mediante la API OpenAI de vLLM.
- Investigacion sobre cuantizacion: la publicacion de la receta AWQ + NVFP4 y las metricas de divergencia KL la convierten en una referencia para estudiar el impacto de la cuantizacion en MoE multimodales.
- Procesamiento de documentacion en ingles y chino: el soporte bilingue cubre casos de traduccion tecnica y resumen de documentos en ambos idiomas.

## Benchmarks y rendimiento

Evaluacion realizada por el autor en 2x RTX 3090, tensor parallel 2, vLLM sobre API OpenAI, thinking activado, muestreo con temperatura 1,0, top-p 0,95 y top-k 20.

| Metrica | Tabla FP8 (INT4-W4A16) | Este modelo (NVFP4) |
|---|---:|---:|
| GSM8K (200) | 98,0% | 98,0% |
| MMLU-Pro (500) | 83,0% | 83,0% |
| KL frente a BF16, nats/token (acuerdo top-1) | 0,114 (90,6%) | 0,117 (90,5%) |
| GPQA-Diamond | 86,1% (frente a 86,6% en BF16) | No medido en esta variante |

El autor indica que cualquier perturbacion pequena de Qwen4 cuesta aproximadamente 0,06 nats/token, y que la tabla NVFP4 anade 0,003 nats/token sobre los expertos INT4. La entrada de imagen no fue evaluada.

## Requisitos de hardware

- VRAM estimada: 12,0 GiB de pesos por GPU en la configuracion de 2 GPUs con tensor parallel 2; aproximadamente 430k tokens de KV en cache en ese mismo despliegue.
- GPUs recomendadas: 2x RTX 3090 (probado), 2x RTX 4090; el autor recomienda esta configuracion para 2 GPUs de 24 GB. Funciona en Ampere (sm_86) sin flags adicionales para la tabla NVFP4.
- Cabe en GPU consumer: si, en 2 GPUs de 24 GB. No se documenta un despliegue en una sola GPU consumer.
- RAM de host: la tabla n-gram permanece en RAM de host, aproximadamente 24 GB para el servidor. La opcion `--engram-config '{"cpu_offload": false}'` la mueve a las GPUs (+5,4 GiB por GPU) pero no resulto mas rapida en las pruebas del autor.
- Opciones de despliegue: vLLM con soporte Qwen4 (main posterior a v0.35.0rc1 o imagen `vllm/vllm-openai:qwen4`), con `--trust-remote-code`, `--reasoning-parser qwen4` y decodificacion especulativa MTP.
- Latencia y throughput: decodificacion de un solo stream de aproximadamente 128 tok/s sin MTP y 178-189 tok/s con MTP K=2 (aceptacion media de 2,0-2,15).

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Avesed/Qwen4-35B-A3B-INT4-W4A16-Engram-NVFP4) | 56,8B | 65.536 en configuracion de ejemplo | INT4 W4A16 + NVFP4 | Apache 2.0 | Hugging Face, 0 descargas |
| Avesed/Qwen4-35B-A3B-INT4-W4A16 | No disponible | No disponible | INT4 W4A16 con tabla FP8 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | No disponible | No disponible | BF16 (pesos oficiales) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base documentadas en la informacion proporcionada. No se dispone de datos de benchmarks de modelos alternativos de otros desarrolladores para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni de esta cuantizacion.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de factualidad en la informacion disponible.
- Idiomas soportados limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- La evaluacion de entrada de imagen no se realizo, por lo que el rendimiento multimodal no esta verificado en esta variante.
- GPQA-Diamond solo se midio en la variante con tabla FP8, no en esta.
- Requiere una version de vLLM con soporte Qwen4 (main posterior a v0.35.0rc1 o imagen especifica); versiones anteriores no funcionaran.
- El despliegue necesita aproximadamente 24 GB de RAM de host adicionales para la tabla n-gram, salvo que se active el offload a GPU.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad de la cuantizacion en dominios no evaluados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avesed/Qwen4-35B-A3B-INT4-W4A16-Engram-NVFP4
- Variante con tabla FP8: https://huggingface.co/Avesed/Qwen4-35B-A3B-INT4-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request de soporte Qwen4 en vLLM: https://github.com/vllm-project/vllm/pull/71659
