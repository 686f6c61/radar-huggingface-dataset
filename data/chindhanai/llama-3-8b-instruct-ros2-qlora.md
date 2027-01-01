# Chindhanai/Llama-3-8B-Instruct-ROS2-QLoRA

## Resumen

Llama-3-8B-Instruct-ROS2-QLoRA es un adaptador LoRA (41,9 millones de parametros, 168 MB) entrenado con QLoRA sobre NousResearch/Meta-Llama-3-8B-Instruct para responder preguntas de desarrollo en ROS 2. Lo publica el usuario Chindhanai y el codigo, la evaluacion y la aplicacion de demostracion estan en el repositorio grounded-llm-trt. El adaptador se entreno con 1.881 pares de pregunta y respuesta generados a partir de la documentacion de ROS 2, y su efecto medible es que las respuestas sean breves (mediana de 15 palabras frente a 101 del modelo base), no que sean mas correctas.

Su relevancia es doble. Por un lado, es un ejemplo de adaptador pequeno y ligero para un dominio tecnico concreto que se puede cargar sobre el modelo base en 4 bits con unos 7 GB de VRAM. Por otro lado, el propio autor documenta de forma explicita que el ajuste fino enseno el estilo de las respuestas y no los hechos: con recuperacion de los 5 fragmentos mas relevantes en el prompt, el modelo base reproduce mas fragmentos de codigo documentados (0,723) que el adaptador (0,365). Es, por tanto, una ficha util para ilustrar los limites de un fine-tuning sin retrieval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) con adaptador LoRA acoplado sobre el modelo base |
| Parametros totales | Modelo base de 8B (no disponible el numero exacto en la informacion) mas 41,9 millones de parametros del adaptador LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso longitud maxima de 512 tokens; el modelo base es Llama 3 de 8B) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (bitsandbytes) para el modelo base; el adaptador se publica en safetensors sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, con dropout de 0,05, aplicado sobre todas las proyecciones de atencion y MLP del modelo base NousResearch/Meta-Llama-3-8B-Instruct. El entrenamiento se hizo con QLoRA en un bucle de PyTorch escrito a mano (sin `Trainer`), sobre una GPU Kaggle T4 en fp16 con gradient scaler, con los pesos base en 4 bits NF4 y doble cuantizacion. Hiperparametros: learning rate 2e-4, micro-batch 1 con 16 pasos de acumulacion, longitud maxima 512 y calculo de la perdida solo sobre los tokens de la respuesta.

El conjunto de entrenamiento consiste en 1.881 pares de pregunta y respuesta generados a partir de la documentacion de ROS 2, separados de los pares de validacion por documento para evitar fuga. La ejecucion completa fue de 351 pasos (3 epocas), pero el checkpoint publicado es el paso 100, que obtuvo la mejor perdida de validacion (1,4835; perplejidad 4,41) medida sobre los primeros 50 de los 282 ejemplos de validacion; a partir de ahi el modelo sobreajusta. No se menciona el uso de RLHF ni DPO. No hay informacion sobre el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto en ingles orientada a preguntas de desarrollo con ROS 2, con respuestas breves y al estilo de las respuestas de entrenamiento.
- Formato de chat de instruct con system prompt, tal como se muestra en el ejemplo de la model card ("You are a precise assistant for ROS2 development questions.").
- Generacion de bloques de codigo y comandos de shell, aunque la fidelidad de estos no esta garantizada (ver limitaciones).
- Integracion con pipelines de recuperacion (RAG) externos: la recuperacion vive en el repositorio grounded-llm-trt, no en el adaptador.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.
- No se documentan capacidades multilingues distintas del ingles.

## Casos de uso

- Asistente de consulta rapida sobre ROS 2 en herramientas de desarrollo: el adaptador produce respuestas de una o dos frases (mediana de 15 palabras), adecuadas para un panel de ayuda integrado en el IDE donde se prioriza la concision.
- Demostracion docente de fine-tuning con QLoRA y PEFT: el repositorio incluye el bucle de entrenamiento, la evaluacion y la aplicacion; el caso se puede reproducir en una T4 de Kaggle en 351 pasos.
- Generacion de respuestas concisas en un pipeline RAG: combinado con recuperacion de los 5 fragmentos mas relevantes obtiene un Token F1 de 0,469 frente a 0,331 del modelo base con la misma recuperacion y 0,342 del adaptador sin recuperacion, segun los resultados publicados.
- Integracion en aplicaciones de chat sobre documentacion tecnica donde el coste por token importa: la reduccion de la mediana de longitud de 101 a 15 palabras recorta directamente el consumo de tokens de salida.
- Banco de pruebas para evaluar alucinacion en comandos: el fallo documentado con `sudo apt install colcon-common-extensions` (frente al correcto `sudo apt install python3-colcon-common-extensions`) sirve como caso de estudio de por que un adaptador de estilo no sustituye a la recuperacion.
- Referencia comparativa en experimentos de adaptacion de dominio: permite medir la diferencia entre ajuste de estilo y aprendizaje de hechos usando el Token F1 y la tasa de reproduccion de fragmentos de codigo como metricas.

