# humusdealer/lte-lora-qwen7b

## Resumen

LTE-LoRA para Qwen-7B-Chat es un adaptador LoRA publicado por el usuario humusdealer como parte de una reproducción del método LTE (Locate-Then-Edit) aplicado a edición de conocimiento sobre el modelo base Qwen/Qwen-7B-Chat. El adaptador se entrena sobre 60.000 ejemplos de alineamiento LTE durante una única época y modifica 143,1 millones de parámetros (1,82 % del total del modelo base), con un rango LoRA de 64 y alpha de 16. Su propósito es reproducir el comportamiento descrito en el trabajo LTE-LoRA, orientado a inyectar y corregir conocimiento factual en un LLM sin reentrenar el modelo completo.

El artefacto es un adaptador PEFT en formato safetensors de 0,6 GB, pensado para cargarse sobre Qwen-7B-Chat mediante la librería `peft`. Se trata de un checkpoint preliminar de una época, no del checkpoint de tres épocas que reporta el paper original, por lo que sus resultados deben interpretarse como una validación inicial del pipeline de entrenamiento más que como una reproducción fiel del rendimiento publicado.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de edición de conocimiento con LoRA sobre un modelo de 7B; por otro, advierte de que el adaptador se ha entrenado y evaluado de forma limitada (200 ejemplos por benchmark de KnowEdit), lo que condiciona cualquier conclusión sobre su calidad. No se dispone de información sobre licencia del modelo base más allá de la del adaptador, ni de idiomas declarados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen-7B-Chat |
| Parametros totales | 143,1 M entrenables en el adaptador (1,82 % del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen-7B-Chat; el autor no la declara) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador sigue el esquema estándar de LoRA: se insertan matrices de baja dimensionalidad en las capas del transformer de Qwen-7B-Chat, con rango r=64, alpha=16 y dropout de 0,05. El entrenamiento se realizó sobre 60.000 ejemplos de alineamiento LTE durante una sola época, en una única GPU RTX 5090 de 32 GB, lo que da como resultado 143,1 millones de parámetros entrenables. La evaluación se limitó a los primeros 200 ejemplos de cada benchmark de KnowEdit, un subconjunto reducido que no cubre el conjunto completo.

La innovación metodológica corresponde al enfoque LTE (Locate-Then-Edit), que localiza las regiones del modelo responsables de un hecho concreto y aplica la edición en esas capas mediante LoRA, en lugar de un ajuste global. El autor indica explícitamente que este checkpoint es preliminar y de una época, frente a las tres épocas del paper original, por lo que la receta de entrenamiento no está completa. No se detalla la composición del dataset de 60.000 ejemplos ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Edición de conocimiento factual: el adaptador está diseñado para inyectar o corregir hechos en Qwen-7B-Chat mediante el método LTE.
- Generación de texto conversacional: hereda las capacidades del modelo base Qwen-7B-Chat, orientado a diálogo.
- Razonamiento y respuesta a preguntas: aplicable a tareas de QA factual sobre el conocimiento editado.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el autor no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Corrección de hechos desactualizados en un asistente conversacional: se carga el adaptador sobre Qwen-7B-Chat para que el modelo responda con datos corregidos sin reentrenar el modelo completo, aprovechando que solo se modifican 143,1 M de parámetros.
- Prototipado de pipelines de edición de conocimiento: el adaptador sirve como banco de pruebas para validar la receta LTE sobre KnowEdit antes de escalar a otras épocas o modelos.
- Investigación en edición de modelos: útil para comparar el efecto de LoRA con r=64 frente a otras configuraciones de rango y alpha en tareas de knowledge editing.
- Despliegue ligero en una sola GPU: al ser un adaptador de 0,6 GB, puede cargarse junto al modelo base en entornos con VRAM limitada, como una RTX 5090 de 32 GB usada en el entrenamiento.
- Evaluación de robustez factual: permite medir la tasa de olvido o de fuga de conocimiento tras la edición en subconjuntos de KnowEdit.
- Integración en flujos de investigación reproducibles: el repositorio de código asociado permite reejecutar el entrenamiento y comparar el checkpoint de una época con el de tres épocas del paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona una evaluación sobre los primeros 200 ejemplos por benchmark de KnowEdit, pero no incluye cifras en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,6 GB; el modelo base Qwen-7B-Chat en precisión completa requiere del orden de 14-16 GB, y en cuantización de 8 bits o 4 bits puede reducirse notablemente (cifras no confirmadas por el autor).
- GPU recomendadas: el entrenamiento se realizó en 1x RTX 5090 de 32 GB; para inferencia son adecuadas GPUs consumer de gama alta con 16 GB o más, así como A100 o H100 para despliegues en producción.
- ¿Cabe en consumer GPU? Sí, previsiblemente en tarjetas con 16 GB o más usando cuantización del modelo base; no hay confirmación explícita del autor.
- Opciones de despliegue: carga mediante `peft` sobre el modelo base; compatible con frameworks de inferencia que soporten adaptadores PEFT (vLLM, TGI, llama.cpp con conversión a GGUF, Ollama), aunque no se documenta compatibilidad específica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTE-LoRA Qwen-7B-Chat (este) | 143,1 M entrenables sobre 7B | no disponible | Edición de conocimiento con LoRA | apache-2.0 | Hugging Face |
| Qwen-7B-Chat (base) | 7B | no disponible en esta ficha | LLM conversacional | no disponible en esta ficha | Hugging Face |
| Adaptadores LoRA genéricos sobre Qwen-7B | variable | heredado del base | Fine-tuning supervisado | variable | Hugging Face |
| Checkpoint LTE-LoRA del paper (3 épocas) | no disponible | no disponible | Edición de conocimiento con LoRA | no disponible | Repositorio del paper |

La comparación directa con alternativas de la misma categoría (adaptadores de edición de conocimiento) no está disponible en la información proporcionada; solo se puede contrastar con el checkpoint de tres épocas del paper, del que no se detallan parámetros ni resultados.

## Limitaciones y advertencias

- Checkpoint preliminar de una época: el autor advierte que no equivale al checkpoint de tres épocas del paper, por lo que el rendimiento puede ser inferior al reportado en la publicación.
- Evaluación parcial: solo se evalúan los primeros 200 ejemplos por benchmark de KnowEdit, lo que limita la validez estadística de cualquier conclusión.
- Sesgos conocidos: no documentados por el autor; al heredar el modelo base, puede reproducir sesgos de Qwen-7B-Chat.
- Riesgo de alucinación: no evaluado; la edición de conocimiento no garantiza la eliminación de respuestas incorrectas fuera del ámbito editado.
- Limitaciones de contexto e idioma: no declaradas; dependen del modelo base y de la configuración de despliegue.
- Restricciones de licencia: el adaptador es apache-2.0, pero la licencia del modelo base Qwen-7B-Chat no se detalla en esta ficha y debe verificarse antes de uso comercial.
- Caveat para producción: al ser un artefacto de reproducción con 0 descargas y sin pipeline declarado, no hay evidencia de uso en producción ni de estabilidad en despliegues reales.

## Enlaces

- Hugging Face: https://huggingface.co/humusdealer/lte-lora-qwen7b
- Modelo base: https://huggingface.co/Qwen/Qwen-7B-Chat
- Código de reproducción: https://github.com/paprika-flow/lte-lora-repro
