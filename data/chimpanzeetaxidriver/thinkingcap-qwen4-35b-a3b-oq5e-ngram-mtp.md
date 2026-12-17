# chimpanzeetaxidriver/ThinkingCap-Qwen4-35B-A3B-oQ5e-ngram-mtp

## Resumen

ThinkingCap-Qwen4-35B-A3B-oQ5e-ngram-mtp es un checkpoint cuantizado en formato MLX derivado de una arquitectura Qwen4 MoE (mezcla de expertos) de aproximadamente 35.038B parametros logicos en el modelo de lenguaje, publicado por el usuario chimpanzeetaxidriver. El autor lo ha generado con la herramienta oQ (oMLX v0.8.6rc2) aplicando cuantizacion de precision mixta, con un promedio efectivo de 5,833 bits por peso excluyendo la tabla de embeddings N-gram, o 9,497 bits por peso para el checkpoint completo.

El checkpoint incorpora tres componentes adicionales sobre el modelo de lenguaje: una tabla de embeddings N-gram de 20.480B de pesos logicos (38,148 GiB en almacenamiento), un modulo de vision de 0.447B y una cabeza MTP (multi-token prediction) de 0.859B. El nombre del repositorio sugiere la presencia de decodificacion especulativa mediante MTP y un mecanismo N-gram, si bien la model card no describe su funcionamiento.

Su relevancia es limitada en el momento de la publicacion: el repositorio no tiene descargas ni likes registrados, no declara licencia ni idiomas, y la informacion disponible se limita a la distribucion de bits de la cuantizacion. Es un artefacto experimental de cuantizacion para el ecosistema MLX (Apple Silicon), no un modelo base documentado con resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mezcla de expertos), segun el tag `qwen4_moe`; detalles internos no disponibles |
| Parametros totales | 56.823B logicos en el checkpoint completo; 35.038B en el modelo de lenguaje |
| Parametros activos | Prefijo del ID "35B-A3B" sugiere aproximadamente 3B activos; no disponible en la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 5-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, I64 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | MLX (safetensors), libreria `mlx`; tamano del repo 67,5 GB (62,825 GiB efectivos) |

Distribucion de bits declarada por el autor:

| Formato de almacenamiento | Pesos logicos | Porcentaje | Almacenamiento | Bits/peso efectivos |
|---|---|---|---|---|
| Affine 5-bit, grupo 64 | 33.018B | 58,106% | 21,141 GiB | 5,50 |
| Affine 6-bit, grupo 64 | 0.690B | 1,214% | 0,522 GiB | 6,50 |
| Affine 8-bit, grupo 128 | 0.129B | 0,227% | 0,124 GiB | 8,25 |
| Affine 8-bit, grupo 64 | 2.036B | 3,584% | 2,015 GiB | 8,50 |
| BF16 | 20.950B | 36,869% | 39,023 GiB | 16,00 |
| I64 | 0.000B | 0,000% | 0,000 GiB | 64,00 |
| Total | 56.823B | 100% | 62,825 GiB | 9,497 |

Desglose por componente:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 35.038B | 24,993 GB / 23,276 GiB |
| Embeddings N-gram | 20.480B | 40,961 GB / 38,148 GiB |
| Vision | 0.447B | 0,893 GB / 0,832 GiB |
| Cabeza MTP | 0.859B | 0,611 GB / 0,569 GiB |
| Total | 56.823B | 67,457 GB / 62,825 GiB |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna mas alla de las etiquetas `qwen4_moe`, `mtp` y `ngram`. Por el identificador Qwen4 MoE y el sufijo "35B-A3B" cabe esperar un transformer de mezcla de expertos con aproximadamente 35B parametros totales y unos 3B activos por token, pero no hay informacion oficial en el repositorio que lo confirme ni que detalle el numero de expertos, la top-k de enrutamiento o el tipo de atencion.

El checkpoint incorpora una tabla de embeddings N-gram de 20.480B de pesos logicos (mas de un tercio del total) almacenada en BF16, lo que domina el tamano del repositorio: 38,148 GiB de los 62,825 GiB totales. Tambien incluye una cabeza MTP (multi-token prediction) de 0.859B parametros, tecnica habitual para decodificacion especulativa, y un modulo de vision de 0.447B parametros. El autor no describe en la model card como se combinan estos componentes en inferencia ni que datos se usaron para el entrenamiento original del modelo base.

