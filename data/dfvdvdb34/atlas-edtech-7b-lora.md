# dfvdvdb34/atlas-edtech-7b-lora

## Resumen

Atlas-edtech-7b-lora es un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, publicado por el usuario dfvdvdb34 bajo licencia Apache 2.0. El modelo parte de la versión cuantizada en 4 bits de Unsloth (unsloth/Qwen2.5-7B-Instruct-bnb-4bit) y se ha entrenado empleando la librería Unsloth, que acelera el proceso de entrenamiento aproximadamente el doble respecto a un pipeline estándar con TRL. El nombre sugiere un enfoque hacia el sector educativo (edtech), aunque la model card no documenta la composición del dataset ni el objetivo concreto del ajuste.

Se trata de un modelo de lenguaje de 7.000 millones de parámetros con arquitectura transformer tipo Qwen2, orientado a generación de texto y disponible en formato safetensors compatible con transformers y text-generation-inference. El repositorio ocupa 0,2 GB, lo que indica que los pesos publicados corresponden a un adaptador LoRA o a una versión reducida, no al modelo completo en precisión completa.

La relevancia de esta ficha es limitada desde el punto de vista de producción: el modelo no registra descargas ni interacciones, no incluye resultados de evaluación y la documentación es mínima. Resulta útil como ejemplo de flujo de trabajo de ajuste fino con Unsloth sobre Qwen2.5, pero no como candidato serio de despliegue sin una validación adicional por parte del equipo que lo adopte.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.000 millones (heredados del modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-7B-Instruct soporta hasta 32.768 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible (el modelo base de partida está en 4 bits bnb; no se documentan cuantizaciones del ajuste) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso con atención de múltiples cabezas, normalización RMSNorm y embeddings rotatorios. El ajuste se realizó con Unsloth, una librería que implementa kernels optimizados para reducir el consumo de memoria y duplicar la velocidad de entrenamiento en comparación con TRL estándar. Según la model card, el entrenamiento fue "2x más rápido" gracias a esta herramienta, y se partió de la versión en 4 bits del modelo base, lo que sugiere el uso de LoRA o QLoRA.

No se documenta el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO posteriores, ni hiperparámetros como el rango del adaptador o la tasa de aprendizaje. Tampoco se especifica si el resultado publicado es el adaptador LoRA fusionado con los pesos base o únicamente el adaptador. El tamaño del repositorio (0,2 GB) apunta a que se trata de un adaptador o de una versión parcial, lo que conviene verificar antes de intentar cargarlo con transformers.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a instrucciones, presumiblemente reforzado por el ajuste fino, aunque no se documenta el dominio exacto.
- Generación de código y matemáticas: capacidades del modelo base, no verificadas tras el ajuste.
- Soporte de tool calling y function calling: no confirmado en la model card; el modelo base Qwen2.5-7B-Instruct lo soporta, pero el ajuste podría haberlo alterado.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingües: la model card declara únicamente inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes educativos: el nombre del modelo sugiere un ajuste orientado a dominios de aprendizaje; puede emplearse para generar explicaciones, ejercicios o resúmenes en inglés, aunque requiere validación previa del contenido pedagógico.
- Experimentación con pipelines de ajuste fino: útil como referencia para equipos que quieran reproducir un flujo QLoRA con Unsloth sobre Qwen2.5-7B y comparar resultados frente al modelo base.
- Generación de documentación técnica en inglés: el modelo puede redactar borradores y resúmenes, aunque sin benchmarks publicados conviene medir la calidad frente al base antes de adoptarlo.
- Chatbot de soporte en inglés para dominios acotados: si el ajuste se ha orientado a un vertical concreto (educación), puede desplegarse con vLLM o TGI para conversaciones multi-turno, siempre con una evaluación previa.
- Investigación académica sobre ajuste eficiente: sirve como caso de estudio de QLoRA con Unsloth y de publicación de adaptadores en Hugging Face.
- Base para nuevos ajustes: al estar bajo Apache 2.0, puede reutilizarse como punto de partida para fine-tunings posteriores en otros dominios, fusionando o continuando el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia del modelo base de 7.000 millones de parámetros, en FP16 requiere aproximadamente 14-16 GB de VRAM; en cuantización de 4 bits, alrededor de 4-6 GB.
- GPU recomendadas: no documentadas. Para el tamaño del modelo base, una A100 40 GB, H100 o L40S ofrecen margen holgado; una RTX 4090 (24 GB) es suficiente en FP16.
- Cabe en GPU de consumo: probablemente sí en una RTX 3090 o RTX 4090 si se cuantiza a 4 u 8 bits, aunque no se confirma para este ajuste concreto.
- Opciones de despliegue: transformers, text-generation-inference (según los tags), vLLM y llama.cpp si se generan pesos GGUF (no publicados).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| atlas-edtech-7b-lora | 7.000 M | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Ajuste fino sin benchmarks publicados |
| Qwen2.5-7B-Instruct | 7.000 M | 32.768 tokens | Apache 2.0 | Hugging Face, muy extendido | Modelo base del que deriva; con evaluación pública |
| Mistral-7B-Instruct-v0.3 | 7.000 M | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa densa de 7B con tool calling |
| Llama-3.1-8B-Instruct | 8.000 M | 128.000 tokens | Llama 3.1 Community License | Hugging Face | Contexto mayor y ecosistema amplio, licencia con restricciones |

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia pública de que el ajuste mejore al modelo base en ninguna tarea.
- Documentación mínima: no se especifica el dataset, los hiperparámetros ni el objetivo del ajuste, lo que dificulta evaluar su idoneidad.
- Riesgo de degradación respecto al modelo base: los ajustes finos sin evaluación pueden reducir capacidades como tool calling o razonamiento.
- Sesgos: no documentados; al heredar de Qwen2.5, arrastra los sesgos del corpus original, no auditados en este ajuste.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir información falsa, especialmente en dominios especializados.
- Idioma: solo se declara inglés, lo que limita su uso en castellano sin una evaluación adicional.
- Licencia Apache 2.0: permite uso comercial, pero el adoptante debe verificar que los datos de ajuste no introduzcan restricciones adicionales no declaradas.
- Tamaño del repositorio (0,2 GB): sugiere que no contiene los pesos completos; es necesario comprobar si se carga como adaptador o requiere fusión previa.
- Sin descargas ni validación comunitaria: no hay señales de uso real que respalden su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dfvdvdb34/atlas-edtech-7b-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
