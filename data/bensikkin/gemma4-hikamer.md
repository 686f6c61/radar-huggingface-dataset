# bensikkin/gemma4-hikamer

## Resumen

`gemma4-hikamer` es un ajuste fino (QLoRA) del modelo Gemma 4 E4B, desarrollado por el usuario de Hugging Face `bensikkin` sobre la base `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`. El modelo está especializado en conversación en japonés con un estilo muy concreto: reproducir diálogos y memes de la comunidad "Hikamer" (internetes japoneses), manteniendo coherencia contextual en conversaciones cotidianas e incorporando de forma natural jerga y referencias de esa subcultura. Se distribuye principalmente como archivo GGUF cuantizado en Q4_K_M, pensado para ejecutarse localmente con `llama.cpp` o `llama-server`.

El modelo soluciona un problema concreto respecto a su versión anterior (denominada `chaos v7`): el descontrol contextual, permitiendo ahora mantener el hilo de una conversación normal e insertar temas y expresiones Hikamer sin perder el contexto. Está diseñado para funcionar sin RAG externo ni system prompt, lo que simplifica su despliegue en aplicaciones conversacionales. La versión actual se etiqueta como `hikamer_v8_sanction`, e incluye un adaptador visual opcional (mmproj en BF16) para entrada de imágenes.

Es relevante ahora porque muestra el ecosistema de fine-tunes de nicho sobre modelos Gemma 4: ajustes muy especializados en idioma y estilo, con cuantización lista para consumo en GPUs de gama media, y con un conjunto de hiperparámetros recomendados explícitos (temperatura 0.65-0.75, top-p 0.90, min-p 0.05, repeat penalty 1.08, thinking desactivado) que facilitan la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E4B; detalles de arquitectura no especificados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (archivo GGUF principal); mmproj en BF16 para vision |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M) + mmproj BF16 |

## Arquitectura y entrenamiento

La model card indica que el modelo parte de `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic` y ha sido ajustado mediante QLoRA en 4 bits usando Unsloth. El conjunto de entrenamiento se centra en conversaciones de X (Twitter) de la comunidad Hikamer, charla cotidiana con bromas internas y conversaciones de tipo "relay" de formato largo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO adicionales.

La innovación principal respecto a la iteración anterior (`chaos v7`) es la mejora en la retención de contexto: el modelo conserva el hilo de una conversación normal y, de forma natural, intercala temas y expresiones propios del estilo Hikamer. También se indica que puede usarse sin RAG externo ni system prompt, lo que sugiere que el estilo está absorbido en los pesos y no depende de contexto inyectado. El modelo soporta etiquetas think en el formato de chat, pero la configuración recomendada es desactivarlas (`enable_thinking: false`).

## Capacidades

- Generación de texto conversacional en japonés con estilo específico Hikamer.
- Mantenimiento de contexto en conversaciones multi-turno (mejora explícita respecto a la versión anterior).
- Inserción natural de jerga, memes y referencias internas de la comunidad Hikamer.
- Capacidad de entrada de imagen (opcional, mediante el archivo `mmproj-gemma4-e4b-hikamer-v8-sanction.BF16.gguf`).
- Modo de razonamiento (etiquetas think) disponible pero recomendado en OFF.
- Funcionamiento autónomo sin RAG externo ni system prompt.
- Uso compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Chatbot de nicho para comunidades japonesas de internet: el modelo reproduce el registro y las referencias Hikamer en conversaciones cotidianas, manteniendo coherencia de contexto sin necesidad de inyectar ejemplos en el prompt.
- Prototipado y demostraciones de fine-tuning QLoRA sobre Gemma 4: sirve como caso de estudio reproducible de ajuste en un dominio estilístico muy concreto.
- Generación de contenido humorístico o paródico en japonés: guiones de broma, respuestas a publicaciones, hilos de X con estilo Hikamer.
- Investigación de estilización lingüística: permite analizar cómo un modelo base it se adapta a un registro subcultural concreto mediante QLoRA de bajo coste.
- Pruebas de robustez frente a alucinación: al ser un modelo con contenido de broma y estilo libre, útil para evaluar la fidelidad factual en contextos lúdicos.
- Despliegue local en entornos con GPU de gama media: el archivo GGUF Q4_K_M (12,6 GB de repo en total, con archivo principal menor) permite correrlo con `llama.cpp` o `llama-server` sin infraestructura en la nube.
- Evaluación de la interacción entre visión y estilo conversacional: con el mmproj BF16 se puede probar entrada de imágenes en un bot conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el archivo GGUF Q4_K_M puede ejecutarse con `llama.cpp`, y el tamaño del repo (12,6 GB, que incluye todos los archivos) sugiere que el archivo principal cabe con holgura en GPUs consumer de 16 GB o superiores. Esta estimación es orientativa y no procede de datos publicados por el autor.
- GPU recomendadas: no disponible.
- Encaje en GPU consumer: no disponible.
- Opciones de despliegue: `llama.cpp` / `llama-server` (con `--jinja --no-mmproj` para uso solo texto; `--chat-template-kwargs "{\"enable_thinking\":false}"`), y uso de mmproj para visión. No se indica compatibilidad con vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bensikkin/gemma4-hikamer | no disponible (base Gemma 4 E4B) | no disponible | sin benchmarks | Apache-2.0 | HF, GGUF |
| llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic (base) | no disponible | no disponible | no disponible | Apache-2.0 | HF |
| Otro fine-tune de Gemma 4 E4B en japonés | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para construir una comparativa cuantitativa con modelos similares.

## Limitaciones y advertencias

- Es una broma o modelo experimental: contiene jerga de internet, parodias y bromas internas; puede producir contenido no apto para uso profesional.
- Riesgo de alucinación explícitamente advertido por el autor ("事実と異なる出力（ハルシネーション）があります").
- Restricción de idioma: solo japonés; no garantiza rendimiento en otros idiomas.
- Licencia Apache-2.0: permite uso comercial, pero conviene considerar que el modelo base es "ultra-uncensored" y que el ajuste puede heredar comportamientos poco restrictivos.
- Configuración sensible: se recomienda system prompt vacío, thinking OFF, temperatura 0.65-0.75, top-p 0.90, min-p 0.05, repeat penalty 1.08; otros ajustes pueden degradar la coherencia.
- Sin datos publicados de benchmarks ni de longitud de contexto: no es posible garantizar calidad en tareas técnicas o factuales.
- El tamaño del repo (12,6 GB) puede ser mayor que el archivo principal por incluir archivos adicionales (mmproj, etc.); prever espacio de almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bensikkin/gemma4-hikamer
- Modelo base: https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
