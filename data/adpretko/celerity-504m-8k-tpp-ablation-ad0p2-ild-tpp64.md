# adpretko/celerity-504m-8k-tpp-ablation-ad0p2-ild-tpp64

## Resumen

Celerity 504M 8K es un checkpoint de lenguaje de 504 millones de parametros entrenado por Cerebras y publicado en Hugging Face por el usuario adpretko. Forma parte de una ablacion experimental sobre el regimen de entrenamiento "tokens per parameter" (TPP), en concreto la variante `ad0.2_ild_tpp64`, que combina un schedule de dropout de atencion dependiente de la capa (lineal, con extremo 0.2) y un objetivo nominal de 64 tokens por parametro. El modelo se ha entrenado sobre 32.194.658.304 tokens con una longitud maxima de secuencia de 8192 tokens y embeddings posicionales ALiBi.

El checkpoint original (`checkpoint_36389.mdl`) se genero en el runtime propietario `cbcore 2.6.0` sobre 2 sistemas CSX de Cerebras y posteriormente se convirtio al formato de Hugging Face mediante un conversor con commit `0e3d5d375695293479df9d2a3717f05f71a345b4`. El resultado es un repositorio de 1,0 GB que requiere `trust_remote_code=True` para cargarse, ya que la arquitectura esta implementada como codigo personalizado (`custom_code`) y no como un transformer estandar de la libreria `transformers`.

La relevancia de esta publicacion es fundamentalmente metodologica: se trata de un artefacto de investigacion para estudiar el efecto del dropout de atencion y del regimen TPP sobre el entrenamiento, no un modelo pensado para produccion. No se han publicado resultados de benchmarks, no se declara licencia y no se especifican idiomas soportados, por lo que su uso practico queda restringido a experimentacion controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings posicionales ALiBi (implementacion custom_code) |
| Parametros totales | 504 millones (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.bin`/checkpoint convertido), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 504 millones de parametros con embeddings posicionales ALiBi en lugar de posiciones absolutas aprendidas o RoPE. La longitud maxima de secuencia durante el entrenamiento fue de 8192 tokens. No se aplico residual dropout (0.0), stochastic depth (0.0) ni LayerDrop (0.0); la unica regularizacion destacable es el dropout de atencion, configurado como un schedule lineal dependiente de la capa cuyo extremo es 0.2 (es decir, las capas superiores o inferiores, segun la convencion del experimento, alcanzan 0.2, mientras que el resto escala linealmente). El autor advierte explicitamente que estos valores no son probabilidades uniformes de dropout.

El entrenamiento se realizo sobre el dataset CommonPile, aumentado con un pool TPP de 103.000 millones de tokens globalmente barajado, con posible repeticion limitada para Pressbooks. Se completaron 36.389 pasos con un batch global de 108, learning rate pico de 0.15, weight decay de 0.0018780976870350363 y `tau_ema` de 0.09754846551842832, acumulando 32.194.658.304 tokens vistos. El objetivo nominal de 64 tokens por parametro se cumple aproximadamente (32,2 B tokens / 504 M parametros ≈ 63,9 TPP). No se documenta RLHF, DPO ni ninguna fase de alineacion posterior al preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el estado de preentrenamiento sin alineacion.
- Modelado de lenguaje con contexto de hasta 8192 tokens gracias a ALiBi, que permite extrapolacion relativa de posiciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles (no se declaran idiomas).
- No dispone de vision, audio ni modo "thinking" explicito.
- El dropout de atencion se desactiva con `model.eval()`, por lo que la inferencia es determinista respecto a la regularizacion.

## Casos de uso

- Investigacion sobre regimenes de entrenamiento TPP: permite reproducir y comparar el efecto de 64 tokens por parametro frente a otros regimenes sobre un mismo corpus (CommonPile), usando el checkpoint como punto de referencia en estudios de scaling.
- Ablacion de dropout de atencion: util para medir como un schedule lineal dependiente de la capa con extremo 0.2 afecta a la perplejidad y a la calidad de generacion en un modelo de 504 M, comparandolo con variantes del mismo experimento.
- Estudio de embeddings ALiBi en contextos largos: con 8192 tokens de ventana, sirve para analizar el comportamiento de ALiBi en tareas de recuperacion de informacion dentro del contexto en modelos pequenos.
- Generacion de texto experimental y completado de secuencias: adecuado para prototipos de investigacion donde se necesita un modelo pequeno (1 GB en disco) que quepa en una sola GPU consumer.
- Fine-tuning academico: al ser un checkpoint de 504 M sin licencia declarada, puede emplearse en entornos de investigacion para estudiar el efecto del preentrenamiento sobre tareas posteriores, siempre que se aclare la situacion legal.
- Reproducibilidad de experimentos Cerebras: el repositorio documenta runtime (`cbcore 2.6.0`), commit del conversor y parametros exactos, lo que facilita replicar el pipeline de conversion y verificar la fidelidad del checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 2 GB solo para pesos (504 M × 4 bytes), mas activaciones y cache KV para 8192 tokens.
- VRAM estimada en fp16/bf16: aproximadamente 1 GB para pesos, con cache KV adicional que crece linealmente con la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para contexto moderado; una RTX 3060, RTX 4060 o superior es suficiente en fp16. Para contexto completo de 8192 tokens conviene disponer de 8-12 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna de gama media.
- Opciones de despliegue: al requerir `custom_code`, la carga debe hacerse con `trust_remote_code=True` en `transformers`; no se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI, que necesitarian una implementacion propia de la arquitectura. La conversion a GGUF no esta documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 504M 8K (este) | 504 M | 8192 | no disponible | Hugging Face, custom_code | Checkpoint de ablacion, sin benchmarks |
| Pythia-410M | 410 M | 2048 | Apache 2.0 | Hugging Face, transformers nativo | Suite de investigacion con benchmarks publicos |
| GPT-2 medium | 355 M | 1024 | MIT | Hugging Face, transformers nativo | Referencia clasica, ampliamente evaluada |
| Cerebras-GPT-590M | 590 M | 2048 | Apache 2.0 | Hugging Face, transformers nativo | Entrenado por Cerebras con regimen Chinchilla |

La comparacion es aproximada: Celerity 504M se distingue por su contexto de 8192 tokens y por ser un artefacto de ablacion, mientras que las alternativas cuentan con licencias claras, benchmarks publicados y soporte nativo en herramientas de despliegue.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifican terminos de uso comercial, lo que impide asumir permiso para produccion.
- Sin fase de alineacion (RLHF/DPO): es probable que genere contenido sesgado, toxico o no alineado con instrucciones.
- Riesgo elevado de alucinacion por tratarse de un modelo pequeno (504 M) solo preentrenado.
- Idiomas soportados no documentados: no hay garantia de calidad fuera del ingles, dado que CommonPile es principalmente angloparlante.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del repositorio; debe auditarse antes de cargar.
- Arquitectura custom no estandar: incompatible con herramientas de inferencia habituales (vLLM, llama.cpp, Ollama) sin trabajo adicional de portabilidad.
- El dropout de atencion con schedule dependiente de la capa debe desactivarse con `model.eval()`; olvidarlo altera las salidas.
- Sin benchmarks publicados: no es posible evaluar su calidad frente a alternativas sin ejecutar evaluaciones propias.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni soporte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0p2-ild-tpp64
- Dataset CommonPile (referenciado en la model card): no disponible como enlace directo en la informacion proporcionada
- Runtime cbcore 2.6.0 (Cerebras): no disponible como enlace directo en la informacion proporcionada
- Paper o blog del experimento TPP: no disponible en la informacion proporcionada
