# gpustack/Inkling-2-Mini-MLX-8bit-dynamic

## Resumen

Inkling-2-Mini-MLX-8bit-dynamic es una cuantizacion de 8 bits de tipo dinamico, nativa para MLX, del modelo multimodal `thinkingmachines/Inkling-2-Mini`, publicada por el equipo de gpustack. El checkpoint esta pensado para ejecutarse en Apple Silicon mediante Genie, un motor de inferencia de binario unico que enruta kernels a Metal y Metal 4. El modelo original emplea la arquitectura `inkling2_loop` y procesa entradas de imagen y texto (pipeline `image-text-to-text`), con 26.388.641.280 parametros totales segun los pesos en safetensors.

La relevancia de esta ficha radica en que es una de las pocas distribuciones MLX que combina cuantizacion mixta (expertos en 8 bits, embeddings, `lm_head` y torre de vision en BF16) con un drafter de decodificacion especulativa empaquetado en el propio repositorio, lo que permite acelerar la generacion en hardware de Apple sin renunciar a la fidelidad numerica en las capas mas sensibles. El repositorio ocupa 30 GB y la licencia es Apache-2.0, heredada de los modelos base.

Se trata de un modelo orientado a desarrolladores que necesitan inferencia local multimodal en Macs con chip de la serie M, con un equilibrio entre calidad y huella de memoria. No se dispone de informacion publica sobre composicion del dataset, numero de tokens de entrenamiento ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (transformer con bucle, segun etiqueta del modelo); multimodal image-text-to-text |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine dinamico (`group_size = 64`, modo `affine`); BF16 en embeddings, `lm_head`, `vision_tower.*`, normas, routers, controladores de bucle y convoluciones cortas; drafter FP8 blockwise |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout MLX, `mlx-vlm >= 0.8.1`), 7 shards, ~27,23 GiB |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` sigue la arquitectura etiquetada como `inkling2_loop`, que segun la model card incluye modulos de tipo router, controladores de bucle y convoluciones cortas, ademas de una torre de vision (`vision_tower.*`). La presencia de `mlp.switch_mlp.{gate_proj,up_proj,down_proj}` indica una estructura de mezcla de expertos (MoE) con proyecciones conmutadas, aunque no se especifica el numero de expertos ni los parametros activos por token. La cuantizacion de gpustack aplica 8 bits affine con `group_size = 64` a todas las proyecciones de atencion y a los expertos enrutados del MoE, manteniendo en BF16 las capas mas sensibles a la precision.

El checkpoint incorpora ademas un drafter de decodificacion especulativa: `incoai/Inkling-2-Mini-DFlash2`, cuantizado en FP8 blockwise y empaquetado bajo `speculator/`. Genie lo carga automaticamente, lo que habilita decodificacion especulativa sin configuracion manual. No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del corpus, tecnicas de alineacion (RLHF/DPO) ni innovaciones adicionales del modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta `conversational`).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`), con torre de vision en BF16.
- Razonamiento y generacion de codigo (el ejemplo oficial de la model card genera una funcion Fibonacci en Python).
- Decodificacion especulativa integrada mediante el drafter `Inkling-2-Mini-DFlash2` en FP8.
- Inferencia nativa en Apple Silicon con kernels Metal y Metal 4 enroutados por hardware.
- Cache de prefijo radix con copia cero (zero-copy) en Genie para reutilizacion de contexto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede generar funciones y fragmentos de codigo (el ejemplo oficial produce una funcion Fibonacci en Python) ejecutandose integramente en Apple Silicon, sin enviar codigo propiedad de la empresa a servicios externos.
- Analisis de imagenes en flujos de documentacion: al ser `image-text-to-text`, permite describir capturas de pantalla, diagramas o figuras y generar texto explicativo, util para mantener documentacion tecnica actualizada.
- Chat conversacional multi-turno en escritorio: la etiqueta `conversational` y la cache de prefijo radix de Genie permiten mantener sesiones largas reutilizando el contexto ya procesado.
- Prototipado rapido de aplicaciones multimodales: el despliegue con `genie serve` expone un endpoint local que se puede integrar en herramientas de escritorio o scripts de automatizacion.
- Generacion aumentada por recuperacion (RAG) local: combinando la ventana de contexto del modelo (no disponible) con la cache de prefijo, se pueden inyectar documentos extensos y hacer preguntas sobre ellos sin salir del equipo.
- Evaluacion e investigacion en cuantizacion: al preservar embeddings, `lm_head` y torre de vision en BF16, sirve como referencia para medir la perdida de calidad de la cuantizacion 8-bit dinamica frente al modelo original.
- Inferencia en entornos con requisitos de privacidad: al ejecutarse en local con Genie, los datos no abandonan la maquina, lo que encaja en escenarios con datos personales o confidenciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos cuantizados ocupan aproximadamente 27,23 GiB en 7 shards; el repositorio completo pesa 30 GB, por lo que se recomienda un Mac con al menos 32 GB de memoria unificada y, preferiblemente, 48 GB o mas para margen de contexto y cache KV.
- GPU recomendadas: exclusivamente Apple Silicon (serie M). La model card indica macOS 14.0+ compatible y macOS 26.0+ recomendado; no se mencionan GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en Macs con chip M de gama alta (M Pro/Max/Ultra) con memoria unificada suficiente; no aplica a GPU discretas de consumo tipo RTX.
- Opciones de despliegue: Genie (`genie serve`, `genie start`, `genie generate`), instalable via npm o pnpm (`@gpustack/genie`), con requisito de Node.js 18+. El layout de pesos es compatible con `mlx-vlm >= 0.8.1`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa con el drafter FP8 empaquetado deberia reducir la latencia frente a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| gpustack/Inkling-2-Mini-MLX-8bit-dynamic | 26,39 B | no disponible | safetensors MLX 8-bit | Apache-2.0 | Apple Silicon (Genie) |
| thinkingmachines/Inkling-2-Mini (original) | no disponible | no disponible | safetensors BF16 | Apache-2.0 | multiplataforma |
| incoai/Inkling-2-Mini-DFlash2 (drafter) | no disponible | no disponible | FP8 blockwise | Apache-2.0 | drafter especulativo |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 8-bit, aunque se describe como "near-lossless", introduce una perdida de precision no cuantificada en la model card; no hay benchmarks que la midan.
- Solo funciona en Apple Silicon con Genie y `mlx-vlm >= 0.8.1`; no es portable a CUDA ni a otros runtimes sin conversion adicional.
- La longitud de contexto no se especifica, lo que impide planificar cargas de trabajo con documentos largos.
- No se documentan sesgos conocidos, riesgo de alucinacion ni cobertura idiomatica; deben asumirse los del modelo base, no evaluados aqui.
- El drafter especulativo puede degradar la calidad si su distribucion diverge de la del modelo objetivo; no se aportan garantias de aceptacion.
- La licencia Apache-2.0 permite uso comercial, pero se debe verificar el cumplimiento de las licencias de los modelos base y del drafter, ambas Apache-2.0 segun la model card.
- El repositorio tiene 122 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion comunitaria.
- Requiere Node.js 18+ para instalar Genie, una dependencia adicional en entornos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Inkling-2-Mini-MLX-8bit-dynamic
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter especulativo: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Genie (motor de inferencia): https://github.com/gpustack/genie
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
