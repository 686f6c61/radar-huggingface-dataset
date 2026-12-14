# Adarshraj31415/qwen25-1.5b-math-sft-rl

## Resumen

`Adarshraj31415/qwen25-1.5b-math-sft-rl` es un checkpoint derivado de `Qwen/Qwen2.5-1.5B` (1.540 millones de parametros) obtenido mediante un pipeline de post-entrenamiento en dos etapas orientado a razonamiento matematico: primero un ajuste supervisado (SFT) de parametros completos sobre 3.500 ejemplos disjuntos de GSM8K durante 2 epocas, y despues un entrenamiento por refuerzo con GRPO implementado en PyTorch puro sobre 3.973 ejemplos no vistos de GSM8K (200 pasos con G=8 rollouts por prompt).

El objetivo declarado es demostrar un pipeline reproducible de "Base -> Math SFT -> RL verificable" con evaluacion en cada etapa frente al modelo base en GSM8K (1.319 problemas), SVAMP fuera de distribucion (300) y MATH-500 fuera de distribucion (500). Se trata de un experimento de investigacion de un autor individual, no de un modelo de produccion: la model card indica que la seccion de resultados se poblara automaticamente cuando termine el pipeline en una RTX PRO 6000, por lo que no hay metricas publicadas en la informacion disponible.

