# mradermacher/FocalRL-4B-GGUF

## Resumen

FocalRL-4B-GGUF es una cuantizacion estatica en formato GGUF del modelo FocalRL-4B, publicado por el usuario mradermacher, conocido en Hugging Face por generar versiones cuantizadas de modelos de terceros para su uso en inferencia local. El repositorio no contiene el modelo original ni documentacion propia: la model card se limita a indicar que se trata de "static quants" del modelo base alojado en XingYing-stack/FocalRL-4B.

El dato mas relevante es la discrepancia entre el nombre comercial ("4B", que sugiere 4 mil millones de parametros) y el recuento real de parametros en los pesos safetensors, que asciende a 333.514.240 (aproximadamente 0,33 mil millones). Esta cifra es coherente con un modelo de la familia SmolLM2-360M o similar, no con un modelo de 4B, por lo que conviene tratar la etiqueta del nombre con cautela.

El repositorio ocupa 1,0 GB e incluye un conjunto amplio de cuantizaciones (Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS y F16). No se dispone de informacion sobre licencia, idiomas, pipeline ni datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base no documenta arquitectura en la informacion disponible) |
| Parametros totales | 333.514.240 (segun safetensors del repo) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con convert_type: hf, quantize_version: 2) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base FocalRL-4B en la documentacion proporcionada. El nombre "FocalRL" sugiere un posible entrenamiento con refuerzo (RL, reinforcement learning), pero no hay datos que lo confirmen. Tampoco se conocen el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica informacion tecnica disponible procede de los metadatos de la cuantizacion: se genero con quantize_version 2, convert_type "hf" y output_tensor_quantised 1, lo que indica que los tensores de salida fueron cuantizados. El proceso lo realizo mradermacher a partir del modelo original de XingYing-stack. No se documentan innovaciones como decodificacion especulativa, atencion lineal ni arquitecturas hibridas.

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de ~0,33B parametros, sin datos especificos publicados.
- Razonamiento y matematicas: no disponible; no hay benchmarks ni descripcion de capacidades.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado local en equipos con recursos limitados: al tratarse de un modelo de ~0,33B parametros en GGUF, puede ejecutarse en CPU o en GPUs de gama baja para validar pipelines de inferencia antes de escalar a modelos mayores.
- Pruebas de integracion con llama.cpp y Ollama: el formato GGUF y la variedad de cuantizaciones permiten verificar el flujo de carga, tokenizacion y generacion en distintas configuraciones de memoria.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye desde Q2_K hasta F16, lo que facilita medir la degradacion de calidad y el ahorro de memoria entre niveles de cuantizacion en un mismo modelo.
- Generacion de texto de baja latencia en dispositivos edge: un modelo de este tamano puede desplegarse en Raspberry Pi o moviles con llama.cpp para tareas sencillas de completado.
- Filtrado y clasificacion de texto a pequena escala: util para tareas de etiquetado o preprocesamiento donde no se requiere un modelo grande.
- Educacion y experimentacion: sirve como caso de estudio de cuantizacion estatica y de las discrepancias entre nombres comerciales y parametros reales en el ecosistema Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para F16, aproximadamente 0,67 GB solo de pesos (333,5M parametros x 2 bytes); para Q8_0, ~0,34 GB; para Q4_K_M, ~0,2 GB. Hay que sumar el overhead de contexto y del runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre, e incluso en CPU pura.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (LM Studio, text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| FocalRL-4B-GGUF (este repo) | 333,5M (segun safetensors) | no disponible | no disponible | GGUF |
| SmolLM2-360M | ~360M | 8K (segun model card publica) | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | ~500M | 32K (segun model card publica) | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 1B | ~1,2B | 128K (segun model card publica) | Llama 3.2 Community License | safetensors, GGUF |

La comparativa se basa en el tamano real de parametros; no hay datos de rendimiento de FocalRL-4B que permitan una comparacion cualitativa. Los modelos alternativos citados cuentan con documentacion publica de contexto y licencia, ausente en este repositorio.

## Limitaciones y advertencias

- Discrepancia de nombre: la etiqueta "4B" no coincide con los 333,5M parametros reales del safetensors; verificar el modelo base antes de usarlo en produccion.
- Ausencia de licencia declarada: no se puede confirmar si el uso comercial esta permitido; contactar con el autor del modelo original (XingYing-stack) antes de desplegarlo.
- Sin documentacion de idiomas: no se puede garantizar soporte de castellano ni de otros idiomas.
- Sin benchmarks: no hay evidencia publicada de calidad, por lo que el riesgo de alucinacion y de respuestas incorrectas es desconocido.
- Modelo cuantizado de terceros: la cuantizacion puede introducir degradacion adicional respecto al modelo original, especialmente en Q2_K y Q3_K_S.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria; tratar como material experimental.
- Sin informacion de contexto: no se puede planificar el uso en conversaciones multi-turno largas sin medir empiricamente el limite.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/FocalRL-4B-GGUF
- Modelo base: https://huggingface.co/XingYing-stack/FocalRL-4B
- Perfil del autor: https://huggingface.co/mradermacher
- GitHub del autor: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
