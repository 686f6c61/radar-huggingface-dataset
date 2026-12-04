# Jlonge4/nanochat-d20-neuron

## Resumen

nanochat-d20-neuron es un modelo de lenguaje de 897 millones de parametros derivado del proyecto educativo nanochat de Andrej Karpathy, adaptado y entrenado por Jlonge4 sobre hardware AWS Trainium. Concretamente, se trata de la variante d20 (20 capas, dimension de embedding de 1280) del modelo base de nanochat, preentrenada durante 3.320 pasos sobre 3.480 millones de tokens en precision bf16 y posteriormente ajustada con 456 pasos de SFT para conversacion.

El interes del modelo no reside en su capacidad bruta, sino en su caracter de demostracion tecnica: es un port del codigo original de nanochat a AWS Neuron, el stack de compilacion para aceleradores Trainium. El autor mantiene un fork especifico (jlonge4/nanochat-neuron) que anade cinco ficheros de adaptacion sobre el commit 92d63d4 de karpathy/nanochat, y este checkpoint es el resultado de ejecutar ese pipeline sobre una instancia trn2.48xlarge con 64 NeuronCores.

Es, por tanto, un modelo de referencia para quienes quieran reproducir el entrenamiento de un LLM pequeno de punta a punta en Trainium, o para quienes necesiten un checkpoint ligero y de licencia MIT con el que experimentar con el pipeline de nanochat en CPU o en Neuron sin partir de cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (nanochat, estilo GPT) |
| Parametros totales | 897M |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (checkpoints del pipeline nanochat, presumiblemente safetensors/pt) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de nanochat: un transformer decoder-only denso con 20 capas y dimension de embedding de 1280, que da lugar a los 897 millones de parametros. El preentrenamiento se ejecuto durante 3.320 pasos sobre 3.480 millones de tokens en bf16, lo que supone una relacion de aproximadamente 3,9 tokens por parametro, bastante por debajo de los regimenes de sobrentrenamiento habituales en modelos pequenos modernos. Posteriormente se aplico un ajuste supervisado (SFT) de 456 pasos para obtener la variante de chat.

La innovacion tecnica principal es el propio port a AWS Neuron: el autor anadio cinco ficheros al repositorio original para que el entrenamiento corriera sobre 64 NeuronCores de una instancia trn2.48xlarge. El repositorio no incluye el estado del optimizador, solo los pesos del modelo base, los del SFT y el tokenizer. No se detalla en la informacion disponible la composicion del dataset, ni si hubo RLHF o DPO mas alla del SFT.

## Capacidades

- Generacion de texto autoregresiva y conversacion multi-turno basica mediante el checkpoint de SFT.
- Razonamiento y conocimiento general limitados por su tamano (897M) y por el volumen de entrenamiento (3,48B tokens).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso estructurado.
- Capacidades multilingues no documentadas; el modelo card no declara idiomas.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking).
- Ejecutable en CPU mediante el script chat_cli del repositorio, y en Trainium con bfloat16.

## Casos de uso

- Reproduccion de experimentos de entrenamiento en AWS Trainium: sirve como checkpoint de referencia para validar que un pipeline Neuron produce resultados comparables al entrenamiento en GPU, usando la configuracion d20 como punto de partida.
- Docencia y formacion en LLMs: su tamano reducido y su licencia MIT permiten diseccionar el ciclo completo (tokenizer, preentrenamiento, SFT) en un curso o taller sin infraestructura costosa.
- Pruebas de integracion del stack Neuron: util para verificar versiones del compilador, del runtime y del hardware trn2 antes de escalar a modelos mayores.
- Prototipado de interfaces de chat: el script chat_cli permite levantar una CLI conversacional en CPU para validar flujos de producto sin depender de APIs externas.
- Benchmarking de ports: comparar throughput y perdida entre la ejecucion en Neuron y en GPU sobre el mismo commit de nanochat para medir la madurez del ecosistema.
- Base para fine-tuning ligero: al ser un modelo pequeno con licencia permisiva, se puede ajustar en un unico acelerador para tareas acotadas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,8 GB en bf16 para los 897M parametros, mas el overhead de activaciones y del tokenizer; en cuantizacion de 8 bits o 4 bits (no documentada oficialmente) cabria en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia bastar en bf16; para entrenamiento o fine-tuning conviene una RTX 3090, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: el repositorio jlonge4/nanochat-neuron con scripts.chat_cli en modo CPU o Trainium; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nanochat-d20-neuron | 897M | no disponible | MIT | Hugging Face, repo de 5,3 GB |
| nanochat d20 original (Karpathy) | 897M | no disponible | MIT | Repositorio karpathy/nanochat |
| SmolLM2-1.7B | 1,7B | 8.192 tokens (segun model card publica) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 0,5B | 32.768 tokens (segun model card publica) | Apache 2.0 | Hugging Face |

La comparacion con SmolLM2 y Qwen2.5 es orientativa por tamano y categoria (LLM pequenos de proposito general); no se dispone de datos de rendimiento de nanochat-d20-neuron para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de 897M entrenado con solo 3,48B tokens: su conocimiento factual y su calidad de razonamiento seran muy inferiores a los de modelos de tamano similar con mayor presupuesto de entrenamiento.
- Riesgo elevado de alucinacion y de respuestas incoherentes en dominios especializados.
- No se documentan sesgos; al no conocerse la composicion del dataset, no es posible evaluar sesgos de genero, raza o idioma.
- Idiomas soportados no declarados: no se garantiza un comportamiento correcto en castellano ni en otros idiomas distintos del ingles.
- Longitud de contexto no documentada; no debe asumirse una ventana larga.
- Aunque la licencia MIT permite uso comercial, la ausencia de evaluaciones de seguridad y de datos de entrenamiento desaconseja su uso en produccion orientada a usuarios finales.
- El repositorio no incluye el estado del optimizador, lo que impide reanudar el preentrenamiento desde el checkpoint publicado.
- El modelo esta pensado como artefacto de investigacion sobre AWS Neuron, no como un asistente listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jlonge4/nanochat-d20-neuron
- Repositorio del port a Neuron: https://github.com/jlonge4/nanochat-neuron
- Repositorio original de nanochat: https://github.com/karpathy/nanochat