Su relevancia es metodologica: documenta de forma modular el codigo de SFT con enmascarado de prompt, GRPO sin critico con normalizacion de tokens tipo Dr. GRPO y penalizacion KL k3 de Schulman, y un verificador matematico exacto con recompensa +1,0 por acierto y +0,2 por formato. La arquitectura subyacente es la del Qwen2.5-1.5B original (transformer decoder-only denso), con etiquetas think en el formato de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Qwen/Qwen2.5-1.5B) |
| Parametros totales | 1,54 mil millones (1.54B segun la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | No disponible en la informacion proporcionada |
| Formato de pesos | No disponible en la informacion proporcionada (checkpoints de PyTorch generados por el pipeline) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B` en estado pretrained (Stage 0) y aplica dos etapas secuenciales. La Stage 1 es un SFT de parametros completos sobre 3.500 ejemplos de entrenamiento de GSM8K disjuntos de los de evaluacion, durante 2 epocas, con enmascarado del prompt y un formato de salida limpio consistente en etiquetas think seguidas de `#### <answer>`, con eliminacion de los calculos intermedios marcados como `<<calc>>`. La Stage 2 es un GRPO implementado en PyTorch puro sin modelo critico, con PPO recortado, normalizacion de tokens al estilo Dr. GRPO y divergencia KL k3 de Schulman, entrenado 200 pasos con G=8 rollouts por prompt sobre 3.973 ejemplos de GSM8K no vistos en las etapas anteriores.

La funcion de recompensa es verificable y exacta: +1,0 si la respuesta final coincide con la solucion de referencia y +0,2 adicional por cumplir el formato esperado. El repositorio incluye codigo modular (`prompts.py`, `data.py`, `train_sft.py`, `train_grpo.py`, `eval.py`, `plot_results.py`, `upload_hub.py`), pruebas unitarias en CPU para el verificador, las mascaras, las ventajas y la KL k3, y un script de lanzamiento end-to-end para RTX PRO 6000. No se documentan innovaciones de arquitectura propias: las innovaciones son de procedimiento (pipeline reproducible y verificador exacto).

## Capacidades

- Generacion de texto y razonamiento matematico de tipo cadena de pensamiento, con etiquetas think en la salida.
- Resolucion de problemas aritmeticos de varios pasos del estilo GSM8K, con respuesta final tras `####`.
- Formato de salida estructurado y verificable, incentivado explicitamente por la recompensa de formato (+0,2).
- Evaluacion fuera de distribucion en SVAMP y MATH-500, segun el diseno del pipeline.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera del dominio matematico.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo thinking configurable mas alla de las etiquetas think del formato de entrenamiento.

## Casos de uso

- Evaluacion de tecnicas de post-entrenamiento: el checkpoint sirve como referencia reproducible para comparar SFT frente a SFT+GRPO en un modelo de 1,5B, con splits disjuntos de GSM8K y evaluacion en SVAMP y MATH-500.
- Investigacion academica en RL verificable: el codigo de GRPO en PyTorch puro, sin critico y con KL k3, es reutilizable para experimentos de razonamiento con recompensas programaticas en dominios donde existe un verificador exacto.
- Docencia y formacion tecnica: el repositorio incluye una guia de teoria con derivaciones y 12 preguntas de entrevista, util para explicar SFT con enmascarado de prompt, ventajas de GRPO y normalizacion de tokens.
- Prototipado de tutores matematicos de bajo coste: un modelo de 1,5B cabe en GPU de consumo y puede servir para generar soluciones paso a paso de problemas aritmeticos en entornos de prueba, siempre que se valide la exactitud de la respuesta final.
- Generacion de datos sinteticos de razonamiento: las trazas con etiquetas think y respuesta final pueden usarse como datos de destilacion o para aumentar conjuntos de entrenamiento matematico, filtrando por el verificador exacto.
- Base para experimentos de cuantizacion y despliegue ligero: al derivar de Qwen2.5-1.5B, es un candidato para probar tecnicas de cuantizacion y motores de inferencia en hardware modesto, aunque el autor no publica artefactos cuantizados.
- Comparativa de etapas en un mismo pipeline: los checkpoints intermedios (base, SFT, GRPO) permiten analizar el impacto aislado de cada etapa en el rendimiento fuera de distribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la seccion de resultados se poblara automaticamente tras completar el pipeline en una RTX PRO 6000, y el unico dato de evaluacion es el diseno experimental: GSM8K con 1.319 problemas, SVAMP fuera de distribucion con 300 y MATH-500 fuera de distribucion con 500, evaluados en las tres etapas (base, SFT y GRPO).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo denso de 1,54B, la inferencia en FP16 requiere del orden de 3-4 GB de VRAM, y en cuantizacion de 8 o 4 bits aproximadamente 2-3 GB, pero estas cifras no proceden de la model card.
- GPU recomendadas para entrenamiento: el autor menciona una RTX PRO 6000 para el pipeline completo (SFT de parametros completos mas GRPO con 200 pasos y G=8 rollouts).
- GPU de consumo: no hay confirmacion del autor; por tamano, un modelo de 1,5B es compatible con GPU de consumo de gama media-alta, pero no se documenta.
- Opciones de despliegue: no disponibles en la informacion proporcionada (no se publican artefactos GGUF, ni instrucciones para vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adarshraj31415/qwen25-1.5b-math-sft-rl | 1,54B | No disponible | SFT + GRPO verificable en matematicas | No disponible | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen2.5-1.5B (base) | 1,54B | No disponible en la informacion | Modelo pretrained generalista | No disponible en la informacion | Hugging Face, modelo de referencia citado por el autor |
| Qwen2.5-Math-1.5B | No disponible en la informacion | No disponible en la informacion | Especializado en matematicas de Qwen | No disponible en la informacion | No verificado en la informacion proporcionada |

La comparativa se limita al modelo base citado en la model card; no hay datos de rendimiento ni de licencia para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- No hay resultados de benchmarks publicados: la model card deja la seccion de resultados vacia a la espera de completar el pipeline, por lo que no se puede verificar la mejora frente al modelo base.
- Checkpoint de investigacion de un autor individual, con 0 descargas y 0 likes: no hay evidencia de validacion por terceros ni de uso en produccion.
- Licencia no especificada en la informacion proporcionada: antes de cualquier uso comercial hay que verificar la licencia del modelo base Qwen2.5-1.5B y la del propio repositorio.
- Dominio muy restringido: el entrenamiento se limita a GSM8K (SFT y RL), por lo que el comportamiento fuera de problemas aritmeticos escolares no esta caracterizado.
- Riesgo de alucinacion en respuestas matematicas: el formato con etiquetas think y respuesta tras `####` no garantiza correccion; el verificador solo actua durante el entrenamiento.
- Riesgo de sobreajuste al formato: la recompensa de formato (+0,2) puede favorecer respuestas bien estructuradas aunque sean incorrectas.
- Sesgos: no se documenta analisis de sesgos, y el entrenamiento en un unico dataset en ingles (GSM8K) limita el soporte multilingue real.
- Idiomas y contexto: no disponibles en la informacion proporcionada; deben consultarse en la model card del modelo base.
- No se publican pesos cuantizados ni recetas de despliegue, lo que anade trabajo de conversion para usar el modelo en motores de inferencia estandar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Adarshraj31415/qwen25-1.5b-math-sft-rl
- Modelo base citado: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Guia de teoria y entrevista mencionada en la model card: `INTERVIEW_THEORY_GUIDE.md` (en el repositorio del autor)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
