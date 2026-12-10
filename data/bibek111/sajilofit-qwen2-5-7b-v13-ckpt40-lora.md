# Bibek111/sajilofit-qwen2.5-7b-v13-ckpt40-lora

## Resumen

SajiloFit AI es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen2.5-7B-Instruct, desarrollado por el usuario Bibek111. Su propósito es especializar un modelo de lenguaje general de 7.000 millones de parámetros en tareas de fitness y nutrición general, en inglés, para integrarse como componente conversacional de una aplicación llamada SajiloFit. No se trata de un modelo completo, sino de un artefacto de adaptación de aproximadamente 0,1 GB que debe cargarse junto al modelo base original.

El adaptador se entrenó mediante ajuste supervisado con QLoRA, con rango 16, alpha 32 y dropout 0,05 sobre los módulos de atención q_proj, k_proj, v_proj y o_proj. La versión publicada corresponde al checkpoint 40 del experimento v13, seleccionado tras una evaluación externa de 200 preguntas comparado con el modelo base limpio y con otra variante (v14-B checkpoint-5).

Su relevancia es limitada y de nicho: demuestra un flujo de trabajo típico de especialización de un LLM open source para un dominio vertical concreto, pero con solo 20 descargas y sin métricas cuantitativas publicadas. La model card reconoce limitaciones significativas, incluyendo errores aritméticos en nutrición y respuestas potencialmente inseguras en alergias y temas médicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal (transformer decoder-only) con adaptador PEFT LoRA sobre Qwen2.5-7B-Instruct |
| Parametros totales | 7.000 millones (modelo base); el adaptador LoRA es un subconjunto adicional de tamaño reducido (repositorio de 0,1 GB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | Carga en BF16/FP16 y carga en 4 bits mediante BitsAndBytes (>=0.46.1); el adaptador puede adjuntarse a cualquiera de las dos |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer causal decoder-only de 7.000 millones de parámetros. La especialización se realizó con QLoRA, es decir, ajuste supervisado con parámetros eficientes donde el modelo base se carga en forma cuantizada para reducir el uso de memoria de GPU mientras se entrenan únicamente los pesos LoRA. La configuración publicada es rango 16, alpha 32, dropout 0,05 y módulos objetivo q_proj, k_proj, v_proj y o_proj, con tipo de tarea CAUSAL_LM.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La selección del checkpoint se basó en una evaluación externa de 200 preguntas (100 estructuradas y 100 de estilo usuario realista) comparando tres variantes: el modelo base limpio, el v13 checkpoint-40 y el v14-B checkpoint-5, generando 600 respuestas en total. El v13 checkpoint-40 resultó seleccionado. No se publican las puntuaciones de esa evaluación.

## Capacidades

- Generación de texto conversacional en inglés orientada a fitness y nutrición general.
- Respuesta a preguntas generales sobre ejercicio y explicación de técnica de ejercicios.
- Creación y modificación de planes de entrenamiento, respetando restricciones de equipamiento, horario y selección de ejercicios.
- Explicación de progresión, recuperación y sustitución de ejercicios.
- Orientación nutricional general y sugerencias de comidas.
- Interpretación de valores nutricionales verificados proporcionados por el backend de la aplicación.
- Solicitud de información esencial faltante en lugar de inventar valores personales precisos.
- Respuestas cautelosas ante preguntas de seguridad, médicas y de alergias.
- Explicación de resultados confirmados de la aplicación sin afirmar acciones que no ha realizado.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente conversacional de fitness en una app móvil: el adaptador responde preguntas sobre ejercicios y rutinas dentro de la aplicación SajiloFit, manteniendo el tono y las restricciones definidas en el system prompt distribuido con el adaptador.
- Generación de rutinas personalizadas: a partir de un perfil de usuario con equipamiento y horario, el modelo propone planes de entrenamiento y los modifica cuando el usuario cambia sus restricciones, delegando el guardado del plan al backend.
- Explicación de técnica de ejercicios: el modelo detalla la ejecución de movimientos concretos, útil para un módulo de ayuda contextual dentro de la app.
- Sugerencias de comidas y orientación nutricional general: responde consultas dietéticas básicas y comenta valores nutricionales que el backend ya ha calculado, sin inventar cifras.
- Triaje cauteloso en preguntas sensibles: ante consultas sobre alergias o síntomas médicos, el adaptador está entrenado para responder con cautela y derivar a profesionales, lo que permite usarlo como primera capa de un flujo con escalado.
- Explicación de resultados de la aplicación: el modelo redacta en lenguaje natural los resultados confirmados por servicios backend (por ejemplo, progreso o cálculos), sin simular acciones que no ha ejecutado.
- Prototipado de especialización vertical: sirve como ejemplo reproducible de cómo adaptar Qwen2.5-7B-Instruct a un dominio concreto con QLoRA y un conjunto de evaluación propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluación externa de 200 preguntas comparando tres variantes, pero no incluye puntuaciones numéricas ni tablas de resultados.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa aproximadamente 0,1 GB, pero requiere cargar el modelo base Qwen2.5-7B-Instruct. En BF16/FP16 se necesitan del orden de 14-16 GB de VRAM solo para los pesos, más memoria para el contexto y las activaciones. En carga de 4 bits con BitsAndBytes el requisito baja aproximadamente a 5-6 GB de VRAM para los pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue en BF16 con concurrencia; RTX 4090 o RTX 3090 para BF16 en un solo usuario; GPUs consumer de 8-12 GB (RTX 3060, RTX 4070) mediante carga en 4 bits.
- Cabe en GPU consumer: sí, especialmente con cuantización de 4 bits. En BF16 requiere GPUs de gama alta con al menos 16 GB.
- Opciones de despliegue: transformers con peft y accelerate; bitsandbytes para carga en 4 bits. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, aunque al ser un adaptador PEFT sobre un modelo estándar podría integrarse en algunos de estos entornos previa conversión y validación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SajiloFit v13 ckpt40 (este) | 7B base + adaptador LoRA | no disponible | Adaptador PEFT sobre Qwen2.5-7B-Instruct | Apache 2.0 | Hugging Face, 20 descargas |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible en la informacion proporcionada | Modelo completo | Apache 2.0 | Hugging Face, ampliamente utilizado |
| SajiloFit v14-B checkpoint-5 | 7B base + adaptador LoRA | no disponible | Adaptador PEFT alternativo del mismo autor | Apache 2.0 | No publicado como repositorio independiente en la informacion disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card reconoce errores aritméticos ocasionales en cálculos nutricionales, errores de razonamiento sobre progresión y fallos en el cumplimiento estricto de restricciones.
- Se identificaron respuestas inseguras o inexactas en preguntas sobre alergias y temas médicos; el modelo no debe considerarse validado médicamente.
- No sustituye a un médico, dietista registrado, fisioterapeuta ni otro profesional cualificado.
- El modelo está entrenado únicamente en inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación en valores personales precisos (calorías, macros, cargas) si no se le proporcionan datos verificados por el backend.
- El adaptador no debe usarse para ejecutar acciones de aplicación (guardar planes, acceder a cuentas, ver vídeos); esas operaciones corresponden a servicios backend de confianza.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni validación clínica.
- Repositorio con muy poca tracción (20 descargas, 0 likes) y sin métricas cuantitativas publicadas; la evaluación es interna y no reproducible con los datos disponibles.
- Es un repositorio solo de adaptador: no contiene los pesos completos y requiere descargar el modelo base por separado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Bibek111/sajilofit-qwen2.5-7b-v13-ckpt40-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este adaptador.
