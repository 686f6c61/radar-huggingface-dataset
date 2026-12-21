# allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp

## Resumen
NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp es una cuantizacion mixta en formato MLX de un modelo de la familia Mistral Large 5, publicada por el usuario allenfp20 en Hugging Face. El checkpoint combina pesos de un modelo de lenguaje de 95.192B parametros logicos (etiquetado como A7B, lo que sugiere una arquitectura de mezcla de expertos con unos 7B parametros activos), un modulo de vision de 1.670B parametros y una cabeza MTP (multi-token prediction) de 3.300B parametros, sumando 100.162B parametros logicos en total.

La relevancia de esta publicacion es practica: aplica cuantizacion mixta de precision (oQ, mediante oMLX v0.8.6rc2) para reducir un modelo de ~100B parametros a 48.763 GiB de almacenamiento con un promedio efectivo de 4.182 bits por peso, lo que permite ejecutarlo en hardware Apple Silicon con memoria unificada. La distribucion de bits es heterogenea: el 47.6% de los pesos se guarda en 3 bits afines (grupo 64), el 48.2% en MXFP4 (grupo 32), y solo un 1.7% en BF16 y un 1.5% en 8 bits, reservando mayor precision para capas sensibles.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye model card descriptiva del modelo base, licencia declarada ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (inferida de la nomenclatura A7B); familia mistral_large5; incluye modulo de vision y cabeza MTP |
| Parametros totales | 100.162B logicos (95.192B LM + 1.670B vision + 3.300B MTP) |
| Parametros activos | Aproximadamente 7B (segun la nomenclatura A7B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 3-bit (grupo 64), affine 4-bit (grupo 64), MXFP4 (grupo 32), affine 6-bit (grupo 64), affine 8-bit (grupo 64), BF16 y FP32; promedio efectivo 4.182 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento
La informacion disponible solo describe el proceso de cuantizacion, no el entrenamiento del modelo base. El checkpoint deriva de un modelo de la familia Mistral Large 5 con arquitectura de mezcla de expertos (la etiqueta A7B indica parametros activos de ~7B sobre un total de ~95B en el LM). El modulo de vision de 1.670B parametros confirma capacidad multimodal, y la cabeza MTP de 3.300B parametros sugiere soporte de decodificacion especulativa mediante prediccion multi-token.

La cuantizacion se realizo con oQ (oMLX v0.8.6rc2), una tecnica de precision mixta que asigna distintos formatos segun la sensibilidad de cada tensor: 47.708B parametros en affine 3-bit grupo 64 (19.439 GiB), 48.318B en MXFP4 grupo 32 (23.906 GiB), 0.805B en affine 6-bit (0.609 GiB), 1.549B en affine 8-bit (1.533 GiB) y 1.750B en BF16 (3.259 GiB). No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento, heredadas del modelo base Mistral Large 5 (no detalladas en la model card).
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 1.670B parametros, lo que indica soporte de entrada de imagenes.
- Prediccion multi-token (MTP): la cabeza dedicada de 3.300B parametros habilita decodificacion especulativa para acelerar la generacion.
- Ejecucion en Apple Silicon mediante MLX, con soporte de cuantizacion mixta de bajo bit.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso
- Inferencia local en Mac con memoria unificada: el checkpoint ocupa 48.763 GiB, por lo que puede cargarse en equipos Apple Silicon de 64 GB o mas (por ejemplo, Mac Studio M2 Ultra o M3 Ultra) usando MLX, sin depender de GPU dedicada.
- Experimentacion con cuantizacion mixta: util para investigar el impacto de asignar 3 bits, MXFP4 y BF16 a distintos tensores de un modelo de ~100B parametros, comparando calidad frente a cuantizaciones uniformes.
- Aceleracion de generacion con MTP: la cabeza de prediccion multi-token permite implementar decodificacion especulativa en pipelines MLX para reducir la latencia por token en tareas de generacion larga.
- Prototipado multimodal en local: el modulo de vision integrado permite probar tareas de descripcion de imagenes o analisis visual en entornos sin conexion a la nube.
- Evaluacion de modelos MoE de gran tamano en entornos con recursos limitados: al activar solo ~7B parametros por token (segun la nomenclatura), el coste computacional por token es mucho menor que el de un modelo denso de 95B, lo que facilita benchmarks comparativos.
- Base para destilacion o ajuste fino ligero: el checkpoint cuantizado sirve como referencia para validar tecnicas de recuperacion de calidad (por ejemplo, ajuste de capas en BF16) antes de invertir en el modelo completo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Almacenamiento: el repositorio ocupa 52.4 GB; el checkpoint en memoria requiere 48.763 GiB (52.359 GB) segun la model card.
- VRAM/memoria unificada estimada para inferencia: al menos ~49 GiB solo para pesos; con cache KV y overhead, se recomienda un equipo con 64 GB de memoria unificada o mas.
- GPU recomendadas: hardware Apple Silicon con MLX (Mac Studio M2 Ultra/M3 Ultra de 64 GB o 128 GB, MacBook Pro M3 Max de 64 GB o 128 GB). En GPU NVIDIA no es directamente ejecutable sin conversion de formato.
- Cabe en consumer GPU: no en GPUs de consumo con 24 GB o menos; requiere memoria unificada de gama alta en Apple Silicon.
- Opciones de despliegue: MLX (libreria nativa del checkpoint) y oMLX; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, dado el formato MLX y la cuantizacion mixta propietaria.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp | 100.162B logicos (~7B activos) | no disponible | MLX safetensors, cuantizacion mixta ~4.18 bits/peso | no disponible | Hugging Face, 0 descargas |
| Modelo base Mistral Large 5 (referencia) | ~95B LM + vision + MTP | no disponible | safetensors BF16/FP16 | no disponible | no disponible en la informacion |
| Cuantizaciones GGUF equivalentes de modelos MoE ~100B | ~100B logicos | no disponible | GGUF Q3/Q4 | depende del modelo base | ampliamente disponible en Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; los datos de rendimiento y licencia del modelo base no estan en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion a 3 bits y MXFP4 en el 95.8% de los pesos puede degradar la calidad respecto al modelo base en tareas sensibles (matematicas, codigo, razonamiento largo); no hay evaluaciones publicadas que lo cuantifiquen.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; debe verificarse la licencia del modelo base Mistral Large 5 antes de cualquier despliegue en produccion.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Longitud de contexto no disponible; el uso en conversaciones largas o documentos extensos requiere verificacion previa.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni pruebas de terceros.
- Formato MLX y cuantizacion mixta oQ: la portabilidad a otros runtimes (vLLM, llama.cpp, TGI) no esta garantizada y requeriria conversion.
- El recuento de parametros no esta verificado por la plataforma; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Riesgo de alucinacion propio de modelos de lenguaje de gran escala, no mitigado ni documentado en la model card.

## Enlaces
- Hugging Face: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
