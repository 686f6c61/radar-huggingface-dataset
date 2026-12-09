# mario-rc/emotional-rlaif-dpo-phi-3-small-8k-instruct

## Resumen

Emotional RLAIF DPO Phi-3-small-8k-instruct es un adaptador LoRA/PEFT entrenado sobre el modelo base microsoft/Phi-3-small-8k-instruct mediante optimización de preferencias directa (DPO) para alinear las respuestas del modelo hacia una mayor inteligencia emocional. Lo desarrolla el usuario mario-rc como parte de un pipeline de RLAIF (Reinforcement Learning from AI Feedback) centrado en la generación de diálogo emocionalmente alineado. El adaptador se entrena con LLaMA-Factory y se distribuye como pesos PEFT separados del modelo base.

El modelo hereda del Phi-3-small-8k-instruct original una arquitectura transformer de tipo decoder-only con un contexto nominal de 8K tokens, y añade la alineación de preferencias para que las respuestas sean más empáticas y adecuadas emocionalmente. El adaptador se apoya en dos fases: un ajuste supervisado (SFT) sobre el subconjunto de diálogos del dataset mario-rc/aif-emotional-generation y una fase posterior de DPO sobre las anotaciones de preferencia del mismo dataset.

Es relevante para experimentación en investigación sobre alineación emocional de modelos conversacionales, un área poco cubierta por los adaptadores estándar. El repositorio es pequeño (0,1 GB), lo que refleja que solo contiene los pesos del adaptador y no el modelo base completo, y se publica bajo licencia MIT. El proyecto forma parte de una familia más amplia de adaptadores emocionales RLAIF publicados por el mismo autor sobre distintos modelos base (Gemma, Llama, Mistral, GLM, entre otros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Phi-3-small-8k-instruct) con adaptador LoRA/PEFT |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Phi-3-small-8k-instruct no se especifica en la información proporcionada) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8K tokens (heredada del nombre del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT/LoRA), librería peft |

## Arquitectura y entrenamiento

El adaptador se construye sobre microsoft/Phi-3-small-8k-instruct, un transformer decoder-only con ventana de contexto de 8K tokens. Sobre este modelo base se aplica un adaptador LoRA/PEFT entrenado en dos etapas: primero un ajuste supervisado (SFT) con el subconjunto de diálogos del dataset mario-rc/aif-emotional-generation, y después una alineación por DPO usando el subconjunto de preferencias aif_annotations del mismo dataset. Todo el entrenamiento se realiza con LLaMA-Factory y la plantilla de prompt `phi`.

La innovación principal no reside en la arquitectura, sino en el pipeline de alineación emocional RLAIF: las preferencias se generan mediante retroalimentación de IA (anotaciones automáticas) en lugar de anotadores humanos, lo que permite escalar la alineación emocional a bajo coste. El adaptador es ligero y se carga sobre el modelo base con PEFT, de modo que los pesos completos del modelo base no se redistribuyen en este repositorio.

## Capacidades

- Generación de texto y diálogo conversacional multi-turno.
- Alineación emocional: respuestas orientadas a mostrar empatía y adecuación emocional según las preferencias aprendidas en DPO.
- Razonamiento y respuesta a instrucciones heredados del modelo base Phi-3-small-8k-instruct.
- Soporte de la plantilla de prompt `phi` para formateo de conversaciones.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigación en alineación emocional: permite comparar el efecto de DPO frente a PPO sobre un mismo modelo base y dataset, cargando el adaptador con PEFT para reproducir experimentos del proyecto.
- Generación de diálogo empático en prototipos: el adaptador puede integrarse en un chatbot de investigación para evaluar si las respuestas resultan más adecuadas emocionalmente que las del modelo base sin alinear.
- Evaluación de pipelines RLAIF: sirve como artefacto de referencia para estudiar cómo las preferencias generadas por IA afectan al comportamiento conversacional en un modelo de contexto 8K.
- Sistemas de acompañamiento conversacional en inglés: útil en entornos de investigación (bienestar, educación emocional) donde se quiera probar respuestas con mayor sensibilidad emocional, siempre con supervisión humana.
- Análisis comparativo entre modelos base: al existir adaptadores equivalentes para Llama, Mistral, Gemma y GLM, permite estudiar qué arquitectura responde mejor a la misma alineación emocional.
- Fine-tuning posterior: el adaptador puede servir como punto de partida (inicialización LoRA) para experimentos adicionales de alineación o ajuste de dominio sobre Phi-3-small.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model-index del autor declara una entrada (`dpo-phi-3-small-8k-instruct`) sin resultados asociados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base Phi-3-small-8k-instruct y de la cuantización elegida.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el adaptador en sí es pequeño (0,1 GB), pero requiere cargar el modelo base completo.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base; el ecosistema LLaMA-Factory sugiere compatibilidad con frameworks de inferencia estándar, aunque no se detallan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tamaño | Método de alineación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emotional-rlaif-dpo-phi-3-small-8k-instruct | Phi-3-small-8k-instruct | no disponible | DPO | MIT | Hugging Face |
| emotional-rlaif-ppo-phi-3-small-8k-instruct | Phi-3-small-8k-instruct | no disponible | PPO | MIT | No listado en la información disponible |
| emotional-rlaif-dpo-llama-3.2-3b-instruct | Llama-3.2-3B-Instruct | 3B | DPO | MIT | Hugging Face |
| emotional-rlaif-dpo-mistral-7b-instruct-v0.3 | Mistral-7B-Instruct-v0.3 | 7B | DPO | MIT | Hugging Face |

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente al modelo base; la alineación emocional no corrige errores factuales.
- Sesgos potenciales heredados del modelo base y del dataset de preferencias generado por IA, que puede amplificar sesgos de los anotadores automáticos.
- Uso previsto exclusivamente para investigación y experimentación; no se documenta validación para producción.
- El adaptador debe cargarse sobre el modelo base correcto con PEFT; no es un modelo autónomo.
- Licencia MIT declarada en el repositorio, pero conviene verificar las condiciones del modelo base Phi-3-small-8k-instruct antes de uso comercial.
- No se publican métricas de evaluación ni resultados de benchmarks que respalden la mejora emocional.

## Enlaces

- Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-dpo-phi-3-small-8k-instruct
- Modelo base: https://huggingface.co/microsoft/Phi-3-small-8k-instruct
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto: https://github.com/Mario-RC/aif-emotional-model/tree/main
