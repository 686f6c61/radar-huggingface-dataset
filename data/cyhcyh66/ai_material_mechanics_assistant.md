# CYHcyh66/AI_Material_mechanics_assistant

## Resumen

AI Material Mechanics Assistant es un ajuste fino por instrucciones de un modelo de la familia Qwen2.5-7B, desarrollado por Yanghao Chen (CYHcyh66), orientado a consultas en chino sobre mecánica de materiales y mecánica de ingeniería introductoria. El modelo responde a preguntas conceptuales, explica fórmulas y resuelve cálculos numéricos con verificación de unidades, cubriendo relaciones tensión-deformación, constantes elásticas, deformación axial, cortante, torsión, flexión de vigas, modelos constitutivos y métodos energéticos.

El proyecto emplea adaptación de bajo rango (LoRA) sobre un modelo base Qwen2.5-7B y publica un checkpoint completo en BF16 con tokenizador y configuración para Hugging Face Transformers, no un adaptador aislado. La arquitectura es `Qwen2ForCausalLM` con 28 capas transformer, anchura oculta de 3.584, anchura feed-forward de 18.944, 28 cabezas de consulta frente a 4 cabezas clave-valor (7 cabezas de consulta por cada clave-valor) y un vocabulario de 152.064 tokens. La configuración declara 131.072 posiciones máximas.

