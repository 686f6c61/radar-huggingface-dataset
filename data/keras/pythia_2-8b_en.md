# keras/pythia_2.8b_en

## Resumen

Pythia 2.8B es un modelo de lenguaje de tipo transformer decoder-only desarrollado originalmente por EleutherAI dentro de la suite Pythia, un conjunto de modelos disenados especificamente para facilitar la investigacion sobre el entrenamiento y el comportamiento de los grandes modelos de lenguaje. La version aqui referenciada, `keras/pythia_2.8b_en`, es una implementacion del modelo Pythia 2.8B adaptada a la libreria Keras Hub, lo que permite cargarlo y ejecutarlo dentro del ecosistema Keras/TensorFlow/JAX.

El modelo resuelve el problema de disponer de un checkpoint reproducible y bien documentado para experimentacion, con pesos publicos y un proceso de entrenamiento transparente. Su relevancia actual radica en que sirve como base para estudios de interpretabilidad, analisis de sesgos y experimentos de alineacion, ademas de ser un punto de partida practico para desarrolladores que trabajan con Keras.

La informacion disponible en la model card de esta version es minima: no se detallan parametros, contexto, licencia ni idiomas. Los datos tecnicos que se presentan a continuacion se basan en el conocimiento publico del modelo Pythia 2.8B original de EleutherAI y en la informacion del repositorio de Hugging Face; los campos no confirmados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-NeoX) |
| Parametros totales | 2.8 mil millones (aproximado, segun el modelo original Pythia 2.8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (segun el modelo original Pythia) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en formato Keras) |
| Idiomas soportados | ingles (segun el sufijo `_en`; no confirmado en la model card) |
| Licencia | no disponible |
| Formato de pesos | Keras (libreria keras-hub); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-NeoX, un transformer decoder-only con atencion causal. La suite Pythia de EleutherAI fue entrenada sobre el dataset The Pile, un corpus de aproximadamente 825 GB de texto diverso en ingles, con un total de 300 mil millones de tokens vistos durante el entrenamiento. Se publicaron checkpoints intermedios (cada 1000 pasos) para permitir estudios de dinamica de entrenamiento. No se dispone de informacion en la model card sobre si esta version concreta de Keras Hub ha sido reentrenada, convertida o simplemente empaquetada.

No se detalla en la informacion proporcionada si hubo RLHF, DPO u otras fases de alineacion. El modelo original Pythia no incluye ajuste por instrucciones ni alineacion, por lo que se comporta como un modelo base de completado de texto.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento basico y completado de texto; no es un modelo ajustado para instrucciones.
- Capacidad limitada de codigo y matematicas, inferior a modelos especializados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles (segun el sufijo `_en`).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en interpretabilidad: analizar activaciones y circuitos internos gracias a los checkpoints intermedios publicados del modelo original.
- Estudio de sesgos y toxicidad: evaluar como un modelo base reproduce sesgos presentes en The Pile.
- Experimentacion educativa con Keras: cargar el modelo en Keras Hub para demostrar pipelines de generacion de texto en cursos y talleres.
- Generacion de texto base para prototipos: completar prompts en ingles en entornos de prueba donde no se requiere alineacion.
- Fine-tuning ligero: servir como punto de partida para ajuste supervisado en tareas especificas en ingles.
- Evaluacion comparativa de frameworks: medir rendimiento de inferencia de Keras Hub frente a otras librerias con el mismo checkpoint.
- Reproducibilidad de experimentos: usar un modelo con entrenamiento documentado para replicar resultados academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision FP16: aproximadamente 5.6 GB solo para pesos, mas memoria para activaciones y cache KV.
- En cuantizacion de 8 bits: alrededor de 3 GB; en 4 bits: alrededor de 1.5-2 GB (estimaciones para el modelo original, no confirmadas para esta version Keras).
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia en FP16 sin cuantizar.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16; en 4-6 GB con cuantizacion.
- Opciones de despliegue: Keras Hub (TensorFlow/JAX), y potencialmente conversion a otros formatos; no se documenta soporte nativo de vLLM, llama.cpp u Ollama para este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pythia 2.8B (Keras Hub) | 2.8B | 2048 | no disponible | Hugging Face (keras-hub) |
| Pythia 2.8B (EleutherAI) | 2.8B | 2048 | Apache 2.0 (original) | Hugging Face |
| GPT-Neo 2.7B | 2.7B | 2048 | MIT (original) | Hugging Face |
| OPT-2.7B | 2.7B | 2048 | OPT-175B License | Hugging Face |

## Limitaciones y advertencias

- Modelo base sin alineacion: no sigue instrucciones de forma fiable y puede generar contenido toxico o sesgado.
- Riesgo de alucinacion elevado en tareas de conocimiento factual.
- Ventana de contexto limitada a 2048 tokens.
- Entrenado principalmente en ingles; rendimiento pobre en castellano y otros idiomas.
- Licencia no disponible en la model card: verificar antes de uso comercial.
- Esta version Keras Hub tiene muy pocas descargas y likes, lo que sugiere poca validacion por la comunidad.
- No se documentan procesos de filtrado o mitigacion de sesgos en esta version.

## Enlaces

- Hugging Face: https://huggingface.co/keras/pythia_2.8b_en
- Modelo original Pythia (EleutherAI): https://huggingface.co/EleutherAI/pythia-2.8b
- Paper Pythia: https://arxiv.org/abs/2304.01373
- Repositorio Keras Hub: https://github.com/keras-team/keras-hub
