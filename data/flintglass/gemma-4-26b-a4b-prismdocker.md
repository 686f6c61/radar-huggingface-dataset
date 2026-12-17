# flintglass/Gemma-4-26B-A4B-PrismDocker

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismDocker` es un adaptador LoRA PEFT de ajuste fino supervisado (SFT) sobre el modelo base `google/gemma-4-26b-a4b-it`, desarrollado por el usuario flintglass. Su proposito concreto es la generacion de Dockerfiles multi-etapa de nivel produccion, con enfasis en verificacion determinista de cuatro ejes: validez del DAG multi-stage y tags fijados, orden estricto de cache de capas, higiene de runtime (`WORKDIR`, `EXPOSE`, `HEALTHCHECK`, `CMD`/`ENTRYPOINT` en forma exec) y endurecimiento de seguridad (usuario no root, limpieza de `apt-get`, ausencia de secretos embebidos).

El adaptador se entrena exclusivamente sobre `flintglass/PrismDocker-Hard-Corpus`, un corpus 100 % sintetico y verificado de forma determinista que cubre 14 stacks de aplicacion, con particiones disjuntas entre entrenamiento, validacion y test. La relevancia practica reside en que, con un incremento de apenas 4 puntos sobre el modelo base en la metrica All-Pass@1 (94,20 % frente a 90,20 %), se obtiene una tasa de exito del 100 % en higiene de runtime y seguridad, un comportamiento especialmente util en pipelines de CI/CD donde un Dockerfile invalido o inseguro rompe el despliegue.

El repositorio pesa 0,3 GB y aloja unicamente el adaptador (`adapter_model.safetensors`); para inferencia local standalone en Ollama o llama.cpp existe una variante GGUF publicada por el mismo autor. La licencia es Apache-2.0 tanto para el adaptador como para el dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) heredada del modelo base `google/gemma-4-26b-a4b-it`; el artefacto publicado es un adaptador LoRA PEFT |
| Parametros totales | 26B (corresponden al modelo base; el adaptador LoRA es de tamano reducido, repo de 0,3 GB) |
| Parametros activos | 4B (segun la nomenclatura A4B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No especificados en este repositorio; existe una variante GGUF publicada en `flintglass/Gemma-4-26B-A4B-PrismDocker-GGUF` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA: `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA (Low-Rank Adaptation) sobre `google/gemma-4-26b-a4b-it`, un transformer de tipo MoE con 26B parametros totales y 4B activos por token. El adaptador se entrena con SFT sobre `flintglass/PrismDocker-Hard-Corpus`, un dataset completamente sintetico generado por un pipeline oraculo dual de verificacion de Dockerfiles (combinando `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`), con particiones estrictamente disjuntas entre stacks de entrenamiento, validacion y test.

El checkpoint seleccionado corresponde a la epoca 1, elegido exclusivamente sobre `validation.jsonl` (300 tareas, mejor All-Pass@1 de validacion del 90,00 %). No se menciona el uso de RLHF o DPO; el procedimiento descrito es SFT con seleccion por validacion. La innovacion principal no es arquitectonica sino de datos: cada Dockerfile del corpus pasa por verificacion determinista en los cuatro ejes de evaluacion, lo que permite medir y optimizar directamente la correccion estructural del codigo generado en lugar de metricas de similitud textual. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de los 14 stacks de aplicacion.

## Capacidades

- Generacion de Dockerfiles multi-etapa de nivel produccion, con tags de imagen base fijados y DAG multi-stage valido.
- Ordenacion correcta de capas para maximizar el aprovechamiento de la cache de build.
- Higiene de runtime: inclusion de `WORKDIR`, `EXPOSE`, `HEALTHCHECK` y `CMD`/`ENTRYPOINT` en forma exec.
- Endurecimiento de seguridad: usuario no root (`USER`), limpieza de `apt-get` en la misma capa y ausencia de secretos embebidos.
- Generacion de texto conversacional y de codigo en el dominio DevOps/contenedores (pipeline `text-generation`).
- Capacidades heredadas del modelo base Gemma-4-26B-A4B-IT (razonamiento general, tool calling, agentes) no estan verificadas ni documentadas en esta ficha; el ajuste se orienta al dominio Docker.
- Soporte multilingue limitado al ingles segun la etiqueta `language: en`.

## Casos de uso

- Generacion automatizada de Dockerfiles en CI/CD: el modelo produce Dockerfiles multi-etapa validos que pueden insertarse en pipelines de build; su 100 % en higiene de runtime y seguridad reduce la probabilidad de builds fallidos o imagenes inseguras.
- Revision y correccion de Dockerfiles existentes: con 94,20 % de All-Pass@1, puede usarse como paso de verificacion que reescribe Dockerfiles defectuosos antes de fusionar un pull request.
- Estandarizacion de imagenes en organizaciones: dado que el corpus cubre 14 stacks de aplicacion, el modelo puede generar plantillas consistentes de Dockerfile para cada stack con las mismas reglas de seguridad.
- Auditoria de seguridad de contenedores: el modelo detecta y corrige patrones como `USER root`, `apt-get` sin limpieza o secretos hardcodeados, integrándose en herramientas de analisis estatico.
- Generacion de Dockerfiles para entornos de desarrollo y pruebas: con 454,3 tokens de media por respuesta, es adecuado para generar variantes de desarrollo/produccion de forma rapida.
- Asistente de migracion de Dockerfiles de una etapa a multi-etapa: el eje Multi-Stage alcanza 99,80 %, por lo que puede reescribir builds monolíticos en builds multi-stage con cache optimizada.
- Integracion en asistentes de codigo para DevOps: el adaptador puede cargarse sobre el modelo base en un asistente que sugiera Dockerfiles seguros en editores o chats tecnicos.