Su relevancia es acotada pero clara: demuestra un flujo reproducible de ajuste fino LoRA con Unsloth sobre un dominio técnico concreto, con un dataset público pequeño (238 ejemplos) y sin datos de evaluación publicados. Es un caso de estudio útil para quienes quieren replicar pipelines de fine-tuning de dominio, no un modelo listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen2ForCausalLM`), 28 capas |
| Parametros totales | No disponible de forma verificada; el repositorio ocupa 15,3 GB en BF16 (4 shards safetensors, 339 tensores, 15.231.233.024 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 posiciones maximas en la configuracion (`max_position_embeddings`) |
| Tipos de cuantizacion | No disponible en el repositorio; los pesos se publican en BF16 |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible (la model card y los metadatos no la indican) |
| Formato de pesos | Safetensors (4 shards + indice), con ficheros de configuracion y tokenizador |

Datos adicionales de configuracion: `hidden_size` 3.584, `intermediate_size` 18.944, `num_attention_heads` 28, `num_key_value_heads` 4, `vocab_size` 152.064.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2.5-7B con atención por grupos (GQA) de ratio 7:1 y bloques feed-forward de anchura 18.944. Sobre el modelo base se aplicó ajuste fino por instrucciones mediante LoRA: las matrices de pesos originales \(W_0\) permanecen congeladas y se entrenan dos proyecciones de bajo rango \(A\) y \(B\), de forma que \(\Delta W = sBA\). El repositorio exportado no especifica los valores concretos de rango \(r\) ni de escala \(s\), ni identifica el repositorio o revisión exactos del modelo base.

El entrenamiento se realizó con el framework Unsloth sobre el dataset propio `CYHcyh66/Material-mechanics`, cuyo fichero publicado `shujuji_demo.json` contiene 238 registros con tres campos (`instruction`, `input`, `output`). Los ejemplos cubren relaciones tensión-deformación, constantes elásticas, deformación axial, cortante, torsión, flexión de vigas, modelos constitutivos y métodos energéticos, en formato de preguntas conceptuales, explicaciones de fórmulas y cálculos numéricos. No se documenta el número total de tokens de entrenamiento, la composición completa del conjunto de entrenamiento ni la partición interna entre entrenamiento y validación, y no consta ninguna etapa de RLHF o DPO.

## Capacidades

- Generación de texto en chino orientada a mecánica de materiales y mecánica de ingeniería introductoria.
- Explicación de fórmulas y conexión entre la hipótesis física y la expresión matemática correspondiente.
- Resolución de cálculos numéricos con verificación de unidades del resultado.
- Cobertura de dominios concretos: tensión-deformación, constantes elásticas, deformación axial, cortante, torsión (por ejemplo, efecto del cambio de diámetro de un eje sobre la tensión torsional), flexión de vigas, modelos constitutivos y métodos energéticos.
- Formato de instrucción con campos `instruction`, `input` y `output`, donde `input` puede ser una cadena vacía.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento explícito: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Tutoría universitaria de mecánica de materiales en chino: el modelo actúa como asistente que responde preguntas conceptuales y explicaciones de fórmulas, usando el modelo base Qwen2.5-7B como punto de partida.
- Resolución guiada de problemas numéricos: el modelo descompone el cálculo paso a paso y comprueba las unidades del resultado final.
- Generación de material docente: a partir de los temas cubiertos en el dataset (torsión, flexión, métodos energéticos), se pueden redactar enunciados y soluciones de ejemplo para práctica.
- Precomputo de respuestas en un chatbot de dominio acotado: con un dataset de 238 ejemplos, el escenario realista es un asistente de refuerzo para un curso concreto, validado por un instructor.
- Punto de partida para ampliación del fine-tuning: el checkpoint completo en BF16 y el flujo LoRA documentado permiten seguir entrenando con más pares instrucción-respuesta del mismo dominio.
- Estudio reproducible de pipeline de fine-tuning: sirve como referencia metodológica de un flujo Unsloth + LoRA + exportación a safetensors sobre un dominio técnico.
- Extracción de explicaciones de un tema concreto: dado el campo `input` de contexto adicional, se pueden formular preguntas que incluyan datos de un problema para obtener una explicación coherente con esos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio no incluye tabla de evaluación, métricas automáticas ni comparación con el modelo base Qwen2.5-7B. Tampoco se documenta el tamaño del conjunto de validación empleado durante el ajuste.

## Requisitos de hardware

- VRAM para inferencia: no calculada de forma verificada, ya que el repositorio solo indica el tamaño del repo (15,3 GB) y no permite inferir de modo fiable el tamaño de pesos ni la VRAM. Como referencia de formato, un checkpoint en BF16 de 15,3 GB ocupa aproximadamente esa cifra en memoria solo para los pesos, a lo que se suma la caché KV y las activaciones. No se ha confirmado oficialmente el número de parámetros.
- GPU recomendadas: no disponibles en la documentación.
- GPU de consumo: no disponible. No hay confirmación de que quepa en tarjetas consumer concreta.
- Opciones de despliegue: el tag de librería es `transformers`, con `text-generation-inference` y `endpoints_compatible` presentes en los tags; el formato safetensors permite cargarlo con Transformers. No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI en la model card.
- Latencia y throughput: no disponibles.

Notas de memoria: los 15,3 GB del repositorio corresponden a 339 tensores repartidos en cuatro shards safetensors. La model card advierte explícitamente que el recuento de bytes de los tensores almacenados no incluye memoria para activaciones ni para la caché de claves y valores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| AI Material Mechanics Assistant | No disponible verificado (checkpoint BF16 de 15,3 GB, familia Qwen2.5-7B) | 131.072 posiciones en configuracion | No disponible | Fine-tune LoRA de dominio en chino sobre mecánica de materiales | Hugging Face, 73 descargas, 0 likes |
| Modelo base Qwen2.5-7B | 7B (familia) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Generalista, multilingüe | Ecosistema Qwen2.5 en Hugging Face |
| Alternativas de dominio en mecánica de materiales | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con sentido es frente al modelo base Qwen2.5-7B: el ajuste LoRA especializa el modelo en un dominio concreto en chino, pero el propio repositorio no documenta el modelo base exacto ni el impacto medido del ajuste. No se dispone de datos para comparar contra terceros.

## Limitaciones y advertencias

- Licencia: no disponible. Sin licencia declarada no se puede confirmar que el uso comercial esté permitido; conviene asumir restricciones hasta obtener confirmación del autor.
- Modelo base no identificado: la configuración exportada no indica el repositorio ni la revisión exactos de Qwen2.5-7B, lo que complica la trazabilidad y la verificación de los términos del modelo base.
- Idiomas: la única lengua soportada es el chino (zh). Las respuestas en castellano u otros idiomas no están garantizadas.
- Riesgo de alucinación: con 238 ejemplos de entrenamiento público y sin resultados de benchmarks, el riesgo de errores en cálculos y de asociaciones inventadas de unidades es alto; todo resultado debe verificarse.
- Cobertura de dominio estrecha: el ajuste cubre mecánica de materiales y mecánica de ingeniería introductoria; fuera de ese ámbito el modelo responde como el Qwen2.5-7B subyacente, sin especialización.
- Sin evaluación: no hay métricas publicadas, ni conjunto de validación documentado, ni comparación cuantitativa con el modelo base; la calidad del ajuste no está acreditada.
- Dataset escaso y sin partición documentada: el fichero público tiene 238 registros y no se documenta la selección completa de entrenamiento ni la división interna entre entrenamiento y validación.
- Descargas muy bajas: 73 descargas y 0 likes en el renovado (actualizado en 2026-12-23) indican que el modelo no ha sido validado por la comunidad.
- Hiperparámetros de LoRA no especificados: no constan rango ni escala, lo que limita la reproducibilidad exacta del ajuste.
- Recuento de parámetros sin verificar: los metadatos de la plataforma indican que el recuento de parámetros no está verificado y que no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Contexto de 131.072 posiciones en configuración: la ventana declarada en config no garantiza calidad a esa longitud, dado que el entrenamiento se hizo con 238 ejemplos cortos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CYHcyh66/AI_Material_mechanics_assistant
- Dataset asociado: https://huggingface.co/datasets/CYHcyh66/Material-mechanics
- Fichero del dataset: https://huggingface.co/datasets/CYHcyh66/Material-mechanics/blob/main/shujuji_demo.json
- Documentación de LoRA en PEFT: https://huggingface.co/docs/peft/main/en/package_reference/lora
- Visor interactivo del flujo de fine-tuning: https://cyhcyh070126-bot.github.io/research-viewer/?project=mechanics-llm&file=%2Fimages%2Fresearch%2Fllm_finetuning_workflow.gif&from=cv
- Animación original del flujo de fine-tuning (GIF, 31 MB): https://cyhcyh070126-bot.github.io/images/research/llm_finetuning_workflow.gif
- Diagrama de proyecto a tamaño completo: https://cyhcyh070126-bot.github.io/images/research/llm_finetuning_workflow_v2.png
