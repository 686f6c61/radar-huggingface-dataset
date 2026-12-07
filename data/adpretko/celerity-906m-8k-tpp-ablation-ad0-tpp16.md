# adpretko/celerity-906m-8k-tpp-ablation-ad0-tpp16

## Resumen

Celerity 906M 8K es un checkpoint de la familia Celerity, un modelo de lenguaje de aproximadamente 906 millones de parámetros entrenado por Cerebras y convertido al formato de Hugging Face por el usuario adpretko. Este checkpoint concreto forma parte de un experimento de ablación denominado `ad0_ild_tpp16`, cuyo objetivo es estudiar el efecto del dropout de atención en un régimen de 16 tokens por parámetro (TPP). El modelo está entrenado sobre un pool de CommonPile de 103.000 millones de tokens con mezcla global aleatoria.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación, no de un modelo listo para producción. No hay pipeline declarado, no hay licencia especificada, no se documentan idiomas soportados y no se han publicado benchmarks. Su interés radica en la trazabilidad del entrenamiento (hiperparámetros, procedencia del checkpoint, commit del conversor) y en servir como punto de comparación dentro de una serie de ablaciones sobre la arquitectura Celerity.

Arquitectónicamente es un transformer decoder-only con embeddings posicionales ALiBi, longitud máxima de secuencia de 8192 tokens y un total de 24.588 pasos de entrenamiento sobre 14.502.592.512 tokens. Requiere `trust_remote_code=True` para cargarse, ya que depende de código personalizado del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings posicionales ALiBi |
| Parámetros totales | 906M (aproximado, según el nombre del checkpoint) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (`pytorch`), con código personalizado (`custom_code`) |
| Tamaño del repositorio | 1,8 GB |
| Tokens de entrenamiento | 14.502.592.512 |
| Tokens por parámetro (nominal) | 16 |
| Pasos de entrenamiento | 24.588 |
| Batch global | 72 |
| Learning rate pico | 0,15 |
| Weight decay | 0,0013897449311354713 |
| tau_ema | 0,19509693103685663 |
| Dropout de atención (extremo) | 0 (escala lineal por capa) |
| Dropout residual | 0,0 |
| Stochastic depth | 0,0 |
| LayerDrop | 0,0 |
| Sistemas CSX | 4 |
| Runtime de origen | cbcore 2.6.0 |
| Commit del conversor | `0e3d5d375695293479df9d2a3717f05f71a345b4` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con embeddings posicionales de tipo ALiBi, lo que permite extrapolación posicional relativa y evita el coste de un mecanismo posicional absoluto aprendido. La longitud máxima de secuencia durante el entrenamiento fue de 8192 tokens. El checkpoint no emplea Mixture of Experts: es un modelo denso de aproximadamente 906M de parámetros. Se desactivan explícitamente el dropout residual, el stochastic depth y el LayerDrop, de modo que la única regularización por dropout relevante es la de atención, configurada como un schedule lineal dependiente de la capa cuyo extremo es 0 en este experimento de ablación.

El entrenamiento se realizó en 4 sistemas CSX de Cerebras con el runtime cbcore 2.6.0, durante 24.588 pasos con un batch global de 72, un learning rate pico de 0,15 y weight decay de 0,0013897449311354713. El dataset es CommonPile, aumentado con un pool TPP de 103.000 millones de tokens mezclado globalmente, con posible repetición limitada para Pressbooks. El checkpoint de origen es `checkpoint_24588.mdl`, convertido posteriormente al formato de Hugging Face en el commit `0e3d5d375695293479df9d2a3717f05f71a345b4`. No se documenta en la información disponible el uso de RLHF, DPO ni ninguna fase de alineación posterior al preentrenamiento.

## Capacidades

- Generación de texto autoregresiva en inglés presumiblemente, aunque los idiomas no están declarados en la model card.
- Modelado de lenguaje de propósito general a partir de preentrenamiento sobre CommonPile.
- Ventana de contexto de hasta 8192 tokens, adecuada para documentos de longitud media.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta capacidad de visión, audio ni modo de razonamiento extendido (thinking mode).
- No se documenta capacidad multilingüe más allá de lo que pueda emerger del corpus de entrenamiento.
- Capacidad de investigación: al ser un checkpoint de ablación, permite reproducir y comparar el efecto del dropout de atención en la serie Celerity.

