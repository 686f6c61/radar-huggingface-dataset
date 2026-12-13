# ilsp/CoRM

## Resumen

CoRM es una familia de modelos de lenguaje de tipo mixture-of-experts (MoE) desarrollada por el ILSP (Institute for Language and Speech Processing, Grecia), presentada en el articulo "Beyond Magnitude: Contrastive Routing for Modular Mixture-of-Experts". El modelo propone un mecanismo de enrutamiento contrastivo que, segun los autores, mejora la seleccion de expertos frente a los enfoques basados unicamente en la magnitud de las activaciones. La familia incluye tres checkpoints: CoRM-182M con enrutamiento top-1 (182M parametros activos, 777M totales), CoRM-182M con enrutamiento top-2 (266M activos, 777M totales) y CoRM-469M con enrutamiento top-1 (469M activos, 2.58B totales).

Son modelos base preentrenados sobre The Pile y no estan ajustados por instrucciones, por lo que su uso previsto es la investigacion sobre arquitecturas MoE y el fine-tuning posterior, no el despliegue directo como asistentes. Su relevancia actual radica en que exploran una alternativa al enrutamiento tradicional de MoE con un coste computacional contenido (entre 182M y 469M parametros activos) y licencia Apache 2.0, lo que facilita su reproduccion y experimentacion.

El repositorio `ilsp/CoRM` actua como punto de entrada de la familia y enlaza a los checkpoints especificos. La implementacion en Hugging Face requiere `trust_remote_code=True` y presenta limitaciones practicas importantes (sin KV cache, sin soporte de `attention_mask`) que condicionan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE) y enrutamiento contrastivo |
| Parametros totales | 777M (variantes 182M) / 2.58B (variante 469M) |
| Parametros activos | 182M (top-1), 266M (top-2), 469M (top-1) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre The Pile, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors via transformers (no se especifican otros formatos) |

## Arquitectura y entrenamiento

CoRM es un transformer de tipo mixture-of-experts con enrutamiento modular. La innovacion principal descrita en el paper es un enrutamiento contrastivo ("contrastive routing") que va mas alla de la seleccion basada en la magnitud de las activaciones, el criterio habitual en arquitecturas MoE. La familia ofrece variantes con top-1 y top-2 expertos activados por token, lo que permite comparar el equilibrio entre coste computacional y capacidad del modelo. Los checkpoints publicados son: CoRM-182M-top1 (182M activos / 777M totales), CoRM-182M-top2 (266M activos / 777M totales) y CoRM-469M-top1 (469M activos / 2.58B totales).

El preentrenamiento se realizo sobre The Pile, un corpus multidisciplinar predominantemente en ingles. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO; al tratarse de modelos base, no se ha realizado ajuste por instrucciones. La implementacion de referencia en Hugging Face utiliza codigo de modelado personalizado (`trust_remote_code=True`).

## Capacidades

- Generacion de texto autoregresiva como modelo base de lenguaje.
- Razonamiento y modelado del lenguaje derivados del preentrenamiento sobre The Pile.
- Enrutamiento modular con seleccion top-1 o top-2 de expertos segun la variante.
- No dispone de ajuste por instrucciones (no es un modelo instruct).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingues: no documentadas; el corpus de entrenamiento es predominantemente ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre enrutamiento en MoE: comparar el enrutamiento contrastivo de CoRM con el enrutamiento por magnitud en tareas controladas, usando las variantes top-1 y top-2 para aislar el efecto del numero de expertos activos.
- Fine-tuning para tareas de dominio especifico: al ser modelos base con licencia Apache 2.0 y tamanos reducidos (182M-469M activos), son adecuados para ajuste supervisado en clasificacion, resumen o generacion de dominio con recursos limitados.
- Experimentos de eficiencia computacional: medir el coste real de inferencia de un MoE con 777M o 2.58B parametros totales pero solo 182M-469M activos, comparandolo con modelos densos de tamano equivalente.
- Reproduccion academica: validar los resultados del paper "Beyond Magnitude: Contrastive Routing for Modular Mixture-of-Experts" con los checkpoints oficiales publicados.
- Generacion de texto base en ingles: completar prompts y generar texto en tareas de continuacion, siempre con fine-tuning previo para uso practico.
- Prototipado de pipelines de transformers: integrar el modelo en experimentos con la libreria transformers usando `trust_remote_code=True` para evaluar su comportamiento frente a alternativas densas.
- Estudio de modularidad y especializacion de expertos: analizar que expertos se activan ante distintos tipos de entrada y como el enrutamiento contrastivo afecta a la especializacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 777M parametros en fp16 requiere aproximadamente 1.6 GB de pesos, y uno de 2.58B aproximadamente 5.2 GB; a ello hay que sumar el coste de activaciones y del codigo de modelado personalizado.
- GPU recomendadas: no especificadas por el autor. Por tamano, las variantes de 777M caben en GPUs consumer (RTX 3060, RTX 4060, RTX 4090); la variante de 2.58B totales es viable en GPUs consumer con 8-12 GB de VRAM en fp16.
- Cabe en GPU consumer: si, previsiblemente en todas las variantes por su tamano total.
- Opciones de despliegue: transformers con `trust_remote_code=True`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI; la ausencia de KV cache en la implementacion de referencia limita el rendimiento en generacion larga.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoRM-182M-top1 | 777M | 182M | no disponible | Apache 2.0 | Hugging Face |
| CoRM-182M-top2 | 777M | 266M | no disponible | Apache 2.0 | Hugging Face |
| CoRM-469M-top1 | 2.58B | 469M | no disponible | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de contexto que permitan una comparacion cuantitativa con alternativas como OLMoE, Qwen1.5-MoE o modelos densos de tamano equivalente. La comparativa se limita, por tanto, a la propia familia CoRM.

## Limitaciones y advertencias

- Modelos base sin ajuste por instrucciones: no siguen instrucciones ni estan alineados; requieren fine-tuning para uso como asistentes.
- La implementacion de Hugging Face no utiliza KV cache, lo que penaliza la generacion autoregresiva larga.
- La implementacion ignora `attention_mask`, por lo que solo admite secuencias sin padding.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo antes de usarlo en produccion.
- Entrenados sobre The Pile, con sesgo hacia el ingles; no hay informacion sobre cobertura multilingue ni sobre sesgos especificos.
- Riesgo de alucinacion inherente a los modelos de lenguaje base, sin mitigaciones documentadas.
- No hay datos publicos de benchmarks que permitan evaluar su calidad frente a alternativas.
- El numero de descargas y likes es cero, lo que sugiere una adopcion practicamente nula y escasa validacion por la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero al ser modelos base sin garantias de calidad, el riesgo recae en el integrador.

## Enlaces

- Repositorio principal: https://huggingface.co/ilsp/CoRM
- Checkpoint CoRM-182M-top1: https://huggingface.co/ilsp/CoRM-182M-top1
- Checkpoint CoRM-182M-top2: https://huggingface.co/ilsp/CoRM-182M-top2
- Checkpoint CoRM-469M-top1: https://huggingface.co/ilsp/CoRM-469M-top1
- Paper: https://arxiv.org/abs/2609.01100
