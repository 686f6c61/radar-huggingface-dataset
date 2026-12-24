# Elfernago3/medi-chat-assistant

## Resumen

medi-chat-assistant es un adaptador LoRA publicado por el usuario Elfernago3 sobre el modelo base unsloth/gemma-3-1b-it-unsloth-bnb-4bit, una versión cuantizada en 4 bits de Gemma 3 1B Instruct de Google. El repositorio contiene únicamente los pesos del adaptador (0,1 GB), no el modelo completo, y está etiquetado como un ajuste mediante SFT (supervised fine-tuning) con las librerías PEFT, TRL y Unsloth. El nombre sugiere un asistente conversacional orientado al ámbito médico, aunque la model card no documenta el conjunto de datos ni el dominio de entrenamiento.

El modelo es relevante como ejemplo de flujo de trabajo de fine-tuning ligero: adaptar un modelo pequeño (1B parámetros) con QLoRA permite obtener un asistente especializado con recursos muy limitados. Sin embargo, la ausencia de benchmarks, de licencia explícita y de documentación sobre los datos de entrenamiento limita seriamente su evaluación para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 1B) con adaptador LoRA |
| Parametros totales | 1B en el modelo base; tamano del adaptador no disponible (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Modelo base en 4 bits (bnb-4bit); adaptador en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | PEFT/LoRA adapter en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante SFT sobre unsloth/gemma-3-1b-it-unsloth-bnb-4bit, una versión de Gemma 3 1B Instruct cuantizada en 4 bits con bitsandbytes y optimizada por Unsloth. Gemma 3 1B es un transformer decoder-only de Google con 1.000 millones de parámetros. El adaptador se entrenó con TRL 0.22.2, PEFT 0.21.2, Transformers 4.57.6, PyTorch 2.11.0+cu130 y Datasets 4.3.0.

No se documenta el número de tokens de entrenamiento, la composición del dataset, el rango ni el alpha del LoRA, ni si hubo fases de RLHF o DPO. La model card solo indica que el entrenamiento fue SFT y que el nombre interno del experimento es "gemma_3_qlora_best". No se describen innovaciones técnicas adicionales.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation).
- Hereda las capacidades del modelo base Gemma 3 1B Instruct: instrucciones, razonamiento básico y generación de código sencillo, aunque no se verifican en esta ficha.
- Soporte multilingüe: no disponible (no se especifican idiomas).
- Tool calling / function calling: no documentado.
- Capacidades de agente o razonamiento multi-paso: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no documentadas; el modelo base es de texto.

## Casos de uso

- Asistente conversacional de dominio médico en prototipos: el nombre del repositorio sugiere un chatbot orientado a consultas sanitarias; podría usarse en demos de atención al paciente, siempre con supervisión humana y sin sustituir criterio clínico.
- Fine-tuning de referencia para desarrolladores: sirve como plantilla de QLoRA con Unsloth y TRL para adaptar Gemma 3 1B a dominios concretos con una sola GPU de consumo.
- Clasificación y resumen de textos cortos en entornos con recursos limitados: al ser un modelo de 1B en 4 bits, puede ejecutarse en portátiles con GPU modesta para tareas de extracción de información.
- Generación de respuestas FAQ: entrenado con SFT conversacional, puede responder preguntas frecuentes de un dominio específico si el dataset de ajuste las cubría.
- Evaluación de técnicas de cuantización: útil como caso de estudio para comparar adaptadores LoRA sobre modelos cuantizados en 4 bits frente al modelo base.
- Integración en pipelines de prototipado con Transformers: la model card incluye un ejemplo con `pipeline("text-generation")` que facilita pruebas rápidas en cuadernos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base en 4 bits ocupa aproximadamente 1-2 GB; con el adaptador y overhead de inferencia se estima un consumo de 2-4 GB, aunque no hay mediciones publicadas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son compatibles.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer con 4 GB o más.
- Opciones de despliegue: Transformers con PEFT (carga del adaptador sobre el base), vLLM con soporte LoRA, TGI; llama.cpp u Ollama requerirían fusionar el adaptador y convertir a GGUF, lo cual no está documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| medi-chat-assistant (este) | 1B + LoRA | No disponible | No disponible | Hugging Face, 0 descargas |
| Gemma 3 1B Instruct (base) | 1B | No disponible aqui | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Llama 3.2 1B Instruct | 1B | 128K | Llama 3.2 Community License | Hugging Face |
| Qwen2.5 1.5B Instruct | 1,5B | 32K | Apache 2.0 | Hugging Face |

El adaptador no aporta métricas propias; su rendimiento depende del modelo base Gemma 3 1B y de la calidad del dataset de SFT, no documentado.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste sobre Gemma 3, hereda los sesgos del modelo base.
- Riesgo de alucinación: alto en un modelo de 1B, especialmente en un dominio sensible como el médico; no hay evaluación que lo mitigue.
- Limitaciones de contexto o idioma: no se especifican; el contexto efectivo depende del modelo base.
- Restricciones de licencia: la licencia no está definida en el repositorio, lo que impide determinar si el uso comercial es viable; además, el modelo base Gemma 3 tiene sus propios términos de uso que deben respetarse.
- Caveats para producción: repositorio sin descargas ni validación comunitaria, sin dataset documentado, sin benchmarks y con la model card en estado de plantilla (el ejemplo de código usa `model="None"`). No se recomienda su uso en producción sin una evaluación exhaustiva y sin aclarar la licencia.
- Al ser un adaptador LoRA, requiere cargar el modelo base cuantizado en 4 bits; no es un modelo autocontenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Elfernago3/medi-chat-assistant
- Modelo base: https://huggingface.co/unsloth/gemma-3-1b-it-unsloth-bnb-4bit
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
