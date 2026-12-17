# mario-rc/emotional-rlaif-dpo-gemma-4-e4b-it

## Resumen

`mario-rc/emotional-rlaif-dpo-gemma-4-e4b-it` es un adaptador LoRA/PEFT entrenado sobre el modelo base `google/gemma-4-E4B-it` mediante Optimizacion Directa de Preferencias (DPO), dentro de un pipeline de RLAIF orientado a la alineacion emocional de respuestas conversacionales. Lo desarrolla el usuario de Hugging Face `mario-rc` como parte de un proyecto mas amplio de adaptadores emocionales publicados para distintas familias de modelos (Gemma 2, Gemma 4, Llama 3, Mistral, GLM-4 y Phi-3).

El adaptador no es un modelo autonomo: requiere cargarse sobre `google/gemma-4-E4B-it` mediante PEFT y se entrena con LLaMA-Factory usando la plantilla de prompt `gemma4n_nothink`. Su proposito es ajustar el estilo y la calidad emocional de las respuestas del modelo base, no mejorar capacidades de razonamiento o codigo. El repositorio ocupa 0,1 GB, lo que confirma que se distribuyen unicamente los pesos del adaptador y no los del modelo base.

Es relevante porque ejemplifica una metodologia replicable de alineacion emocional con DPO sobre modelos pequenos (familia E4B) y porque publica el dataset y el codigo del pipeline, lo que permite reproducir o adaptar el entrenamiento a otros modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4 E4B); adaptador LoRA/PEFT |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de la familia E4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Tamano del repositorio | 0,1 GB |
| Metodo de alineacion | DPO (Direct Preference Optimization) |
| Framework de entrenamiento | LLaMA-Factory |
| Plantilla de prompt | `gemma4n_nothink` |
| Dataset | `mario-rc/aif-emotional-generation` |
| Modelo base | `google/gemma-4-E4B-it` |
| Descargas / likes | 34 / 0 |
| Fecha de creacion | 2026-09-16 |
| Ultima actualizacion | 2026-12-10 |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-4-E4B-it`, un modelo de la familia Gemma 4 en su variante E4B. El adaptador en si es un LoRA/PEFT de bajo rango, entrenado con LLaMA-Factory. La alineacion se realiza en dos fases dentro de un pipeline RLAIF: una fase de ajuste supervisado (SFT) sobre el subconjunto `dialogues` del dataset `mario-rc/aif-emotional-generation`, y una fase posterior de DPO sobre el subconjunto `aif_annotations`, que contiene pares de preferencia.

La innovacion principal no esta en la arquitectura del adaptador, sino en el procedimiento: se generan anotaciones de preferencia de forma automatizada (RLAIF) y se usan para alinear el modelo hacia respuestas emocionalmente adecuadas mediante DPO, evitando la necesidad de anotacion humana a gran escala. El prompt template `gemma4n_nothink` indica que el entrenamiento se realiza con el modo de razonamiento desactivado del modelo base (etiquetas think deshabilitadas). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni hiperparametros del LoRA (rango, alpha, modulos objetivo).

## Capacidades

- Generacion de texto conversacional en ingles con alineacion emocional.
- Respuestas orientadas a empatia y adecuacion emocional gracias al entrenamiento DPO sobre preferencias anotadas.
- Hereda las capacidades del modelo base `google/gemma-4-E4B-it` (razonamiento, codigo, matematicas, multilingue), aunque el adaptador solo modula el estilo emocional.
- Modo de razonamiento desactivado por defecto segun la plantilla `gemma4n_nothink`.
- No se documenta soporte explicito de tool calling, function calling, agentes o vision en la informacion disponible.
- Soporte multilingue: no disponible; la model card declara unicamente ingles.

## Casos de uso

- Investigacion en alineacion emocional: el adaptador sirve como punto de partida reproducible para experimentar con DPO y RLAIF sobre modelos pequenos, comparando con los adaptadores PPO y DPO publicados para otros modelos base.
- Evaluacion comparativa de metodos de alineacion: al existir versiones PPO y DPO para el mismo modelo base (Gemma 4 E4B), permite medir el efecto diferencial de cada algoritmo sobre la calidad emocional de las respuestas.
- Chatbots de acompanamiento o soporte emocional en ingles: el modelo puede gestionar conversaciones multi-turno con un tono mas empatico que el modelo base, aunque la longitud de contexto no esta documentada y debe verificarse en el modelo base.
- Generacion de respuestas en entornos de simulacion de dialogo: util para generar corpus sinteticos de conversaciones emocionalmente etiquetadas que alimenten otros entrenamientos.
- Prototipado de asistentes conversacionales en ingles con requisitos de sensibilidad emocional, desplegando el adaptador sobre el modelo base en entornos de investigacion.
- Analisis de sesgos y robustez emocional: permite estudiar como el DPO sobre preferencias anotadas automaticamente afecta a la diversidad y correccion de las respuestas.
- Fine-tuning incremental: al ser un adaptador LoRA, se puede combinar o continuar entrenando con nuevos datos de preferencia sin tocar los pesos del modelo base.

## Benchmarks y rendimiento

La model card declara un `model-index` con nombre `dpo-gemma-4-e4b-it` pero con la lista de resultados vacia (`results: []`). No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base `google/gemma-4-E4B-it` y de la cuantizacion empleada. El adaptador LoRA anade un coste marginal minimo (0,1 GB en disco).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; debe evaluarse segun el modelo base y la cuantizacion.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base; el ecosistema de LLaMA-Factory sugiere compatibilidad con los flujos de exportacion habituales (fusion del adaptador y conversion a GGUF), aunque no se documenta explicitamente en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Tamano | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `emotional-rlaif-dpo-gemma-4-e4b-it` (este) | `google/gemma-4-E4B-it` | E4B | DPO | Apache 2.0 | Hugging Face |
| `emotional-rlaif-ppo-gemma-4-e4b-it` | `google/gemma-4-E4B-it` | E4B | PPO | Apache 2.0 | Hugging Face |
| `emotional-rlaif-dpo-gemma-4-e2b-it` | `google/gemma-4-E2B-it` | E2B | DPO | Apache 2.0 | Hugging Face |
| `emotional-rlaif-dpo-gemma-2-9b-it` | `google/gemma-2-9b-it` | 9B | DPO | Apache 2.0 | Hugging Face |

La comparativa se limita a los adaptadores del mismo autor, ya que no se dispone de datos de rendimiento de terceros ni de benchmarks publicados. La diferencia principal entre ellos es el modelo base, el tamano y el algoritmo de alineacion (DPO frente a PPO).

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; no hay evidencia de calidad en castellano.
- No es un modelo autonomo: requiere el modelo base `google/gemma-4-E4B-it` y la libreria PEFT para funcionar.
- No se han publicado benchmarks ni evaluaciones cuantitativas; el rendimiento emocional no esta verificado de forma objetiva.
- El entrenamiento con preferencias generadas automaticamente (RLAIF) puede introducir sesgos del anotador automatico y degradar la diversidad de respuestas.
- Riesgo de alucinacion heredado del modelo base; el adaptador no mitiga este problema.
- La licencia Apache 2.0 se declara para el adaptador, pero el uso comercial debe verificar tambien los terminos del modelo base `google/gemma-4-E4B-it`.
- El modelo tiene muy poca adopcion (34 descargas, 0 likes) y no ha sido validado por la comunidad.
- La plantilla `gemma4n_nothink` desactiva el modo de razonamiento; no debe esperarse capacidad de razonamiento extendido.
- No se documenta la longitud de contexto efectiva tras el ajuste ni el impacto del adaptador en tareas fuera del dominio emocional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-dpo-gemma-4-e4b-it
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto en GitHub: https://github.com/Mario-RC/gemma-4-emotional-rlaif
- Adaptador PPO equivalente: https://huggingface.co/mario-rc/emotional-rlaif-ppo-gemma-4-e4b-it
- Adaptador DPO para Gemma 4 E2B: https://huggingface.co/mario-rc/emotional-rlaif-dpo-gemma-4-e2b-it
- Adaptador DPO para Gemma 2 9B: https://huggingface.co/mario-rc/emotional-rlaif-dpo-gemma-2-9b-it
