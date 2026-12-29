# AtomGradient/Qwen3.5-Chronos-4B-OpenVINO-INT4

## Resumen

Qwen3.5-Chronos-4B-OpenVINO-INT4 es un paquete de modelo para inferencia en dispositivo (on-device) publicado por el usuario AtomGradient el 15 de diciembre de 2026, con ultima actualizacion el 28 de diciembre del mismo ano. Se presenta como una exportacion cuantizada en INT4 y empaquetada en formato OpenVINO de un modelo de 4B parametros de la familia Qwen3.5, integrada en el runtime Chronos v0.8.0. El paquete incluye un "role-manifold bridge" firmado de 256 dimensiones orientado a aprendizaje continuo (continual-learning).

El modelo esta pensado para ejecucion local en multiples backends: Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD, con enrutamiento automatico que el autor declara inferior a 2 ms y arbitraje de "Tier-2 VSP1" sin texto. Por el sufijo del nombre y el tamano del repositorio (3,6 GB), el formato de pesos es OpenVINO INT4, no safetensors ni GGUF.

La licencia es el principal punto atencion: se distribuye bajo MITNC-1.1 (MIT + clausula "No Capture") con un addendum "No Claude", que prohibe explicitamente el uso por parte de Anthropic, PBC, Claude, Claude Code, ClaudeBot y laboratorios con restricciones asimetricas de investigacion. Se trata de una licencia source-available, no OSI open source, con terminos heredados del modelo base recogidos en NOTICE.md y LICENSE-weights.txt. El modelo tiene 53 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada |
| Parametros totales | 4B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 |
| Idiomas soportados | no disponible |
| Licencia | mitnc-1.1-no-claude (MIT + No Capture + No Claude; source-available, no OSI) |
| Formato de pesos | OpenVINO INT4 (packaged); se mencionan bridges `.v9rk` y `.v9pp` firmados |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base (si es transformer denso, MoE, hibrido u otra), ni el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El nombre indica que deriva de Qwen3.5 y que tiene 4B parametros.

Lo que si describe el autor es la capa de despliegue: un paquete `llm` "lockless" combinado con un "signed 256d continuous role-manifold bridge" para Chronos v0.8.0. El sistema ofrece enrutamiento automatico entre backends (Apple Metal, CUDA, OpenVINO, Vulkan, CPU SIMD) en menos de 2 ms, arbitraje de Tier-2 mediante `VSP1` sin texto y un mecanismo de relay "Path B". La etiqueta `continual-learning` sugiere que el paquete esta orientado a actualizacion continua del modelo, aunque no se aportan detalles del metodo.

## Capacidades

- Generacion de texto auto-regresiva (capacidad implicita en un LLM de la familia Qwen3.5; no detallada en la informacion disponible).
- Ejecucion local en dispositivo (on-device) en Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD.
- Enrutamiento automatico de backend con latencia declarada inferior a 2 ms.
- Integracion con aprendizaje continuo (continual-learning) mediante el "role-manifold bridge" de 256 dimensiones.
- Arbitraje de Tier-2 "VSP1" en modo sin texto.
- Soporte de relay "Path B" (sin mas detalle).
- Capacidades de codigo, matematicas, vision, tool calling, agentes, multilingue o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en dispositivo de un LLM de 4B: el paquete cuantizado en INT4 cabe en el repositorio de 3,6 GB, lo que permite ejecutarlo en portatiles y estaciones de trabajo sin GPU dedicada de datacenter mediante OpenVINO o CPU SIMD.
- Aplicaciones en tiempo real con Apple Silicon: el enrutamiento automatico hacia Apple Metal y la latencia declarada inferior a 2 ms facilitan integrar el modelo en apps nativas de macOS con respuesta percibida como inmediata.
- Pipelines heterogeneos: el soporte de CUDA, Vulkan, OpenVINO y CPU SIMD permite seleccionar el backend segun el hardware disponible en cada despliegue sin cambiar el codigo de la aplicacion.
- Escenarios de investigacion sobre aprendizaje continuo: el "role-manifold bridge" firmado y las etiquetas `chronos` y `continual-learning` apuntan a experimentos de actualizacion incremental del modelo en produccion.
- Prototipos de agentes locales: modelos de 4B son un tamano tipico para asistentes personales on-device; el enrutamiento automatico simplifica la portabilidad entre backends.
- Evaluacion de runtimes alternativos: util para comparar Chronos v0.8.0 frente a vLLM, llama.cpp u Ollama en el mismo modelo base, aunque el formato OpenVINO INT4 limita esa comparacion directa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una latencia de enrutamiento automatico inferior a 2 ms; no hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia de generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 3,6 GB, coherente con un modelo de 4B en INT4 (unos 2 a 2,5 GB de pesos mas overhead).
- GPU recomendadas: el paquete soporta Apple Metal, CUDA, Vulkan y CPU SIMD, pero no se enumeran modelos concretos (H100, RTX 4090, etc.).
- Cabida en GPU consumer: probable por el tamano (4B en INT4), pero no confirmado en la informacion disponible.
- Opciones de despliegue: Chronos v0.8.0 (`chronos-learn==0.8.0`, `chronos-infer==0.8.0`) con backend OpenVINO; no se mencionan vLLM, llama.cpp ni Ollama, y el formato OpenVINO INT4 no es compatible directamente con ellos sin conversion.
- Latencia y throughput estimados: solo se reporta la latencia del enrutador automatico (<2 ms); no hay datos de generacion.

## Comparativa con modelos similares

No disponible en la informacion proporcionada. No se citan modelos comparables ni resultados de evaluacion que permitan establecer una comparativa con alternativas de la misma familia o tamano.

## Limitaciones y advertencias

- Licencia restrictiva: MITNC-1.1 + No Claude es source-available, no OSI open source. Prohibe explicitamente su uso por Anthropic, PBC, Claude, Claude Code, ClaudeBot y laboratorios con restricciones asimetricas o "VIP gating". Revisar LICENSE, NOTICE.md y LICENSE-weights.txt antes de uso comercial.
- Terminos heredados del modelo base: se conservan las condiciones del modelo original de Qwen3.5; el uso comercial puede estar sujeto a requisitos adicionales que no se detallan.
- Informacion tecnica escasa: no hay datos de arquitectura, contexto, idiomas, entrenamiento ni benchmarks; no es posible evaluar calidad sin pruebas propias.
- Formato propietario: los pesos en OpenVINO INT4 y los bridges `.v9rk`/`.v9pp` firmados requieren el runtime Chronos, lo que limita la portabilidad a vLLM, llama.cpp u otros.
- Adopcion muy baja: 53 descargas y 0 likes; no hay evidencia de validacion comunitaria.
- Riesgo de alucinacion y sesgos: no documentados en la model card; deberian asumirse los habituales de un LLM cuantizado a INT4.
- No se especifica el pipeline en Hugging Face (`pipeline: no disponible`), lo que puede indicar metadatos incompletos o un paquete no orientado al uso estandar con `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-4B-OpenVINO-INT4
- Paquetes de runtime: `chronos-learn==0.8.0` y `chronos-infer==0.8.0` (instalables via `python -m pip install`)
- Licencia y atribucion: LICENSE, NOTICE.md y LICENSE-weights.txt dentro del repositorio del modelo (enlaces relativos; no se proporcionan URL absolutas)
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada
