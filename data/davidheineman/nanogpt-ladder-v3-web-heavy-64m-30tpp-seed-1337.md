# davidheineman/nanogpt-ladder-v3-web-heavy-64m-30tpp-seed-1337

## Resumen

NanoGPT 64M — Web heavy — 30 tokens per parameter es un modelo de lenguaje de pequeno tamano (64 millones de parametros) entrenado desde cero con el framework NanoGPT, un proyecto de referencia minimalista para preentrenamiento de transformers. Lo desarrolla el usuario davidheineman y forma parte de una serie de experimentos etiquetada como "ladder", orientada al estudio cientifico de los datos de entrenamiento en contextos de reinforcement learning (science-of-rl-data).

El modelo se ha preentrenado sobre una mezcla de datos "web-heavy" (con predominio de contenido web) durante 30 tokens por parametro, lo que equivale a unos 1.920 millones de tokens procesados. Esta escala de entrenamiento (30 TPP) es superior a la regla clasica de Chinchilla (20 TPP) y sugiere un interes en estudiar el efecto de sobrentrenar modelos pequenos con mezclas de datos concretas.

Su relevancia es fundamentalmente de investigacion: no es un modelo de proposito general ni compite en benchmarks de produccion, sino una pieza reproducible dentro de un barrido experimental (con semilla fija, seed 1337) para analizar como afectan la composicion del corpus y la proporcion de tokens por parametro al rendimiento final. El repositorio contiene unicamente los pesos (`model.pt`) y el codigo de arquitectura (`model.py`), sin tokenizador ni pipeline de inferencia empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (NanoGPT, estilo GPT-2) |
| Parametros totales | 64 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`model.pt`); codigo en `model.py` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only al estilo GPT-2 implementado en NanoGPT, con 64 millones de parametros. El repositorio incluye el codigo de definicion en `model.py`, pero la model card no detalla numero de capas, dimensiones de embedding, numero de cabezas de atencion ni longitud de contexto, por lo que estos datos figuran como no disponibles.

El entrenamiento se realizo sobre una mezcla de datos "web-heavy" durante 30 tokens por parametro, es decir, aproximadamente 1.920 millones de tokens para un modelo de 64M. La semilla fija (1337) y la nomenclatura "ladder-v3" indican que forma parte de un barrido controlado de experimentos para estudiar el impacto de la mezcla de datos y la cantidad de tokens por parametro. No se documenta en la model card el uso de RLHF, DPO, instruccion tuning ni ninguna innovacion de decodificacion; el modelo parece ser un preentrenamiento base puro.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano del modelo (64M) y por tratarse de un modelo base sin ajuste por instrucciones.
- Modelado de lenguaje de siguiente token; no se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; la mezcla "web-heavy" sugiere predominio de ingles.
- No se documentan modos especiales (thinking mode, vision, audio).

## Casos de uso

- Investigacion sobre mezclas de datos: sirve como punto de comparacion reproducible (seed 1337, 30 TPP) frente a otras variantes de la serie "ladder" para medir el efecto de la composicion del corpus en la perdida de validacion.
- Experimentos de escalado de tokens por parametro: permite contrastar el rendimiento de un modelo de 64M entrenado a 30 TPP frente a variantes con menos o mas tokens por parametro.
- Baseline en estudios de science-of-rl-data: util como modelo de referencia de bajo coste antes de aplicar tecnicas de RL o filtrado de datos.
- Prototipado rapido en CPU o GPU de gama baja: sus 64M de parametros permiten iterar en local sin infraestructura dedicada.
- Docencia y reproduccion de NanoGPT: el par `model.py` + `model.pt` facilita estudiar el ciclo completo de preentrenamiento de un transformer pequeno.
- Pruebas de pipelines de evaluacion: modelo ligero para validar herramientas de scoring (perplejidad, benchmarks sinteticos) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 256 MB solo para pesos (64M x 4 bytes), mas overhead de activaciones y contexto.
- VRAM estimada en fp16/bf16: aproximadamente 128 MB para pesos.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU.
- Despliegue: al usar formato PyTorch nativo con codigo propio, requiere cargar `model.py` y `model.pt`; no hay conversion documentada a GGUF, safetensors ni integracion con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles; por el tamano, se espera inferencia en milisegundos en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NanoGPT 64M web-heavy 30 TPP (este) | 64M | no disponible | no disponible | PyTorch nativo | Preentrenamiento base, experimento de mezcla de datos |
| GPT-2 small | 124M | 1024 | MIT | PyTorch, safetensors, GGUF | Referencia clasica, casi el doble de parametros |
| Pythia-70M | 70M | 2048 | Apache 2.0 | safetensors | Suite de investigacion con checkpoints intermedios |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | safetensors, GGUF | Modelo pequeno moderno con ajuste por instrucciones |

La comparacion es orientativa: este modelo es un artefacto de investigacion sin tokenizador ni pipeline publicados, por lo que su uso directo frente a alternativas empaquetadas es limitado.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene conversaciones coherentes.
- Tamano muy reducido (64M): capacidad limitada de razonamiento, conocimiento factual y coherencia en textos largos.
- Riesgo elevado de alucinacion y de generar texto plausible pero incorrecto.
- Licencia no especificada: no queda claro si se permite uso comercial; conviene contactar con el autor antes de cualquier uso en produccion.
- Idiomas y contexto no documentados: no se puede garantizar comportamiento multilingue ni ventanas de contexto concretas.
- Sin tokenizador ni pipeline de inferencia publicados: la reproducibilidad depende de reconstruir el entorno NanoGPT a partir de `model.py`.
- Entrenado sobre datos web sin filtrado documentado: posible presencia de sesgos y contenido de baja calidad en el corpus.
- No apto para produccion sin evaluacion previa y sin una licencia clara.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-web-heavy-64m-30tpp-seed-1337
- Repositorio NanoGPT (referencia del framework): https://github.com/karpathy/nanoGPT
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
