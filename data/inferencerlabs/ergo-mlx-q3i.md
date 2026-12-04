# inferencerlabs/Ergo-MLX-Q3i

## Resumen

Ergo-MLX-Q3i es una cuantización dinámica en formato MLX del modelo Ergo, desarrollado originalmente por Amazon-FMR y redistribuido por inferencerlabs. Se trata de un build que comprime el modelo base en BF16 hasta una media de 3 bits por peso (bpw), manteniendo las capas sensibles a mayor precisión para preservar el rendimiento en tareas de código dentro de un presupuesto de memoria de 512 GiB. El objetivo es hacer viable la inferencia de un modelo de gran tamaño en hardware Apple Silicon de gama alta, concretamente en un M3 Ultra.

La relevancia de esta ficha radica en su carácter práctico: es una cuantización orientada a despliegue local en Mac con memoria unificada muy grande, no un modelo nuevo. El repositorio ocupa 435,9 GB, lo que da una idea de la escala del modelo base. La model card reporta un rendimiento de aproximadamente 12,9 tokens por segundo con 500 tokens de generación en un M3 Ultra consumiendo unos 437 GiB.

No se dispone de información sobre la arquitectura interna, el número de parámetros ni la longitud de contexto del modelo base en la documentación proporcionada. La model card incluye una tabla de métricas de cuantización que, según el propio autor, corresponde a la conversión de otro modelo (GLM 5.1) por limitaciones de memoria y tiempo, por lo que no deben atribuirse a Ergo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3i (media de 3 bpw, capas sensibles en mayor precisión); el autor referencia tambien variantes Q4, Q4i, Q5, Q6 y Q8 del pipeline |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | MLX (libreria mlx) |
| Modelo base | Amazon-FMR/Ergo |
| Tamano del repositorio | 435,9 GB |
| Framework de inferencia | MLX (version modificada) |
| Hardware de referencia | Apple M3 Ultra |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Ergo (transformer, MoE, híbrido u otra) en la documentación proporcionada. Tampoco se detallan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO.

Lo que sí documenta esta ficha es el proceso de cuantización: se parte del modelo en BF16 y se aplica una cuantización dinámica con una media de 3 bits por peso, elevando la precisión en las capas identificadas como sensibles para mantener el rendimiento en código. La cuantización se realizó con una versión modificada de MLX. El autor indica que las cifras de calidad de la tabla de la model card provienen de la conversión de GLM 5.1 y no de Ergo, por lo que no es posible validar la pérdida de calidad específica de este build.

## Capacidades

- Generación de texto y conversación multi-turno, según los tags del repositorio (text-generation, conversational).
- Rendimiento en tareas de código reforzado mediante la preservación de capas sensibles a mayor precisión durante la cuantización.
- Inferencia local en Apple Silicon mediante MLX.
- Idiomas: únicamente inglés según los metadatos.
- Soporte de tool calling, function calling, agentes, visión, audio o modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo Mac con memoria unificada muy alta: el build está pensado para ejecutarse en un M3 Ultra con unos 437 GiB de memoria, lo que permite alojar el modelo completo sin depender de la nube.
- Asistencia de código en entorno local y privado: la cuantización preserva capas sensibles para mantener calidad en generación de código, útil en equipos que no pueden enviar código a APIs externas.
- Prototipado de aplicaciones conversacionales en inglés: el tag conversational y la pipeline text-generation permiten integrarlo en chats multi-turno dentro de un stack MLX.
- Investigación sobre cuantización extrema: sirve como caso de estudio de cuantización dinámica a 3 bpw con protección de capas, comparando perplejidad y precisión de tokens frente al modelo base.
- Evaluación comparativa de builds MLX: útil para medir throughput y latencia en hardware Apple frente a otras cuantizaciones del mismo modelo base.
- Despliegue de demostraciones offline: al ejecutarse en local, permite demos sin conectividad ni costes de API, adecuado para entornos controlados.

## Benchmarks y rendimiento

La model card incluye una tabla de métricas de cuantización, pero el propio autor advierte que corresponde a la conversión de GLM 5.1, no a Ergo. Se reproduce a título informativo y no como rendimiento de este modelo:

| Cuantizacion (bpw) | Perplejidad | Precision de tokens | Divergencia perdida |
|---|---|---|---|
| Q4 | 1,35937 | 89,75% | 28,98% |
| Q4i | 1,21093 | 97,70% | 10,65% |
| Q5 | 1,24218 | 94,60% | 17,55% |
| Q6 | 1,21875 | 96,85% | 16,03% |
| Q8 | 1,21875 | 97,65% | 9,92% |
| Base | 1,20312 | 100,0% | 0,000% |

Datos de rendimiento medidos en M3 Ultra: aproximadamente 12,9 tokens/s con 500 tokens generados y un consumo de unos 437 GiB.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para Ergo en la información disponible.

## Requisitos de hardware

- Memoria: el autor reporta unos 437 GiB de memoria unificada en uso durante la inferencia en un M3 Ultra; el repositorio ocupa 435,9 GB.
- GPU recomendadas: Apple M3 Ultra es el hardware de referencia. No cabe en GPUs de consumo convencionales (RTX 4090, etc.) por el tamaño del modelo.
- Consumer GPU: no viable en ninguna GPU de consumo actual por el volumen de memoria requerido.
- Opciones de despliegue: MLX (versión modificada por el autor) e Inferencer v2.5.6, con la que fue probado. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: aproximadamente 12,9 tokens/s en M3 Ultra para 500 tokens de generación.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de arquitectura, parámetros ni benchmarks del modelo base Ergo que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base Amazon-FMR/Ergo antes de cualquier despliegue en producción.
- Solo inglés: los metadatos indican únicamente el idioma en, sin soporte multilingüe declarado.
- Riesgo de alucinación: inherente a los modelos generativos; el autor declara explícitamente que no garantiza exactitud ni adecuación contextual.
- Pérdida de calidad por cuantización: la compresión a 3 bpw puede degradar la precisión respecto al modelo base; las métricas publicadas no corresponden a Ergo, por lo que no hay validación de calidad específica.
- Requisitos de hardware extremos: unos 437 GiB de memoria, lo que limita su uso a estaciones Apple de gama muy alta.
- Dependencia de un fork de MLX: la cuantización se hizo con una versión modificada de MLX, lo que puede complicar la reproducibilidad y el soporte a largo plazo.
- Descargo del autor: inferencerlabs no es creador ni propietario del modelo y no se responsabiliza de daños derivados de su uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/inferencerlabs/Ergo-MLX-Q3i
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Vídeos de demostración: https://youtube.com/xcreate
- Inferencer: https://inferencer.com
- MLX (repositorio oficial): https://github.com/ml-explore/mlx
