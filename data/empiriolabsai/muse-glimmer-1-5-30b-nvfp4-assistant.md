# empiriolabsai/Muse-Glimmer-1.5-30B-NVFP4-assistant

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-assistant es el drafter DFlash-2 cuantizado en NVFP4 que acompana al modelo Muse Glimmer 1.5 30B, un transformer causal denso de unos 29,6 mil millones de parametros con encoder de percepcion integrado, desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026 bajo licencia Apache 2.0. Este repositorio concreto es un mirror sin modificaciones del original `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant`, publicado por el usuario `empiriolabsai`.

El drafter es un modelo auxiliar de aproximadamente 2,8 mil millones de parametros y 5 capas, entrenado con QAT en W4A16, que se usa junto al modelo principal para decodificacion especulativa (DFlash-2). Su proposito es acelerar la inferencia local del modelo de 30B proponiendo tokens que el modelo principal verifica en paralelo, reduciendo la latencia sin alterar la distribucion de salida.

Su relevancia radica en que forma parte de un ecosistema disenado explicitamente para despliegue local eficiente: el modelo principal soporta contexto de mas de 1 millon de tokens, entradas multimodales (texto, imagen y video) y viene acompanado de esquemas de cuantizacion NVFP4 e INT4 obtenidos mediante destilacion con conciencia de cuantizacion (QAD). Este repositorio en particular solo contiene el drafter, no los pesos del modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (modelo principal) + drafter DFlash-2 de 5 capas para decodificacion especulativa |
| Parametros totales | ~2,8B en el drafter (el modelo principal asociado tiene ~29,6B, incluyendo el encoder de vision) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 1M+ tokens en el modelo principal; no disponible para el drafter |
| Tipos de cuantizacion | NVFP4 (1x16 bloques) en atencion, MLP y proyeccion de caracteristicas del drafter; el modelo principal ofrece NVFP4 e INT4 (INT4w/INT8a) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 1,9 GB); el ecosistema incluye variantes GGUF para el encoder de percepcion |

## Arquitectura y entrenamiento

El drafter DFlash-2 es una red de 5 capas con aproximadamente 2,8 mil millones de parametros, entrenada con quantization-aware training (QAT) en formato W4A16 sobre atencion, MLP y proyeccion de caracteristicas. No aplica cuantizacion a las activaciones ni a la cache KV del propio drafter. Su funcion es proponer secuencias de tokens candidatos que el modelo principal Muse Glimmer 1.5 30B verifica en una sola pasada, lo que acelera la generacion en hardware compatible.

El modelo principal que acompana a este drafter es un transformer causal denso con encoder de percepcion ViT-G/14 de ~1,8B parametros, 52 capas, dimension oculta de 6656, atencion con patron repetido [Local, Local, Local, Global] y ventana deslizante de 2048, atencion con compuerta (gated attention), GQA con ratio 16:1 (32 cabezas Q y 2 KV), FFN SwiGLU con dimension intermedia de 19,968 y RoPE con theta 500.000 solo en capas locales. El vocabulario es de 202.048 tokens (200.000 BPE + 2.048 especiales). Los esquemas cuantizados se obtuvieron mediante destilacion con conciencia de cuantizacion (QAD) a partir del modelo BF16, y el encoder de percepcion usa PTQ en precision mixta. El cutoff de conocimiento del modelo principal es 2026-02-28.

## Capacidades

