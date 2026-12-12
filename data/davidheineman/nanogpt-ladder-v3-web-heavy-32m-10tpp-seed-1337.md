# davidheineman/nanogpt-ladder-v3-web-heavy-32m-10tpp-seed-1337

## Resumen

NanoGPT 32M — Web heavy — 10 tokens per parameter es un modelo de lenguaje de pequeno tamano (32 millones de parametros) publicado por el usuario davidheineman en Hugging Face. Se trata de un checkpoint de investigación dentro de una familia de experimentos etiquetada como "science-of-rl-data", orientada al estudio de los datos empleados en reinforcement learning y en el preentrenamiento de modelos de lenguaje. El modelo sigue la implementacion de referencia NanoGPT, el conocido repositorio de Andrej Karpathy que reproduce de forma minimalista el entrenamiento de un transformer decoder-only al estilo GPT.

El modelo se ha preentrenado sobre una mezcla de datos "web-heavy" (con predominio de contenido web) durante 10 tokens por parametro, lo que equivale aproximadamente a 320 millones de tokens de entrenamiento. Esta escala es deliberadamente pequena: el objetivo no es competir con modelos de produccion, sino servir como punto de comparacion controlado en estudios sobre mezclas de datos, escalado y tecnicas de RL aplicadas a modelos pequenos.

Su relevancia es por tanto metodologica: permite a investigadores reproducir y analizar el efecto de distintas proporciones de datos web en modelos de 32M de parametros, con un coste computacional muy bajo. No dispone de model card detallada, licencia declarada ni información sobre idiomas, y sus pesos se distribuyen en formato nativo de PyTorch (`model.pt`), no en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (NanoGPT) |
| Parametros totales | 32M (aproximadamente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP32 nativo de PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`model.pt`); codigo de arquitectura en `model.py` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura NanoGPT, un transformer decoder-only con atencion causal multi-cabeza, normalizacion tipo LayerNorm y embeddings posicionales aprendidos, tal como se define en el fichero `model.py` incluido en el repositorio. Con 32M de parametros, se situa en el rango de los modelos de juguete para investigación, muy por debajo de los modelos de miles de millones de parametros que dominan el ecosistema actual.

El entrenamiento se realizo sobre una mezcla de datos denominada "web-heavy", cuyo contenido exacto no se detalla en la model card, durante 10 tokens por parametro (aproximadamente 320M de tokens). No se especifica si hubo fases de ajuste fino supervisado, RLHF o DPO, ni se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El nombre del repositorio incluye la semilla 1337, lo que sugiere que forma parte de un barrido experimental con multiples semillas para medir varianza.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por su tamano de 32M de parametros.
- Razonamiento y conocimiento del mundo muy limitados, propios de un modelo de esta escala.
- Generacion de codigo y matematicas: no fiable a esta escala.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; probablemente limitadas al ingles por la composicion web-heavy.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre mezclas de datos: el modelo sirve como punto de control para medir el efecto de una mezcla "web-heavy" frente a otras proporciones en el mismo presupuesto de tokens.
- Reproducibilidad de experimentos: al incluir `model.py` y pesos nativos, permite reproducir exactamente el entrenamiento y la inferencia en entornos de investigación.
- Educacion y docencia: util para explicar el funcionamiento interno de un transformer GPT a estudiantes, dado su bajo coste y codigo legible.
- Baseline en estudios de escalado: comparar curvas de perdida frente a modelos de mayor tamano con la misma mezcla de datos.
- Pruebas de infraestructura de entrenamiento: validar pipelines de preprocesado, tokenizacion y checkpoints con un modelo que entrena en minutos.
- Experimentos de RL sobre datos: como parte de la familia "science-of-rl-data", sirve para estudiar tecnicas de seleccion o ponderacion de datos en modelos pequenos antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (32M parametros × 4 bytes ≈ 128 MB de pesos, mas activaciones y cache de atencion).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para inferencia.
- Cabe en cualquier GPU consumer e integrada; tambien en Raspberry Pi y entornos embebidos.
- Opciones de despliegue: PyTorch nativo (cargando `model.pt` con `model.py`); no hay versiones GGUF ni soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; a esta escala la latencia es del orden de milisegundos en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT 32M web-heavy (este) | 32M | no disponible | no disponible | PyTorch | Hugging Face |
| GPT-2 small | 124M | 1024 | MIT | PyTorch, safetensors, GGUF | Hugging Face, OpenAI |
| NanoGPT (Karpathy, referencia) | variable (10M-124M) | configurable | MIT | PyTorch | GitHub |
| Pythia-70M | 70M | 2048 | Apache 2.0 | safetensors | Hugging Face |

La comparativa es aproximada: este modelo se distingue por su caracter experimental y su falta de documentacion de licencia e idiomas, frente a alternativas como GPT-2 small o Pythia-70M, que cuentan con licencias claras y ecosistema de herramientas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre datos web, es probable que herede sesgos presentes en ese corpus.
- Riesgo de alucinacion: alto en terminos relativos, dado el reducido tamano del modelo y su limitada capacidad de almacenar conocimiento factual.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y los idiomas soportados no se especifican.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se recomienda su uso comercial sin aclaracion previa del autor.
- Caveats para produccion: no apto para aplicaciones en produccion; es un artefacto de investigación sin garantias de calidad, seguridad ni soporte.
- Formato de pesos no estandar: al distribuirse solo en `model.pt`, requiere cargar el codigo de `model.py`, lo que complica su integracion con herramientas estandar del ecosistema.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-web-heavy-32m-10tpp-seed-1337
- Repositorio NanoGPT de referencia: https://github.com/karpathy/nanoGPT
