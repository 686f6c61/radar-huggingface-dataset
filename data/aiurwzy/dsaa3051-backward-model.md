# Aiurwzy/DSAA3051-backward-model

## Resumen

DSAA3051-backward-model es un adaptador LoRA (PEFT) entrenado sobre el modelo base meta-llama/Llama-2-7b-chat-hf. Su función es la retrotraducción de instrucciones (instruction backtranslation): dado un texto de respuesta, el adaptador genera la instrucción del usuario que presumiblemente habría provocado esa respuesta. Se trata de una técnica descrita en el artículo arXiv:2308.06259, empleada habitualmente para aumentar conjuntos de datos de instrucciones a partir de corpus de texto sin etiquetar.

El adaptador lo publica el usuario Aiurwzy en el contexto de la asignatura DSAA3051 y está entrenado sobre los pares de primer turno del dataset OpenAssistant Guanaco (9.844 pares, 1 época, 615 pasos de optimización). El entrenamiento emplea QLoRA con cuantización NF4, rango 8 y adaptadores aplicados únicamente a las proyecciones q y v.

Es un artefacto de investigación de ámbito muy acotado: no es un modelo conversacional general, sino un componente auxiliar para pipelines de generación de datos sintéticos de instrucciones. El repositorio tiene un tamaño de 0,0 GB (solo pesos del adaptador) y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) con adaptador LoRA sobre proyecciones q y v |
| Parametros totales | 7B en el modelo base; el adaptador LoRA no declara recuento propio (rango 8 sobre q/v) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama 2 admite 4.096 tokens) |
| Tipos de cuantizacion | Entrenado con NF4 QLoRA; el adaptador se distribuye en safetensors y se puede combinar con el base en fp16/bf16 o cuantizado |
| Idiomas soportados | no disponible (el dataset Guanaco es mayoritariamente multilingüe, pero el autor no lo declara) |
| Licencia | llama2 (LLAMA 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el base meta-llama/Llama-2-7b-chat-hf |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-2-7b-chat-hf (revisión f5db02db724555f92da89c216ac04704f23d4590), un transformer decoder-only de 7.000 millones de parámetros con atención causal estándar. La adaptación es un LoRA de rango 8 restringido a las proyecciones de query y value de la atención, entrenado con QLoRA en precisión NF4. Esto implica que solo se ajusta una fracción muy pequeña de los pesos y que el resto del modelo permanece congelado.

Los datos de entrenamiento son los pares de primer turno del dataset timdettmers/openassistant-guanaco, con 9.844 ejemplos procesados durante 1 época y 615 pasos de optimización (semilla 3051). El prompt de sistema es fijo: «Write the user's instruction that would elicit the following answer. Return only the instruction.» seguido del texto de respuesta. No se documenta uso de RLHF, DPO ni decodificación especulativa; la innovación metodológica es la propia retrotraducción de instrucciones, que permite generar pares instrucción-respuesta a partir de texto plano.

## Capacidades

- Generación de instrucciones a partir de una respuesta dada (tarea única del adaptador).
- Formato de salida restringido: se espera únicamente la instrucción, sin texto adicional.
- Aprovecha la plantilla de chat de Llama 2 Chat para estructurar el turno.
- No se declaran capacidades de tool calling, function calling ni razonamiento multi-paso más allá de lo que herede del base.
- Capacidades multilingües: no declaradas por el autor; dependen del base y del dataset, mayoritariamente en inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Generación de datos sintéticos de instrucciones: a partir de un corpus de respuestas o documentos, el adaptador produce instrucciones plausibles que permiten construir pares para fine-tuning supervisado.
- Aumento de datasets de instrucciones: aplicar el adaptador sobre respuestas existentes de un dataset para duplicar o diversificar las instrucciones asociadas.
- Destilación de conocimiento desde corpus no etiquetados: convertir texto libre en ejemplos instrucción-respuesta reutilizables en pipelines de SFT.
- Investigación en instruction backtranslation: reproducir y comparar el procedimiento de arXiv:2308.06259 con un adaptador pequeño y de bajo coste.
- Docencia y experimentación con PEFT: el adaptador sirve como ejemplo práctico de QLoRA de rango 8 sobre Llama 2 para asignaturas de aprendizaje automático.
- Preprocesado para evaluaciones: generar instrucciones candidatas que luego se filtran y se usan para medir la calidad de un modelo evaluado en tareas de instrucción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa muy poco (repositorio de 0,0 GB); el coste real lo determina el modelo base de 7B.
- Inferencia en fp16: aproximadamente 14 GB de VRAM para los pesos, más overhead de activaciones y KV cache.
- Inferencia cuantizada a 4 bits (NF4/GPTQ/AWQ): alrededor de 4-6 GB de VRAM, viable en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090.
- GPU recomendadas para producción: A100 40/80 GB, H100 o L40S si se sirve en fp16 con lotes grandes; RTX 4090 para desarrollo.
- Opciones de despliegue: Transformers + PEFT (carga del adaptador), vLLM o TGI fusionando el adaptador en el base, y llama.cpp/Ollama tras convertir los pesos fusionados a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSAA3051-backward-model | 7B (base) + LoRA r=8 | no disponible (base 4.096) | Retrotraducción de instrucciones | llama2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4.096 | Chat general | llama2 | Hugging Face, ampliamente usado |
| Adaptadores Humpback de instruction backtranslation | 7B/13B/33B/65B | 4.096 | Retrotraducción de instrucciones | llama2 | Hugging Face (Meta AI) |
| Modelos de generación de instrucciones tipo Self-Instruct | variable | variable | Generación de instrucciones | variable | Repositorios de investigación |

## Limitaciones y advertencias

- Artefacto de investigación con 0 descargas y 0 valoraciones: no hay evidencia pública de calidad ni de robustez.
- Entrenado solo con pares de primer turno de Guanaco; puede degradarse con respuestas largas, técnicas o de dominio especializado.
- Riesgo de alucinación: puede generar instrucciones que no se corresponden semánticamente con la respuesta de entrada.
- No se declaran idiomas soportados; el comportamiento fuera del inglés no está garantizado.
- La licencia llama2 impone restricciones de uso comercial y obligaciones de atribución sobre el modelo base; el adaptador hereda esas condiciones.
- Requiere cargar el modelo base de Meta, cuyo acceso puede estar sujeto a aceptación de términos en Hugging Face.
- No debe usarse como modelo conversacional directo: su prompt de sistema está fijado a la tarea de retrotraducción.
- El adaptador solo modifica las proyecciones q y v con rango 8; su capacidad de ajuste es limitada por diseño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aiurwzy/DSAA3051-backward-model
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Dataset de entrenamiento: https://huggingface.co/datasets/timdettmers/openassistant-guanaco
- Artículo de instruction backtranslation: https://arxiv.org/abs/2308.06259
- Librería PEFT: https://github.com/huggingface/peft
- Licencia Llama 2: https://ai.meta.com/llama/license/
