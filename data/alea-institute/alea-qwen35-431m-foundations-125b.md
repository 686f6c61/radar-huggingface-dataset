# alea-institute/alea-qwen35-431m-foundations-125b

## Resumen

ALEA Qwen 3.5 431M Foundations 125B es un modelo base de tipo Mixture of Experts (MoE) entrenado desde cero por alea-institute sobre el conjunto de datos ALEA Foundations, con un presupuesto declarado de 125B tokens y un schedule smoothstep. Se trata de una ejecucion "fresh step-zero": el checkpoint publicado corresponde al paso inicial del entrenamiento, y la primera liberacion de pesos esta prevista para la actualizacion 10.000. Por tanto, no es un modelo utilizable en produccion sino un punto de partida experimental de investigacion sobre el que documentar la evolucion del entrenamiento.

El modelo tiene 430.965.344 parametros totales, ocho capas, anchura 1.280, 16 expertos enrutados por capa, dos expertos seleccionados por token y una rama compartida, con tokenizer ALEA SW64K y embeddings no atados. El autor advierte explicitamente de que es un modelo base sin terminar, sin entrenamiento de chat, y que deben esperarse salidas incorrectas o repetitivas. Su relevancia actual es metodologica: permite reproducir un schedule de preentrenamiento MoE a pequena escala y trazar checkpoints periodicos cada 10.000 actualizaciones.

