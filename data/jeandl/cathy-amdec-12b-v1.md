# Jeandl/Cathy-AMDEC-12B-v1

## Resumen

Cathy-AMDEC-12B-v1 es un ajuste fino (fine-tune) del modelo Mistral-Nemo-Instruct-2407, desarrollado por el usuario Jeandl y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de tipo transformer denso con 12.247.782.400 parametros (aproximadamente 12,2 mil millones), derivado directamente del modelo base de Mistral AI, lo que le confiere una arquitectura Mistral moderna con soporte nativo de contexto largo.

El modelo esta orientado a conversacion y generacion de texto en frances, segun declara su model card en el campo `language: fr`. No se documenta en la informacion disponible el proceso de entrenamiento, el dataset utilizado ni las tecnicas de alineacion aplicadas durante el ajuste fino, mas alla de heredar la base instruct de Mistral-Nemo.

Su relevancia actual es limitada pero concreta: ofrece una alternativa ajustada al frances sobre una base solida y de licencia permisiva, con pesos en formato safetensors y compatibilidad con transformers y text-generation-inference. El numero de descargas (9) y de likes (0) indica que es un modelo reciente y de nicho, sin adopcion significativa en la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Nemo) |
| Parametros totales | 12.247.782.400 (~12,2 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Mistral-Nemo) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | frances (declarado); herencia multilingue del base no confirmada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Mistral-Nemo-Instruct-2407, un transformer denso de Mistral AI con aproximadamente 12 mil millones de parametros. La arquitectura subyacente corresponde a la familia Mistral-Nemo, que incorpora mejoras sobre generaciones anteriores de Mistral en cuanto a eficiencia de atencion y soporte de contexto extendido, aunque la model card de este ajuste no detalla modificaciones estructurales propias.

No se dispone de informacion sobre el numero de tokens de entrenamiento del ajuste fino, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT supervisado. Tampoco se documentan innovaciones tecnicas adicionales introducidas por el autor. Toda la informacion tecnica disponible se limita a la herencia del modelo base y a los metadatos de Hugging Face.

## Capacidades

- Generacion de texto conversacional en frances, segun el idioma declarado en la model card.
- Generacion de texto general y respuesta a instrucciones, heredada de la base Mistral-Nemo-Instruct.
- Razonamiento y codigo: capacidades presumibles por herencia del base, no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: solo se declara frances; el resto de idiomas del base no se confirman.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Asistentes conversacionales en frances: el modelo puede gestionar dialogos multi-turno en frances gracias a su ajuste especifico sobre la base instruct, adecuado para chatbots de atencion al cliente en mercados francoparlantes.
- Generacion de contenido editorial en frances: redaccion de articulos, resumenes y textos de marketing con un modelo afinado para ese idioma y licencia permisiva.
- Prototipado rapido de aplicaciones NLP: al ser un modelo de 12 B con licencia Apache 2.0 y pesos safetensors, es sencillo de integrar con transformers y text-generation-inference en entornos de desarrollo.
- Investigacion academica sobre fine-tuning: sirve como punto de partida o referencia para estudiar ajustes sobre Mistral-Nemo en idiomas distintos del ingles.
- Traduccion y adaptacion de contenido hacia el frances: uso como generador en pipelines de localizacion, siempre con revision humana por el riesgo de alucinacion.
- Despliegue en infraestructura propia: al ser un modelo denso de 12 B, puede servirse en GPUs de gama alta con cuantizacion, aunque no se documentan recetas oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo denso de 12,2 B en FP16 se requiere aproximadamente 24-25 GB de VRAM, y en cuantizacion de 8 bits en torno a 13-14 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: A100 40 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 justo o cuantizaciones; GPUs con 16 GB o menos requeririan cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 con FP16 ajustado o cuantizaciones, y en GPUs de 16-24 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), y potencialmente llama.cpp/Ollama si se generan GGUF (no publicados en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cathy-AMDEC-12B-v1 | ~12,2 B | no disponible | Frances | Apache 2.0 | Hugging Face |
| Mistral-Nemo-Instruct-2407 (base) | ~12 B | no disponible en esta ficha | Multilingue | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct | ~7 B | no disponible en esta ficha | Multilingue | Apache 2.0 | Hugging Face |

La comparativa se limita a la base de la que deriva y a un modelo de tamano inferior de la misma familia; no se dispone de datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al heredar de Mistral-Nemo, puede reproducir sesgos del corpus original.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; no se ha evaluado en esta ficha.
- Limitaciones de contexto o idioma: solo se declara soporte de frances; el rendimiento en otros idiomas no esta confirmado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Mistral-Nemo.
- Caveats para produccion: modelo con muy poca adopcion (9 descargas, 0 likes), sin benchmarks publicados ni documentacion de entrenamiento; no recomendable para produccion sin evaluacion propia previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeandl/Cathy-AMDEC-12B-v1
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
