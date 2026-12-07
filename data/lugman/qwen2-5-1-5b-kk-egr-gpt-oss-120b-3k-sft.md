# lugman/Qwen2.5-1.5B-KK-EGR-GPT-OSS-120B-3K-SFT

## Resumen

Qwen2.5-1.5B-KK-EGR-GPT-OSS-120B-3K-SFT es un ajuste fino supervisado (SFT) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face. El objetivo del ajuste no es crear un asistente generalista, sino mejorar el razonamiento logico deductivo en un dominio muy concreto: los puzles de "caballeros y bribones" (Knights and Knaves), en los que cada personaje miente siempre o dice siempre la verdad. El modelo se entreno sobre 3.000 de estos puzles con soluciones reescritas por gpt-oss-120b mediante una tecnica denominada Exemplar-Guided Rewriting (EGR), que reescribe cada solucion en el estilo de las propias respuestas del estudiante.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con 1.543.714.304 parametros totales y una ventana de contexto que hereda del modelo base (32.768 tokens segun la especificacion de Qwen2.5, aunque la model card no lo explicita). El repositorio ocupa 9,3 GB e incluye ramas con los pesos tras la primera y la segunda de las tres epocas de entrenamiento.

Su relevancia es acotada pero interesante para investigacion: sirve como caso de estudio de como un modelo pequeno puede especializarse en una tarea de razonamiento formal con datos sinteticos generados por un modelo mayor. Los resultados publicados muestran mejoras notables en puzles de 3 a 5 personas (59,0 % de acierto), con degradacion clara al aumentar la complejidad (22,1 % en 6-8 personas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (heredada del base Qwen2.5, 32.768 tokens segun especificacion del fabricante) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Tamano del repositorio | 9,3 GB |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Dataset de entrenamiento | lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites (config `egr`) |
| Semilla de entrenamiento | 3407 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con normalizacion RMSNorm, atencion con RoPE, GQA (grouped-query attention) y sesgo QKV, tal como define la familia Qwen2.5. No se introduce ninguna modificacion arquitectonica: el ajuste es puramente de pesos via SFT.

El entrenamiento se realizo sobre 3.000 puzles de Knights and Knaves de entre 3 y 5 personas. La innovacion metodologica es la reescritura guiada por ejemplos (EGR): las soluciones generadas por el profesor gpt-oss-120b se reescriben imitando el estilo de las respuestas del propio estudiante a la misma tarea, de modo que el formato de las etiquetas de entrenamiento sea mas cercano a la distribucion de salida del modelo pequeno. Se entrenaron tres epocas; el repositorio expone los pesos tras la primera (`epoch-1`) y la segunda (`epoch-2`), ademas de la version final. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El dataset es sintetico y de dominio unico, lo que explica tanto la mejora en la tarea objetivo como la falta de transferencia a otras capacidades.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento logico deductivo especializado en puzles de Knights and Knaves de 3 a 5 personas.
- Resolucion de problemas matematicos basicos (MATH, con rendimiento limitado).
- Seguimiento de instrucciones formato (IFEval) a nivel basico.
- Generacion de codigo sencillo (MBPP), con tasa de exito moderada.
- Razonamiento de sentido comun y conocimiento general (ARC-Challenge).
- Soporte de tool calling / function calling: no documentado en la model card; heredado potencialmente del base, pero no verificado tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en razonamiento formal: el modelo sirve como banco de pruebas para estudiar como el SFT con datos sinteticos reescritos afecta al razonamiento deductivo en modelos pequenos, comparando las ramas `epoch-1` y `epoch-2`.
- Generacion de explicaciones de puzles logicos: util para producir cadenas de razonamiento paso a paso en problemas de caballeros y bribones con fines educativos o de divulgacion.
- Evaluacion de tecnicas de destilacion: permite medir el impacto de la reescritura guiada por ejemplos (EGR) frente a SFT clasico sobre el mismo dataset, al disponer de las distintas epocas.
- Prototipado de tutores logicos: integrable en entornos de ensenanza de logica proposicional donde se requieran explicaciones en ingles sobre restricciones de veracidad.
- Benchmark de robustez: util para analizar la degradacion de rendimiento al escalar el tamano del problema (de 3-5 a 6-8 personas), un fenomeno relevante en razonamiento compositional.
- Despliegue ligero en CPU o GPU de gama baja para demos de razonamiento: con 1,5B parametros cabe en hardware modesto, aunque el rendimiento fuera del dominio objetivo sera limitado.
- Generacion de datos sinteticos de logica: puede emplearse como generador de borradores de soluciones que luego se filtren o verifiquen con un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluacion, en porcentaje):

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 59,0 |
| Knights and Knaves, 6-8 personas (accuracy) | 22,1 |
| MATH (accuracy) | 27,7 |
| IFEval (accuracy) | 36,3 |
| ARC-Challenge (accuracy) | 62,1 |
| MBPP (pass rate) | 37,3 |

No se proporcionan resultados del modelo base en la misma configuracion de evaluacion, por lo que no es posible cuantificar la ganancia atribuible al ajuste a partir de la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, alrededor de 0,8-1 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente en FP16. Para despliegue en produccion, A10G, L4 o A100 sobran.
- Cabe en GPU consumer: si, en toda la gama RTX 30/40 con 8 GB o mas, e incluso en GPUs integradas o CPU con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp/Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-EGR-GPT-OSS-120B-3K-SFT | 1,54B | No disponible (base: 32.768) | Knights and Knaves (SFT) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Asistente generalista | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 | Asistente generalista | Apache 2.0 (Qwen license para algunos tamanos) | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 131.072 | Asistente generalista | Llama 3.2 Community License | Hugging Face |

La comparativa de rendimiento directo no esta disponible: la model card no incluye resultados del base ni de alternativas bajo el mismo protocolo de evaluacion, por lo que no se pueden establecer diferencias cuantitativas fiables.

## Limitaciones y advertencias

- El ajuste esta especializado en un unico tipo de tarea (Knights and Knaves); el rendimiento en tareas generales puede haberse degradado respecto al base por sobreajuste al dominio.
- Degradacion severa al aumentar la complejidad: 22,1 % en puzles de 6-8 personas frente a 59,0 % en 3-5, lo que sugiere poca generalizacion composicional.
- Resultados de MATH (27,7 %), IFEval (36,3 %) y MBPP (37,3 %) son bajos para estandares actuales; no es adecuado para produccion en matematicas, seguimiento de instrucciones o codigo.
- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion: al ser un modelo de 1,5B ajustado con datos sinteticos, puede generar cadenas de razonamiento plausibles pero incorrectas, especialmente fuera del rango de 3-5 personas.
- Sesgos: no documentados, pero heredados del base y del profesor gpt-oss-120b usado para generar las soluciones.
- Licencia Apache 2.0 permite uso comercial, pero la calidad fuera del dominio objetivo hace desaconsejable su uso en produccion generalista.
- No se publican variantes cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos sin GPU.
- El dataset de entrenamiento es sintetico y de dominio unico; no se documenta filtrado de calidad ni verificacion formal de las soluciones reescritas.
- Repositorio de 9,3 GB para un modelo de 1,5B: incluye multiples ramas de pesos (epoch-1, epoch-2, final), lo que infla el tamano de descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-EGR-GPT-OSS-120B-3K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
