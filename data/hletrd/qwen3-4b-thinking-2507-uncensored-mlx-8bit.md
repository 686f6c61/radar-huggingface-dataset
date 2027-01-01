# hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit

## Resumen

`hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit` es una cuantizacion en 8 bits para MLX del modelo `Qwen/Qwen3-4B-Thinking-2507` de Alibaba Qwen, publicada por el usuario hletrd el 19 de diciembre de 2026. Se trata de un derivado "abliterated" y "uncensored": se ha modificado el modelo base para eliminar total o parcialmente los mecanismos de rechazo aprendidos durante el ajuste, de modo que responda a peticiones que el modelo original declinaria. El formato MLX esta pensado para ejecucion en hardware Apple Silicon (M1/M2/M3/M4) mediante los frameworks MLX y mlx-lm.

El modelo hereda la arquitectura transformer densa de Qwen3 y la variante "Thinking-2507", orientada a razonamiento explicito con modo de pensamiento y etiquetas think. El repositorio ocupa 4,3 GB en disco, coherente con una cuantizacion de 8 bits de un modelo de 4B parametros mas el tokenizer y ficheros auxiliares. Su relevancia ahora es doble: por un lado, permite ejecutar localmente un modelo de razonamiento de 4B en portatiles Apple sin GPU dedicada; por otro, interesa a quienes investigan el efecto de las tecnicas de abliteration sobre modelos pequenos de razonamiento, aunque tambien implica riesgos legales y de seguridad importantes para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 (variante Thinking-2507) |
| Parametros totales | 4B (denominacion oficial del modelo base; recuento no verificado en la model card) |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (formato MLX) |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (8-bit) |

Otros datos del repositorio: libreria `mlx`, pipeline `text-generation`, tamano de repo 4,3 GB, 194 descargas, 0 likes, acceso restringido (gated). El modelo base es `Qwen/Qwen3-4B-Thinking-2507` y la model card referencia el paper arXiv 2505.09388.

## Arquitectura y entrenamiento

El modelo base, Qwen3-4B-Thinking-2507, es un transformer denso de 4.000 millones de parametros de la familia Qwen3, con una fase de ajuste ("2507") orientada a reforzar el razonamiento de tipo cadena de pensamiento y un modo de pensamiento explicito que el modelo enmarca mediante etiquetas think. La arquitectura Qwen3 incluye mejoras como normalizacion QK, liberacion de la fase de preentrenamiento y ajuste post-entrenamiento combinando SFT y optimizacion por preferencias, segun la documentacion publica del modelo base.

Sobre esta base se aplico una cuantizacion post-entrenamiento a 8 bits en formato MLX y, adicionalmente, una modificacion "abliterated/uncensored" cuyo procedimiento exacto no se documenta en la informacion disponible. La abliteration suele consistir en proyectar fuera de los pesos las direcciones de activacion asociadas a la negativa a responder, pero no hay detalles tecnicos en la model card sobre si se empleo ese metodo u otro, ni sobre datos o evaluacion posteriores.

## Capacidades

- Generacion de texto conversacional en ingles, chino y coreano.
- Razonamiento multi-paso con modo de pensamiento explicito (etiquetas think) heredado de Qwen3-Thinking.
- Resolucion de problemas matematicos y logicos de complejidad media, limitada por el tamano de 4B.
- Generacion de codigo basica y explicacion de fragmentos, sin garantia de calidad comparable a modelos mas grandes.
- Respuestas potencialmente sin filtros a peticiones que el modelo base rechazaria (objetivo declarado del modelo "uncensored").
- Compatibilidad con el stack MLX: `mlx-lm` para generacion y servidor OpenAI-compatible (`mlx_lm.server`).
- Soporte de tool calling: no disponible (no consta en la model card; Qwen3 lo contempla en versions oficiales, pero no se verifica en este derivado).
- Capacidades de vision, audio o modo agente: no disponibles.

## Casos de uso

