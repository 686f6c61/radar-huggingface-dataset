# davidheineman/nanogpt-ladder-v3-math-heavy-16m-30tpp-seed-1337

## Resumen

NanoGPT 16M — Math heavy — 30 tokens per parameter es un modelo de lenguaje de pequeno tamano (16 millones de parametros) entrenado desde cero con la implementacion NanoGPT, un proyecto minimalista de Andrej Karpathy para reproducir el entrenamiento de transformadores decoder-only de GPT-2. El autor del repositorio, davidheineman, lo publica dentro de una linea de trabajo etiquetada como "science-of-rl-data" y "reinforcement-learning", lo que sugiere que forma parte de un estudio sobre la composicion de datos de entrenamiento y su efecto en el aprendizaje, mas que un modelo destinado a uso productivo.

El nombre del checkpoint indica tres decisiones de diseno: una mezcla de datos con alta proporcion de contenido matematico ("math-heavy"), un presupuesto de entrenamiento de 30 tokens por parametro (es decir, unos 480 millones de tokens vistos) y una semilla concreta (seed 1337) para reproducibilidad. Se trata, por tanto, de un modelo de investigacion reproducible, no de un asistente general.

Su relevancia es acotada: sirve como punto de referencia controlado para estudiar como varia el rendimiento de un modelo diminuto segun la mezcla de datos y la semilla, y para validar pipelines de entrenamiento. No compite con modelos de produccion ni esta pensado para ello. La model card es extremadamente escueta y no documenta licencia, idiomas ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (NanoGPT, estilo GPT-2) |
| Parametros totales | 16M (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`model.pt`), codigo en `model.py` |

## Arquitectura y entrenamiento

La arquitectura es la de NanoGPT: un transformer decoder-only con atencion causal multi-cabeza, normalizacion de capas pre-LN, embeddings aprendidos y capas feed-forward con activacion GELU. El codigo de arquitectura se distribuye junto a los pesos en `model.py`, lo que permite reconstruir el modelo sin dependencias de librerias de alto nivel. No se especifican el numero de capas, dimensiones ocultas ni numero de cabezas, por lo que la configuracion exacta no esta disponible en la informacion proporcionada.

El entrenamiento se realizo sobre una "math-heavy mixture" durante 30 tokens por parametro, lo que con 16M de parametros equivale a aproximadamente 480 millones de tokens procesados. La semilla 1337 indica que el experimento busca reproducibilidad. No se documenta si hubo fases de ajuste fino supervisado, RLHF o DPO; las etiquetas "reinforcement-learning" y "science-of-rl-data" apuntan a que el modelo forma parte de un estudio sobre datos para RL, pero no se confirma que se haya aplicado RL a este checkpoint concreto. No se detalla la composicion exacta del dataset ni el tokenizador empleado.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por su tamano de 16M de parametros.
- Razonamiento matematico elemental, presumiblemente favorecido por la mezcla de datos math-heavy, aunque sin datos de evaluacion publicados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles; el modelo card no especifica idiomas de entrenamiento.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Reproduccion de experimentos de ciencia de datos de entrenamiento: el checkpoint con semilla fija (1337) y presupuesto definido (30 tokens por parametro) permite replicar exactamente una condicion experimental y comparar con otras semillas o mezclas.
- Estudio del efecto de la mezcla de datos en modelos pequenos: al ser "math-heavy", sirve para medir cuanto mejora (o empeora) un modelo diminuto en tareas aritmeticas frente a mezclas generalistas.
- Docencia y formacion: el par `model.py` + `model.pt` es un ejemplo autocontenido de entrenamiento de un GPT desde cero, util en cursos de aprendizaje automatico.
- Pruebas de pipelines de inferencia: su tamano (0.1 GB de repo) lo hace idoneo para validar integraciones de PyTorch, scripts de carga de pesos y entornos de evaluacion sin coste de GPU.
- Baseline en investigacion de RL sobre datos: como referencia de partida en estudios que comparan politicas entrenadas con RL frente a modelos preentrenados de igual escala.
- Pruebas de robustez y sesgo a escala reducida: permite experimentar con metodos de evaluacion de alucinacion y sesgo en modelos minimos antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (16M de parametros ocupan unos 64 MB en FP32, 32 MB en FP16); el repositorio completo pesa 0.1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 2060, RTX 3060, RTX 4090) e incluso CPU para inferencia en tiempo real.
- Cabe en cualquier GPU consumer y en la mayoria de entornos integrados; tambien es viable en CPU.
- Opciones de despliegue: PyTorch nativo con el `model.py` incluido; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos en GGUF o safetensors limita el uso de esos runners sin conversion previa.
- Latencia y throughput: no disponibles; por el tamano, se espera latencia de milisegundos por token en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NanoGPT 16M math-heavy (este) | 16M | no disponible | no disponible | Hugging Face (0.1 GB) |
| GPT-2 small (OpenAI) | 124M | 1024 tokens | MIT | Hugging Face |
| TinyLlama 1.1B | 1.1B | 2048 tokens | Apache 2.0 | Hugging Face |
| SmolLM 135M | 135M | 2048 tokens | Apache 2.0 | Hugging Face |

La comparacion es orientativa: este checkpoint es dos ordenes de magnitud menor que GPT-2 small y no dispone de evaluacion publicada, por lo que no es directamente comparable en rendimiento con los modelos de la tabla. Su interes es metodologico (reproducibilidad, mezcla de datos), no de capacidad.

## Limitaciones y advertencias

- Modelo de 16M de parametros: capacidad linguistica y de razonamiento muy limitada; no apto para uso en produccion ni para tareas abiertas.
- Sin licencia declarada: no se puede asumir permiso de uso comercial; conviene contactar con el autor antes de cualquier uso fuera de investigacion.
- Sin idiomas documentados: se desconoce la cobertura linguistica y la calidad en castellano.
- Riesgo elevado de alucinacion y de generar texto incoherente, especialmente fuera del dominio matematico.
- Sin datos de evaluacion: no hay evidencia publicada de su rendimiento en MMLU, GSM8K ni otras pruebas.
- Formato de pesos nativo PyTorch: requiere el `model.py` del repositorio para cargarse; no hay versiones GGUF ni safetensors.
- Contexto no documentado: se desconoce la ventana maxima y el tokenizador, lo que dificulta su integracion en pipelines estandar.
- El nombre incluye "reinforcement-learning" como etiqueta, pero no se confirma que se haya aplicado RL a este checkpoint; no debe asumirse alineacion ni instruccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-math-heavy-16m-30tpp-seed-1337
- Repositorio NanoGPT de referencia: https://github.com/karpathy/nanoGPT
