# Manihatethisusername/galan-ilmu-gemma4-e4b-general-lora

## Resumen

Galan Ilmu es un adaptador LoRA de investigacion en fase temprana, desarrollado por el usuario Manihatethisusername, que se aplica sobre el modelo base `unsloth/gemma-4-E4B-it`. El objetivo declarado es mejorar el rendimiento en dhivehi (idioma de Maldivas, escrito en alfabeto thaana) dentro de un proyecto llamado Galan Ilmu, orientado a investigacion, educacion, chat y escritura. El adaptador se entreno en 4-bit QLoRA con Unsloth sobre una GPU T4 de Google Colab.

El modelo no es un modelo fundacional, sino un adaptador PEFT (formato safetensors, ~0,3 GB) que hereda la arquitectura, el contexto y las capacidades del modelo base Gemma 4 E4B. Su relevancia actual es limitada: se trata de un experimento abierto con 0 descargas y 0 likes en Hugging Face, y la propia model card reconoce que los resultados en dhivehi aun presentan derivas tematicas, tokens mezclados de escrituras y cifras no verificadas. Es util como caso de estudio de fine-tuning de bajo coste para idiomas de bajos recursos, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base transformer Gemma 4 E4B; el adaptador no define arquitectura propia |
| Parametros totales | No disponible (el adaptador pesa ~0,3 GB; los parametros del modelo base no se detallan en la informacion proporcionada) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | Entrenado en 4-bit QLoRA; cuantizaciones de inferencia del adaptador no disponibles |
| Idiomas soportados | Ingles y dhivehi (thaana) segun la model card; campo `language` no disponible en los metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA entrenado con QLoRA de 4 bits mediante Unsloth sobre el modelo base `unsloth/gemma-4-E4B-it`, en una GPU T4 de Google Colab. La model card documenta tres iteraciones: la v1 se entreno durante 150 pasos sobre datos de instruccion en dhivehi muestreados y datos bilingues; la v2 (`v2-seed4204`) anadio 250 pasos con semilla 4204 sobre la v1, con checkpoints frecuentes en Google Drive; y la v3 prevista es un adaptador nuevo (`r=16, lora_alpha=16, seed=7305`) centrado en fluidez en dhivehi y fundamentacion factual, con ejemplos explicitos de incertidumbre y rechazo en dhivehi y datos thaana filtrados.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describen innovaciones tecnicas del adaptador mas alla del uso de QLoRA y Unsloth. El modelo base Gemma 4 E4B no viene descrito en la model card proporcionada.

## Capacidades

- Generacion de texto conversacional e instruccional, heredada del modelo base.
- Redaccion y asistencia de escritura en ingles, con resultados descritos como "generalmente claros y coherentes".
- Fine-tuning orientado a investigacion, educacion, chat y escritura en el contexto del proyecto Galan Ilmu.
- Soporte de dhivehi (thaana) en desarrollo, con deriva tematica, tokens mezclados de escrituras y cifras no verificadas reconocidas por el autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponible.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Investigacion linguistica sobre idiomas de bajos recursos: el adaptador sirve como base experimental para estudiar como el fine-tuning LoRA de bajo coste (T4, Colab) afecta a la calidad en dhivehi, comparando las versiones v1, v2 y v3.
- Prototipado de asistentes conversacionales en dhivehi: puede desplegarse como demo interna para recoger feedback de hablantes nativos sobre gramatica y frases thaana, tal y como solicita el autor en la model card.
- Generacion de pares de preguntas y respuestas para ampliar datasets: las salidas del modelo, tras revision humana, pueden servir como material candidato para filtrar y construir un corpus de entrenamiento en dhivehi.
- Educacion y tutoria en ingles: el modelo base y el adaptador pueden usarse para explicaciones y ejercicios en ingles en un contexto educativo, con supervision humana.
- Redaccion asistida bilingue: apoyo a la escritura de borradores en ingles con traduccion o adaptacion al dhivehi, siempre con revision posterior por las limitaciones declaradas.
- Evaluacion comparativa de adaptadores: util como referencia en experimentos que midan el efecto de distintos seeds, pasos y datos de entrenamiento sobre la calidad multilingue.
- Reproduccion de pipelines QLoRA: el repositorio documenta hiperparametros y versiones, por lo que sirve como ejemplo reproducible de fine-tuning con Unsloth.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa ~0,3 GB y requiere cargar el modelo base Gemma 4 E4B, cuyo peso en memoria no se detalla en la informacion proporcionada.
- GPU recomendadas: el entrenamiento se realizo en una T4 de Google Colab; para inferencia se recomienda una GPU con memoria suficiente para el modelo base, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT y puede cargarse con la libreria `peft` sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Galan Ilmu Gemma 4 E4B General LoRA | No disponible (adaptador de ~0,3 GB sobre Gemma 4 E4B) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Modelo base `unsloth/gemma-4-E4B-it` | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face |
| Otros adaptadores LoRA para dhivehi | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El dhivehi (thaana) esta en desarrollo: las salidas pueden derivar a frases fuera de tema, generar tokens mezclados de escrituras o producir cifras no verificadas.
- Riesgo de alucinacion en cifras y datos factuales, reconocido explicitamente por el autor.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- No se especifica la longitud de contexto ni el comportamiento del adaptador en conversaciones largas.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero deben revisarse las condiciones del modelo base Gemma 4 E4B, no detalladas en la informacion proporcionada.
- El proyecto se encuentra en fase de investigacion temprana (v1/v2, v3 en preparacion); no es recomendable para produccion sin evaluacion adicional.
- El repositorio no tiene descargas ni likes, por lo que no hay evidencia externa de calidad o estabilidad.
- No se documentan capacidades de tool calling, agentes ni multimodalidad, por lo que no deben asumirse.

## Enlaces

- Hugging Face: https://huggingface.co/Manihatethisusername/galan-ilmu-gemma4-e4b-general-lora
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Proyecto Galan Ilmu: https://galan-ilmu.vercel.app