## Benchmarks y rendimiento

Evaluacion sobre `PrismDocker-Hard` (`hard_test`, n = 500 Dockerfiles multi-etapa, 4 stacks no vistos), con `temperature=0.0` y `max_tokens=1024`:

| Modelo | All-Pass@1 | Multi-Stage | Layer Cache | Runtime Hygiene | Security | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismDocker` (Ep 1) | 94,20 % | 99,80 % | 94,20 % | 100,00 % | 100,00 % | 454,3 |
| `google/gemma-4-26b-a4b-it` (base sin ajustar) | 90,20 % | 98,00 % | 92,20 % | 100,00 % | 99,80 % | 415,6 |
| `DeepSeek-V3.2` | 97,60 % | 99,60 % | 98,40 % | 99,60 % | 100,00 % | 394,5 |
| `Gemma-4-31B-IT` | 97,20 % | 98,80 % | 98,40 % | 100,00 % | 100,00 % | 382,8 |
| `GPT-OSS-120B` | 91,00 % | 98,00 % | 91,60 % | 98,00 % | 98,20 % | 494,4 |
| `Qwen3.6-35B-A3B` | 89,20 % | 98,60 % | 97,00 % | 99,60 % | 93,20 % | 434,3 |
| `Qwen3.8-27B` | 88,00 % | 98,40 % | 88,40 % | 98,40 % | 98,60 % | 386,8 |

Notas: las lineas base frontier se evaluaron zero-shot sin ajuste sobre este corpus. El autor advierte que todas las particiones proceden de stacks sinteticos generados por el mismo oraculo dual, por lo que los resultados pueden no transferir directamente a Dockerfiles reales fuera de esa distribucion.

## Requisitos de hardware

- VRAM para inferencia: el adaptador LoRA se monta sobre el modelo base de 26B parametros totales / 4B activos; en precision bf16 se estiman aproximadamente 52-56 GB de VRAM para los pesos del modelo base, mas overhead de activaciones y cache KV.
- En cuantizacion de 4 bits (variante GGUF) el modelo base puede ocupar del orden de 14-16 GB, lo que lo hace viable en GPUs de consumo de gama alta.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bf16 sin cuantizar; RTX 4090 (24 GB) o RTX 3090 (24 GB) para cuantizacion 4 bits.
- Cabe en GPU de consumo: si, en configuraciones cuantizadas (4-5 bits) con 24 GB de VRAM; no cabe en bf16 en GPUs de 24 GB.
- Opciones de despliegue: PEFT + Transformers para el adaptador LoRA (carga mediante `PeftModel.from_pretrained`); la variante GGUF permite llama.cpp, Ollama y otros runtimes GGUF. vLLM y TGI no estan documentados especificamente para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (PrismDocker-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismDocker` | 26B totales / 4B activos (adaptador LoRA) | No disponible | 94,20 % | Apache-2.0 | Hugging Face (adaptador + variante GGUF) |
| `google/gemma-4-26b-a4b-it` (base) | 26B totales / 4B activos | No disponible | 90,20 % | No disponible en esta ficha | Hugging Face |
| `google/gemma-4-31b-it` | 31B | No disponible | 97,20 % | No disponible en esta ficha | Hugging Face |
| `DeepSeek-V3.2` | No disponible | No disponible | 97,60 % | No disponible en esta ficha | OpenRouter |
| `Qwen3.6-35B-A3B` | 35B totales / 3B activos | No disponible | 89,20 % | No disponible en esta ficha | Hugging Face |

La comparativa debe interpretarse con cautela: los modelos frontier se evaluaron zero-shot, sin ajuste sobre el corpus, mientras que PrismDocker es un ajuste especifico para esa distribucion sintetica. En el eje de seguridad, PrismDocker iguala al 100 % a DeepSeek-V3.2 y Gemma-4-31B-IT, superando a Qwen3.6-35B-A3B (93,20 %) y GPT-OSS-120B (98,20 %).

## Limitaciones y advertencias

- Distribucion sintetica: todo el corpus se genero con el mismo oraculo dual, por lo que el rendimiento en Dockerfiles reales fuera de esa distribucion no esta garantizado; el propio autor lo advierte.
- Idioma: solo ingles (`en`); no se documenta soporte para otros idiomas.
- Sesgos: no se documentan sesgos adicionales, pero al ser un ajuste de dominio estrecho sobre datos sinteticos puede sobreajustarse a los patrones de los 14 stacks de entrenamiento.
- Riesgo de alucinacion: como todo modelo generativo, puede producir instrucciones de Dockerfile plausibles pero incorrectas (tags inexistentes, comandos mal escritos); se recomienda validacion determinista en CI antes de usar los Dockerfiles.
- Licencia: Apache-2.0, sin restricciones conocidas para uso comercial segun la model card.
- Dependencia del modelo base: el adaptador requiere `google/gemma-4-26b-a4b-it`; las condiciones de licencia del modelo base deben verificarse por separado.
- Contexto: la longitud de contexto no esta documentada en esta ficha.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion en produccion ni de validacion independiente por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDocker
- Variante GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDocker-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDocker-Hard-Corpus
