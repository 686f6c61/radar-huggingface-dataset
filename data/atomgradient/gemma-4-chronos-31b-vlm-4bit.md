# AtomGradient/Gemma-4-Chronos-31B-VLM-4bit

## Resumen

Gemma-4-Chronos-31B-VLM-4bit es un paquete de pesos cuantizados a 4 bits publicado por AtomGradient el 17 de diciembre de 2026, derivado de la familia Gemma 4 de Google y presentado como un modelo multimodal (`llm_vlm`) de 31B de parametros en el nombre del repositorio, empaquetado junto con los llamados "puentes de manifold" firmados (`.v9rk` / `.v9pp`) del framework Chronos v0.8.0. El autor lo orienta a despliegue "on-device" y a aprendizaje continuo, con enrutado automatico de backend (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`) declarado por debajo de 2 ms.

El modelo no se publica como una model card tecnica convencional: el README describe un paquete de software (dependencias `chronos-learn==0.8.0` y `chronos-infer==0.8.0`, descarga via `hf download`) mas que las caracteristicas del modelo base. No se documentan datos de entrenamiento, conjunto de benchmarks, idiomas soportados ni proceso de alineacion, por lo que muchas especificaciones de esta ficha quedan como no disponibles.

Es relevante ahora principalmente por su licencia atipica (`MITNC-1.1` con addendum "No Claude", que prohibe de forma explicita el uso por Anthropic PBC, Claude, Claude Code, ClaudeBot y laboratorios con restricciones asimetricas de investigacion) y por su propuesta de un runtime propio para ejecutar un VLM de 31B en hardware heterogeneo, incluido CPU con SIMD. El repositorio tiene 18,5 GB y, en el momento de la consulta, 50 descargas y 0 "likes".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma detallada; el autor indica `llm_vlm` (modelo de lenguaje y vision) de la familia Gemma 4, sin especificar transformer, MoE ni hibrida |
| Parametros totales | 31B segun el nombre del repositorio; el recuento de parametros de Hugging Face aparece sin verificar |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (unica variante publicada en este repositorio) |
| Idiomas soportados | No disponibles |
| Licencia | `mitnc-1.1-no-claude` (MIT + No Capture & No Claude License, `SPDX-License-Identifier: LicenseRef-MITNC-1.1-NoClaude`); los terminos de los pesos base se conservan en `LICENSE-weights.txt` y `NOTICE.md` |
| Formato de pesos | `safetensors` (tags del repositorio); el paquete incluye puentes de manifold firmados `.v9rk` y `.v9pp` |

Otros datos del repositorio: ID `AtomGradient/Gemma-4-Chronos-31B-VLM-4bit`, tamano 18,5 GB, etiquetas `safetensors`, `gemma4`, `chronos`, `on-device`, `continual-learning`, `llm_vlm`, `4-bit`, `region:us`, pipeline no disponible.

## Arquitectura y entrenamiento

El README no describe la arquitectura interna del modelo base mas alla de identificarlo como `llm_vlm` de la familia Gemma 4 y etiquetarlo como cuantizado a 4 bits. La parte diferenciadora documentada es el empaquetado Chronos v0.8.0: un "lockless model package" que incluye un puente de manifold de roles continuo de 256 dimensiones (`256d`) firmado, con enrutado automatico `AUTO` entre backends (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`) declarado en menos de 2 ms, arbitraje Tier-2 `VSP1` sin texto ("zero-text") y reles Path B. Se proporcionan dos librerias de Python versionadas en paralelo: `chronos-learn==0.8.0` y `chronos-infer==0.8.0`.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO, el proceso de cuantizacion a 4 bits ni las tecnicas de optimizacion (por ejemplo, decodificacion especulativa o atencion lineal). Las afirmaciones de latencia y enrutado proceden del README del autor y no van acompanadas de metodologia, hardware de referencia ni reproducibilidad publicada.

## Capacidades

