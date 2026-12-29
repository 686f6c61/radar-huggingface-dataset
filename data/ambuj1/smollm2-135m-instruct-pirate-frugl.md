# ambuj1/SmolLM2-135M-Instruct-pirate-frugl

## Resumen

SmolLM2-135M-Instruct-pirate-frugl es un ajuste fino (fine-tune) del modelo SmolLM2-135M-Instruct de Hugging FaceTB, publicado por el usuario ambuj1. Se trata de un modelo conversacional de 135 millones de parametros especializado en adoptar una personalidad de pirata (estilo "pirate" y roleplay de personaje) al responder preguntas generales. El objetivo es demostrar que es posible adaptar un modelo pequeno a un estilo de habla concreto con recursos muy limitados: el ajuste se realizo en 48 segundos sobre un MacBook Air con 16 GB de RAM, sin GPU dedicada.

El modelo parte de la arquitectura Llama (transformer decoder-only) de SmolLM2-135M-Instruct y aplica un LoRA de rango 16 sobre las siete capas lineales de las 30 capas del transformer, entrenado durante 100 pasos con un lote de 4 y contexto de 128 tokens sobre 207 conversaciones cortas de ejemplo. Despues, el adaptador LoRA se fusiono en los pesos base y se exporto en formato f32 con safetensors. La relevancia principal es de caracter practico y educativo: muestra un flujo reproducible para crear personajes conversacionales pequenos que caben en cualquier portatil y se ejecutan en local.

