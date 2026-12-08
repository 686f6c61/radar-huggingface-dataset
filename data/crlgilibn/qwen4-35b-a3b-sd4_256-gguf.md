# crlgilibn/Qwen4-35B-A3B-SD4_256-GGUF

## Resumen

Qwen4-35B-A3B-SD4_256-GGUF es una cuantizacion personalizada del modelo multimodal Qwen4-35B-A3B (desarrollado por Alibaba Qwen) publicada por el usuario crlgilibn. Se trata de una cuantizacion extrema a 2,36 bits por peso (bpw) que combina un tipo de cuantizacion propio basado en retículos D4 desplazados en 4 dimensiones (GGML_TYPE_SD4_256, type id 44) con una transformada de Hadamard ortogonal de 128 puntos (FWHT-128), aplicada sobre los 32.200 millones de parametros de los expertos MoE.

El objetivo declarado es ejecutar un modelo de 35.900 millones de parametros totales dentro de 12 GB de VRAM (por ejemplo, una RTX 4070) con una ventana de contexto de 32.768 tokens, apoyandose en una tabla n-gram respaldada por SSD. El repositorio ocupa 10,6 GB y el archivo principal pesa 9,9 GiB. La licencia es Apache 2.0, heredada del modelo base.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion agresiva fuera del ecosistema estandar de llama.cpp; por otro, advierte de que requiere un parche propio del runtime, por lo que no es un GGUF convencional utilizable con builds oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (con componentes SSM: `ssm_out`, `ple_conv1d`) |
| Parametros totales | 35.896.231.808 (~35,9B) |
| Parametros activos | ~3B (indicado por el sufijo A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (configuracion medida) |
| Tipos de cuantizacion | SD4_256 + FWHT-128 (2,125 bpw) en expertos MoE; Q4_K en capas sensibles; Q6_K en `output.weight`; Q4_K en `token_embd.weight`; F32 en `ple_conv1d`; media de 2,36 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tipo custom `GGML_TYPE_SD4_256`, type id 44) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con aproximadamente 35,9B parametros totales y unos 3B activos por token. La model card de esta cuantizacion menciona modulos SSM (`ssm_out`, `ple_conv1d`) y capas `hc_*`, lo que sugiere una arquitectura hibrida con componentes de estado recurrente ademas de atencion, aunque la model card no detalla la composicion exacta ni los datos de entrenamiento del modelo original.

La innovacion de esta publicacion es exclusivamente la cuantizacion. Los expertos (`ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`) se cuantizan con SD4_256: 256 puntos antipodales exactos en las cinco primeras capas del retículo D4 mas (0,5)^4, un byte por cada cuatro pesos con escala de bloque FP16 cada 128 pesos, precedido de una transformada de Hadamard de 128 puntos. Las capas sensibles (atencion, `ssm_out`, `ffn_down_shexp`, `hc_*`) se mantienen en Q4_K. La cuantizacion se genero desde Q8_0 sin matriz de importancia (imatrix). No se dispone de informacion sobre el proceso de alineamiento (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento multimodal (pipeline `image-text-to-text`).
- Procesamiento de imagenes y texto combinados, segun el pipeline declarado del modelo base.
- Soporte de conversaciones multi-turno con contexto de 32.768 tokens.
- Capacidades de mezcla de expertos con activacion dispersa (~3B parametros activos).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Uso de tabla n-gram externa (`--ple`) para decodificacion asistida por n-gramas respaldada en SSD.
- Capacidades especificas de tool calling, agentes o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: ejecutar un modelo MoE de ~35,9B en una RTX 4070 de 12 GB con 32K de contexto, gracias a la cuantizacion a 2,36 bpw y a la tabla n-gram en SSD.
- Prototipado de aplicaciones multimodales en estaciones de trabajo modestas: el pipeline image-text-to-text permite experimentar con entrada de imagen y texto sin acceso a GPUs de datacenter.
- Evaluacion de tecnicas de cuantizacion extrema: util como referencia para investigadores que estudian reticulos D4, transformadas de Hadamard y su impacto en calidad frente a Q4_K o Q2_K.
- Despliegue de asistentes conversacionales con contexto largo: los 32.768 tokens permiten mantener historiales extensos en tareas de soporte o analisis documental.
- Servicio local con `llama-server`: la configuracion documentada permite levantar un endpoint compatible con la API de llama.cpp para integracion en herramientas propias.
- Experimentacion con decodificacion asistida por n-gramas: la tabla `--ple` externa permite estudiar el equilibrio entre VRAM y almacenamiento SSD en inferencia.
- Investigacion sobre arquitecturas hibridas MoE/SSM: permite inspeccionar el comportamiento de capas `ssm_out` y `ple_conv1d` en un entorno de recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos medidos son de velocidad en una RTX 4070 (12 GB):

| Metrica | Valor |
|---|---|
| Contexto | 32.768 tokens |
| Velocidad de generacion | 69,6 – 96,1 tok/s (sostenida, sin reallocaciones de grafo) |
| Evaluacion de prompt | ~196 tok/s |
| Configuracion | `-ngl 99`, `-fa on`, cache K/V en q8_0 |

## Requisitos de hardware

- VRAM: disenado para caber en 12 GB (RTX 4070), con contexto de 32K y cache K/V en q8_0.
- GPU recomendadas: RTX 4070 (medido); cualquier GPU con 12 GB o mas deberia poder ejecutarlo, aunque no se han publicado mediciones en otras.
- Almacenamiento: se requiere el archivo principal de 9,9 GiB mas la tabla n-gram `Qwen4-35B-A3B-engram-Q8_0.gguf_file` de 21,76 GB en SSD (0 VRAM).
- Despliegue: exclusivamente `llama.cpp` compilado con `llama-cpp-sd4-256.patch`; no es compatible con builds oficiales, vLLM, TGI, Ollama ni llama.cpp sin parche.
- Memoria de sistema: `token_embd.weight` se mantiene en RAM de CPU (`-ot per_layer_token_embd=CPU`), por lo que se necesita RAM suficiente adicional.
- Throughput: 69,6–96,1 tok/s de generacion y ~196 tok/s de evaluacion de prompt en RTX 4070.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento del modelo base ni de alternativas comparables, y el tipo de cuantizacion es propietario, por lo que no existe una comparacion directa publicada.

## Limitaciones y advertencias

- Requiere un parche propio de llama.cpp (`llama-cpp-sd4-256.patch`); no funciona con el runtime estandar ni con otras herramientas de inferencia.
- La cuantizacion a 2,36 bpw es extremadamente agresiva y no se han publicado evaluaciones de degradacion de calidad frente al modelo original.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.
- Depende de un archivo externo de 21,76 GB en SSD para la tabla n-gram, lo que anade complejidad operativa y latencia de acceso a disco.
- Los idiomas soportados no estan documentados.
- Riesgo de alucinacion y sesgos del modelo base: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks de calidad impide garantizar un rendimiento adecuado en produccion.
- El autor es un usuario individual (crlgilibn), no el equipo oficial de Qwen; conviene tratar la publicacion como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/crlgilibn/Qwen4-35B-A3B-SD4_256-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del parche: https://github.com/crlgilibn/qwn
- Parche de llama.cpp: https://github.com/crlgilibn/qwn/blob/main/patches/llama-cpp-sd4-256.patch
- Tabla n-gram (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
