# nazotelif/turkllm-1.1-lite

## Resumen

TürkLLM 1.1 Lite es una variante compacta de 4,46 millones de parámetros derivada de los pesos de TürkLLM 1.1, un modelo de generación de texto en turco publicado por el usuario nazotelif en Hugging Face. El modelo se distribuye bajo licencia MIT y está etiquetado con el pipeline `text-generation` y el idioma turco (`tr`) como único idioma soportado.

Se trata de un modelo de escala muy reducida, orientado a experimentación y a tareas de generación de texto en turco con requisitos de cómputo mínimos. El repositorio ocupa 0,0 GB y contiene únicamente los ficheros `model.bin`, `model.json` y `tokenizer.json`; no se incluye el código fuente ni la aplicación web asociada, que se enlazan por separado.

Su relevancia es limitada en términos de rendimiento frente a modelos multilingües de gran escala, pero resulta útil como caso de estudio de modelos lingüísticos pequeños para turco y como base para prototipos ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (transformer decoder-only, según etiqueta `gpt`) |
| Parametros totales | 4,46 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (`tr`) |
| Licencia | MIT |
| Formato de pesos | `model.bin` (formato binario propietario del autor), `model.json`, `tokenizer.json` |

## Arquitectura y entrenamiento

La model card indica que se trata de una variante compacta de 4,46 millones de parámetros derivada de los pesos de TürkLLM 1.1. La etiqueta `gpt` sugiere una arquitectura transformer de tipo decoder-only, pero no se detalla el número de capas, dimensiones de atención, mecanismo de atención ni función de activación.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se documenta el proceso de destilación o recorte aplicado para obtener la variante Lite a partir de los pesos de 1.1.

## Capacidades

- Generación de texto en turco.
- Modelo de escala muy reducida (4,46 M de parámetros), adecuado para experimentación y prototipos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al turco según la etiqueta de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación educativa con modelos de lenguaje pequeños: el tamaño de 4,46 M de parámetros permite entrenar, ajustar y ejecutar el modelo en CPU o en GPU de gama baja, lo que lo hace útil para prácticas de fine-tuning y análisis de arquitecturas transformer.
- Generación de texto en turco para prototipos: puede emplearse para completar frases o generar respuestas breves en turco en demos y pruebas de concepto, siempre con expectativas ajustadas a su escala.
- Pruebas de tokenización en turco: el fichero `tokenizer.json` permite estudiar cómo se segmenta el turco (lengua aglutinante) y evaluar el impacto de la tokenización en modelos pequeños.
- Integración en aplicaciones web ligeras: el autor enlaza una aplicación web en Vercel, por lo que el modelo puede servir como backend de demostración para interfaces de chat o autocompletado en turco.
- Benchmarking de referencia para modelos compactos: sirve como línea base para comparar variantes Lite frente a la versión completa 1.1 en tareas de generación en turco.
- Investigación sobre recorte y destilación de modelos: al derivarse de los pesos de 1.1, puede utilizarse para estudiar el efecto de la reducción de parámetros en la calidad de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (FP32) dado el tamaño de 4,46 M de parámetros; en cuantización de 8 o 4 bits ocuparía unos pocos megabytes.
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo puede ejecutarse en CPU sin problemas.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en Raspberry Pi o dispositivos embebidos.
- Opciones de despliegue: al distribuirse en formato `model.bin` propietario con `model.json`, no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión previa a safetensors o GGUF; se requiere el código del autor o una conversión manual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TürkLLM 1.1 Lite | 4,46 M | no disponible | turco | MIT | Hugging Face (`nazotelif/turkllm-1.1-lite`) |
| TürkLLM 1.0 Lite | no disponible | no disponible | turco | no disponible | Hugging Face (`nazotelif/turkllm-1.0-lite`) |
| TürkLLM 1.0 | no disponible | no disponible | turco | no disponible | Hugging Face (`nazotelif/turkllm`) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Escala muy reducida (4,46 M de parámetros): la calidad de generación será limitada en comparación con modelos de miles de millones de parámetros; es probable que produzca texto incoherente o repetitivo en contextos complejos.
- Riesgo de alucinación elevado: los modelos de este tamaño tienen poca capacidad de retener conocimiento factual.
- Sesgos conocidos: no disponibles; al entrenarse presumiblemente con datos en turco, puede reflejar sesgos presentes en esas fuentes.
- Limitaciones de idioma: solo se declara soporte para turco; el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución, siempre que se mantenga el aviso de copyright y la licencia.
- Formato de pesos no estándar: `model.bin` con `model.json` no es compatible con las herramientas habituales (transformers, llama.cpp, vLLM) sin conversión, lo que dificulta su integración en producción.
- Sin código fuente incluido: el repositorio no contiene el código de inferencia ni de entrenamiento, lo que limita la reproducibilidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/nazotelif/turkllm-1.1-lite
- Aplicación web: https://turkllm.vercel.app
- Versión 1.0: https://huggingface.co/nazotelif/turkllm
- Versión 1.0 Lite: https://huggingface.co/nazotelif/turkllm-1.0-lite