La ficha se elabora a partir de la model card y de los metadatos de Hugging Face; no hay datos publicados de benchmarks, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (8 capas, 16 expertos enrutados, 2 activos por token, rama compartida) |
| Parametros totales | 430.965.344 |
| Parametros activos | No disponible (el autor indica 2 de 16 expertos por token, sin cifra de activos) |
| Longitud de contexto | 2.048 posiciones por secuencia durante el entrenamiento; ventana de inferencia no disponible |
| Tipos de cuantizacion | No disponible (checkpoint en transformers, sin versiones GGUF publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Pesos de la libreria transformers (formato de archivo no especificado); tokenizer ALEA SW64K incluido en el checkpoint |

## Arquitectura y entrenamiento

Arquitectura MoE de ocho capas con anchura 1.280, 16 expertos enrutados por capa, seleccion de dos expertos por token y una rama compartida adicional. Los embeddings estan desatados (untied) y el tokenizer es el ALEA SW64K. El entrenamiento usa secuencias de 2.048 posiciones con 80 secuencias por actualizacion y optimizador AdamW con learning rate maximo de 0.0003. El schedule de datos es el "125B ALEA Foundations smoothstep", un schedule local corregido que puede diferir del valor por defecto del dataset publico.

El checkpoint es un "fresh step-zero", es decir, el estado inicial del run. La primera liberacion de pesos del autor esta prevista en la actualizacion 10.000, y las etiquetas publicas usaran el formato `step-N` cada 10.000 actualizaciones hasta la actualizacion final. Se excluyen del repo el estado del optimizador y las entradas de evaluacion. El manifiesto de entrenamiento tiene SHA-256 `ba0908a1ce2ad89204a18ce6550ebc6f242bc544a798146461f5bcd0570e3248` y el "visit tape" SHA-256 `65db89265d74d38e831c78e54f38f20853550befb08259cde6ec34d7868f3291`. No se documenta uso de RLHF, DPO ni SFT; el autor indica explicitamente que no hay entrenamiento de chat.

## Capacidades

- Generacion de texto autoregresiva en modo completado, con tokenizador ALEA SW64K y token de inicio con ID 0.
- No hay capacidades de chat, instrucciones ni alineacion; el modelo es un base model experimental.
- No se documentan tool calling, function calling ni soporte de agentes.
- No se documentan capacidades multilingues; los idiomas no estan disponibles en los metadatos.
- No se documentan capacidades de vision, audio, razonamiento explicito ni modo de pensamiento.
- Al estar en step-zero y sin checkpoint entrenado significativo, no se garantiza ninguna capacidad funcional mas alla de la generacion de tokens por parte de la arquitectura inicial.

## Casos de uso

- Investigacion sobre schedules de preentrenamiento MoE: usar este step-zero como punto de partida para reproducir el schedule smoothstep de 125B tokens y estudiar estabilidad de enrutamiento de expertos.
- Trazabilidad de checkpoints: comparar las actualizaciones `step-N` cada 10.000 pasos para analizar perdida, perplejidad y comportamiento del router a lo largo del entrenamiento.
- Validacion de pipelines de evaluacion: como checkpoint inicial, sirve para probar la integracion con Transformers 5.27.1 y el tokenizer SW64K antes de publicar pesos intermedios.
- Prototipado de sistemas de monitorizacion de entrenamiento: el manifiesto SHA-256 y el visit tape permiten verificar integridad y reproducibilidad de los datos de entrenamiento.
- Ablacion de tokenizers y embeddings atados frente a no atados en arquitecturas MoE de menos de 500M parametros.
- Base para experimentos academicos de escalado de expertos: variar el numero de expertos enrutados o la seleccion por token manteniendo el resto de hiperparametros constantes.
- No se recomienda como componente de aplicaciones productivas, de atencion al cliente ni generacion de codigo, dado que el autor advierte de salidas incorrectas o repetitivas y ausencia de entrenamiento de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El checkpoint publicado es un step-zero, por lo que no existirian metricas de tarea comparables a las de modelos entrenados.

## Requisitos de hardware

- VRAM estimada: con 430.965.344 parametros, en precision FP16 el peso ronda los 0,86 GB y en BF16 los mismos; sumando activaciones y overhead de inferencia con 2.048 posiciones de contexto, una estimacion prudente es de 2-3 GB de VRAM.
- Cabe en GPUs de consumo como RTX 3090, RTX 4070 Ti, RTX 4090 o superiores, ademas de tarjetas de 8 GB en adelante con precision reducida.
- GPUs recomendadas para entrenamiento o evaluacion a escala: A100 40/80 GB, H100 80 GB o L40S, aunque el tamano del modelo no exige hardware de datacenter para inferencia.
- Opciones de despliegue: la model card indica usar Transformers 5.27.1 con el tokenizer del checkpoint; no se han publicado pesos GGUF para llama.cpp ni Ollama. La compatibilidad con vLLM o TGI no esta documentada, aunque la etiqueta `endpoints_compatible` sugiere soporte basico en endpoints gestionados.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados para este modelo, ni de alternativas MoE del mismo orden de parametros identificadas en la informacion proporcionada.

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALEA Qwen 3.5 431M Foundations 125B | 430.965.344 | 2.048 (entrenamiento) | No disponible | No disponible | Checkpoint step-zero en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Checkpoint en step-zero: el autor avisa de que las salidas seran incorrectas o repetitivas y que se trata de un modelo base sin terminar.
- Sin entrenamiento de chat ni alineacion: no seguira instrucciones y no es apto para dialogos de usuario.
- Sin datos de idiomas: no se puede asumir soporte de castellano ni de ningun idioma concreto.
- Contexto limitado: el entrenamiento usa 2.048 posiciones; no hay evidencia de comportamiento mas alla de esa ventana.
- Gestion manual de la generacion: el token de inicio tiene ID 0 y no se entreno token de fin en frontera de registro, por lo que hay que limitar explicitamente la longitud generada.
- Licencia no disponible: no se puede confirmar el uso comercial; ademas, la etiqueta `experimental` refuerza que no es un modelo para produccion.
- Dependencia de version: la model card pide Transformers 5.27.1, lo que puede complicar la integracion en entornos con versiones anteriores.
- Riesgo de alucinacion y sesgos: no evaluable en un step-zero, pero inherente a un base model sin filtrado ni evaluacion publicada.
- Los SHA-256 y el visit tape son propios de un schedule local corregido, que puede no coincidir con el dataset publico por defecto.

## Enlaces

- Hugging Face: https://huggingface.co/alea-institute/alea-qwen35-431m-foundations-125b
- Dataset ALEA Foundations (commit referenciado): https://huggingface.co/datasets/alea-institute/alea-foundations/tree/72fdf8d33b9a870bfa828f67bf6d96cd8dd177c6
- No se han encontrado papers, blogs, repositorios ni demos adicionales especificos del modelo en la busqueda web; los resultados devueltos (aleaoffice.com, aleaonline.com, mathalea.fr, Wikipedia) corresponden a entidades no relacionadas con este modelo.