## Benchmarks y rendimiento

Resultados publicados en la model card: 282 preguntas de validacion reservadas (separadas por documento), decodificacion greedy, como maximo 150 tokens nuevos, 4-bit NF4 y top 5 fragmentos recuperados cuando se usa recuperacion. Una sola ejecucion en una sola maquina.

| Configuracion | Token F1 | Fragmentos de codigo reproducidos (n=52) | Mediana de palabras |
|---|---|---|---|
| Base | 0,177 | 0,136 | 101 |
| Base + recuperacion | 0,331 | 0,723 | 58,5 |
| Este adaptador | 0,342 | 0,112 | 15 |
| Este adaptador + recuperacion | 0,469 | 0,365 | 14 |

Notas del autor: el Token F1 mide el solapamiento de palabras con la respuesta de referencia, y las referencias provienen del mismo generador que los datos de entrenamiento, por lo que parte de la mejora del adaptador refleja el estilo y no la correccion. La metrica de fragmentos de codigo reproducidos solo se apoya en 52 de las 282 referencias, procedentes de 17 documentos. no disponible para MMLU, HumanEval, GSM8K u otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada: unos 7 GB libres en GPU NVIDIA; la asignacion pico de PyTorch para la pregunta de ejemplo fue de 6,04 GB, con el modelo base cargado en 4 bits NF4 y doble cuantizacion mas el adaptador.
- GPU recomendadas: el autor probo con una RTX 5070 Ti; cualquier GPU NVIDIA con 8 GB o mas de VRAM deberia ser suficiente para la configuracion 4-bit descrita. No se dan datos para A100, H100 u otras.
- Cabe en GPU de consumo: si, con cuantizacion 4-bit NF4, en tarjetas de 8 GB o superiores.
- Opciones de despliegue: transformers (probado con 5.14.1), peft (0.21.3), bitsandbytes (0.50.2) y torch (2.11.0+cu128); la aplicacion de demostracion se arranca con `python src/deploy/app.py` desde el repositorio. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Llama-3-8B-Instruct-ROS2-QLoRA | 8B base + 41,9 M adaptador | no disponible | llama3 | Adaptador de dominio ROS 2; Token F1 0,469 con recuperacion |
| NousResearch/Meta-Llama-3-8B-Instruct (base) | 8B | no disponible | llama3 | Mismo modelo base; 0,723 de fragmentos de codigo con recuperacion frente a 0,365 del adaptador |
| Otros adaptadores QLoRA para dominios tecnicos | No disponible | No disponible | No disponible | No se ha identificado un comparable concreto en la informacion proporcionada |

## Limitaciones y advertencias

- El ajuste fino enseno el estilo de respuesta, no los hechos: el adaptador escribe comandos de ROS 2 plausibles pero incorrectos, como `sudo apt install colcon-common-extensions` en lugar de `sudo apt install python3-colcon-common-extensions`.
- Sin recuperacion en el prompt el adaptador reproduce solo el 11,2 % de los fragmentos de codigo de referencia, frente al 72,3 % del modelo base con recuperacion.
- Con fragmentos recuperados en el prompt, el adaptador tiende a omitir comandos que si aparecen en los extractos (recall de fragmentos 0,365 frente a 0,723 del modelo base).
- El adaptador nunca vio extractos recuperados durante el entrenamiento.
- Entrenado y evaluado con preguntas individuales en ingles, no en conversaciones multi-turno.
- El checkpoint se eligio sobre 50 ejemplos de validacion; el modelo sobreajusta despues del paso 100.
- El Token F1 se calcula contra referencias generadas por el mismo modelo que genero los datos de entrenamiento, lo que infla la comparacion.
- La metrica de fragmentos de codigo se basa en solo 52 preguntas de 17 documentos.
- Todos los resultados provienen de una unica ejecucion en una unica maquina.
- Licencia llama3: se aplican las condiciones de la licencia de Llama 3 de Meta para uso comercial y redistribucion; revisar antes de desplegar.
- No se han identificado datos sobre sesgos; el adaptador esta entrenado en un unico dominio tecnico y en un solo idioma.

## Enlaces

- Hugging Face: https://huggingface.co/Chindhanai/Llama-3-8B-Instruct-ROS2-QLoRA
- Repositorio (codigo, evaluacion y aplicacion): https://github.com/Dew2345566/grounded-llm-trt
- Seccion de reproduccion del repositorio: https://github.com/Dew2345566/grounded-llm-trt#reproduce
- Modelo base: https://huggingface.co/NousResearch/Meta-Llama-3-8B-Instruct
