# lugman/Llama-3.2-1B-KK-EGR-DeepSeek-V4.1-Flash-3K-SFT

## Resumen

Llama-3.2-1B-KK-EGR-DeepSeek-V4.1-Flash-3K-SFT es un ajuste fino (SFT) del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario lugman en Hugging Face. El objetivo del ajuste es especializar un modelo pequeno de 1.235.814.400 parametros en la resolucion de acertijos de Caballeros y Escuderos (Knights and Knaves) con entre 3 y 5 personas, un tipo de problema de razonamiento logico deductivo.

El entrenamiento se realizo sobre 3.000 acertijos de este tipo cuyas soluciones fueron reescritas por un modelo profesor (DeepSeek v4.1 Flash) mediante una tecnica denominada Exemplar-Guided Rewriting (EGR), que reformula cada solucion en el estilo de las respuestas del propio modelo estudiante a la misma tarea. La semilla de entrenamiento fue 3407 y se realizaron tres epocas, con ramas `epoch-1` y `epoch-2` que conservan los pesos intermedios.

El modelo es relevante como ejemplo de destilacion de razonamiento en un modelo de 1B parametros: demuestra que un ajuste fino dirigido puede mejorar sustancialmente una tarea logica concreta (72,7% de precision en 3-5 personas) aunque el rendimiento decae con el numero de participantes (38,9% en 6-8 personas) y el modelo sigue siendo limitado en tareas generales como MATH o MBPP. La longitud de contexto no esta especificada en la informacion disponible, aunque hereda la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), heredada de meta-llama/Llama-3.2-1B-Instruct |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 1B parametros en su variante Instruct, un transformer decoder-only con atencion causal estandar. Sobre esa base se aplico un ajuste fino supervisado (SFT) con 3.000 ejemplos de acertijos Knights and Knaves de 3 a 5 personas. Las respuestas objetivo no son las originales del profesor, sino reescrituras generadas por DeepSeek v4.1 Flash mediante Exemplar-Guided Rewriting (EGR): cada solucion se reescribe en el estilo de las respuestas que el propio modelo estudiante produce para la misma tarea, lo que reduce la discrepancia de distribucion entre el profesor y el estudiante.

El entrenamiento se ejecuto durante tres epocas con semilla 3407, y el repositorio conserva ramas con los pesos tras la primera y la segunda epoca (`epoch-1`, `epoch-2`). El dataset utilizado es `lugman/KK-Llama-3.2-1B-DeepSeek-V4.1-Flash-Rewrites`, configuracion `egr`. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Instruct.
- Razonamiento logico deductivo especializado en acertijos Knights and Knaves de 3 a 5 personas (72,7% de precision reportada).
- Razonamiento en acertijos Knights and Knaves de 6 a 8 personas con rendimiento notablemente inferior (38,9%).
- Resolucion de problemas matematicos basicos (10,7% en MATH), con capacidad limitada.
- Seguimiento de instrucciones (46,3% en IFEval).
- Razonamiento cientifico de nivel escolar (44,9% en ARC-Challenge).
- Generacion de codigo simple (34,6% de pass rate en MBPP).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte explicito de agentes o razonamiento multi-paso mas alla de la resolucion de los acertijos.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Investigacion en destilacion de razonamiento: el modelo sirve como caso de estudio de como Exemplar-Guided Rewriting permite transferir habilidades logicas de un profesor grande (DeepSeek v4.1 Flash) a un estudiante de 1B parametros, util para experimentos academicos sobre SFT y estilo de respuestas.
- Generacion de datos sinteticos de logica: puede emplearse para producir soluciones de acertijos Knights and Knaves que sirvan como material de entrenamiento o evaluacion en pipelines de investigacion sobre razonamiento deductivo.
- Benchmark de referencia para modelos pequenos: con sus puntuaciones publicadas en seis benchmarks, resulta util como linea base contra la que comparar otros ajustes finos de Llama-3.2-1B en tareas de logica.
- Educacion y divulgacion: puede integrarse en demos interactivas que expliquen paso a paso la resolucion de acertijos logicos de pocas personas, aprovechando su especializacion en el dominio.
- Pruebas de robustez y alineacion: su degradacion controlada al aumentar el numero de participantes (de 3-5 a 6-8) lo hace adecuado para estudiar como escala el razonamiento en modelos pequenos.
- Prototipado rapido en entornos con recursos limitados: al ser un modelo de 1B parametros, puede desplegarse en hardware modesto para validar ideas de producto antes de escalar a modelos mayores.
- Evaluacion de tecnicas de reescritura de datos: permite comparar el efecto de EGR frente a otras estrategias de destilacion en tareas de razonamiento logico.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluacion, en porcentaje):

| Benchmark | Puntuacion |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 72,7 |
| Knights and Knaves, 6-8 personas (accuracy) | 38,9 |
| MATH (accuracy) | 10,7 |
| IFEval (accuracy) | 46,3 |
| ARC-Challenge (accuracy) | 44,9 |
| MBPP (pass rate) | 34,6 |

No se proporcionan resultados del modelo base Llama-3.2-1B-Instruct en la informacion disponible para calcular la mejora relativa.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 2,5 GB solo para los pesos, mas memoria para el contexto y el runtime.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 1,3-1,5 GB; con 4 bits: alrededor de 0,8-1 GB (estimaciones orientativas, no confirmadas en la informacion disponible).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos profesionales, A100 o H100 no son necesarias pero funcionan.
- Cabe holgadamente en GPU consumer, incluidas tarjetas de gama de entrada con 4-6 GB de VRAM.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-KK-EGR-DeepSeek-V4.1-Flash-3K-SFT | 1,24 B | no disponible | Knights and Knaves 3-5 personas | llama3.2 | Hugging Face (297 descargas) |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 128K (segun model card oficial) | Instrucciones generales | llama3.2 | Hugging Face (ampliamente disponible) |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32K (segun model card oficial) | Instrucciones generales y multilingue | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,71 B | 8K (segun model card oficial) | Instrucciones generales | Apache 2.0 | Hugging Face |

La comparativa se limita a parametros, contexto y licencia; no se dispone de resultados de benchmarks de los modelos alternativos en la informacion proporcionada para comparar rendimiento en Knights and Knaves.

## Limitaciones y advertencias

- El modelo esta especializado en un unico tipo de tarea (Knights and Knaves de 3 a 5 personas); su rendimiento general fuera de ese dominio es bajo (MATH 10,7%, MBPP 34,6%).
- Degradacion acusada al aumentar el numero de participantes: 38,9% en 6-8 personas frente a 72,7% en 3-5.
- Solo soporta ingles segun la model card; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion y de razonamientos incorrectos en problemas logicos mas alla de la distribucion de entrenamiento.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribucion.
- El modelo es un ajuste fino de un modelo base de 1B parametros, por lo que hereda sus sesgos y limitaciones de conocimiento.
- No se documentan evaluaciones de seguridad, sesgo ni robustez adversarial en la informacion disponible.
- El repositorio tiene 0 likes y 297 descargas, lo que sugiere una validacion comunitaria limitada; conviene tratarlo como modelo experimental de investigacion.
- La longitud de contexto efectiva no esta documentada; no debe asumirse la del modelo base sin verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-EGR-DeepSeek-V4.1-Flash-3K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Llama-3.2-1B-DeepSeek-V4.1-Flash-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
