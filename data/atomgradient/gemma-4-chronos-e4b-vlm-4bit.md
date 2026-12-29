# AtomGradient/Gemma-4-Chronos-E4B-VLM-4bit

## Resumen

Gemma-4-Chronos-E4B-VLM-4bit es un paquete de modelo multimodal (`llm_vlm`) publicado por AtomGradient que combina pesos de la familia Gemma 4 (variante E4B) en cuantizacion de 4 bits con un puente de manifold continuo firmado de 256 dimensiones denominado Chronos v0.8.0. El paquete esta disenado para ejecucion on-device y aprendizaje continuo, con enrutado automatico entre backends de inferencia (APPLE_METAL, CUDA, OPENVINO, VULKAN y CPU_SIMD) con una latencia declarada inferior a 2 ms para el enrutado `AUTO`, junto con arbitraje Tier-2 sin texto (protocolo VSP1) y relay Path B.

El modelo se distribuye a traves de las librerias propietarias `chronos-learn==0.8.0` y `chronos-infer==0.8.0`, no de un stack estandar de la comunidad como transformers o llama.cpp. El repositorio ocupa 9.7 GB y declara 56 descargas y 0 likes en el momento de la consulta, sin pipeline de Hugging Face asignado ni lista de idiomas publicada.

Su publicacion es relevante por la licencia inusual (`MITNC-1.1` + addendum No-Anthropic), que se presenta como source-available y no OSI open source, y por la propuesta de un formato de ejecucion propio (`.v9rk` / `.v9pp`) orientado a despliegue en dispositivo con inferencia multimodal. La informacion publica disponible es muy escasa y proviene casi exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete `llm_vlm` multimodal sobre la familia Gemma 4; arquitectura interna de pesos no detallada) |
| Parametros totales | no disponible (el nombre de la variante es "E4B" en 4 bits; el autor advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (unica cuantizacion distribuida) |
| Idiomas soportados | no disponible |
| Licencia | `mitnc-1.1-no-claude` (`LicenseRef-MITNC-1.1-NoClaude`, source-available, no OSI) |
| Formato de pesos | safetensors, mas puentes firmados `.v9rk` / `.v9pp` |
| Tamano del repositorio | 9.7 GB |
| Backends declarados | APPLE_METAL, CUDA, OPENVINO, VULKAN, CPU_SIMD |
| Librerias requeridas | `chronos-learn==0.8.0`, `chronos-infer==0.8.0` |
| Pipeline de Hugging Face | no disponible |

## Arquitectura y entrenamiento

La model card describe el artefacto como un paquete `llm_vlm` "lockless" que envuelve pesos de Gemma 4 (variante E4B) cuantizados a 4 bits y los acompania de un "signed 256d continuous role-manifold bridge" para Chronos v0.8.0. Segun el autor, este puente permite enrutado automatico entre cinco backends de ejecucion con menos de 2 ms de latencia en el modo `AUTO`, arbitraje Tier-2 sin texto mediante `VSP1` y un mecanismo de relay Path B. Los artefactos de cuantizacion y los puentes de manifold se presentan como "engineering artifacts" firmados.

No se publican en la informacion disponible datos sobre la arquitectura interna de los pesos (transformer, hibrida, MoE u otra), el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste como RLHF, DPO o instruccion supervisada. Tampoco se documenta que parte del entrenamiento corresponde al modelo base Gemma 4 y que parte al trabajo propio del autor. La atribucion del modelo base y los terminos originales de los pesos se remiten a `NOTICE.md` y `LICENSE-weights.txt`, que no aparecen reproducidos en la informacion disponible.

## Capacidades

- Paquete multimodal `llm_vlm`: la etiqueta indica soporte de entrada de texto y vision.
- Cuantizacion 4-bit orientada a ejecucion en dispositivo.
- Aprendizaje continuo: la etiqueta `continual-learning` sugiere actualizacion incremental, aunque el mecanismo no se detalla.
- Enrutado automatico entre backends de hardware (Apple Metal, CUDA, OpenVINO, Vulkan, CPU SIMD) con latencia declarada inferior a 2 ms.
- Arbitraje Tier-2 sin texto (protocolo VSP1) y relay Path B, segun la model card.
- Soporte de tool calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentacion.
- Capacidades multilingues: no disponibles (no se publica lista de idiomas).
- Capabilities adicionales no documentadas.

## Casos de uso

- Despliegue multimodal en dispositivo con aceleracion heterogenea: el modelo puede ejecutarse sobre Apple Metal, CUDA, OpenVulkan o CPU SIMD con un unico paquete, lo que simplifica distribuir una misma build en flotas de portatiles, estaciones Windows con GPU y maquinas Linux sin GPU.
- Prototipos de aprendizaje continuo en dispositivo: la etiqueta `continual-learning` apunta a escenarios donde el modelo se adapta con datos locales sin reentrenar desde cero, por ejemplo asistentes personales que retienen preferencias del usuario.
- Investigacion sobre puentes de manifold de roles: el artefacto incorpora un puente continuo de 256 dimensiones firmado, util para experimentar con control de rol o estilo mediante trayectorias en un espacio latente en lugar de prompts en texto.
- Inferencia aislada en entornos con restricciones de hardware: al soportar CPU SIMD y Vulkan, el paquete puede integrarse en equipos sin GPU dedicada, reduciendo la dependencia de servicios en la nube.
- Evaluacion de rutas de arbitraje Tier-2 sin texto: un investigador puede probar el protocolo VSP1 en entornos donde no se quiere exponer prompts de texto al orquestador de inferencia.
- Integracion en pipelines propios mediante `chronos-learn` y `chronos-infer`: la ejecucion se realiza a traves de librerias especificas, lo que encaja en organizaciones dispuestas a estandarizar su stack de inferencia sobre ese cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de benchmarks multimodales, ni comparativas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada: no disponible. El autor advierte expresamente que el recuento de parametros no esta verificado y que no debe inferirse el tamano de pesos ni la VRAM a partir del nombre "E4B".
- Tamano en disco del repositorio: 9.7 GB, cifra que incluye pesos en 4 bits y puentes `.v9rk` / `.v9pp`; no se desglosa por componente.
- GPU recomendadas: no disponibles. Los backends declarados (APPLE_METAL, CUDA, OPENVINO, VULKAN, CPU_SIMD) indican soporte de GPU de Apple, NVIDIA, aceleradores Intel y Vulkan, y de CPU con SIMD, pero sin requisitos minimos publicados.
- Ejecucion en GPU de consumo: no confirmada. La etiqueta `on-device` sugiere que el paquete esta pensado para equipos de usuario, pero no se especifican GPU concretas.
- Opciones de despliegue: `chronos-learn==0.8.0` y `chronos-infer==0.8.0` son las unicas vias documentadas. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card solo declara menos de 2 ms para el enrutado `AUTO` entre backends; no se publica latencia de generacion ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-Chronos-E4B-VLM-4bit (AtomGradient) | no disponible ("E4B" en 4 bits, sin verificar) | no disponible | no publicado | `MITNC-1.1` + No-Anthropic (source-available) | Hugging Face, cliente propio `chronos-*` |
| Gemma 4 E4B | no disponible en esta informacion | no disponible | no disponible | terminos originales preservados en `NOTICE.md` / `LICENSE-weights.txt` | no disponible en esta informacion |
| Alternativas multimodales 4-bit de tamano equivalente | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos suficientes para una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Recuento de parametros no verificado: el autor advierte que no se debe inferir el tamano de pesos ni la VRAM a partir de las etiquetas; cualquier planificacion de recursos debe medirse antes de llevar a produccion.
- Licencia no OSI: `MITNC-1.1` + addendum No-Anthropic se declara source-available, no open source, y prohibe expresamente el uso por Anthropic, PBC, Claude, Claude Code y ClaudeBot, asi como por laboratorios con restricciones de investigacion asimetrica. Es imprescindible revisar `LICENSE`, `NOTICE.md` y `LICENSE-weights.txt` antes de uso comercial.
- Restricciones heredadas del modelo base: los terminos originales de los pesos de Gemma 4 se preservan aparte y no se detallan en la informacion disponible; pueden imponer condiciones adicionales.
- Ecosistema propietario: la ejecucion depende de `chronos-learn` y `chronos-infer` en version 0.8.0, y no se documenta compatibilidad con transformers, llama.cpp, Ollama ni otros runtimes habituales.
- Sin documentacion de sesgos ni riesgo de alucinacion: la model card no incluye analisis de sesgos, evaluaciones de seguridad ni tasas de alucinacion.
- Idiomas y contexto desconocidos: al no publicarse lista de idiomas ni longitud de contexto, no es posible garantizar comportamiento en castellano ni conversaciones largas.
- Traccion comunitaria minima: 56 descargas y 0 likes en el momento de la consulta, sin pipeline de Hugging Face asignado.
- Generacion de texto no verificada: aunque el paquete es `llm_vlm`, la documentacion describe sobre todo el framework de enrutado y los puentes, no las capacidades concretas de generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomGradient/Gemma-4-Chronos-E4B-VLM-4bit
- Perfil del autor: https://huggingface.co/AtomGradient
- Ficheros de licencia (relativos al repositorio): LICENSE, NOTICE.md, LICENSE-weights.txt
- Documentacion de las librerias: no disponible
- Paper, blog, demo o repositorio adicional: no disponible