- Inferencia local en Mac: ejecutar un modelo de razonamiento de 4B cuantizado a 8 bits en un MacBook con chip Apple Silicon usando `mlx-lm`, con un consumo de memoria moderado que encaja en 8-16 GB unificados.
- Asistentes offline para desarrollo personal: prototipar tecnicas de prompting sobre un modelo con modo de pensamiento sin depender de APIs externas ni GPU dedicada.
- Investigacion sobre abliteration y seguridad: comparar el comportamiento del modelo uncensored frente al Qwen3-4B-Thinking-2507 original en tareas de rechazo, toxicidad o fidelidad, documentando cuanto se degrada la capacidad de razonamiento tras la modificacion.
- Educacion tecnica: estudiar como se comporta un modelo de razonamiento con etiquetas think en un entorno controlado, inspeccionando las trazas de razonamiento generadas.
- Generacion de codigo en entornos aislados: ayuda puntual para scripts y explicaciones en maquinas sin conexion a internet.
- Evaluacion de cuantizaciones: servir como referencia de comparacion entre versiones 4-bit y 8-bit de un mismo modelo base en benchmarks ligeros y tareas de percepcion de calidad.

No es recomendable su uso en atencion al cliente, generacion de contenido publico, entornos regulados ni pipelines de produccion sin evaluacion adicional y filtros de seguridad propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: dado que el repo ocupa 4,3 GB, se necesita aproximadamente 5-6 GB de memoria libre para cargar pesos y overhead de inferencia; el pico puede acercarse a 8 GB con contexto largo.
- Hardware Apple Silicon: apto en Mac con 16 GB de memoria unificada en adelante; en Mac de 8 GB puede funcionar con contexto corto pero con riesgo de swap. En M1/M2/M3/M4 Max/Ultra el rendimiento sera notablemente mejor.
- GPU dedicadas NVIDIA/AMD: no es el objetivo del formato MLX; para CUDA habria que buscar las versiones GGUF del modelo base.
- Opciones de despliegue: MLX (`mlx-lm`), `mlx_lm.server` con API compatible con OpenAI y `mlx-lm` como libreria de Python. No hay version GGUF en este repo.
- Latencia y throughput estimados: no disponibles; dependeran del chip Apple Silicon y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit | 4B | No disponible | Apache 2.0 | MLX 8-bit | Derivado uncensored, solo Apple Silicon |
| Qwen/Qwen3-4B-Thinking-2507 (oficial) | 4B | No disponible | Apache 2.0 | Safetensors | Modelo base con filtros y soporte multimodal en el ecosistema Qwen |
| Versiones GGUF de Qwen3-4B-Thinking | 4B | No disponible | Apache 2.0 | GGUF | Compatibles con llama.cpp, Ollama y LM Studio; cuantizaciones 4-8 bits |

La diferencia clave frente al modelo base es la eliminacion de filtros; frente a las versiones GGUF, el formato MLX y el acceso restringido limitan la portabilidad.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar, tanto para uso personal como comercial.
- Modelo "uncensored": puede generar contenido que, en la mayoria de jurisdicciones, tendria repercusiones legales o de politica de uso (contenido peligroso, protegido o danino). Su uso en produccion exige revision legal y filtros adicionales.
- La abliteration degrada frecuentemente el rendimiento en tareas de razonamiento y conocimiento, y puede incrementar la tasa de alucinacion al debilitar el ajuste de seguridad y utilidad.
- Tamano de 4B: fiabilidad limitada en matematicas avanzadas, codigo complejo y tareas de razonamiento largo respecto a modelos de 30B o superiores.
- Idiomas: solo se listan ingles, chino y coreano; no se garantiza calidad en castellano u otros idiomas.
- Longitud de contexto no documentada; en cuantizaciones 8-bit de MLX la memoria efectiva puede limitar el contexto real.
- No hay evaluacion publicada de seguridad, sesgos ni calidad; cualquier despliegue exige benchmarks propios.
- Formato MLX atado a Apple Silicon: no es portable a servidores CUDA sin conversion ni busqueda de alternativas GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Paper referenciado en tags: https://arxiv.org/abs/2505.09388
- Documentacion de MLX: https://github.com/ml-explore/mlx
- mlx-lm (libreria de inferencia): https://github.com/ml-explore/mlx-lm
