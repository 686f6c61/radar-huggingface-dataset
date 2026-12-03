# MayurChawla/Qwen2.5-3B-Hinglish-Instruct-4bit

## Resumen

Qwen2.5-3B-Hinglish-Instruct-4bit es un ajuste fino del modelo Qwen2.5-3B-Instruct en su version ya cuantizada a 4 bits para el framework MLX, desarrollado por el usuario MayurChawla. El objetivo es especializar el modelo en conversaciones naturales en hinglish, es decir, el code-switching entre hindi y english que se usa de forma cotidiana en la India. El modelo parte de la base de Qwen2.5, una arquitectura transformer de 3.085.938.688 parametros, y anade un ajuste LoRA de rango 8 fusionado en los pesos.

La relevancia de este modelo es acotada pero concreta: cubre un nicho linguistico que los modelos generalistas tratan de forma irregular, el hinglish conversacional, y lo hace sobre un formato optimizado para Apple Silicon mediante MLX. El repositorio ocupa 1,7 GB y esta pensado para inferencia rapida en Macs con chips M1, M2, M3 o M4.

Se trata de un modelo de investigacion con licencia qwen-research, con solo 41 descargas y sin likes en el momento de la consulta, lo que indica un proyecto pequeno y de nicho. No es un modelo para produccion a gran escala, sino una especializacion ligera sobre una base conocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen 2.5 |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la base Qwen2.5-3B-Instruct soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | 4-bit MLX |
| Idiomas soportados | en, hi (ingles y hindi, con foco en hinglish code-switched) |
| Licencia | qwen-research (license: other) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen 2.5, con 3.085.938.688 parametros. Sobre la version base mlx-community/Qwen2.5-3B-Instruct-4bit, ya cuantizada a 4 bits para MLX, se aplico un ajuste fino mediante LoRA de rango 8 que posteriormente se fusiono en los pesos del modelo. El adaptador LoRA en bruto esta disponible por separado en MayurChawla/Qwen2.5-3B-Hinglish-LoRA.

El entrenamiento uso el dataset MayurChawla/hinglish-instruct-dataset, con aproximadamente 1.300 turnos conversacionales curados en hinglish. La configuracion fue de aproximadamente 1,2 epocas (350 iteraciones), batch size 4, learning rate 5e-5 y longitud maxima de secuencia de 1024 tokens. La perdida de validacion convergio de aproximadamente 1,86 a 1,71, y la perdida de entrenamiento llego a aproximadamente 1,22. No se menciona uso de RLHF ni DPO en la informacion disponible. La innovacion tecnica principal es la propia especializacion linguistica y la optimizacion para MLX en Apple Silicon.

## Capacidades