## Casos de uso

- Investigación sobre regularización: el checkpoint permite reproducir el experimento `ad0_ild_tpp16` y comparar el efecto de distintos endpoints de dropout de atención sobre la perplejidad y la calidad de generación en modelos de ~900M de parámetros.
- Estudio de eficiencia por tokens por parámetro: al estar etiquetado con 16 TPP, sirve para analizar la relación entre tokens vistos y calidad en el régimen de compute-optimal frente a checkpoints con más o menos TPP.
- Evaluación de embeddings posicionales ALiBi: útil para experimentos que midan extrapolación posicional más allá de los 8192 tokens de entrenamiento, ya que ALiBi está diseñado para generalizar a longitudes no vistas.
- Baseline en pipelines de conversión: al incluir el commit exacto del conversor y el runtime de origen, es un caso de prueba para validar herramientas de conversión de checkpoints Cerebras a Hugging Face.
- Fine-tuning supervisado en dominios acotados: con 906M de parámetros y contexto de 8192 tokens, puede adaptarse con LoRA a tareas de clasificación o generación de dominio específico en entornos con recursos limitados.
- Reproducibilidad de ablaciones: sirve como punto de control intermedio en series de experimentos que varíen learning rate, weight decay o batch size, dado que todos los hiperparámetros están documentados con precisión numérica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 1,8 GB para los pesos (coherente con el tamaño del repositorio), más overhead de activaciones y caché KV; en la práctica, entre 3 y 5 GB para inferencia con contexto moderado.
- VRAM estimada en fp32: aproximadamente 3,6 GB solo para pesos.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB para pesos; en 4 bits, alrededor de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para inferencia en fp16 con contexto corto. Para contexto completo de 8192 tokens conviene disponer de 12-16 GB.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más.
- Opciones de despliegue: requiere `trust_remote_code=True`, por lo que la carga debe hacerse con `transformers`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; al no haber pesos GGUF publicados, llama.cpp y Ollama no están disponibles de forma directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 906M 8K (este) | ~906M | 8192 | no disponible | Hugging Face, requiere `trust_remote_code` | Checkpoint de ablación, sin benchmarks |
| Cerebras Celerity (checkpoints públicos de la familia) | ~900M (según variante) | variable | no disponible en esta ficha | Hugging Face | Misma arquitectura base; comparación directa no verificada en la información disponible |
| Modelos densos de ~1B parámetros de otras familias | ~1B | variable | variable | Hugging Face | No se dispone de datos de benchmarks de este checkpoint para una comparación cuantitativa |

No se dispone de datos de benchmarks de este checkpoint que permitan una comparación cuantitativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint de ablación, no un modelo alineado ni ajustado para instrucciones; no debe esperarse un comportamiento de asistente.
- No se documenta licencia, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor antes de cualquier despliegue en producción.
- No se declaran idiomas soportados; el rendimiento fuera del inglés (si el corpus es mayoritariamente anglófono) puede ser deficiente.
- Riesgo de alucinación inherente a un modelo preentrenado sin RLHF ni DPO.
- No hay benchmarks publicados, por lo que no es posible estimar su calidad relativa frente a otros modelos de tamaño similar.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del repositorio; conviene auditar el código antes de cargarlo en entornos sensibles.
- El dataset incluye posible repetición limitada de Pressbooks, lo que puede introducir sesgos de dominio en la distribución de entrenamiento.
- El dropout de atención está desactivado en `model.eval()`, pero cualquier uso en modo entrenamiento con los valores por defecto puede comportarse de forma distinta a la esperada.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria; no hay evidencia externa de su funcionamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0-tpp16
- Repositorio de Cerebras (referencia de la familia Celerity): no disponible en la información proporcionada
- Paper o blog de Celerity: no disponible en la información proporcionada
- Commit del conversor: `0e3d5d375695293479df9d2a3717f05f71a345b4` (referenciado en la model card, sin URL directa disponible)
