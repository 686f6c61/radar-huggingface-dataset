# lugman/Qwen2.5-1.5B-KK-SGR-Opus-GPT-OSS

## Resumen

Qwen2.5-1.5B-KK-SGR-Opus-GPT-OSS es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicado por el usuario lugman en Hugging Face bajo licencia Apache 2.0. El modelo esta especializado en la resolucion de acertijos de tipo "caballeros y escuderos" (Knights and Knaves), un tipo de problema de razonamiento logico en el que cada personaje miente siempre o dice siempre la verdad y hay que deducir la identidad de cada uno a partir de sus afirmaciones.

El entrenamiento se realizo sobre 3.000 acertijos de este tipo, con entre 3 y 5 personajes, cuyas soluciones docentes fueron reescritas por el modelo gpt-oss-120b siguiendo una instruccion disenada por Claude Opus 5.5 mediante una tecnica denominada Surprisal-Guided Rewriting (SGR). Esta tecnica busca que las reescrituras se aproximen al estilo que el propio modelo base produciria, lo que facilita el aprendizaje. La semilla de entrenamiento fue 3407 y el dataset utilizado esta publicado como lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites, en la configuracion `sgr-no-exemplars`.

Se trata de un modelo de nicho, con 1.543.714.304 parametros reales en safetensors y un tamano de repositorio de 9,3 GB, pensado para investigacion sobre razonamiento logico y evaluacion de tecnicas de destilacion y reescritura guiada por sorpresa. No es un modelo de proposito general: su rendimiento fuera del dominio de los acertijos logicos es limitado, como reflejan sus puntuaciones en benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2.5, con atencion causal estandar y 1.500 millones de parametros. Sobre esta base se aplico un ajuste fino supervisado (SFT) con 3.000 ejemplos de acertijos Knights and Knaves de 3 a 5 personajes. Las soluciones docentes originales fueron reescritas por gpt-oss-120b bajo una instruccion generada por Claude Opus 5.5 con la tecnica Surprisal-Guided Rewriting (SGR), que orienta la reescritura para que se acerque a la distribucion que el propio modelo estudiante produciria, reduciendo la discrepancia entre datos de entrenamiento y capacidades del modelo base.

El entrenamiento se realizo durante tres epocas con semilla 3407; el repositorio incluye las ramas `epoch-1` y `epoch-2` con los pesos tras la primera y la segunda epoca, ademas de los pesos finales. No se documenta en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales, ni el numero total de tokens de entrenamiento. El dataset esta publicado en Hugging Face con la configuracion `sgr-no-exemplars`.

## Capacidades

- Generacion de texto y razonamiento logico, con especializacion en acertijos Knights and Knaves de 3 a 5 personajes.
- Razonamiento deductivo multi-paso sobre restricciones de veracidad y mentira.
- Generacion de codigo basica y resolucion de problemas matematicos elementales (hereda capacidades del modelo base, con rendimiento limitado).
- Seguimiento de instrucciones (IFEval) a nivel basico.
- Capacidades conversacionales multi-turno heredadas de Qwen2.5-1.5B-Instruct.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y multi-step reasoning: no documentadas especificamente; el razonamiento multi-paso se limita al dominio de los acertijos.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre razonamiento logico: evaluacion de la capacidad de modelos pequenos para resolver acertijos Knights and Knaves y comparacion con el modelo base sin ajustar.
- Estudio de tecnicas de destilacion: analisis del impacto de Surprisal-Guided Rewriting frente a otros metodos de reescritura de datos docentes en modelos de 1.500 millones de parametros.
- Generacion de datos sinteticos de razonamiento: uso del modelo para producir cadenas de razonamiento en problemas de logica proposicional que sirvan como material de entrenamiento o evaluacion.
- Evaluacion de robustez: comparacion del rendimiento entre acertijos de 3-5 personajes (75,3 % de acierto) y de 6-8 personajes (34,1 %), lo que permite estudiar la degradacion del razonamiento con la longitud de la cadena deductiva.
- Prototipado educativo: generacion de explicaciones paso a paso de acertijos logicos para herramientas de ensenanza de logica, dado que el modelo esta entrenado para producir soluciones reescritas de forma clara.
- Despliegue en entornos con recursos limitados: al tener 1.500 millones de parametros, puede ejecutarse en GPU de consumo para experimentos de investigacion o demos interactivas de resolucion de acertijos.
- Baseline para comparativas de fine-tuning: referencia para medir la eficacia de tecnicas de ajuste fino en dominios acotados con modelos pequenos.

## Benchmarks y rendimiento

Resultados publicados por el autor (media de tres ejecuciones de evaluacion, en porcentaje):

| Benchmark | Puntuacion |
|---|---|
| Knights and Knaves, 3-5 personajes (accuracy) | 75,3 |
| Knights and Knaves, 6-8 personajes (accuracy) | 34,1 |
| MATH (accuracy) | 31,7 |
| IFEval (accuracy) | 33,2 |
| ARC-Challenge (accuracy) | 63,4 |
| MBPP (pass rate) | 41,1 |

No se han publicado en la informacion disponible resultados comparativos directos con el modelo base Qwen2.5-1.5B-Instruct ni con otros modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 4-5 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,6 GB para pesos; en 4 bits, unos 0,9 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). Cabe holgadamente en GPU de consumo.
- Despliegue: compatible con transformers, text-generation-inference (TGI) y endpoints compatibles segun los tags del repositorio. No se han publicado conversiones a GGUF ni recetas para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-SGR-Opus-GPT-OSS | 1.543.714.304 | no disponible | Knights and Knaves 3-5 | apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.500 millones aprox. | 32.768 tokens (segun documentacion de Qwen) | Proposito general | apache-2.0 | Hugging Face |
| Qwen2.5-1.5B (base preentrenado) | 1.500 millones aprox. | 32.768 tokens (segun documentacion de Qwen) | Proposito general | apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y su variante preentrenada, ya que no se dispone de datos de otros ajustes finos especializados en Knights and Knaves en la informacion proporcionada. No se dispone de resultados de benchmarks del modelo base en esta ficha para comparar directamente.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste fino se realizo exclusivamente sobre acertijos Knights and Knaves de 3 a 5 personajes; el rendimiento cae drasticamente en acertijos de 6 a 8 personajes (34,1 % frente a 75,3 %).
- Rendimiento general limitado: las puntuaciones en MATH (31,7 %), IFEval (33,2 %) y MBPP (41,1 %) indican que el ajuste fino no mejora, y probablemente degrada, las capacidades generales del modelo base.
- Riesgo de alucinacion: como todo modelo generativo de 1.500 millones de parametros, puede producir cadenas de razonamiento plausibles pero incorrectas, especialmente en problemas con muchas restricciones.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Contexto: no se especifica la longitud de contexto soportada en la informacion disponible; se asume la del modelo base, pero no esta confirmado.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo es de investigacion y su rendimiento fuera del dominio de los acertijos no lo hace adecuado para produccion general.
- Datos de entrenamiento sinteticos: las soluciones docentes fueron reescritas por gpt-oss-120b, lo que puede introducir sesgos o errores sistematicos en el estilo de razonamiento aprendido.
- Sin garantias de mantenimiento: el autor no ha publicado informacion sobre soporte, actualizaciones ni evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-Opus-GPT-OSS
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
