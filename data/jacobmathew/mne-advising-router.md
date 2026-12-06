# jacobmathew/mne-advising-router

## Resumen

`jacobmathew/mne-advising-router` es un adaptador LoRA publicado en Hugging Face que se aplica sobre el modelo base TinyLlama/TinyLlama-1.1B-Chat-v1.0. Se trata, por tanto, de un fine-tuning ligero mediante PEFT (Parameter-Efficient Fine-Tuning) y no de un modelo completo: los pesos del repositorio son los del adaptador, que debe cargarse junto con el checkpoint base de TinyLlama para poder realizar inferencia.

El nombre del repositorio sugiere un propósito de enrutamiento o clasificación en un contexto de asesoramiento académico ("advising router"), aunque la model card no documenta explícitamente la tarea, el conjunto de datos ni el procedimiento de entrenamiento. El autor no ha completado ninguno de los campos descriptivos de la plantilla estándar de Hugging Face, por lo que la mayor parte de la información técnica figura como no disponible.

El modelo es relevante únicamente como ejemplo de adaptador LoRA sobre un modelo pequeño (1.100 millones de parámetros) y para experimentación local con recursos limitados. No cuenta con descargas ni valoraciones en el momento de la consulta, y su licencia no está declarada, lo que limita su uso en producción sin aclaración previa por parte del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (TinyLlama-1.1B-Chat-v1.0) |
| Parametros totales | 1.100 millones (modelo base); el adaptador LoRA añade un número reducido de parámetros no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (heredada del modelo base TinyLlama-1.1B-Chat-v1.0; no verificada en la model card) |
| Tipos de cuantizacion | no disponible en el adaptador; el modelo base admite cuantizaciones GGUF, GPTQ y AWQ de la comunidad |
| Idiomas soportados | no disponible (el modelo base soporta principalmente inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.22.0, transformers |
| Tamano del repositorio | 0,0 GB (adaptador de pequeño tamaño) |
| Modelo base | TinyLlama/TinyLlama-1.1B-Chat-v1.0 |

## Arquitectura y entrenamiento

El adaptador se construye sobre TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only de tipo Llama con 1.100 millones de parámetros, atención multi-cabeza con RoPE y normalización RMSNorm, preentrenado sobre aproximadamente 3 billones de tokens y posteriormente ajustado con instrucciones y preferencias. Sobre esa base, el autor aplica un fine-tuning LoRA mediante la librería PEFT, que congela los pesos originales e introduce matrices de bajo rango en determinadas capas lineales.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados, los hiperparámetros del LoRA (rango, alpha, dropout), el régimen de precisión ni si se emplearon técnicas de alineación adicionales como RLHF o DPO. La model card es una plantilla sin rellenar y no incluye ninguna innovación técnica destacable más allá del uso estándar de LoRA. El nombre del repositorio apunta a una tarea de enrutamiento en un dominio de asesoramiento, pero no se documenta la formulación concreta del problema.

## Capacidades

- Generación de texto conversacional heredada del modelo base TinyLlama-1.1B-Chat-v1.0, con calidad limitada por el tamaño del modelo.
- Posible especialización en tareas de enrutamiento o clasificación en un dominio de asesoramiento, inferida únicamente del nombre del repositorio y no verificada.
- Soporte de instrucciones y formato de chat del modelo base (etiquetas de rol de TinyLlama).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües no declaradas; el modelo base está orientado principalmente al inglés.
- No se documenta modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Experimentación con adaptadores LoRA: sirve como ejemplo práctico de carga de un adaptador PEFT sobre TinyLlama para desarrolladores que quieran reproducir el flujo de trabajo con `PeftModel.from_pretrained`.
- Prototipado de enrutadores de bajo coste: si el adaptador fue entrenado para clasificar consultas en un contexto de asesoramiento, podría emplearse como componente de enrutamiento en un sistema mayor, aunque la falta de documentación obliga a validarlo empíricamente.
- Evaluación de fine-tuning ligero en hardware modesto: al ser un adaptador sobre un modelo de 1,1 B de parámetros, permite iterar en una GPU de consumo sin grandes inversiones.
- Docencia y formación: útil como caso de estudio de cómo se publica un adaptador PEFT y qué información mínima debería acompañarlo.
- Pruebas de integración con la librería transformers y PEFT: permite verificar pipelines de carga de adaptadores en entornos controlados.
- Investigación sobre model cards incompletas: sirve como ejemplo de las carencias documentales habituales en repositorios de adaptadores y de su impacto en la reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación, y el autor no proporciona comparaciones con el modelo base ni con otros adaptadores.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión fp16, el modelo base de 1,1 B de parámetros requiere aproximadamente 2,2 GB solo para los pesos, más overhead de activaciones y caché KV; en cuantización de 4 bits puede situarse en torno a 0,7-1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar el modelo base en fp16; una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: sí, en modelos como GTX 1660, RTX 3050, RTX 4060 o superiores, especialmente con cuantización.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF; vLLM y TGI son compatibles con el modelo base, aunque la carga de adaptadores LoRA en estos servidores requiere configuración adicional.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend, pero para un modelo de 1,1 B se esperan decenas de tokens por segundo en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jacobmathew/mne-advising-router | 1,1 B (base) + LoRA | 2.048 (base) | no disponible | Hugging Face, 0 descargas |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 | 1,1 B | 2.048 | Apache 2.0 | Hugging Face, ampliamente utilizado |
| Adaptadores LoRA comunitarios sobre TinyLlama | 1,1 B (base) + LoRA | 2.048 (base) | variable | Hugging Face, numerosos ejemplos |

La comparación se limita al modelo base y a adaptadores genéricos, ya que no se dispone de información sobre adaptadores equivalentes en el mismo dominio de asesoramiento. El rendimiento del adaptador frente al modelo base no puede evaluarse sin benchmarks publicados.

## Limitaciones y advertencias

- La model card está completamente sin rellenar: no se documentan propósito, datos de entrenamiento, evaluación ni limitaciones, lo que impide valorar su idoneidad para cualquier uso.
- La licencia no está declarada, por lo que no se puede garantizar el uso comercial ni la redistribución.
- El adaptador hereda los sesgos y riesgos del modelo base TinyLlama-1.1B-Chat-v1.0, incluyendo sesgos de género, culturales y lingüísticos presentes en sus datos de preentrenamiento.
- Riesgo elevado de alucinación, acentuado por el reducido tamaño del modelo base (1,1 B de parámetros).
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Soporte multilingüe no declarado; el modelo base está orientado principalmente al inglés.
- El repositorio no tiene descargas ni valoraciones, lo que sugiere que no ha sido validado por la comunidad.
- No se recomienda su uso en producción sin una evaluación independiente y sin aclarar la licencia con el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jacobmathew/mne-advising-router
- Modelo base TinyLlama-1.1B-Chat-v1.0: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Librería PEFT: https://github.com/huggingface/peft
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact#compute
