# mario-rc/emotional-rlaif-ppo-llama-3.2-1b-instruct

## Resumen

Emotional RLAIF PPO Llama-3.2-1B-Instruct es un adaptador LoRA/PEFT entrenado sobre meta-llama/Llama-3.2-1B-Instruct por el autor independiente mario-rc. El adaptador se ha alineado mediante Proximal Policy Optimization (PPO) dentro de un pipeline de RLAIF (Reinforcement Learning from AI Feedback) orientado a generar respuestas conversacionales con mayor carga emocional. El entrenamiento se realizo con el framework LLaMA-Factory y la plantilla de prompt llama3, usando el dataset mario-rc/aif-emotional-generation.

El modelo resuelve un problema concreto: adaptar un modelo pequeno de 1B parametros para que sus respuestas en dialogo reflejen matices emocionales, algo que los modelos instruct genericos tienden a aplanar. Forma parte de una familia mas amplia de adaptadores emocionales publicados por el mismo autor sobre bases como Llama 3.2, Llama 3, Gemma 2, Gemma 4, GLM-4 y Mistral, lo que permite comparar metodos de alineacion (PPO frente a DPO) sobre distintas arquitecturas.

Por su tamano (1B parametros, adaptador de aproximadamente 0,1 GB en el repositorio) es un modelo pensado para investigacion y experimentacion, no para produccion a gran escala. Su relevancia actual radica en que demuestra un flujo completo de RLAIF con recompensa basada en preferencias anotadas por IA sobre un modelo pequeno y desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptador LoRA/PEFT |
| Parametros totales | 1B (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 1B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Llama-3.2-1B-Instruct, un transformer decoder-only de Meta con 1B parametros. La contribucion del autor es un adaptador LoRA entrenado en dos fases dentro de un pipeline de RLAIF: primero un ajuste supervisado (SFT) sobre el split dialogues del dataset mario-rc/aif-emotional-generation, y despues un entrenamiento con PPO usando un modelo de recompensa alineado con preferencias del split aif_annotations. El entrenamiento se realizo con LLaMA-Factory y la plantilla de prompt llama3.

La innovacion tecnica principal es el uso de retroalimentacion generada por IA (RLAIF) en lugar de anotacion humana directa para construir el modelo de recompensa, lo que abarata el ciclo de alineacion. El autor publica variantes paralelas con DPO sobre las mismas bases, lo que permite estudiar el efecto del algoritmo de alineacion (PPO frente a DPO) manteniendo datos y arquitectura constantes.

## Capacidades

- Generacion de texto conversacional en ingles con enfasis en matiz emocional.
- Dialogo multi-turno con la plantilla de prompt llama3.
- Alineacion de respuestas hacia preferencias anotadas por IA (modelo de recompensa del pipeline RLAIF).
- Capacidad de razonamiento, codigo y matematicas heredada del modelo base Llama-3.2-1B-Instruct, no reforzada especificamente por este adaptador.
- Soporte de tool calling: no documentado en la model card; depende del modelo base y no se garantiza tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking o vision: no disponible.

## Casos de uso

- Investigacion en alineacion emocional: comparar PPO frente a DPO sobre la misma base y dataset para medir como cambia el tono de las respuestas; el autor publica ambas variantes, lo que facilita el estudio controlado.
- Prototipado de chatbots de acompanamiento: generar respuestas con carga emocional en ingles para validar disenos de conversacion antes de escalar a modelos mayores.
- Generacion de datos sinteticos de dialogo emocional: usar el adaptador para producir respuestas etiquetables que alimenten posteriores ciclos de SFT o RLAIF.
- Evaluacion de modelos de recompensa: emplear el adaptador como politica de referencia para probar el modelo de recompensa del pipeline aif_annotations.
- Experimentacion educativa: estudiar el flujo completo de PPO con LLaMA-Factory sobre un modelo de 1B que cabe en una GPU de consumo.
- Pruebas de regresion de pipelines de alineacion: verificar que cambios en el dataset o en el reward model producen variaciones medibles en el estilo de respuesta.
- Despliegue en entornos con recursos limitados: servir el adaptador junto al base 1B en CPU o GPU modesta para demos internas de dialogo emocional.

## Benchmarks y rendimiento

El model-index de la model card declara una entrada (ppo-llama-3.2-1b-instruct) sin resultados. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1B en fp16 ocupa aproximadamente 2 GB; en 4 bits, alrededor de 1 GB. El adaptador LoRA anade una fraccion minima (repositorio de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU con llama.cpp u Ollama (previa fusion del adaptador con el base y conversion a GGUF).
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM y TGI tras fusionar el adaptador con el modelo base; llama.cpp u Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Alineacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emotional-rlaif-ppo-llama-3.2-1b-instruct | 1B | no disponible | PPO (RLAIF) | llama3.2 | Hugging Face |
| emotional-rlaif-dpo-llama-3.2-1b-instruct | 1B | no disponible | DPO (RLAIF) | llama3.2 | Hugging Face |
| emotional-rlaif-ppo-llama-3.2-3b-instruct | 3B | no disponible | PPO (RLAIF) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1B | no disponible | RLHF generico de Meta | llama3.2 | Hugging Face |

Las tres variantes del autor comparten base, dataset y pipeline, por lo que la comparacion directa aisla el efecto del tamano y del algoritmo de alineacion. El modelo base de Meta sirve como referencia de comportamiento instruct sin el ajuste emocional.

## Limitaciones y advertencias

- Entrenado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Al ser un adaptador de investigacion, no se han publicado evaluaciones cuantitativas de calidad, sesgo ni seguridad.
- Riesgo de alucinacion inherente a un modelo de 1B parametros, especialmente en tareas de conocimiento factual.
- El ajuste con PPO sobre un modelo de recompensa derivado de anotaciones de IA puede amplificar sesgos presentes en el dataset aif-emotional-generation.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de la licencia de Llama 3.2 antes de cualquier despliegue productivo.
- Requiere cargar el modelo base meta-llama/Llama-3.2-1B-Instruct por separado; el repositorio solo contiene el adaptador.
- No hay garantia de soporte de tool calling ni de comportamiento agentico tras el ajuste.
- El modelo no debe usarse en contextos de salud mental o atencion a personas vulnerables sin evaluacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-ppo-llama-3.2-1b-instruct
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto: https://github.com/Mario-RC/sml-emotional-rlaif
- Variante DPO equivalente: https://huggingface.co/mario-rc/emotional-rlaif-dpo-llama-3.2-1b-instruct
- Variante PPO sobre Llama 3.2 3B: https://huggingface.co/mario-rc/emotional-rlaif-ppo-llama-3.2-3b-instruct
- LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
