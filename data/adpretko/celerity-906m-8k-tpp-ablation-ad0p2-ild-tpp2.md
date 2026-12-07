# adpretko/celerity-906m-8k-tpp-ablation-ad0p2-ild-tpp2

## Resumen

Celerity 906M 8K es un punto de control de la familia Celerity, entrenado en hardware Cerebras y convertido posteriormente al formato de Hugging Face. Lo publica el usuario adpretko como parte de una ablacion centrada en el esquema de attention dropout (TPP, tokens per parameter). El modelo tiene aproximadamente 906 millones de parametros y una longitud de contexto maxima de 8192 tokens, con embeddings posicionales de tipo ALiBi.

El checkpoint concreto corresponde al experimento `ad0.2_ild_tpp2`, entrenado sobre 6915 pasos con un batch global de 32, lo que suma unos 1.812 millones de tokens vistos. La relacion nominal de tokens por parametro es de 2, un regimen de entrenamiento claramente inferior al de los modelos de produccion actuales (que suelen superar ampliamente las decenas de tokens por parametro). Esto sugiere que se trata de un artefacto de investigacion para estudiar el efecto del dropout en atencion, no de un modelo pensado para despliegue comercial.

El dataset de entrenamiento es CommonPile, aumentado con un pool TPP de 103000 millones de tokens barajado globalmente. La relevancia del checkpoint es, por tanto, experimental: permite reproducir y comparar variantes de un mismo entrenamiento bajo distintas configuraciones de dropout, siempre que se disponga del codigo personalizado (`trust_remote_code=True`) y del runtime cbcore compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings posicionales ALiBi (familia Celerity, entrenado en Cerebras) |
| Parametros totales | 906 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch original; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`pytorch`), con `custom_code` y carga mediante `trust_remote_code=True` |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only de la familia Celerity, con embeddings posicionales ALiBi en lugar de posiciones aprendidas o RoPE. El entrenamiento se realizo en 4 sistemas CSX de Cerebras con el runtime cbcore 2.6.0, sobre 6915 pasos, batch global de 32 y una tasa de aprendizaje pico de 0.15. La longitud maxima de secuencia durante el entrenamiento fue de 8192 tokens. No se aplicaron residual dropout, stochastic depth ni LayerDrop (todos a 0.0), de modo que la unica regularizacion por dropout es la de atencion.

La innovacion experimental del checkpoint es el esquema de attention dropout: el valor 0.2 es el extremo final de una programacion de dropout dependiente de la capa con escalado lineal (`linear`), no una probabilidad uniforme. El autor advierte explicitamente de esta distincion. El dataset combina CommonPile con un pool TPP de 103000 millones de tokens barajado globalmente, con posible repeticion limitada en el subconjunto Pressbooks. No se documenta RLHF, DPO ni fases de alineacion posteriores al preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva basica, derivada del preentrenamiento sobre CommonPile.
- Contexto de hasta 8192 tokens, adecuado para documentos de longitud media.
- Razonamiento y codigo: no se documentan capacidades especificas ni evaluaciones al respecto.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el dataset base (CommonPile) es mayoritariamente en ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion sobre regularizacion en atencion: el checkpoint sirve para comparar el efecto de una programacion lineal de attention dropout con extremo 0.2 frente a otras variantes de la misma ablacion, manteniendo constantes el resto de hiperparametros.
- Reproduccion de experimentos Cerebras: permite reentrenar o evaluar la misma configuracion (`ad0.2_ild_tpp2`) con el runtime cbcore y verificar la curva de perdida reportada.
- Estudio de regimenes de tokens por parametro: con 2 TPP nominales y 1.812 millones de tokens vistos, es util para analizar el comportamiento en regimen de undertraining frente a checkpoints con mas datos.
- Baseline de modelos de ~900M con contexto de 8K: sirve como referencia en comparaciones controladas de perplejidad sobre CommonPile.
- Pruebas de infraestructura de carga personalizada: valida flujos de `trust_remote_code=True` y conversion de checkpoints `.mdl` a formato Hugging Face.
- Experimentos de eficiencia con ALiBi: permite medir el coste de extrapolacion posicional con ALiBi en secuencias cercanas a 8192 tokens en hardware consumer o de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,8 GB solo para pesos (906M parametros), mas overhead de activaciones y cache KV para 8192 tokens.
- En fp32: alrededor de 3,6 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para contexto corto en precision media; para contexto completo de 8192 tokens conviene disponer de 16 GB o mas (RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4070 o superiores, siempre que se gestione la cache KV.
- Opciones de despliegue: al requerir `custom_code` y pesos PyTorch, la integracion con vLLM, llama.cpp, Ollama o TGI no esta documentada; la carga directa con `transformers` y `trust_remote_code=True` es la via indicada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 906M 8K (este checkpoint) | ~906M | 8192 | no disponible | Hugging Face, requiere `custom_code` |
| Alternativas de ~1B con contexto 8K | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma familia Celerity ni de resultados que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Modelo experimental de ablacion: no esta pensado para uso en produccion ni para tareas de usuario final.
- Entrenamiento limitado: 1.812 millones de tokens y 2 TPP nominales, muy por debajo de lo habitual en modelos desplegables; es esperable una calidad baja en tareas generativas.
- Sesgos: no documentados, pero heredados del dataset CommonPile; no se ha realizado ninguna fase de alineacion.
- Riesgo de alucinacion: alto, dado el regimen de undertraining y la ausencia de RLHF/DPO.
- Idiomas: no se documentan; el sesgo hacia el ingles es probable.
- Licencia: no disponible, por lo que no se puede confirmar el uso comercial.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene revisarlo antes de cargar el modelo.
- El dropout de atencion no es uniforme: el valor 0.2 es el extremo de una programacion lineal por capa; interpretarlo como dropout uniforme llevaria a conclusiones erroneas en evaluaciones.
- El dropout se desactiva con `model.eval()`; cualquier evaluacion debe hacerse en ese modo para reproducir el comportamiento previsto.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0p2-ild-tpp2
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
