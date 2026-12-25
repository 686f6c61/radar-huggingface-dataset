# Indexnusrefather/Nyx-RP-9B-V2-Preview

## Resumen

Nyx-RP-9B-V2-Preview es un ajuste fino (finetune) del modelo Qwen 3.5 9B orientado a roleplay (RP) de formato largo, consistencia de personaje y razonamiento previo a la prosa. Lo desarrolla el usuario Indexnusrefather y se publica como un adaptador LoRA (PEFT) listo para fusionar y convertir a GGUF, entrenado sobre el dataset propio DSV-4.1-1017-RP-COT con datos del profesor Deepseek V4.1 1017 que incluyen tokens de razonamiento. Segun la model card, el entrenamiento proceso mas de 100 millones de tokens en una sola epoca, con datos de unos 170 millones de tokens y el optimizador Muon, realizado en un equipo domestico con una unica RTX 5070 Ti.

El modelo hereda la arquitectura transformer de Qwen 3.5 9B (unos 9.000 millones de parametros, segun el nombre y el modelo base) y anade una cadena de pensamiento concisa y en personaje, con etiquetas think, que el autor describe como cercana al estilo de Deepseek. Es relevante ahora por dos motivos: propone un enfoque de entrenamiento centrado en ampliar la longitud de cada fila del dataset en lugar de multiplicar filas o usar profesores mas caros, y ofrece una version preliminar con escalado de LoRA ajustable para que los usuarios calibren la intensidad del ajuste sobre cuantizaciones del modelo base.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face; muchos detalles tecnicos (contexto, cuantizaciones, benchmarks) no estan disponibles y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen 3.5 9B); publicada como adaptador LoRA PEFT |
| Parametros totales | No disponible (el repo indica un recuento sin verificar; el nombre del modelo sugiere ~9B sobre el base Qwen 3.5 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card menciona conversaciones de contexto largo, sin cifra) |
| Tipos de cuantizacion | No disponible de forma explicita; se menciona la cuantizacion UD-Q3-K-XL como "best value" y builds GGUF de Unsloth del base |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (LoRA PEFT), GGUF (conversion), transformers |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen 3.5 9B, un transformer denso de aproximadamente 9.000 millones de parametros. El ajuste se realizo con el optimizador Muon y se documento con mas de 100 millones de tokens procesados en una epoca, sobre un dataset de unos 170 millones de tokens (Indexnusrefather/DSV-4.1-1017-RP-COT). El autor indica que los datos provienen del modelo profesor Deepseek V4.1 1017 e incluyen tokens de razonamiento. La filosofia del dataset, segun la model card, fue ampliar la longitud de cada fila en lugar de aumentar el numero de filas o recurrir a profesores mas costosos.

La innovacion tecnica destacada es la cadena de pensamiento "concisa y en personaje": el modelo razona antes de escribir la prosa, tratando el roleplay como un problema de razonamiento estructurado. El entrenamiento se llevo a cabo en una unica GPU RTX 5070 Ti. Se distribuyen ficheros LoRA con distintos factores de escala (1.0, 0.9-0.85, 0.8-0.7 y 0.6 o menos) para modular la intensidad del ajuste sobre cuantizaciones del modelo base. No se informa de RLHF, DPO ni de la composicion detallada del dataset.

## Capacidades

- Generacion de texto creativo y narrativo de formato largo, con foco en roleplay.
- Razonamiento previo a la respuesta mediante etiquetas think, con cadena de pensamiento concisa y en personaje.
- Consistencia de persona y voz de personaje en conversaciones multi-turno.
- Conversacion (pipeline conversational) y generacion de texto estandar.
- Escalado ajustable del efecto LoRA mediante el factor de escala.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue via transformers.
- No se documentan capacidades de codigo, matematicas, vision, audio ni tool calling.

## Casos de uso

- Roleplay interactivo de formato largo: el modelo esta entrenado para mantener voz de personaje y coherencia a lo largo de conversaciones extensas, con razonamiento previo que reduce incoherencias narrativas.
- Escritura creativa asistida: generacion de relatos y dialogos con control de estilo, usando el escalado de LoRA para ajustar el grado de "intensidad" del personaje.
- Simulacion de personajes para juegos de texto o novelas visuales: integrable via transformers o GGUF en un backend de inferencia local.
- Prototipado de asistentes conversacionales con personalidad: el adaptador puede fusionarse sobre Qwen 3.5 9B y desplegarse en infraestructura propia con licencia Apache 2.0.
- Investigacion sobre fine-tuning con LoRA y optimizador Muon: el repo documenta el dataset, la escala y el hardware, lo que permite reproducir o comparar el enfoque de filas largas.
- Experimentacion con cuantizaciones GGUF en hardware de consumo: el autor recomienda UD-Q3-K-XL como mejor relacion calidad/tamano, adecuado para equipos con VRAM limitada.
- Evaluacion de tecnicas de chain-of-thought en personaje: util para estudiar como afectan los tokens de razonamiento a la calidad de la prosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo denso de ~9B, una cuantizacion Q3-Q4 requiere del orden de 5-7 GB de VRAM, y FP16 en torno a 18-20 GB; son estimaciones genericas, no datos del autor.
- GPU recomendadas: no disponible. El autor entreno en una RTX 5070 Ti; para inferencia, GPUs de consumo con 8-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) serian suficientes con cuantizacion GGUF.
- Cabe en GPU de consumo: si, con cuantizaciones GGUF (el autor cita UD-Q3-K-XL como mejor opcion).
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama/LM Studio via GGUF, y endpoints compatibles; no se mencionan vLLM ni TGI de forma explicita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyx-RP-9B-V2-Preview | ~9B (base Qwen 3.5 9B) | No disponible | Roleplay + CoT en personaje | Apache 2.0 | Hugging Face (LoRA + GGUF) |
| Qwen 3.5 9B (base) | ~9B | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Otros finetunes RP de ~9B | No disponible | No disponible | Roleplay | Variable | No disponible |

La comparativa con alternativas concretas de roleplay de tamano similar no esta disponible en la informacion proporcionada. El unico comparable directo documentado es el modelo base Qwen 3.5 9B, sobre el que se aplica el adaptador.

## Limitaciones y advertencias

- Es una version "Preview": el autor la describe como un avance reciente que requiere feedback y experimentacion; no es un modelo estable para produccion sin evaluacion previa.
- Sesgos conocidos: no documentados, pero al tratarse de un finetune de roleplay sobre datos generados por un profesor, puede heredar sesgos de estilo y contenido del dataset.
- Riesgo de alucinacion: no evaluado; los modelos de roleplay con cadena de pensamiento pueden generar contenido plausible pero incorrecto en contextos factuales.
- Limitacion de idioma: solo ingles; no hay soporte documentado para castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen 3.5 9B y del dataset.
- El efecto del LoRA puede ser demasiado intenso con escala 1.0; el autor recomienda reducirla (0.85-0.7) para "aterrizar" el modelo.
- No hay datos publicados de contexto maximo, benchmarks ni cuantizaciones oficiales; el tamano del repo (49.9 GB) incluye multiples artefactos y no debe usarse para inferir el tamano de los pesos.
- Existe una version posterior anunciada (Indexnusrefather/Nyx-RP-V2.5-9B), por lo que esta preview puede quedar obsoleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Indexnusrefather/Nyx-RP-9B-V2-Preview
- Dataset de entrenamiento: https://huggingface.co/datasets/Indexnusrefather/DSV-4.1-1017-RP-COT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Builds GGUF del base (Unsloth): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Version posterior: https://huggingface.co/Indexnusrefather/Nyx-RP-V2.5-9B