- Generacion de texto y procesamiento multimodal (etiqueta `llm_vlm`), con entrada de vision segun indica la clasificacion del propio autor.
- Ejecucion "on-device" mediante el runtime Chronos, con seleccion automatica de backend entre Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD.
- Aprendizaje continuo, segun la etiqueta `continual-learning` del repositorio; no se detalla el mecanismo ni si requiere el paquete `chronos-learn`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el repositorio no declara idiomas).
- Modo de razonamiento explicito (thinking mode): no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU consumer: el paquete a 4 bits (18,5 GB en disco) permite cargar un VLM de 31B en equipos con una unica GPU de gama alta, usando el backend CUDA o Apple Metal seleccionado por el enrutador `AUTO`.
- Clasificacion y descripcion de imagenes en entornos sin conexion: al ser un `llm_vlm` empaquetado con runtime propio, se puede integrar en procesos locales de etiquetado o extraccion de informacion de capturas y documentos escaneados donde no se permite enviar datos a la nube.
- Prototipado de flujos de aprendizaje continuo: la combinacion de `chronos-learn` con la etiqueta `continual-learning` apunta a experimentos de ajuste incremental sobre datos propios; util para investigacion academica que necesite adaptar el modelo sin depender de infraestructura de terceros.
- Despliegue en infraestructura heterogenea: el soporte declarado de OpenVINO, Vulkan y CPU SIMD permite servir el modelo en servidores sin GPU o con hardware Intel, no solo en CUDA, reduciendo el coste frente a despliegues exclusivamente en A100/H100.
- Evaluacion comparativa de runtimes alternativos: el repositorio puede usarse como banco de pruebas para medir el enrutado `AUTO` (< 2 ms declarado) y el arbitraje `VSP1` frente a vLLM, llama.cpp u Ollama al servir un VLM cuantizado a 4 bits.
- Escenarios con restricciones de licencia por proveedor: el addendum "No Claude" y las exclusiones de la licencia `MITNC-1.1` lo hacen apto para organizaciones que quieran vetar el uso del modelo por parte de determinados actores o dentro de herramientas asociadas a Anthropic; conviene validar con el departamento legal que las clausulas son aplicables engastadas en su uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 18,5 GB de peso en disco en formato 4 bits, la carga completa requiere del orden de esos 18,5 GB de memoria mas la sobrecarga de KV cache y activaciones, cantidad que no se puede precisar porque no se documenta la longitud de contexto.
- GPU recomendadas: no disponibles en la model card. El autor declara soporte para CUDA (sin especificar generaciones), Apple Metal, OpenVINO, Vulkan y CPU SIMD.
- Compatibilidad con GPU consumer: no confirmada. Si los 18,5 GB son cifra de pesos (mas cache y activaciones), cabria en GPUs con 24 GB como la RTX 4090, pero no hay dato de VRAM publicado que lo verifique.
- Opciones de despliegue: `chronos-infer==0.8.0` (backend propio) con `chronos-learn==0.8.0`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles salvo la afirmacion del autor de enrutado `AUTO` inferior a 2 ms entre backends, que no mide generacion de tokens y carece de hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-Chronos-31B-VLM-4bit (AtomGradient) | 31B segun nombre (sin verificar) | No disponible | No disponible | MITNC-1.1 + No Claude (source-available) | Hugging Face, 18,5 GB |
| Gemma 4 base (Google) | No disponible | No disponible | No disponible | Terminos de pesos indicados en `LICENSE-weights.txt`, no especificados | No especificada en la informacion recibida |
| Otros VLM 4-bit de ~30B | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos suficientes en la informacion proporcionada para establece comparativas cuantitativas con alternativas concretas; las unicas referencias identificables son los terminos de pesos de la familia Gemma 4 heredados por este paquete.

## Limitaciones y advertencias

- Ausencia de model card tecnica: no se documentan datos de entrenamiento, idiomas, contexto, benchmarks ni proceso de alineacion, por lo que no es posible evaluar fiabilidad, sesgos ni rendimiento antes de desplegar.
- Riesgo de alucinacion: no evaluable con la informacion disponible; sin benchmarks publicados no hay evidencia de control de factualidad.
- Licencia restrictiva y no estandar: `MITNC-1.1 + No Claude` es "source-available", no OSI open source, y excluye de forma explicita a Anthropic PBC, Claude, Claude Code, ClaudeBot y laboratorios con "asymmetric research restriction or VIP gating". Requiere revision legal antes de uso comercial o corporativo, y las definiciones exactas de "Excluded Parties" quedan en el fichero `LICENSE`, no en la model card.
- Terminos heredados del modelo base: el uso de los pesos esta sujeto adicionalmente a `LICENSE-weights.txt` y `NOTICE.md`, no reproducidos en la informacion recibida.
- Dependencia de un runtime propio y minoritario: requiere `chronos-learn==0.8.0` y `chronos-infer==0.8.0`, sin integracion documentada con ecosistemas estandar como transformers, vLLM o llama.cpp, lo que dificulta el despliegue en produccion.
- Adopcion muy baja: 50 descargas y 0 "likes" en el momento de la consulta, sin senales de validacion independiente por parte de la comunidad.
- Recuento de parametros sin verificar: el "31B" procede del nombre del repositorio; no se debe derivar de el ni el tamano real ni la VRAM necesaria.
- Formato de cuantizacion no detallado: "4-bit" no especifica esquema (GPTQ, AWQ, NF4 u otro) ni si los pesos de vision estan cuantizados, lo que impide predecir perdida de calidad.
- Riesgos de terminologia no estandar en la documentacion del autor: conceptos como "puentes de manifold firmados", "arbitraje VSP1" o "Path B relay" no tienen definiciones verificables fuera del propio repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Gemma-4-Chronos-31B-VLM-4bit
- Licencia (referenciada en la model card): `LICENSE` en el repositorio de Hugging Face (no se proporciona URL completa)
- Atribucion de pesos upstream: `NOTICE.md` y `LICENSE-weights.txt` en el repositorio de Hugging Face (no se proporcionan URL completas)
- Paquetes Python mencionados: `chronos-learn==0.8.0` y `chronos-infer==0.8.0` (no se proporcionan URL de indice de paquetes)
- No se han encontrado en la informacion disponible papers, blogs, repositorios de GitHub ni demos adicionales.
