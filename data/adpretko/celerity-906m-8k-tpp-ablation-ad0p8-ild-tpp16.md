# adpretko/celerity-906m-8k-tpp-ablation-ad0p8-ild-tpp16

## Resumen

Celerity 906M 8K es un checkpoint de la familia Celerity, un modelo de lenguaje de aproximadamente 906 millones de parametros entrenado por Cerebras y convertido al formato de Hugging Face por el usuario adpretko. Se trata de una ablacion concreta de un experimento de entrenamiento mas amplio, identificada como `ad0.8_ild_tpp16`, cuyo proposito es estudiar el efecto de un schedule de attention dropout dependiente de la capa (con valor final 0.8 y escalado lineal) sobre el rendimiento del modelo.

El modelo emplea una arquitectura transformer con embeddings posicionales de tipo ALiBi y una longitud maxima de secuencia de 8192 tokens. Fue entrenado sobre unos 14.500 millones de tokens (14,5B) procedentes de CommonPile, con un pool TPP (tokens per parameter) de 103B tokens globalmente mezclado, lo que da una ratio nominal de 16 tokens por parametro. El entrenamiento se realizo en 4 sistemas CSX de Cerebras durante 24.588 pasos.

Su relevancia es fundamentalmente de investigacion: al tratarse de una ablacion aislada de un estudio mas amplio, permite a otros investigadores reproducir o comparar el impacto de tecnicas de regularizacion especificas (attention dropout escalado por capa) en modelos de escala media. No es un modelo pensado para produccion ni para uso general, y su model card no documenta capacidades, benchmarks ni casos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con embeddings posicionales ALiBi |
| Parametros totales | 906M (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (repo de 1,8 GB), requiere `trust_remote_code=True` |
| Tokens de entrenamiento | 14.502.592.512 (14,5B) |
| Ratio tokens/parametro | 16 (nominal) |
| Dataset | CommonPile, pool TPP de 103B tokens globalmente mezclado |
| Pasos de entrenamiento | 24.588 |
| Batch global | 72 |
| Learning rate pico | 0.15 |
| Weight decay | 0.0013897449311354713 |
| tau_ema | 0.19509693103685663 |
| Attention dropout | endpoint 0.8, escalado lineal por capa |
| Residual dropout / stochastic depth / layerdrop | 0.0 / 0.0 / 0.0 |
| Sistemas de entrenamiento | 4 CSX (Cerebras) |
| Runtime de origen | cbcore 2.6.0 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de unos 906 millones de parametros con embeddings posicionales ALiBi en lugar de posiciones aprendidas o RoPE. Esta eleccion permite extender la longitud de contexto hasta 8192 tokens sin necesidad de reentrenamiento posicional, y es coherente con la tradicion de modelos entrenados en hardware Cerebras. No se documenta el numero de capas, dimension del modelo ni numero de cabezas de atencion.

El entrenamiento se realizo sobre CommonPile, un corpus de datos abiertos, aumentado con un pool TPP de 103B tokens globalmente mezclado (con posible repeticion limitada para Pressbooks). Se completaron 24.588 pasos con un batch global de 72, un learning rate pico de 0.15 y weight decay de aproximadamente 0.00139. La innovacion tecnica central de esta ablacion es el uso de un schedule de attention dropout dependiente de la capa: el valor 0.8 es el endpoint de una rampa lineal a lo largo de las capas, no una probabilidad uniforme de dropout. El dropout se desactiva durante la evaluacion estandar con `model.eval()`. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicional.

## Capacidades

- Generacion de texto autoregresiva basica, derivada de un transformer estandar.
- Razonamiento y codigo: no se documentan capacidades especificas ni evaluaciones al respecto.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el corpus CommonPile es predominantemente en ingles.
- Capacidades especiales (vision, audio, thinking mode): no documentadas.
- Ventana de contexto de 8192 tokens para generacion condicionada.

## Casos de uso

- Investigacion sobre regularizacion: el modelo sirve como punto de comparacion en estudios sobre el efecto del attention dropout escalado por capa frente a dropout uniforme, dado que su configuracion exacta esta documentada.
- Reproducibilidad de ablaciones: permite a otros grupos cargar el checkpoint y verificar resultados de experimentos de entrenamiento realizados en Cerebras.
- Analisis de embeddings posicionales: util para estudiar el comportamiento de ALiBi en contextos de hasta 8192 tokens en modelos de escala media.
- Evaluacion de modelos pequenos en tareas de lenguaje: puede emplearse como baseline en benchmarks de clasificacion o generacion de texto corto, siempre que se documenten sus limitaciones.
- Estudio de eficiencia de entrenamiento: la ratio de 16 tokens por parametro y los detalles del batch permiten analizar la relacion entre datos y rendimiento en esta escala.
- Docencia y formacion: como ejemplo didactico de como se documenta una ablacion de entrenamiento y como se convierte un checkpoint de Cerebras a Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,8 GB, lo que sugiere pesos en precision de 16 bits (aproximadamente 1,8 GB para 906M parametros). En fp16 se necesitan unos 2 GB de VRAM mas overhead de activaciones; en fp32, unos 3,6 GB.
- GPU recomendadas: cualquier GPU consumer moderna con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4090) puede alojar el modelo en fp16. Para lotes grandes o contexto de 8192 tokens conviene una GPU con 16 GB o mas.
- Cabe en GPU consumer: si, en la mayoria de GPU con 6 GB o mas en cuantizacion de 16 bits.
- Opciones de despliegue: al requerir `trust_remote_code=True` y pesos PyTorch personalizados, el despliegue con vLLM, TGI o llama.cpp no esta garantizado; la via mas segura es PyTorch con `transformers` y `trust_remote_code=True`. La conversion a GGUF no esta documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 906M 8K (esta ablacion) | 906M | 8192 | no disponible | Hugging Face, requiere trust_remote_code |
| Modelos de ~1B de proposito general (p. ej. familias tipo Llama, Qwen, Gemma en esa escala) | ~1B | variable (2K-128K) | variable (a menudo permisiva) | amplia, con ecosistema de herramientas |
| Otros checkpoints Cerebras/Celerity | variable | variable | no disponible | segun publicacion del autor |

No se dispone de datos de rendimiento comparables para esta ablacion, por lo que la comparativa se limita a parametros, contexto y disponibilidad.

## Limitaciones y advertencias

- Es una ablacion de investigacion, no un modelo afinado para uso general; su calidad en tareas reales no esta evaluada.
- No se documentan sesgos conocidos, pero el corpus CommonPile y la ausencia de alineacion implican riesgos de sesgo y de generacion de contenido inapropiado.
- Riesgo de alucinacion elevado por la falta de RLHF/DPO y por el limitado volumen de entrenamiento (14,5B tokens).
- Contexto limitado a 8192 tokens; no hay soporte documentado de extension.
- Idiomas no documentados; el entrenamiento parece centrado en ingles.
- Licencia no disponible: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor antes de cualquier uso en produccion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar el codigo antes de cargarlo.
- El attention dropout con endpoint 0.8 es agresivo; aunque se desactiva en `model.eval()`, puede afectar a la estabilidad si se usa el modelo en modo entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0p8-ild-tpp16
- Perfil del autor: https://huggingface.co/adpretko
- Cerebras (organizacion que entreno el checkpoint original): https://www.cerebras.ai
- CommonPile (dataset de entrenamiento): https://huggingface.co/datasets/common-pile
