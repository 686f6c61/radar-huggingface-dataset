# Chidvilash3/interview-scorer-qlora

## Resumen
Interview Answer Scorer (QLoRA Adapter) es un adaptador PEFT entrenado con QLoRA sobre el modelo base mistralai/Mistral-7B-Instruct-v0.3, desarrollado por Chidvilash Yeccharla, Sanjay y Srijita Nath en el marco del proyecto AI Mock Interview Coach para el curso CS6140 Machine Learning de Northeastern University. Su funcion es puntuar respuestas de entrevistas tecnicas en cinco dimensiones: relevancia, profundidad, claridad, ejemplos y puntuacion global.

El adaptador se entrena con cuantizacion 4-bit NF4 y LoRA de rango 16, con 41.943.040 parametros entrenables sobre un total de 3.800.305.664 (1,10%). El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador, no el modelo base completo, por lo que su despliegue requiere cargar Mistral-7B-Instruct-v0.3 y aplicar el adaptador encima.

Es relevante como ejemplo de ajuste fino eficiente en hardware de consumo: el entrenamiento se realizo en una GPU T4 de Google Colab con 15 GB de VRAM, lo que demuestra que es posible especializar un modelo de 7B para una tarea concreta de evaluacion estructurada sin infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-Instruct-v0.3) con adaptador LoRA |
| Parametros totales | 3.800.305.664 en el modelo base; adaptador con 41.943.040 parametros entrenables (1,10%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | 4-bit NF4 para el entrenamiento QLoRA; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Mistral-7B-Instruct-v0.3, un transformer decoder-only de 7B parametros. El ajuste fino emplea QLoRA con cuantizacion 4-bit NF4 del modelo base y LoRA de rango 16 con alpha 32 y dropout 0,05, aplicado a los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj.

El entrenamiento se realizo durante 3 epocas (162 pasos, tamano de batch efectivo 8) con optimizador paged_adamw_8bit, learning rate 2e-4, weight decay 0,01, 20 pasos de warmup, precision mixta BF16 y batch size 2 con acumulacion de gradientes de 4. La perdida final de entrenamiento fue 0,2504. El dataset consta de 500 ejemplos sinteticos etiquetados que cubren 12 roles tecnologicos, 3 categorias de pregunta (conductual, tecnica y situacional) y 3 niveles de calidad (debil, medio y fuerte), divididos en 425 ejemplos de entrenamiento y 75 de test. No se menciona el uso de RLHF ni DPO.

## Capacidades
- Puntuacion de respuestas de entrevista en cinco dimensiones: relevancia, profundidad, claridad, ejemplos y puntuacion global.
- Generacion de texto en ingles orientada a evaluacion estructurada.
- Especializacion en preguntas conductuales, tecnicas y situacionales de 12 roles tecnologicos.
- Capacidad de razonamiento y evaluacion cualitativa heredada del modelo base Mistral-7B-Instruct-v0.3.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de pensamiento, vision o audio: no disponible.

## Casos de uso
- Evaluacion automatizada de simulacros de entrevista: el adaptador puntua respuestas de candidatos en las cinco dimensiones definidas, permitiendo generar informes de retroalimentacion estructurados en plataformas de preparacion de entrevistas.
- Seleccion preliminar de candidatos: en procesos de contratacion tecnica, el modelo puede asignar puntuaciones objetivas a respuestas escritas a preguntas conductuales y tecnicas, reduciendo el tiempo de cribado manual.
- Calibracion de entrevistadores: los equipos de recursos humanos pueden comparar sus evaluaciones humanas con las puntuaciones del modelo para detectar sesgos o inconsistencias en los criterios de evaluacion.
- Generacion de feedback formativo en bootcamps: instituciones educativas pueden integrar el adaptador en plataformas de practica para que los estudiantes reciban puntuaciones detalladas por dimension y sepan que area mejorar.
- Investigacion sobre evaluacion automatica de respuestas abiertas: el modelo sirve como linea base reproducible para experimentos de scoring de texto con dimensiones multiples, dado que la configuracion de entrenamiento y el dataset estan documentados.
- Prototipado de asistentes de carrera: desarrolladores pueden integrar el adaptador en chatbots de orientacion profesional que evalúen respuestas de practica y sugieran mejoras concretas.
- Benchmarking de tecnicas QLoRA: por su tamano reducido (0,1 GB) y sus metricas publicadas, el adaptador es util como referencia para comparar estrategias de ajuste fino eficiente en tareas de evaluacion estructurada.

## Benchmarks y rendimiento

Resultados en el conjunto de test reservado (75 ejemplos):

| Dimension | MAE | RMSE | Correlacion |
|---|---|---|---|
| Relevance | 0,55 | 0,92 | 0,939 |
| Depth | 0,33 | 0,60 | 0,983 |
| Clarity | 0,32 | 0,57 | 0,983 |
| Examples | 0,45 | 1,07 | 0,964 |
| Overall | 0,23 | 0,50 | 0,989 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores corresponden exclusivamente a la tarea de scoring sobre el dataset sintetico del autor.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 4,73 GB segun la model card, correspondiente al adaptador y al modelo base cuantizado en 4-bit. En precision completa (BF16) del modelo base se requeririan del orden de 14-16 GB.
- GPU recomendadas: Google Colab T4 (15 GB) fue la hardware de entrenamiento; para inferencia en 4-bit son suficientes GPUs consumer como RTX 3060 (12 GB) o RTX 4090 (24 GB).
- Cabe en GPU consumer: si, en configuracion 4-bit; en BF16 requiere GPUs de 16 GB o superiores.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador sobre Mistral-7B-Instruct-v0.3; vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Interview Answer Scorer (QLoRA) | 7B base + 41,9M adaptador | No disponible | Scoring de entrevistas en 5 dimensiones | Apache 2.0 | Hugging Face (adaptador) |
| Mistral-7B-Instruct-v0.3 | 7B | No disponible en la informacion | Instrucciones generales | Apache 2.0 | Hugging Face |
| Modelos de scoring genericos | No disponible | No disponible | Evaluacion de texto | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables especificos de scoring de entrevistas en la informacion proporcionada. La comparativa directa mas relevante es con el modelo base Mistral-7B-Instruct-v0.3, del que el adaptador hereda arquitectura, contexto y licencia, anadiendo especializacion en la tarea de evaluacion.

## Limitaciones y advertencias
- El adaptador se entrena con 500 ejemplos sinteticos, lo que limita la generalizacion a distribuciones reales de respuestas de entrevista.
- Solo soporta ingles; no hay evidencia de rendimiento en castellano u otros idiomas.
- El conjunto de test es pequeno (75 ejemplos), por lo que las metricas publicadas tienen alta incertidumbre estadistica.
- Riesgo de alucinacion heredado del modelo base, especialmente si se solicita al modelo justificar puntuaciones fuera de su dominio de entrenamiento.
- El repositorio contiene unicamente el adaptador (0,1 GB); es imprescindible descargar el modelo base Mistral-7B-Instruct-v0.3 y aplicar el adaptador con PEFT.
- No se documentan sesgos conocidos, pero el dataset sintetico de 12 roles tecnologicos puede no representar la diversidad de candidatos y roles reales.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso de puntuaciones automatizadas en decisiones de contratacion recae en el integrador.
- No hay informacion sobre latencia, throughput ni comportamiento en produccion con cargas concurrentes.
- El modelo fue desarrollado en un contexto academico (CS6140, Northeastern University) y no se documenta validacion externa ni auditoria de calidad.

## Enlaces
- Hugging Face: https://huggingface.co/Chidvilash3/interview-scorer-qlora
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Paper o blog del proyecto: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
