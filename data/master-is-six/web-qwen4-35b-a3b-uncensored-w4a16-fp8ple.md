# master-is-six/Web-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE

## Resumen

Web-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE es una compilacion cuantizada del modelo multimodal master-is-six/Web-Qwen4-35B-A3B-Uncensored, publicado por el usuario master-is-six. Se trata de una variante "abliterated" y "uncensored" de un modelo de la familia Qwen4 con arquitectura MoE (mezcla de expertos), orientada a tareas de imagen-texto-a-texto, es decir, con capacidad de vision. El repositorio contiene los pesos en formato safetensors con cuantizacion W4A16-INT4 mediante compressed-tensors, complementada con una tabla PLE (Engram) en FP8 E4M3.

La relevancia de esta ficha radica en su empaquetado para despliegue en servidores vLLM y SGLang, con un peso total declarado de 42,59 GiB, de los cuales unos 22 GiB corresponden a pesos activos del modelo y unos 20,5 GiB a la tabla FP8 Engram/PLE que puede descargarse a NVMe o RAM. Segun la model card, esto permite ejecutarlo en una unica RTX 5090 de 32 GB o en dos RTX 3090/4090 de 24 GB con tensor-parallel de 2.

El modelo base declara 56.823.261.843 parametros totales en safetensors (unos 56,8 mil millones), aunque el nombre comercial hace referencia a "35B-A3B", lo que sugiere un modelo MoE con aproximadamente 35 mil millones de parametros y unos 3 mil millones activos por token. La licencia es Apache 2.0. No se dispone de informacion sobre los idiomas soportados ni de resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe) con vision tower, atencion, Linear-Attn/SSM, shared experts, routers, hyper-connections y MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); denominacion comercial 35B-A3B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16-INT4 (compressed-tensors, pack-quantized, group_size=32, busqueda de escalas BF16 optima por MSE) + FP8 E4M3 para tabla PLE; columna vertebral critica en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de la familia Qwen4, con un torre de vision (vision tower) y componentes de atencion hibridos que la model card denomina "Linear-Attn/SSM", ademas de shared experts, routers, hyper-connections y un modulo MTP (multi-token prediction) fechado el 2026-12-07. La variante aqui descrita aplica una "abliteration" optimizada de baja distorsion seguida de un post-entrenamiento multi-etapa completo, segun indica el autor. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica principal de este repositorio es la cuantizacion: se aplica W4A16-INT4 con compressed-tensors sobre las proyecciones de los expertos (31.488 proyecciones cuantizadas), manteniendo en BF16 las partes criticas (vision tower 333/333, atencion, Linear-Attn/SSM, shared experts, routers, hyper-connections, embed_tokens, lm_head y MTP). La tabla PLE/Engram se almacena en FP8 E4M3 y puede descargarse a disco. El autor declara una integridad de cuantizacion verificada con coseno minimo de dequantizacion por capa de 0,995202, un RMSE relativo maximo de 0,09784 y cero valores NaN/Inf en las 31.488 proyecciones cuantizadas.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4.
- Procesamiento multimodal imagen-texto-a-texto (pipeline image-text-to-text), con torre de vision conservada en BF16.
- Razonamiento multi-paso y soporte de agentes, segun la orientacion del modelo base.
- Capacidad de tool calling / function calling: no confirmada explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo "uncensored" y "abliterated": el autor indica que se ha reducido el alineamiento de rechazo, lo que afecta al comportamiento del modelo ante peticiones sensibles.
- Soporte de decodificacion con MTP (multi-token prediction) integrado en el modelo base.
- Compatibilidad declarada con vLLM y SGLang, incluyendo endpoints compatibles.

## Casos de uso

- Despliegue de inferencia multimodal en hardware de consumo: gracias al empaquetado W4A16 con offload de la tabla Engram a NVMe, el modelo puede servirse en una RTX 5090 de 32 GB o en dos RTX 3090/4090 con tensor-parallel de 2, lo que permite montar un servidor de vision-lenguaje local sin GPUs de centro de datos.
- Procesamiento de documentos con imagenes: al conservar la torre de vision en BF16, es adecuado para tareas de extraccion de informacion de capturas, formularios o diagramas combinadas con generacion de texto.
- Investigacion sobre alineamiento y abliteration: al ser una variante "uncensored", sirve para estudiar el efecto de la eliminacion de capas de rechazo sobre el comportamiento del modelo y su calidad general.
- Evaluacion de tecnicas de cuantizacion: el repositorio documenta metricas de integridad (coseno de dequantizacion, RMSE relativo), por lo que es util como caso de estudio para comparar W4A16-INT4 con FP8 en modelos MoE multimodales.
- Servicio de chat multi-turno con contexto largo: si el modelo base soporta ventanas de contexto amplias (no confirmado en esta ficha), podria emplearse en atencion al cliente o asistentes conversacionales; conviene verificar la longitud de contexto antes de producción.
- Prototipado de agentes con vision: combinando el pipeline image-text-to-text con el soporte de vLLM/SGLang, se puede integrar en pipelines de agentes que reciben imagenes y ejecutan acciones, siempre que se valide el soporte real de tool calling.
- Fine-tuning ligero o adaptacion posterior: al estar en formato compressed-tensors compatible con vLLM y SGLang, puede servir como base cuantizada para experimentos de despliegue, aunque el reentrenamiento sobre pesos INT4 es limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 42,59 GiB totales declarados por el autor, de los cuales ~22 GiB son pesos activos y ~20,5 GiB corresponden a la tabla FP8 Engram/PLE descargable a NVMe o RAM.
- GPU recomendadas: 1x RTX 5090 (32 GB) o 1x RTX PRO 6000 con offload de Engram a disco; 2x RTX 3090 o 2x RTX 4090 (24 GB) con tensor-parallel de 2.
- Cabe en GPU de consumo: si, en las configuraciones anteriores segun la model card.
- Opciones de despliegue: vLLM (con `--engram-config '{"disk_offload": true}'`) y SGLang; el repositorio declara compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE | 56,8B totales (35B-A3B comercial) | no disponible | Apache 2.0 | Hugging Face |
| master-is-six/Web-Qwen4-35B-A3B-Uncensored (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas Qwen4 MoE de la misma familia | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de especificaciones de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una variante "uncensored" y "abliterated": el autor ha reducido deliberadamente el alineamiento de rechazo, lo que puede producir contenido inapropiado, sesgado o danino. No es recomendable para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en esta informacion.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento en produccion.
- La cuantizacion W4A16-INT4 introduce perdida de precision (RMSE relativo maximo declarado de 0,09784); aunque el autor reporta integridad verificada, el rendimiento real puede diferir del modelo en BF16.
- El despliegue requiere `--trust-remote-code` y la opcion de offload de Engram a disco, lo que anade complejidad operativa y dependencia de la velocidad de NVMe.
- Aunque la licencia es Apache 2.0, el uso comercial debe evaluarse con cautela dado el caracter "uncensored" del modelo y la ausencia de garantias del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del funcionamiento declarado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Modelo base: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
