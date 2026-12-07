# adpretko/celerity-906m-8k-tpp-ablation-ad0p8-ild-tpp64

## Resumen

Celerity 906M 8K es un checkpoint de la familia Celerity, un conjunto de modelos de lenguaje de unos 906 millones de parametros entrenados originalmente en hardware Cerebras (sistemas CSX) y convertidos posteriormente al formato de Hugging Face. Este checkpoint concreto forma parte de un experimento de ablacion centrado en el "tokens per parameter" (TPP) y en un esquema de dropout de atencion dependiente de la capa, identificado por el autor como `ad0.8_ild_tpp64`. El modelo resuelve la tarea general de modelado de lenguaje autoregresivo (generacion de texto y continuacion de secuencias) y su interes es fundamentalmente de investigacion: permite estudiar el efecto del TPP y del dropout de atencion sobre el entrenamiento.

La arquitectura es un transformer decoder-only con embeddings posicionales ALiBi y una longitud maxima de secuencia de 8192 tokens. Se entreno durante 57.108 pasos sobre aproximadamente 58.000 millones de tokens, con un ratio nominal de 64 tokens por parametro, sobre el dataset CommonPile aumentado con un pool TPP de 103.000 millones de tokens globalmente mezclado. El repositorio ocupa 1,8 GB y requiere cargarse con `trust_remote_code=True` por incluir codigo personalizado.

Se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card de uso, sin licencia declarada y sin benchmarks publicados. Su relevancia es acotada: sirve como punto de referencia en estudios de escalado y regularizacion, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings posicionales ALiBi |
| Parametros totales | 906 M (segun el nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 8192 tokens (longitud maxima de secuencia durante el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (`pytorch`), con `custom_code`; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con embeddings posicionales de tipo ALiBi, lo que le permite manejar secuencias de hasta 8192 tokens. El entrenamiento se realizo en 4 sistemas CSX de Cerebras con el runtime `cbcore 2.6.0`, un batch global de 124, learning rate pico de 0,15, weight decay de aproximadamente 0,0012 y un `tau_ema` de 0,0975. El checkpoint de origen es `checkpoint_57108.mdl`, entrenado durante 57.108 pasos sobre 58.010.763.264 tokens, lo que corresponde a un ratio nominal de 64 tokens por parametro (TPP).

La innovacion tecnica del experimento es el uso de un dropout de atencion dependiente de la capa con un schedule lineal: el valor 0,8 (`ad0.8`) es el extremo del schedule, no una probabilidad uniforme de dropout. El autor aclara explicitamente que las tasas de dropout de atencion distintas de cero son extremos de un schedule lineal por capa. El dropout se desactiva durante la evaluacion ordinaria con `model.eval()`. El dataset es CommonPile, aumentado con un pool TPP de 103.000 millones de tokens globalmente mezclado, con posible repeticion limitada para Pressbooks. No se menciona RLHF, DPO ni fine-tuning por preferencias.

## Capacidades

- Generacion de texto autoregresiva y continuacion de secuencias en el dominio del dataset de entrenamiento (CommonPile).
- Modelado de lenguaje a nivel de token con contexto de hasta 8192 tokens.
- Capacidad multilingue: no disponible (no se declara en la model card).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.
- Al ser un checkpoint de ablacion sin post-entrenamiento documentado, no se garantizan capacidades de instruccion, codigo o matematicas.

## Casos de uso

- Investigacion sobre escalado y tokens por parametro: el checkpoint permite reproducir y comparar curvas de perdida frente a otros puntos del mismo experimento de ablacion, dado que expone el numero exacto de pasos y tokens.
- Estudio del dropout de atencion dependiente de la capa: sirve para analizar el efecto del schedule lineal con extremo 0,8 sobre la calidad del modelo en tareas de modelado de lenguaje.
- Baseline en experimentos de entrenamiento en Cerebras: al documentar el runtime `cbcore 2.6.0`, el batch y el learning rate, es util como referencia para validar pipelines de entrenamiento en hardware CSX.
- Evaluacion de embeddings posicionales ALiBi: permite medir el comportamiento de ALiBi en secuencias de hasta 8192 tokens frente a otras alternativas posicionales.
- Generacion de texto de dominio general en entornos de investigacion: con 906 M de parametros y contexto de 8K, puede usarse para experimentos de continuacion de texto sobre corpus similares a CommonPile, siempre con `model.eval()`.
- Reproducibilidad de articulos o estudios internos: el identificador de conversion (`0e3d5d375695293479df9d2a3717f05f71a345b4`) y el checkpoint de origen permiten trazar el artefacto exacto usado en un experimento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 906 M de parametros en FP16 ocupa aproximadamente 1,8 GB de pesos; en FP32, unos 3,6 GB. Estas cifras son estimaciones, no datos del autor.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs de consumo con suficiente memoria, pero no se documenta compatibilidad.
- Cabe en consumer GPU: previsiblemente si por tamano de pesos, pero no confirmado por el autor.
- Opciones de despliegue: no disponible. Requiere `trust_remote_code=True` y pesos PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 906M 8K (este) | 906 M | 8192 | no disponible | Hugging Face, `custom_code` | Checkpoint de ablacion, sin benchmarks |
| Alternativas de ~1B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint de ablacion de investigacion, no un modelo afinado para instrucciones ni para produccion.
- No se declara licencia, por lo que el uso comercial no esta autorizado de forma explicita y debe consultarse con el autor.
- No se documentan idiomas soportados; el entrenamiento sobre CommonPile no garantiza un rendimiento multilingue equilibrado.
- Riesgo de alucinacion y de generar contenido sesgado o incorrecto, inherente a un modelo base sin post-entrenamiento ni filtros.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar dicho codigo antes de cargarlo.
- El dropout de atencion debe desactivarse con `model.eval()` durante la evaluacion; de lo contrario los resultados no seran representativos.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- No hay benchmarks publicados, por lo que no puede afirmarse su calidad relativa frente a otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0p8-ild-tpp64
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
