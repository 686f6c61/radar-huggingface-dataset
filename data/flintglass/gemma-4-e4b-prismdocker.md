# flintglass/Gemma-4-E4B-PrismDocker

## Resumen

`flintglass/Gemma-4-E4B-PrismDocker` es un adaptador LoRA PEFT de ajuste fino supervisado (SFT) sobre el modelo base `google/gemma-4-e4b-it`, desarrollado por el usuario flintglass. Su especialidad es la generación de Dockerfiles multi-etapa de calidad de producción, con énfasis en orden de caché de capas, higiene de ejecución y endurecimiento de seguridad.

El adaptador se ha entrenado exclusivamente con el corpus sintético `flintglass/PrismDocker-Hard-Corpus`, compuesto por Dockerfiles multi-etapa verificados de forma determinista en 14 stacks de aplicación. La relevancia actual radica en que un modelo de 4B parámetros ajustado con LoRA consigue un 97,20 % de All-Pass@1 en la tarea específica, superando al modelo base sin ajustar (94,00 %) y situándose al nivel de modelos frontera mucho mayores como DeepSeek-V3.2 o Gemma-4-31B-IT.

El repositorio ocupa 0,6 GB y contiene únicamente el adaptador (`adapter_model.safetensors`), no los pesos completos. Para inferencia local autónoma se ofrece una versión GGUF separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma-4-E4B-IT) con adaptador LoRA PEFT |
| Parametros totales | No disponible (el adaptador LoRA es compacto; el modelo base es Gemma-4-E4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repo; existen cuantizaciones GGUF en `flintglass/Gemma-4-E4B-PrismDocker-GGUF` |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de ajuste fino supervisado sobre `google/gemma-4-e4b-it`. No se modifica la arquitectura del modelo base: se añaden matrices de bajo rango entrenables que se cargan con `peft.PeftModel.from_pretrained` sobre el modelo base de Gemma-4-E4B-IT. El checkpoint seleccionado corresponde a la época 2, elegido estrictamente por mejor All-Pass@1 de validación (91,67 % sobre 300 tareas de `validation.jsonl`).

El entrenamiento se realizó exclusivamente sobre `flintglass/PrismDocker-Hard-Corpus`, un corpus 100 % sintético de Dockerfiles multi-etapa verificados de forma determinista en 14 stacks de aplicación. La verificación se apoya en un oráculo de doble modelo (`google/gemma-4-26b-a4b-it` + `openai/gpt-oss-120b`) bajo licencia Apache-2.0. Los splits de entrenamiento y evaluación usan stacks de ingeniería estrictamente disjuntos. No se documenta el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de Dockerfiles multi-etapa válidos con etiquetas de imagen base fijadas (pinned base tags).
- Ordenación estricta de capas para maximizar el aprovechamiento de la caché de construcción.
- Higiene de ejecución: inclusión correcta de `WORKDIR`, `EXPOSE`, `HEALTHCHECK` y formas exec de `CMD`/`ENTRYPOINT`.
- Endurecimiento de seguridad: usuario no root (`USER`), limpieza de `apt-get` y ausencia de secretos embebidos.
- Generación de texto y conversación en inglés (pipeline `text-generation`, `conversational`).
- Especialización en dominios Docker, Dockerfile, contenedores, DevOps y seguridad.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación automática de Dockerfiles en pipelines de CI/CD: el modelo produce Dockerfiles multi-etapa verificables con un 97,20 % de All-Pass@1, lo que permite integrarlo como generador previo a un paso de validación de build.
- Auditoría y corrección de Dockerfiles existentes: su especialización en higiene de ejecución y seguridad (99,40 % en ambos ejes) lo hace adecuado para detectar ausencia de `USER` no root, `apt-get` sin limpiar o secretos embebidos.
- Estandarización de imágenes base en organizaciones: el eje de multi-etapa alcanza un 99,80 %, útil para normalizar el uso de tags fijados y DAG de etapas.
- Asistente de desarrollo para equipos DevOps: responde en inglés sobre buenas prácticas de contenedores con un modelo de 4B, desplegable en hardware modesto.
- Optimización de caché de capas: el 97,60 % en el eje de layer cache lo hace apto para reordenar instrucciones y reducir tiempos de build.
- Generación de plantillas por stack de aplicación: entrenado sobre 14 stacks, puede producir Dockerfiles adaptados a cada uno de ellos.
- Evaluación comparativa interna de generadores de Dockerfiles: sirve como referencia especializada frente a modelos generalistas en tareas de contenedores.

## Benchmarks y rendimiento

Evaluación sobre `PrismDocker-Hard` (`hard_test`, n = 500 Dockerfiles multi-etapa, 4 stacks no vistos), con `temperature=0.0` y `max_tokens=1024`, verificando cuatro ejes deterministas.

| Modelo | All-Pass@1 | Multi-Stage | Layer Cache | Runtime Hygiene | Security | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismDocker` (Ep 2) | 97,20 % | 99,80 % | 97,60 % | 99,40 % | 99,40 % | 451,9 |
| `google/gemma-4-e4b-it` (base sin ajustar) | 94,00 % | 100,00 % | 96,00 % | 98,60 % | 99,20 % | 391,9 |
| `DeepSeek-V3.2` | 97,60 % | 99,60 % | 98,40 % | 99,60 % | 100,00 % | 394,5 |
| `Gemma-4-31B-IT` | 97,20 % | 98,80 % | 98,40 % | 100,00 % | 100,00 % | 382,8 |
| `GPT-OSS-120B` | 91,00 % | 98,00 % | 91,60 % | 98,00 % | 98,20 % | 494,4 |
| `Qwen3.6-35B-A3B` | 89,20 % | 98,60 % | 97,00 % | 99,60 % | 93,20 % | 434,3 |
| `Qwen3.8-27B` | 88,00 % | 98,40 % | 88,40 % | 98,40 % | 98,60 % | 386,8 |

Las líneas base frontera se evaluaron zero-shot sin ajuste sobre este corpus. El adaptador mejora al base en +3,20 puntos de All-Pass@1 con un incremento del 15,3 % en tokens medios generados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador LoRA sobre Gemma-4-E4B, los requisitos equivalen a los del modelo base más una sobrecarga mínima del adaptador.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no documentada; el tamaño del adaptador (0,6 GB) sugiere que el cuello de botella es el modelo base, no el adaptador.
- Opciones de despliegue: carga mediante PEFT + Transformers (`PeftModel.from_pretrained` sobre el base); para `ollama` y `llama.cpp` se remite al repositorio GGUF `flintglass/Gemma-4-E4B-PrismDocker-GGUF`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | All-Pass@1 (PrismDocker-Hard) | Licencia | Disponibilidad |
|---|---:|---|---|
| `flintglass/Gemma-4-E4B-PrismDocker` | 97,20 % | Apache-2.0 | Adaptador LoRA + GGUF |
| `google/gemma-4-e4b-it` | 94,00 % | No disponible en la info | Modelo base |
| `DeepSeek-V3.2` | 97,60 % | No disponible en la info | Zero-shot baseline |
| `Gemma-4-31B-IT` | 97,20 % | No disponible en la info | Zero-shot baseline |
| `GPT-OSS-120B` | 91,00 % | No disponible en la info | Zero-shot baseline |

El adaptador iguala a Gemma-4-31B-IT y se queda a 0,40 puntos de DeepSeek-V3.2 con un modelo base de 4B parámetros, lo que implica un coste de inferencia muy inferior. Frente al base sin ajustar gana 3,20 puntos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el corpus es 100 % sintético y generado por un oráculo de doble modelo, lo que puede introducir sesgos de distribución propios de ese pipeline.
- Riesgo de alucinación: no cuantificado; la evaluación mide validez estructural de Dockerfiles, no corrección semántica de la aplicación empaquetada.
- Idioma: solo inglés (`en`); no se garantiza rendimiento en otros idiomas.
- Contexto: longitud de contexto no disponible.
- Licencia: Apache-2.0, permisiva para uso comercial, pero el modelo base `google/gemma-4-e4b-it` tiene su propia licencia que debe verificarse por separado.
- Evaluación en dominio estrecho: los benchmarks son específicos de Dockerfiles; el rendimiento en tareas generales de texto no está medido.
- Distribución sintética: los splits usan stacks disjuntos, pero la naturaleza sintética del corpus limita la generalización a Dockerfiles reales de producción.
- Repositorio sin descargas ni likes en el momento de la consulta; madurez de la comunidad no contrastada.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/flintglass/Gemma-4-E4B-PrismDocker
- Versión GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismDocker-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDocker-Hard-Corpus
