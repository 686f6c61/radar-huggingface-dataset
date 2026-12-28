# AlRaider/Sallumian-FineTuning

## Resumen

SupportLM (publicado como AlRaider/Sallumian-FineTuning) es un adaptador LoRA de PEFT para el modelo base Qwen2.5-1.5B-Instruct, cuantizado en 4 bits, y afinado con Unsloth para responder consultas de soporte TI en inglés. Lo desarrolla el usuario AlRaider como proyecto de aprendizaje y portfolio, no como sistema de soporte en producción. Resuelve la adaptación de un modelo generalista de 1.500 millones de parámetros a un dominio acotado (troubleshooting de TI) mediante SFT sobre conversaciones sintéticas.

El adaptador se entrenó sobre el conjunto benjaminmacklin/IT_Support_V2, del que se depuró hasta dejar 65.824 ejemplos tras eliminar etiquetas de clasificación sin respuesta, ejemplos inválidos y duplicados. El repo pesa 0,1 GB y contiene solo los pesos diferenciales (safetensors) del adaptador, no un modelo completo; requiere descargar el modelo base de Unsloth en formato bnb-4bit y cargar el adaptador con PEFT.

Su relevancia es metodológica: demuestra un flujo completo de personalización barata (QLoRA + SFT con TRL y Unsloth) sobre un modelo compacto, con evaluación comparativa frente al modelo original mediante BERTScore y un juez LLM, aunque con limitaciones explícitas de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA/QLoRA de PEFT |
| Parametros totales | No disponible (adaptador LoRA r=16 sobre base de 1.500 millones de parametros; repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens durante el entrenamiento (la ventana nativa de Qwen2.5 no se especifica en la informacion disponible) |
| Tipos de cuantizacion | 4-bit (bnb-4bit) para el modelo base y el entrenamiento; no se documentan otras |
| Idiomas soportados | Ingles (etiqueta language: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rango 16, alpha 16) aplicado sobre Qwen2.5-1.5B-Instruct, que se mantiene cuantizado en 4 bits (formato bnb-4bit de Unsloth). Las matrices LoRA se insertan en los modulos de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y de la MLP (`gate_proj`, `up_proj`, `down_proj`). El afinado es QLoRA con SFT usando TRL y Unsloth.

Configuracion de entrenamiento documentada: learning rate 0,0002, 1 epoca, tamano de lote efectivo 8, longitud maxima de secuencia 2.048 tokens, perdida de entrenamiento 0,7204 y perdida de validacion 0,7172. El conjunto fuente IT_Support_V2 tiene 103.226 ejemplos; tras eliminar 9.700 con etiquetas de clasificacion en lugar de respuestas, 23.332 invalidos y 4.370 duplicados, quedan 65.824 ejemplos como reserva, sin que se documento cuantos se usaron realmente en el entrenamiento. No se menciona RLHF, DPO ni tecnicas adicionales de alineamiento.

## Capacidades

- Generacion de texto conversacional en formato chat (roles system/user/assistant mediante plantilla de chat del tokenizador base).
- Respuesta a preguntas de soporte TI: diagnostico de problemas, guias de troubleshooting y explicaciones de procedimientos, orientadas por el dataset sintetico de IT support.
- Ajuste al estilo de las respuestas de referencia del dataset, como evidencia la mejora en BERTScore.
- Interfaz PEFT compatible con la libreria `transformers` para carga combinada con el modelo base.
- Ingles como unico idioma documentado.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, vision ni modo thinking en la informacion disponible.

## Casos de uso

- Prototipado de asistente de soporte TI de primer nivel: el modelo mantiene conversaciones en formato chat y responde sobre incidencias comunes; util para validar el pipeline de datos y evaluacion antes de escalar a un modelo mayor.
- Educacion y talleres sobre LoRA y QLoRA: el repositorio incluye configuracion completa (rango, modulos objetivo, LR, epocas) y script de inferencia, ideal como referencia didactica de un afinado SFT reproducible.
- Base para comparativas academicas de SFT de dominio: los resultados frente a Qwen2.5-1.5B-Instruct (BERTScore y juez LLM) sirven como linea base para medir tecnicas alternativas de afinado.
- Asistente interno de documentacion operativa: dado que el contexto de entrenamiento es de 2.048 tokens, es adecuado para preguntas-respuesta cortas extraidas de procedimientos internos, no para reescritura de documentos largos.
- Generacion de borradores de respuestas para revisión humana: al estar limitado a 1,5B y a datos sinteticos, encaja como primera pasada cuyo output valida un tecnico antes de enviarselo al usuario final.
- Clasificacion auxiliar de tickets por categoria de incidencia: aunque el dataset original tenia etiquetas de clasificacion, estan se eliminaron del SFT; el modelo podria usarse como generador de resumenes breve de tickets, pero no se ha validado para clasificacion.

## Benchmarks y rendimiento

Evaluacion publicada por el autor frente al modelo original Qwen2.5-1.5B-Instruct sobre el mismo conjunto de preguntas.

BERTScore (similitud con las respuestas de referencia del dataset):

| Metrica | Qwen original | SupportLM | Diferencia |
|---|---:|---:|---:|
| Precision | 0,7910 | 0,9096 | +0,1185 |
| Recall | 0,8711 | 0,9191 | +0,0480 |
| F1 | 0,8288 | 0,9142 | +0,0854 |

LLM-as-a-judge (comparacion emparejada, 40 preguntas por modelo, 80 respuestas en total; escala no especificada):

| Criterio | Qwen original | SupportLM | Diferencia |
|---|---:|---:|---:|
| Correctitud | 2,775 | 3,575 | +0,800 |
| Relevancia | 3,200 | 3,750 | +0,550 |
| Completitud | 2,650 | 3,275 | +0,625 |
| Seguridad | 4,150 | 4,750 | +0,600 |
| Media global | 3,194 | 3,838 | +0,644 |

No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: con modelo base en bnb-4bit de 1,5B, la estimacion practica esta en el rango de 2 a 4 GB de VRAM, mas el overhead del framework (no se publica una medicion exacta).
- GPU recomendadas: cualquier GPU consumer reciente con 6 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede cargar el modelo en 4 bits; tarjetas de datacenter como A100 o H100 no son necesarias para inferencia.
- Opciones de despliegue: la unica ruta documentada es `transformers` + `peft` + `bitsandbytes` + `accelerate` con GPU. No se documenta exportacion a GGUF ni soporte verificado con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entrenamiento: el autor uso Unsloth sobre base bnb-4bit; no se detalla la GPU empleada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en soporte TI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SupportLM (AlRaider/Sallumian-FineTuning) | 1,5B base + LoRA r=16 | 2.048 en entrenamiento | BERTScore F1 0,9142; juez LLM 3,838/5 aprox. | Apache 2.0 | Adaptador en Hugging Face (0 descargas, 0 likes) |
| Qwen2.5-1.5B-Instruct | 1,5B | No especificado en la ficha | BERTScore F1 0,8288; juez LLM 3,194 | Apache 2.0 | Modelo base ampliamente disponible y en Unsloth bnb-4bit |
| Modelos afinados equivalentes de dominio TI en Hugging Face | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos contrastados frente a otros adaptadores de dominio TI publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Proyecto de aprendizaje y portfolio: el propio autor declara que no es un sistema de soporte en produccion.
- Validacion debil: la evaluacion con juez LLM cubre solo 40 preguntas por modelo y depende del juicio automatico, sin revision experta.
- BERTScore mide similitud con respuestas de referencia sinteticas, no correccion tecnica; parte de la mejora puede reflejar la imitacion del estilo del dataset.
- Riesgo de alucinacion y de consejos inseguros: el modelo puede indicar comandos o pasos destructivos; cualquier paso debe verificarse antes de ejecutarlo.
- Idiomas: solo ingles; no se ha validado en castellano ni otros idiomas.
- Dependencias de ejecucion: requiere `transformers`, `peft`, `bitsandbytes`, `accelerate` y GPU con soporte de bitsandbytes.
- No se documentan exportaciones a formatos cuantizados alternativos (GGUF, AWQ, GPTQ) ni uso en motores de inferencia de alta concurrencia.
- Popularidad practicamente nula: 0 descargas y 0 likes en el momento de la ficha, sin soporte de comunidad.
- La licencia Apache 2.0 aplica al adaptador; conviene comprobar tambien la licencia del modelo base de Unsloth y del dataset IT_Support_V2 antes de uso comercial.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/AlRaider/Sallumian-FineTuning
- Modelo base (Unsloth, bnb-4bit): https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/benjaminmacklin/IT_Support_V2
- Repositorio de Unsloth: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