Es un modelo de nicho orientado a demostraciones, prototipos de personajes y experimentacion con fine-tuning accesible, no a tareas de razonamiento complejo o produccion exigente. Su licencia Apache 2.0 facilita su reutilizacion y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama), base SmolLM2-135M-Instruct |
| Parametros totales | 135 millones (segun nombre y model card; recuento de parametros no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el entrenamiento uso contexto de 128 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en f32; el modelo base permite cuantizacion estandar, pero no se documenta en la ficha) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (f32, LoRA fusionado; sin adaptador LoRA separado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M-Instruct: un transformer decoder-only de 30 capas con atencion y capas lineales de tipo Llama, con 135 millones de parametros y tokenizador propio de SmolLM2. Sobre esta base se aplico un LoRA de rango 16 en las siete capas lineales de cada una de las 30 capas (210 modulos adaptados en total). El entrenamiento se ejecuto con la herramienta frugl 0.5.2 durante 100 pasos, lote de 4 y secuencia de 128 tokens, usando 207 conversaciones cortas de tematica pirata incluidas en el repositorio de frugl (train.jsonl) y 40 conversaciones adicionales reservadas para validacion.

El entrenamiento solo supervisa las respuestas del asistente (no las preguntas del usuario). La perdida de entrenamiento bajo de 3.97 a 1.15 y la de validacion de 3.74 a 1.65 en 100 pasos, con un pico de memoria de 1.64 GB y 48.4 segundos de ejecucion (53.7 s incluyendo las dos comprobaciones de validacion) en un Apple M4 MacBook Air con 16 GB. Tras el entrenamiento, el adaptador LoRA se fusiono en los pesos base mediante `frugl export --merge-lora`, de modo que el repositorio contiene un modelo plano sin LoRA en precision f32. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales mas alla del ajuste supervisado.

## Capacidades

- Generacion de texto conversacional en ingles con estilo de pirata (muletillas como "Arr", vocabulario marinero y tono caracteristico).
- Respuesta a preguntas abiertas de consejo, viajes, entrevistas y relaciones sociales manteniendo el personaje.
- Roleplay y caracterizacion de personaje en conversaciones de un solo turno o de pocos turnos.
- Formato de chat conversacional compatible con el pipeline de transformers y con el formato de mensajes `role`/`content`.
- Compatible con text-generation-inference y endpoints compatibles segun las etiquetas del repositorio.
- Capacidad multilingue: limitada al ingles.
- No se documentan capacidades de tool calling, agentes, vision, audio, modo de razonamiento (etiquetas think) ni matematicas avanzadas.

## Casos de uso

- Prototipo de personaje conversacional en local: ejecutar el modelo en un portatil sin GPU para demostrar un asistente con personalidad de pirata en una terminal mediante `frugl chat`, util como ejemplo docente de fine-tuning accesible.
- Educacion y talleres de fine-tuning: usar la receta documentada (LoRA rango 16, 100 pasos, 207 ejemplos) como plantilla reproducible para ensenar a ajustar un LLM pequeno con presupuesto de memoria planificado (1.31 GiB planificados, 1.64 GB pico real).
- Pruebas de concepto de roleplay y avatares de texto: integrar el modelo en demos de chatbots de personaje donde el requisito sea bajo coste de inferencia y ejecucion en CPU o Apple Silicon.
- Evaluacion de tecnicas de merge de LoRA: comparar el comportamiento del modelo antes y despues de fusionar el adaptador, util para investigacion sobre despliegue de adaptadores pequenos.
- Generacion de respuestas estilizadas para contenido creativo: producir respuestas breves con registro pirata para guiones, juegos de texto o bots de foro, siempre con revision humana por el riesgo de invencion de datos.
- Banco de pruebas de pipelines de transformers: validar integraciones de `pipeline("text-generation")` con modelos de 0.5 GB de repositorio en entornos con recursos muy restringidos.
- Referencia para construir modelos similares de dominio: replicar el flujo con un CSV de pares pregunta/respuesta propio (`frugl new chats.csv --job answers`) para crear personajes sectoriales, como el ejemplo del lector de recibos citado en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la evolucion de la perdida durante el ajuste:

| Metrica | Inicio | Fin |
|---|---|---|
| Train loss (un lote) | 3.97 | 1.15 |
| Val loss (40 conversaciones) | 3.74 | 1.65 |

Tiempo de entrenamiento: 48.4 s (53.7 s con validacion) en Apple M4 MacBook Air de 16 GB.

## Requisitos de hardware

- Repositorio de 0.5 GB con pesos en f32 (135 millones de parametros); la huella de inferencia en f32 es del orden de 0.5-0.6 GB, mas el overhead de activaciones, que es minimo con contextos cortos.
- Cabe en cualquier CPU moderna, en Apple Silicon (M1 en adelante) y en GPU consumer muy basicas; incluso tarjetas de 2-4 GB de VRAM pueden alojarlo en f32 o en cuantizacion.
- Entrenamiento del LoRA: el autor documenta planificacion de 1.31 GiB por paso (275.20 MiB de parametros persistentes, 37.27 MiB de estado del optimizador, 1.01 GiB de memoria transitoria) y un pico real de 1.64 GB, ejecutado sin GPU en un MacBook Air M4 de 16 GB.
- Opciones de despliegue documentadas: `frugl chat` (Homebrew en Apple silicon y Linux x86_64) y el `pipeline("text-generation")` de transformers; las etiquetas del repo indican compatibilidad con text-generation-inference y endpoints compatibles. No se documenta soporte explícito con vLLM, llama.cpp, Ollama o TGI en la model card, aunque la arquitectura base Llama permitiria conversion estandar.
- Latencia y throughput: no disponibles. El unico dato temporal es el entrenamiento (48.4 s para 100 pasos en M4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ambuj1/SmolLM2-135M-Instruct-pirate-frugl | 135M | uso entrenado a 128 tokens (contexto nativo no disponible) | Apache 2.0 | Hugging Face (119 descargas, 1 like) | Fine-tune LoRA de personaje pirata fusionado en f32 |
| HuggingFaceTB/SmolLM2-135M-Instruct (base) | 135M | no disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente descargado | Modelo generalista conversacional en ingles; sin personaje |
| ambuj1/receipt-reader-0.6b-frugl | 0.6B (segun nombre) | no disponible | no disponible en esta ficha | Hugging Face | Ejemplo del mismo autor para lectura de recibos; mayor tamano |
| ambuj1/build-your-own-ai (Space) | variable | no disponible | no disponible | Hugging Face Spaces | Demo en navegador para entrenar un modelo propio; no es un modelo comparable en si |

## Limitaciones y advertencias

- Tamano muy reducido (135 millones de parametros): el propio autor advierte que el modelo "inventa hechos" (alucinaciones frecuentes) y no es fiable para tareas factuales.
- Sesgos conocidos: no se documentan evaluaciones de sesgos; el estilo de pirata incluye genero gramatical y cliches que pueden aparecer de forma estereotipada.
- Limitacion de idioma: solo ingles; no hay datos de rendimiento en castellano.
- Contexto corto en entrenamiento (128 tokens): las respuestas son breves y el modelo puede degradarse con conversaciones largas o contextos extensos, aunque la ventana nativa de la base no se documenta.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y avisos correspondientes; no hay restricciones adicionales documentadas.
- Caveat de produccion: los pesos estan en f32 y no se documentan cuantizaciones probadas; para despliegue real seria necesario validar conversion (GGUF, etc.) e inferencia con memorias de contexto mayores.
- Recuento de parametros sin verificar: las cifras de 135M provienen del nombre y la model card, no de un recuento verificado del repositorio.
- No apto para tool calling, agentes, codigo o matematicas: no se documenta ninguna de estas capacidades ni evaluaciones que las respalden.

## Enlaces

- Hugging Face: https://huggingface.co/ambuj1/SmolLM2-135M-Instruct-pirate-frugl
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio frugl: https://github.com/ambujone/frugl
- Datos de ejemplo (207 chats pirata): https://github.com/ambujone/frugl/blob/main/examples/chat/train.jsonl
- Space para entrenar tu propio modelo en el navegador: https://huggingface.co/spaces/ambuj1/build-your-own-ai
- Modelo de ejemplo del mismo autor (lector de recibos): https://huggingface.co/ambuj1/receipt-reader-0.6b-frugl