- Generacion de texto conversacional en hinglish, con mezcla natural de hindi y english.
- Respuesta a instrucciones y preguntas de caracter general heredadas de Qwen2.5-3B-Instruct.
- Conversacion multi-turno con formato de chat (chat template de Qwen).
- Capacidades basicas de razonamiento y codigo heredadas del modelo base, aunque no reforzadas por el ajuste.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada; depende de lo que herede de la base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas ni documentadas en la model card.
- Capacidades multilingues limitadas a en e hi, con especial enfasis en el registro code-switched.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente conversacional para usuarios indios: el modelo puede mantener conversaciones naturales en hinglish, el registro que muchos usuarios usan a diario, lo que mejora la cercania frente a respuestas en ingles formal o hindi puro.
- Chatbot de soporte en aplicaciones orientadas al mercado indio: permite atender consultas donde el usuario mezcla hindi y english, reduciendo la friccion linguistica.
- Prototipado rapido en Mac: gracias a MLX y a los 1,7 GB del repositorio, se puede lanzar un chat interactivo en local con `mlx_lm.chat` sin infraestructura de GPU.
- Educacion y tutoria informal: responde preguntas sobre aprendizaje de programacion u otros temas en el tono coloquial del hinglish, como muestra el ejemplo de la model card sobre que lenguaje de programacion aprender.
- Investigacion sobre code-switching: sirve como punto de partida o referencia para estudiar el comportamiento de modelos pequenos en mezcla de idiomas.
- Filtrado y generacion de datos sinteticos en hinglish: puede usarse para generar ejemplos conversacionales en ese registro dentro de pipelines de aumento de datos.
- Demostraciones y pruebas de concepto en dispositivos Apple: adecuado para validar ideas sin coste de nube, dado su tamano reducido y su formato MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida de validacion de aproximadamente 1,86 a 1,71 y perdida de entrenamiento de aproximadamente 1,22.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,7 GB en formato 4-bit MLX; en memoria unificada de Apple Silicon se necesita un margen adicional para el contexto y el runtime, por lo que se recomienda al menos 4-6 GB de memoria disponible.
- GPU recomendadas: el modelo esta disenado para Apple Silicon (M1, M2, M3, M4). No esta pensado para GPUs NVIDIA ni CUDA.
- Cabe en consumer GPU: si, en el sentido de que cabe en Macs consumer con memoria unificada suficiente; no se distribuye en formato compatible con CUDA de forma nativa.
- Opciones de despliegue: MLX (mlx-lm), con chat interactivo via `mlx_lm.chat` y API Python via `mlx_lm.load` y `mlx_lm.generate`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-3B-Hinglish-Instruct-4bit | 3.085.938.688 | no disponible | qwen-research | Hugging Face, MLX |
| Qwen2.5-3B-Instruct (base) | 3.000 millones aprox. | 32.768 tokens (segun Qwen) | qwen-research | Hugging Face, amplia |
| mlx-community/Qwen2.5-3B-Instruct-4bit | 3.000 millones aprox. | 32.768 tokens (segun Qwen) | qwen-research | Hugging Face, MLX |

La comparativa se limita a la base y a la version cuantizada de la que deriva, ya que no se dispone de datos de rendimiento de este ajuste ni de otros modelos especificos de hinglish en la informacion proporcionada. La diferencia frente a la base es la especializacion linguistica y el ajuste LoRA; frente a la version mlx-community, el unico cambio es el ajuste fino en hinglish.

## Limitaciones y advertencias

- El ajuste se entreno con aproximadamente 1.300 turnos, un volumen pequeno que puede provocar sobreajuste al estilo del dataset y poca generalizacion.
- Para hindi formal en escritura devanagari o para tareas en ingles puro, la model card recomienda usar el modelo base Qwen2.5.
- Riesgo de alucinacion inherente a un modelo de 3.000 millones de parametros, agravado por el ajuste ligero.
- Sesgos conocidos: no documentados en la informacion proporcionada; cabe esperar los sesgos heredados de Qwen2.5 y del dataset de hinglish.
- Limitaciones de contexto: la longitud de contexto no se confirma en la informacion; el entrenamiento uso secuencias de 1024 tokens, lo que puede limitar el rendimiento en contextos largos.
- Restricciones de licencia: licencia qwen-research, que restringe el uso comercial; es necesario revisar los terminos de Qwen para cualquier despliegue productivo.
- El modelo esta ligado al ecosistema MLX y a Apple Silicon; no es portable directamente a otros runtimes sin conversion.
- Proyecto con muy poca traccion (41 descargas, 0 likes), sin garantias de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MayurChawla/Qwen2.5-3B-Hinglish-Instruct-4bit
- Modelo base: https://huggingface.co/mlx-community/Qwen2.5-3B-Instruct-4bit
- Adaptador LoRA: https://huggingface.co/MayurChawla/Qwen2.5-3B-Hinglish-LoRA
- Dataset: https://huggingface.co/datasets/MayurChawla/hinglish-instruct-dataset
- Repositorio MLX: https://github.com/ml-explore/mlx
- Licencia Qwen: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
