# Murat463/my-custom-qwen

## Resumen

my-custom-qwen es un ajuste fino (fine-tune) del modelo Qwen2.5-3B-Instruct, publicado por el usuario Murat463 en Hugging Face. Se trata de un derivado del checkpoint cuantizado en 4 bits de Unsloth (unsloth/Qwen2.5-3B-Instruct-bnb-4bit), sobre el que se ha aplicado entrenamiento adicional utilizando la libreria Unsloth y TRL. El modelo conserva la arquitectura transformer decoder-only de la familia Qwen2 y el tamano de aproximadamente 3.000 millones de parametros del modelo original.

La relevancia de esta ficha es limitada: el repositorio no incluye informacion sobre el dataset de ajuste, el objetivo del entrenamiento ni resultados de evaluacion. La model card se limita a indicar el modelo base, la licencia Apache 2.0 y que el entrenamiento se realizo con Unsloth, sin detallar hiperparametros, numero de pasos ni composicion de los datos. El tamano del repositorio (0,1 GB) sugiere que los pesos publicados podrian corresponder a adaptadores o a un checkpoint parcial, aunque no se especifica.

A pesar de la escasez de documentacion, el modelo hereda las capacidades del Qwen2.5-3B-Instruct subyacente: generacion de texto, razonamiento basico, codigo y soporte multilingue (aunque la model card declara unicamente ingles). Es un modelo pequeno, adecuado para experimentacion en hardware de consumo, pero sin garantias de calidad derivadas del ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | no disponible (heredados del base: ~3.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, no confirmado en este fine-tune) |
| Tipos de cuantizacion | no disponible (el base fue entrenado desde un checkpoint bnb-4bit) |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen2, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm y activacion SwiGLU. El checkpoint base es la version Instruct de Qwen2.5-3B cuantizada en 4 bits mediante bitsandbytes y distribuida por Unsloth. Sobre esa base se ha realizado un ajuste fino adicional con las librerias Unsloth y TRL, segun los tags del repositorio.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. La model card no documenta hiperparametros, duracion del entrenamiento ni metodo de ajuste (LoRA, QLoRA o full fine-tuning). La unica innovacion tecnica mencionada es el uso de Unsloth, que acelera el entrenamiento aproximadamente 2 veces mediante kernels optimizados y gestion eficiente de memoria, pero no se aportan metricas concretas.

## Capacidades

- Generacion de texto autoregresiva, heredada del Qwen2.5-3B-Instruct base.
- Razonamiento basico y respuesta a instrucciones, sujeto a la calidad del ajuste fino (no documentada).
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling: no confirmado en este fine-tune; el base Qwen2.5-Instruct lo soporta.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: la model card declara solo ingles, aunque el base soporta varios idiomas.
- Modo thinking: no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Experimentacion con ajuste fino: el modelo sirve como ejemplo de pipeline Unsloth + TRL para desarrolladores que quieran replicar el flujo de entrenamiento en un modelo de 3B.
- Prototipado rapido de chatbots en ingles: al ser un modelo pequeno, puede desplegarse en una GPU de consumo para pruebas de concepto de atencion al cliente.
- Generacion de texto en entornos con recursos limitados: su tamano permite inferencia en GPUs de 8-12 GB con cuantizacion adicional.
- Educacion e investigacion: util para estudiar el efecto de un fine-tune no documentado sobre un base conocido.
- Base para nuevos ajustes: puede servir como punto de partida para experimentos de QLoRA en dominios especificos.
- Evaluacion comparativa de fine-tunes: permite contrastar el comportamiento frente al Qwen2.5-3B-Instruct original en tareas controladas.
- No se recomienda su uso en produccion sin una evaluacion previa, dado que no hay benchmarks ni documentacion del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~3B en fp16 se estiman 6-7 GB, y en 4 bits alrededor de 2-3 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: probablemente si, en modelos con 8 GB o mas de VRAM, aunque no esta verificado.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag), y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Murat463/my-custom-qwen | ~3B (heredados) | no disponible | apache-2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens | apache-2.0 | Hugging Face, ampliamente usado |
| Llama-3.2-3B-Instruct | 3B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face |

No se dispone de datos de rendimiento del fine-tune para comparar calidad; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento, lo que impide evaluar sesgos introducidos por el ajuste fino.
- Riesgo de alucinacion inherente a los modelos de 3B, no mitigado ni evaluado en este checkpoint.
- La model card declara solo ingles; el rendimiento en castellano no esta verificado.
- No hay benchmarks publicados, por lo que no se puede confirmar que el fine-tune mejore al modelo base en ninguna tarea.
- El modelo base fue cuantizado en 4 bits antes del ajuste, lo que puede degradar la calidad respecto al Qwen2.5-3B-Instruct original en fp16.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- No se especifica si los pesos publicados son completos o adaptadores LoRA, lo que afecta a la forma de cargarlos.

## Enlaces

- Hugging Face: https://huggingface.co/Murat463/my-custom-qwen
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Qwen2.5-3B-Instruct (modelo original): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
