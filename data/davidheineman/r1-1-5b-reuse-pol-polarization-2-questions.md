# davidheineman/r1-1.5b-reuse-pol-polarization-2-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Pol polarization — 2 questions", desarrollado por el usuario davidheineman dentro del marco de investigación "science-of-rl-data". No se trata de un modelo de lenguaje completo, sino de un ajuste fino de bajo rango (LoRA) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un modelo destilado de razonamiento de 1.500 millones de parámetros.

El adaptador se describe como un "teacher LoRA" de polarización entrenado durante 4.096 respuestas con un pool de dos preguntas. Por tanto, su propósito es experimental: forma parte de un estudio sobre reutilización de datos y dinámicas de polarización en el aprendizaje por refuerzo, no de un artefacto orientado a producción. El repositorio es de tipo PEFT (librería peft), con pesos en safetensors y un tamaño de 0,1 GB.

Dado que se apoya en DeepSeek-R1-Distill-Qwen-1.5B, hereda las capacidades de razonamiento y generación de texto del modelo base, incluidas las etiquetas think propias de la familia R1. La información pública disponible es mínima: no se especifican licencia, idiomas ni resultados de evaluación, por lo que muchas especificaciones deben considerarse no disponibles o heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (base: DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | Adaptador LoRA de bajo rango; el modelo base tiene 1.500 millones de parametros (el adaptador anade una fraccion no especificada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del adaptador; heredada del modelo base (no especificada aqui) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar, no documentada en esta ficha) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se carga sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B mediante la libreria peft. El modelo base es un transformer decoder-only de tipo Qwen de 1.500 millones de parametros, destilado de la familia DeepSeek-R1 y orientado a generacion de texto con razonamiento (etiquetas think). El adaptador no modifica la arquitectura del base: anade matrices de bajo rango entrenadas sobre las capas del modelo.

Segun la model card, el entrenamiento consistio en 4.096 respuestas con un pool de dos preguntas, en el contexto de un estudio de "polarizacion" y reutilizacion de datos para RL. Se describe como "teacher LoRA" final para dicha polarizacion. No se documentan el numero de tokens, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla del propio esquema LoRA.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base DeepSeek-R1-Distill-Qwen-1.5B, incluidas las etiquetas think.
- Ajuste especifico sobre un pool de dos preguntas de polarizacion, orientado a experimentos de investigacion.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el base esta orientado a razonamiento, pero el adaptador no lo especifica.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio): no disponibles; el base es solo texto.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como "teacher" en experimentos que estudian como la reutilizacion de datos afecta a la polarizacion de politicas; se carga con peft sobre el base para reproducir el estudio.
- Analisis de polarizacion de respuestas: permite examinar como un ajuste sobre dos preguntas concretas desplaza la distribucion de salidas del modelo base en tareas de razonamiento.
- Reproducibilidad de experimentos: al ser un adaptador pequeno (0,1 GB), facilita la replicacion de resultados en entornos con recursos limitados.
- Docencia y formacion en RL: sirve como ejemplo practico de como se entrena y carga un LoRA sobre un modelo destilado de razonamiento.
- Evaluacion comparativa base vs. adaptador: util para medir el efecto del ajuste LoRA en benchmarks de razonamiento sobre el mismo modelo base.
- Prototipado en consumer GPU: al partir de un base de 1.500 millones de parametros, puede ejecutarse en GPUs de consumo para pruebas de investigacion, no para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 0,1 GB; el modelo base de 1.500 millones de parametros requiere aproximadamente 3 GB en FP16 y en torno a 1-2 GB con cuantizacion de 4 bits (estimacion habitual para este tamano; no confirmada en la informacion).
- GPU recomendadas: el base cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090; para entrenamiento o lotes grandes se recomienda A100 o H100.
- Cabe en consumer GPU: si, al tratarse de un base de 1.500 millones de parametros.
- Opciones de despliegue: transformers + peft (segun la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (sobre DeepSeek-R1-Distill-Qwen-1.5B) | 1.500 M (base) + LoRA | No disponible | No disponible | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (modelo base publico) |
| Otros LoRA de investigacion sobre el mismo base | 1.500 M (base) + LoRA | No disponible | Variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Artefacto de investigacion: entrenado sobre un pool de dos preguntas, no esta pensado para uso general ni produccion.
- Sesgos conocidos: no documentados; puede heredar sesgos del modelo base.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo; no evaluado en este adaptador.
- Limitaciones de contexto o idioma: no documentadas; depende del modelo base.
- Restricciones de licencia: la licencia no esta disponible, lo que impide confirmar el uso comercial; debe verificarse antes de cualquier despliegue.
- Caveat de produccion: al ser un LoRA con 0 descargas y sin evaluacion publica, no se recomienda su uso en entornos productivos sin una validacion exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-pol-polarization-2-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
