# isbondarev/deepseek-r1-distill-qwen-1.5b-adapter-sql

## Resumen

`isbondarev/deepseek-r1-distill-qwen-1.5b-adapter-sql` es un adaptador LoRA (PEFT) entrenado sobre el modelo destilado `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, publicado por el usuario isbondarev. El nombre del repositorio sugiere una especialización en generación de SQL, aunque la model card no documenta explícitamente la tarea ni el dataset utilizado (aparece como "user_dataset"). No se trata de un modelo completo, sino de un delta de pesos que debe cargarse junto al modelo base.

El adaptador se entrenó con Llama Factory y PEFT 0.18.1, con una única época, learning rate de 1e-4, batch size de 4 y scheduler coseno con warmup del 10 %. El repositorio ocupa unos 0,1 GB, coherente con un adaptador LoRA de rango bajo sobre un modelo de 1.500 millones de parámetros.

Su relevancia es limitada: cuenta con 9 descargas y 0 likes, la licencia es "other" y la documentación es prácticamente inexistente. Es un artefacto de experimentación más que un modelo listo para producción, útil como ejemplo de fine-tuning ligero sobre la familia DeepSeek-R1 Distill.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2 (modelo base DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 1.500 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base soporta 32.768 tokens según su documentación oficial |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización aplica al modelo base) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `DeepSeek-R1-Distill-Qwen-1.5B`, un transformer decoder-only de la familia Qwen2 con 1.500 millones de parámetros, destilado por DeepSeek a partir de su modelo de razonamiento R1. El adaptador en sí es un LoRA de bajo rango gestionado con PEFT 0.18.1, entrenado mediante Llama Factory.

Los hiperparámetros documentados son: learning rate 1e-4, train batch size 4, eval batch size 8, semilla 42, optimizador AdamW fused (betas 0,9/0,999, epsilon 1e-8), scheduler coseno con warmup ratio 0,1 y una sola época. No se especifica el número de tokens de entrenamiento, la composición del dataset ("user_dataset") ni si hubo etapas de RLHF o DPO. Tampoco se detalla el rango ni el alpha del LoRA, ni qué módulos se adaptaron. El nombre del repositorio apunta a una especialización en SQL, pero no hay confirmación en la documentación.

## Capacidades

- Generación de texto conversacional, heredada del modelo base.
- Razonamiento paso a paso con etiquetas think, característico de la familia DeepSeek-R1 Distill.
- Generación de SQL: el identificador del repositorio lo sugiere, pero no está documentado ni verificado.
- Soporte de tool calling: no disponible en la documentación; el modelo base no lo declara de forma explícita.
- Capacidades de agente multi-paso: no documentadas.
- Capacidades multilingües: no documentadas para el adaptador; el modelo base tiene cobertura multilingüe amplia, aunque no cuantificada aquí.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Prototipado de asistentes de consulta SQL: cargar el adaptador sobre el modelo base para generar consultas a partir de lenguaje natural en entornos de prueba, aprovechando el razonamiento del modelo destilado.
- Experimentación académica con LoRA: usar el repositorio como referencia de configuración de Llama Factory (LR, scheduler, optimizador) para reproducir fine-tunings similares.
- Evaluación de la calidad del fine-tuning: comparar las salidas del adaptador frente al modelo base sin adaptar en tareas de generación de SQL.
- Base para un fine-tuning posterior: partir de este adaptador y continuar el entrenamiento con un dataset SQL propio y documentado.
- Despliegue en local para pruebas: el modelo base de 1,5 B cabe en GPUs de consumo, lo que permite iterar rápidamente en un portátil con GPU.
- Docencia y demostraciones: ilustrar el flujo completo de PEFT (descarga del adaptador, carga con `PeftModel`, merge con el base) en cursos de ajuste fino.

## Benchmarks y rendimiento

El model-index del autor declara una entrada `lora_adapter` con la lista de resultados vacía. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador ocupa unos 0,1 GB; el modelo base de 1,5 B en fp16 requiere aproximadamente 3 GB de VRAM.
- En cuantización de 8 bits, el modelo base ronda los 1,5-2 GB de VRAM; en 4 bits, alrededor de 1 GB.
- GPUs recomendadas: cualquier GPU de consumo con 6 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia; A100/H100 no son necesarias.
- Cabe en GPUs de consumo sin problema.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador), llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF, vLLM tras el merge.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| isbondarev/…-adapter-sql | Adaptador LoRA sobre 1,5 B | No disponible | Fine-tuning específico | other | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | 32.768 tokens | Modelo base | MIT (según su model card) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Modelo instructivo general | Apache 2.0 | Hugging Face |
| Adaptadores LoRA comunitarios sobre Qwen2 | Variable | Depende del base | Fine-tunings específicos | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo para el adaptador.

## Limitaciones y advertencias

- Documentación mínima: la model card es autogenerada y no describe la tarea, el dataset ni las limitaciones.
- Dataset sin especificar ("user_dataset"): imposible evaluar sesgos, cobertura o calidad de los datos de entrenamiento.
- Licencia "other": es necesario consultar los términos exactos antes de cualquier uso comercial; la licencia del adaptador puede diferir de la del modelo base.
- Riesgo de alucinación inherente al modelo base, especialmente en la generación de SQL con esquemas desconocidos.
- El adaptador no es un modelo autónomo: requiere cargar el modelo base y, para despliegue, fusionar los pesos.
- Idiomas soportados no declarados; el comportamiento fuera del dominio de entrenamiento es incierto.
- Sin benchmarks ni métricas de evaluación publicadas: no hay evidencia objetiva de mejora frente al modelo base.
- Uso en producción no recomendado sin una evaluación previa sobre un conjunto de validación propio.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/isbondarev/deepseek-r1-distill-qwen-1.5b-adapter-sql
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Repositorio de Llama Factory: https://github.com/hiyouga/LLaMA-Factory
- Documentación de PEFT: https://huggingface.co/docs/peft