La cuantizacion se realizo con oQ (oMLX v0.8.6rc2), con precision mixta: la mayor parte de los pesos del modelo de lenguaje se almacena en affine 5-bit grupo 64 (33.018B pesos logicos), mientras que un 36,869% de los pesos logicos permanece en BF16. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: capacidades esperables de un modelo Qwen4 MoE, aunque no documentadas en la model card.
- Vision: el checkpoint incluye un modulo de vision de 0.447B parametros, lo que sugiere soporte multimodal imagen-texto; no hay detalles sobre resolucion, tareas ni formato de entrada.
- Decodificacion especulativa: la cabeza MTP de 0.859B parametros esta disenada para prediccion multi-token, lo que en principio acelera la generacion.
- Mecanismo N-gram: la tabla de embeddings N-gram de 20.480B parametros apunta a un esquema de recuperacion o mejora de prediccion basado en n-gramas; su funcion exacta no esta documentada.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido ("thinking"): no disponible; el nombre "ThinkingCap" sugiere su presencia, pero no hay confirmacion en la documentacion.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion de 5 bits estan orientados a ejecucion en Macs con chips de la serie M; el checkpoint completo ocupa 62,825 GiB, por lo que requiere un equipo con memoria unificada de 64 GB o superior.
- Prototipado de decodificacion especulativa: la cabeza MTP incluida permite experimentar con prediccion multi-token y medir la aceleracion frente a decodificacion autoregresiva estandar en el framework MLX.
- Investigacion sobre embeddings N-gram: la tabla de 20.480B parametros es un objeto de estudio en si mismo para analizar como un mecanismo N-gram complementa a un transformer MoE en tareas de generacion.
- Evaluacion de cuantizacion de precision mixta: el checkpoint sirve como caso practico para comparar la perdida de calidad de una cuantizacion oQ de 5-8 bits frente al modelo base en BF16, dado que el autor publica la distribucion exacta de bits por capa.
- Experimentos de vision-lenguaje: el modulo de vision de 0.447B parametros permite probar tareas de descripcion de imagenes o respuesta visual en local, aunque sin garantias de calidad documentadas.
- Base para ajuste fino o destilacion: al estar en safetensors y con licencia no declarada, su uso en produccion requiere primero verificar los terminos del modelo original Qwen4; en investigacion puede servir como punto de partida para LoRA sobre el modelo de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el checkpoint completo ocupa 62,825 GiB (67,457 GB), por lo que se necesita al menos 64 GB de memoria unificada en Apple Silicon para cargarlo en MLX; el modelo de lenguaje solo ocupa 23,276 GiB, pero los embeddings N-gram de 38,148 GiB dominan el requisito.
- GPU recomendadas: chips Apple M-series con 64 GB o mas de memoria unificada (M2 Ultra, M3 Ultra, M4 Max con 64-128 GB). En GPU NVIDIA no es directamente ejecutable con MLX; requeriria conversion a otro formato.
- Cabe en GPU de consumo: no en RTX 4090 (24 GB) ni en GPUs consumer de 32 GB, dado el tamano del checkpoint completo. El modelo de lenguaje aislado (23,276 GiB) quedaria justo en el limite de una RTX 4090, pero el checkpoint publicado no esta en formato compatible con CUDA.
- Opciones de despliegue: MLX (libreria declarada), oMLX v0.8.6rc2 para la cuantizacion; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato MLX no es compatible directamente con ellos sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el checkpoint deriva de una arquitectura Qwen4 MoE de aproximadamente 35B parametros totales y unos 3B activos, categoria en la que existen alternativas como Qwen3-30B-A3B o Mixtral 8x7B, pero no hay resultados que permitan compararlos con este checkpoint cuantizado.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-oQ5e-ngram-mtp | 56,823B logicos (35,038B LM) | No disponible | No disponible | MLX safetensors | Hugging Face, 0 descargas |
| Qwen3-30B-A3B | No disponible en esta ficha | No disponible | No disponible | No disponible | No disponible |
| Mixtral 8x7B | No disponible en esta ficha | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al no haber model card del modelo base ni evaluaciones, no se puede caracterizar el comportamiento del modelo.
- Riesgo de alucinacion: no evaluado; la cuantizacion agresiva a 5 bits en el 58% de los pesos logicos puede degradar la fidelidad factual respecto al modelo original, pero no hay mediciones que lo confirmen.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados.
- Licencia: no disponible. Antes de cualquier uso comercial es imprescindible verificar la licencia del modelo Qwen4 original y los terminos de la cuantizacion oQ.
- Tamano del repositorio: 67,5 GB, con 38,148 GiB dedicados solo a la tabla de embeddings N-gram; esto limita el despliegue a equipos con 64 GB o mas de memoria unificada.
- Formato: MLX es exclusivo de Apple Silicon; no hay pesos GGUF ni safetensors en formato estandar para CUDA, lo que restringe su uso a ese ecosistema salvo conversion.
- Madurez: el repositorio tiene 0 descargas y 0 likes, fue creado y actualizado el mismo dia (17 de diciembre de 2026) y no incluye documentacion de uso, ejemplos de inferencia ni resultados de evaluacion.
- Parametros activos: el sufijo "A3B" sugiere unos 3B activos, pero no esta verificado en la model card; no se deben sacar conclusiones de rendimiento a partir de ese dato.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/ThinkingCap-Qwen4-35B-A3B-oQ5e-ngram-mtp
- Repositorio de la herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