- Generacion de texto autoregresiva acelerada mediante decodificacion especulativa DFlash-2 en combinacion con el modelo principal.
- El modelo principal asociado soporta razonamiento, generacion de codigo y tareas agenticas de multiples pasos.
- Soporte multimodal de entrada en el modelo principal: texto, imagen y video (hasta 4.096 tokens visuales por imagen).
- Manejo de contexto extendido de mas de 1 millon de tokens en el modelo principal, orientado a flujos de trabajo agenticos y de programacion de larga duracion.
- Uso de herramientas y llamadas a funciones de forma mas concisa segun la model card del modelo principal.
- El drafter en si no genera respuestas finales: produce borradores de tokens que el modelo principal valida.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia local del modelo Muse Glimmer 1.5 30B: el drafter se carga junto al modelo principal en motores que soportan decodificacion especulativa, reduciendo la latencia por token en GPUs Blackwell con soporte nativo de NVFP4.
- Asistentes de codigo en estacion de trabajo: combinado con el modelo principal, permite autocompletado y generacion de codigo con contexto largo (1M+ tokens) en equipos con GPU consumer de gama alta o aceleradores de Apple.
- Flujos agenticos de larga duracion: el modelo principal con contexto extendido y trazas de razonamiento mas cortas es adecuado para agentes que encadenan muchas llamadas a herramientas, donde la aceleracion del drafter reduce el coste total por tarea.
- Procesamiento de documentos con imagenes y video: el encoder de percepcion del modelo principal permite analizar capturas, diagramas o fotogramas dentro de pipelines de extraccion de informacion.
- Despliegue en entornos con restricciones de hardware pre-Blackwell: el ecosistema ofrece una variante INT4 (INT4w/INT8a) con su propio drafter para GPUs NVIDIA anteriores, AMD/Intel y CPUs, util cuando no hay Tensor Cores NVFP4.
- Evaluacion comparativa de decodificacion especulativa: este repositorio sirve como referencia reproducible (mirror con SHA-256 identicos) para medir el impacto del drafter DFlash-2 en throughput y tasa de aceptacion de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el esquema NVFP4 presenta una perdida media de precision del 1,3 % frente al 2,0 % del esquema INT4 respecto al modelo en precision completa, sin detallar tareas concretas.

## Requisitos de hardware

- VRAM estimada para el drafter: el repositorio ocupa 1,9 GB en disco en formato NVFP4; la VRAM en inferencia sera del orden de 2-3 GB adicionales a la del modelo principal, aunque el dato exacto no esta disponible.
- El modelo principal de ~29,6B en NVFP4 requiere hardware con Tensor Cores NVFP4 nativos (NVIDIA Blackwell) para aprovechar la aceleracion; en otros entornos se sirve en W4A16 con activaciones BF16/FP16.
- GPU recomendadas: NVIDIA Blackwell para NVFP4 nativo; GPUs pre-Blackwell, AMD/Intel y CPUs con la variante INT4; Apple M5+ con Neural Accelerators para INT8 nativo.
- No cabe en GPUs consumer de gama media junto al modelo principal; el drafter por si solo es ligero, pero carece de utilidad sin el modelo principal.
- Opciones de despliegue: motores con soporte de decodificacion especulativa; la model card remite a una guia de inicio temporal hasta que el soporte nativo de Muse Glimmer 1.5 llegue a los motores upstream. No se especifican vLLM, llama.cpp ni Ollama como opciones confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-assistant (este drafter) | ~2,8B (drafter) | No disponible | Apache 2.0 | Hugging Face (mirror) |
| Muse-Glimmer-1.5-30B-NVFP4 (modelo principal) | ~29,6B | 1M+ | Apache 2.0 | Hugging Face |
| Variante INT4 del drafter (misma coleccion) | ~2,8B | No disponible | Apache 2.0 | Hugging Face |
| Otros drafters de decodificacion especulativa | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio es un mirror no oficial publicado por un tercero (`empiriolabsai`); el credito y el mantenimiento corresponden a `meta-models`. Conviene verificar la integridad y preferir el repositorio original en produccion.
- El drafter no es un modelo autonomo: sin el modelo principal Muse Glimmer 1.5 30B no produce respuestas utiles.
- La cuantizacion NVFP4 introduce una perdida media de precision del 1,3 % frente al modelo BF16 segun la model card; en tareas sensibles a la precision conviene validar la salida.
- El soporte nativo de Muse Glimmer 1.5 en motores upstream era temporalmente inexistente en el momento de la publicacion, segun la propia model card; el despliegue requiere seguir la guia de inicio provisional.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento multilingue sin evaluacion propia.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son aplicables los riesgos habituales de los modelos de lenguaje de gran escala.
- La licencia Apache 2.0 permite uso comercial, pero al ser un mirror conviene revisar los terminos del repositorio original.

## Enlaces

- Repositorio Hugging Face (mirror): https://huggingface.co/empiriolabsai/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Repositorio original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Modelo principal: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del encoder de percepcion (arXiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper sobre cuantizacion de cache KV sin escala global (arXiv:2609.19969): https://arxiv.org/abs/2609.19969
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Blog de NVIDIA sobre quantization-aware training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
