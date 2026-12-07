# adpretko/celerity-906m-8k-tpp-ablation-ad0p2-ild-tpp16

## Resumen

Celerity 906M 8K es un checkpoint de investigación de la familia Celerity, entrenado por Cerebras y convertido posteriormente al formato de Hugging Face por el usuario adpretko. Se trata de un modelo de lenguaje de aproximadamente 906 millones de parámetros con una ventana de contexto de 8192 tokens, diseñado como parte de una ablación sobre el número de tokens por parámetro (TPP, tokens per parameter) en el entrenamiento. El identificador concreto (`ad0.2_ild_tpp16`) indica un experimento con un endpoint de dropout de atención de 0.2, un escalado lineal del dropout dependiente de la capa y un objetivo nominal de 16 tokens por parámetro.

El modelo se entrenó sobre CommonPile, un corpus abierto, combinado con un pool TPP de 103000 millones de tokens con mezcla global, lo que sitúa el entrenamiento en 14 502 592 512 tokens efectivos a lo largo de 24 588 pasos. Emplea embeddings posicionales ALiBi en lugar de posiciones absolutas aprendidas, lo que facilita la extrapolación a secuencias largas y es coherente con su contexto de 8K.

Su relevancia es fundamentalmente metodológica: no es un modelo orientado a producción, sino un artefacto de ablación que permite estudiar cómo afectan las tasas de dropout de atención y la relación tokens/parámetro al rendimiento final. La información pública disponible es limitada (sin licencia declarada, sin idiomas especificados, sin benchmarks), por lo que debe tratarse como material de investigación reproducible más que como un modelo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings posicionales ALiBi (según model card) |
| Parametros totales | Aproximadamente 906M (según nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | No disponible (pesos en formato PyTorch; cuantización posible vía herramientas externas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (repo de 1.8 GB), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con embeddings posicionales ALiBi, una elección que evita parámetros posicionales aprendidos y permite manejar secuencias de hasta 8192 tokens. La innovación principal del experimento reside en el esquema de dropout de atención: en lugar de una tasa uniforme, se aplica una programación dependiente de la capa con escalado lineal, cuyo endpoint es 0.2. La model card aclara explícitamente que estas tasas no son probabilidades uniformes de dropout, sino extremos de una programación lineal por capa. El dropout se desactiva con `model.eval()` durante la evaluación ordinaria.

El entrenamiento se realizó en 4 sistemas CSX de Cerebras con el runtime cbcore 2.6.0, durante 24 588 pasos y un total de 14 502 592 512 tokens. Se usó un batch global de 72, learning rate pico de 0.15, weight decay de aproximadamente 0.00139 y un tau_ema de 0.195. El dataset combina CommonPile con un pool TPP de 103000 millones de tokens con mezcla global, con posible repetición limitada en la porción de Pressbooks. No se aplicaron residual dropout, stochastic depth ni LayerDrop. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva con contexto de hasta 8192 tokens.
- Modelado de lenguaje base; no se documenta ajuste por instrucciones ni modo de razonamiento explícito.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingües: no documentadas; el corpus de entrenamiento (CommonPile) es mayoritariamente inglés.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.
- Al ser un checkpoint de ablación, su utilidad principal es la experimentación y la comparación metodológica, no el uso directo como asistente.

## Casos de uso

- Investigación sobre tokens por parámetro: el modelo permite reproducir y analizar el efecto del objetivo TPP (16 en este caso) sobre la pérdida y las capacidades emergentes, comparándolo con otros checkpoints de la misma serie.
- Estudio de esquemas de dropout de atención: sirve para evaluar empíricamente cómo una programación lineal por capa con endpoint 0.2 afecta a la estabilidad y generalización del entrenamiento.
- Experimentos con ALiBi en contexto medio: útil para probar extrapolación posicional y comportamiento en secuencias cercanas a 8K tokens frente a posiciones absolutas.
- Modelado de lenguaje sobre CommonPile: puede emplearse para tareas de continuación de texto y perplejidad sobre dominios representados en ese corpus.
- Baseline para ajuste fino: al ser un modelo de 906M en formato PyTorch, puede servir como punto de partida para fine-tuning en tareas concretas con recursos moderados.
- Reproducibilidad de entrenamiento en Cerebras: el detalle de hiperparámetros y procedencia permite replicar o auditar el experimento en la infraestructura CSX.
- Evaluación de conversión de formato: útil para validar el pipeline de conversión desde checkpoints `.mdl` de Cerebras a Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1.8-2 GB de pesos, más overhead de activaciones y caché KV; en la práctica unos 4-6 GB para contexto de 8K.
- En cuantización de 8 bits: alrededor de 1 GB de pesos; en 4 bits, en torno a 0.5-0.6 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; también A100/H100 para despliegues por lotes.
- Cabe holgadamente en GPU consumer, incluso en tarjetas de 8 GB con cuantización.
- Opciones de despliegue: PyTorch nativo con `trust_remote_code=True`; conversión a GGUF para llama.cpp/Ollama; vLLM o TGI requerirían adaptar el código personalizado, ya que el modelo no usa una arquitectura estándar registrada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 906M 8K (este) | ~906M | 8192 | No disponible | Hugging Face, código personalizado |
| Modelos de ~1B tipo Llama/Qwen (referencia genérica) | ~1B | 2K-32K según variante | Licencias abiertas habituales | Amplia, ecosistema estándar |
| Checkpoints de ablación de otras series Cerebras | Variable | Variable | No disponible | Repos de investigación |

No se dispone de datos de rendimiento comparativo para este checkpoint concreto; la comparación debe hacerse por parámetros y contexto, no por benchmarks.

## Limitaciones y advertencias

- Modelo de investigación sin benchmarks publicados; no hay evidencia de calidad en tareas downstream.
- Sin licencia declarada: el uso comercial es jurídicamente incierto y debe consultarse con el autor.
- Idiomas no especificados; el corpus (CommonPile) sugiere predominio del inglés, con cobertura limitada de castellano.
- Riesgo de alucinación y sesgos heredados del corpus de entrenamiento, sin filtrado por RLHF documentado.
- No es un modelo ajustado por instrucciones; no debe esperarse comportamiento de asistente.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de cargarlo.
- El esquema de dropout de atención es específico del experimento y no debe interpretarse como una propiedad del modelo en inferencia (se desactiva con `model.eval()`).
- Posible repetición limitada de datos en la porción de Pressbooks, lo que puede sesgar el comportamiento en ese dominio.
- Sin soporte documentado de tool calling ni agentes; integrarlo en pipelines de producción requeriría trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0p2-ild-tpp16
- CommonPile (dataset de entrenamiento): no disponible en la información proporcionada
- Paper o blog de Cerebras sobre Celerity: no disponible en la información proporcionada
- Repositorio cbcore: no disponible en la información proporcionada
- Commit del conversor: `0e3d5d375695293479df9d2a3717f05f71a345b4` (sin URL asociada en la información disponible)
