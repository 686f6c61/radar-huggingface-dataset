# adpretko/celerity-504m-8k-tpp-ablation-ad0-tpp4

## Resumen

Celerity 504M 8K es un checkpoint de la familia Celerity, entrenado por Cerebras en sus sistemas CSX y convertido posteriormente al formato de Hugging Face. El modelo que nos ocupa corresponde al experimento de ablacion `ad0_ild_tpp4`, un punto concreto de una campana de experimentos sobre tokens por parametro (TPP) y esquemas de dropout de atencion. Con 504 millones de parametros y una longitud de contexto maxima de 8192 tokens, se situa en la gama de modelos pequenos orientados a experimentacion controlada mas que a despliegue de producto.

La relevancia de esta publicacion es fundamentalmente metodologica: documenta de forma explicita los hiperparametros de entrenamiento (learning rate pico de 0.15, batch global de 36, weight decay de 0.0025, 6823 pasos, aproximadamente 2012 millones de tokens vistos) y permite reproducir o comparar el efecto de variaciones en el dropout de atencion. El dataset empleado es CommonPile, aumentado con un pool TPP de 103000 millones de tokens mezclado globalmente.

Se trata de un modelo de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card orientada a usuarios finales ni datos de evaluacion publicados. Su interes practico es limitado fuera de la reproduccion de experimentos de scaling y ablaciones de regularizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings posicionales ALiBi (custom_code, framework Celerity) |
| Parametros totales | 504 millones (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (repo solo con pesos PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (custom_code, requiere `trust_remote_code=True`) |
| Tamano del repositorio | 1.0 GB |
| Tokens de entrenamiento | 2 012 184 576 |
| Pasos de entrenamiento | 6823 |
| Learning rate pico | 0.15 |
| Batch global | 36 |
| Weight decay | 0.002504107311062507 |
| Dropout de atencion (endpoint) | 0 |
| Escalado de dropout por capa | lineal |
| Residual dropout | 0.0 |
| Stochastic depth | 0.0 |
| LayerDrop | 0.0 |
| Sistemas de entrenamiento | 2 x CSX (Cerebras) |
| Runtime de origen | cbcore 2.6.0 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con embeddings posicionales de tipo ALiBi, lo que le permite extrapolar posiciones relativas mas alla de la longitud vista en entrenamiento, aunque el contexto declarado es de 8192 tokens. No emplea mecanismos de mezcla de expertos ni arquitecturas hibridas: es un transformer denso de 504 millones de parametros. La implementacion requiere codigo personalizado (`custom_code`) y la carga debe hacerse con `trust_remote_code=True`, lo que implica ejecutar codigo del autor del repositorio.

El entrenamiento se realizo sobre CommonPile, un corpus abierto, aumentado con un pool de 103000 millones de tokens mezclado globalmente bajo el esquema TPP, con posible repeticion limitada en la fuente Pressbooks. El checkpoint corresponde al paso 6823, con unos 2012 millones de tokens procesados, lo que arroja aproximadamente 4 tokens por parametro nominal, coherente con la etiqueta `tpp4` del experimento. El dropout de atencion se aplica mediante un schedule lineal dependiente de la capa cuyo endpoint es 0 en este checkpoint; el autor aclara explicitamente que estos valores no son probabilidades uniformes de dropout. No se documenta uso de RLHF, DPO ni fases de ajuste fino posteriores al preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva en el idioma o idiomas presentes en CommonPile (no se especifica la composicion linguistica).
- Modelado de lenguaje base; no hay evidencia de ajuste por instrucciones ni de alineamiento.
- Ventana de contexto de 8192 tokens, adecuada para documentos de longitud media.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- No se documenta soporte multimodal (vision, audio).
- No se documenta modo de razonamiento explicito ni etiquetas think.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Reproduccion de ablaciones de scaling: el checkpoint permite comparar el efecto del TPP y del schedule de dropout de atencion frente a otros puntos de la misma campana, ya que todos los hiperparametros estan documentados.
- Investigacion sobre regularizacion en transformers pequenos: con dropout residual, stochastic depth y LayerDrop a cero y un schedule de dropout de atencion lineal, sirve para aislar el impacto de esta ultima tecnica.
- Baseline para experimentos de eficiencia en entrenamiento: los 2012 millones de tokens y 6823 pasos sobre 2 sistemas CSX ofrecen una referencia concreta para estudiar curvas de perdida.
- Estudio de embeddings posicionales ALiBi: util para medir extrapolacion posicional mas alla de 8192 tokens en un modelo de 504M.
- Filtrado y analisis de corpus: al ser un modelo base entrenado sobre CommonPile, puede emplearse para calcular perplejidad y detectar dominios o documentos anomalos en pipelines de curacion de datos.
- Prototipado de pipelines de carga con `trust_remote_code`: sirve para validar integraciones con la libreria Celerity y el conversor de checkpoints antes de escalar a modelos mayores de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 2 GB solo para pesos (504M x 4 bytes), mas activaciones y cache KV para 8192 tokens.
- VRAM estimada en fp16/bf16: aproximadamente 1 GB para pesos; el repositorio ocupa 1.0 GB, consistente con pesos en precision reducida.
- VRAM estimada en int8: alrededor de 0.5 GB para pesos; en int4, unos 0.25 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas es suficiente para inferencia en fp16; una RTX 3060, RTX 4060 o superior cubre el caso con holgura. Para entrenamiento o ajuste fino se recomienda al menos 24 GB (RTX 3090, RTX 4090, A10G) o A100/H100 si se busca throughput.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 8 GB o mas.
- Opciones de despliegue: al requerir `custom_code` y depender del runtime Celerity, no es compatible de forma directa con vLLM, llama.cpp, Ollama o TGI sin conversion previa a una arquitectura estandar. El uso previsto es mediante PyTorch con `trust_remote_code=True`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 504M 8K (este) | 504M | 8192 | no disponible | Hugging Face, requiere custom_code | Checkpoint de ablacion, sin benchmarks |
| Pythia 410M | 410M | 2048 | Apache 2.0 | Hugging Face, transformers estandar | Suite de investigacion con checkpoints intermedios |
| GPT-2 medium | 355M | 1024 | MIT | Hugging Face, transformers estandar | Referencia clasica, sin ALiBi |
| OPT-350M | 350M | 2048 | OPT-175B license | Hugging Face, transformers estandar | Pesos estandar, sin codigo custom |

La comparativa es aproximada: no hay datos de rendimiento publicados para este checkpoint, por lo que la comparacion se limita a parametros, contexto, licencia y facilidad de despliegue. Frente a Pythia u OPT, la ventaja de Celerity es el contexto de 8192 tokens y la documentacion exhaustiva de hiperparametros; la desventaja es la dependencia de codigo personalizado y la ausencia de licencia declarada.

## Limitaciones y advertencias

- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse al autor antes de cualquier despliegue productivo.
- Modelo base sin ajuste por instrucciones: no es fiable para tareas de chat o seguimiento de instrucciones sin un fine-tuning posterior.
- Riesgo de alucinacion inherente a un modelo de 504M entrenado con solo 4 tokens por parametro; la calidad factografica sera limitada.
- Idiomas soportados no documentados; el rendimiento fuera del ingles (si CommonPile es mayoritariamente anglofono) sera probablemente deficiente.
- Requiere `trust_remote_code=True`, lo que supone ejecutar codigo arbitrario del repositorio; conviene auditar el codigo antes de cargarlo.
- No es compatible con runtimes de inferencia estandar (vLLM, llama.cpp, Ollama) sin conversion, lo que limita su uso en produccion.
- Sin datos de evaluacion publicados: no hay evidencia empirica de calidad frente a alternativas.
- El checkpoint corresponde a un unico punto de una ablacion; no representa necesariamente la mejor configuracion de la familia.
- Cero descargas y cero likes indican ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0-tpp4
- Repositorio de Celerity (referencia de la familia): no disponible en la informacion proporcionada
- Paper o blog de Cerebras sobre Celerity: no disponible en la informacion proporcionada
- Dataset CommonPile: no disponible enlace directo en la informacion proporcionada
- Runtime cbcore 2.6.0: no disponible enlace en la informacion proporcionada
