# MrGaris/TionAI-340M

## Resumen

TionAI-340M es un modelo de lenguaje en ucraniano desarrollado por el usuario MrGaris, entrenado desde cero con arquitectura GPT-2 de 336,1 millones de parámetros. Su objetivo es ofrecer un modelo base de continuación de texto en ucraniano, entrenado específicamente sobre el corpus FineWeb2-HQ-Plus en el subconjunto `ukr_Cyrl`. No se trata de un chatbot ni de un modelo ajustado para instrucciones, sino de una base para generación de texto autocompletado.

El modelo se encuentra en un estado intermedio de entrenamiento: el paso 141.361 de un total de 200.000, con una pérdida de entrenamiento aproximada de 2,87 y una pérdida de validación de 2,60. Esta circunstancia es relevante para cualquier evaluación práctica, ya que el modelo no ha completado su ciclo de entrenamiento y su calidad puede mejorar con los pasos restantes.

Su relevancia radica en ser un ejemplo de entrenamiento desde cero en un idioma de recursos medios como el ucraniano, con arquitectura estándar y pesos publicados en formato safetensors bajo la librería transformers. El repositorio ocupa 16,8 GB, lo que sugiere la presencia de múltiples ficheros de pesos o checkpoints intermedios, aunque los metadatos del Hub indican 336.128.000 parámetros en los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer causal, decoder-only) |
| Parametros totales | 336.128.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 16,8 GB |
| Estado de entrenamiento | paso 141.361 de 200.000 (train loss ≈ 2,87, val loss ≈ 2,60) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura GPT-2 estándar, es decir, un transformer causal de tipo decoder-only con 336,1 millones de parámetros. Según la model card, fue entrenado desde cero (from-scratch) sobre textos en ucraniano procedentes del conjunto FineWeb2-HQ-Plus, en concreto el subconjunto `ukr_Cyrl`. No se indica en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicó alguna fase de ajuste por instrucciones, RLHF o DPO.

El entrenamiento no ha finalizado: el checkpoint publicado corresponde al paso 141.361 de un total de 200.000, con una pérdida de entrenamiento de aproximadamente 2,87 y una pérdida de validación de 2,60. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o arquitecturas híbridas. La model card señala explícitamente que el modelo es un continuador de texto base y no un chatbot.

## Capacidades

- Generación de texto en ucraniano mediante continuación de contexto (autocompletado de prefijos).
- Modelado causal de lenguaje: predice el siguiente token a partir de una secuencia previa.
- Uso como modelo base para ajuste posterior (fine-tuning) en tareas downstream en ucraniano.
- Soporte de la librería transformers mediante `AutoTokenizer` y `AutoModelForCausalLM`.
- Compatibilidad declarada con text-generation-inference y endpoints compatibles, según los tags del Hub.
- No dispone de modo de razonamiento (thinking mode), ni etiquetas think, ni capacidad multimodal.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta capacidad de agentes ni de razonamiento multi-paso.
- No se documenta soporte multilingüe más allá del ucraniano.

## Casos de uso

- Generación de texto ucraniano para prototipado: el modelo puede continuar prefijos de texto en ucraniano para experimentar con generación automática, dado su entrenamiento específico en el subconjunto `ukr_Cyrl`.
- Modelo base para fine-tuning en dominio concreto: al ser un modelo base GPT-2 de 336M parámetros, puede adaptarse mediante ajuste supervisado a tareas como clasificación de texto, resumen o generación de titulares en ucraniano.
- Investigación sobre entrenamiento desde cero en idiomas de recursos medios: sirve como referencia reproducible de un pipeline from-scratch sobre FineWeb2-HQ-Plus, con estado de entrenamiento documentado a mitad de ciclo.
- Evaluación de perplejidad en ucraniano: permite medir la calidad del modelado del lenguaje en textos ucranianos y comparar con pérdidas de entrenamiento y validación publicadas.
- Experimentación con cuantización y despliegue ligero: un modelo de 336M parámetros es manejable en hardware de consumo para pruebas de inferencia y comparación entre formatos de pesos.
- Integración mediante transformers en pipelines de generación de texto: puede cargarse con `AutoTokenizer` y `AutoModelForCausalLM` para pruebas de continuación de secuencias en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta pérdidas de entrenamiento y validación (train loss ≈ 2,87, val loss ≈ 2,60) en el paso 141.361 de 200.000, sin resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño (336M parámetros), la inferencia en fp32 ronda los 1,3 GB de pesos, en fp16 unos 0,67 GB y en cuantización de 8 bits aproximadamente 0,34 GB, sin contar caché de atención ni overhead.
- GPU recomendadas: no disponible. No se documentan requisitos oficiales ni GPU objetivo.
- Capacidad en GPU de consumo: no disponible. Por tamaño de parámetros, un modelo de 336M es compatible con GPUs de consumo actuales, pero no se especifica en la documentación.
- Opciones de despliegue: transformers (documentado), text-generation-inference (tag del Hub), endpoints compatibles (tag del Hub). No se documentan llama.cpp, Ollama, vLLM ni TGI con detalles de configuración.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TionAI-340M | 336.128.000 | no disponible | no disponible | Hugging Face (MrGaris/TionAI-340M) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables documentados (mismo tamaño o misma tarea y idioma) con datos verificables de parámetros, contexto, rendimiento y licencia. Por tanto, no se ofrece una comparativa cuantitativa con alternativas como GPT-2 en ucraniano u otros modelos base ucranianos, al no contar con sus especificaciones en esta fuente.

## Limitaciones y advertencias

- Modelo en entrenamiento incompleto: el checkpoint corresponde al paso 141.361 de 200.000, por lo que la calidad final no está garantizada y puede degradarse o mejorar en el tramo restante.
- No es un chatbot: la model card indica explícitamente que es un modelo base de continuación de texto, sin ajuste por instrucciones; no debe esperarse seguimiento de instrucciones ni formato conversacional.
- Licencia no disponible: no se especifica licencia, por lo que no puede confirmarse el uso comercial ni las obligaciones de atribución.
- Longitud de contexto no documentada: no se indica la ventana de contexto, lo que dificulta planificar aplicaciones con entradas largas.
- Idiomas: entrenado únicamente en ucraniano (`ukr_Cyrl`), sin evidencia de capacidades multilingües.
- Riesgo de alucinación: siendo un modelo causal de lenguaje sin fase de alineamiento documentada, puede generar contenido plausible pero incorrecto.
- Sesgos: no se documentan evaluaciones de sesgo ni la composición de FineWeb2-HQ-Plus, por lo que los sesgos del corpus de entrenamiento pueden reflejarse en las salidas.
- Datos faltantes: no se documentan tokens de entrenamiento, cuantizaciones, benchmarks, ni requisitos de hardware.
- Repositorio de 16,8 GB: el tamaño del repositorio es muy superior al de los pesos de un modelo de 336M parámetros, lo que puede indicar checkpoints intermedios u otros artefactos adicionales no detallados.

## Enlaces

- Hugging Face: https://huggingface.co/MrGaris/TionAI-340M
- Dataset mencionado en la model card: FineWeb2-HQ-Plus (subconjunto `ukr_Cyrl`), sin enlace directo disponible en la información proporcionada.
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
