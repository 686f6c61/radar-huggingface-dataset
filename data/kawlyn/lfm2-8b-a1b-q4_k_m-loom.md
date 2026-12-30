# Kawlyn/lfm2-8b-a1b-q4_k_m-loom

## Resumen

El repositorio `Kawlyn/lfm2-8b-a1b-q4_k_m-loom` es un bundle compilado para el runtime HRX Loom (`v0.3.0`) del modelo Liquid AI LFM2-8B-A1B, en cuantizacion `Q4_K_M` (5,14 GB). No es un modelo entrenado por el autor del repositorio, sino una conversion y compilacion optimizada para GPU AMD de consumo con soporte `@rdna4` y `@rdna3`, verificada en una AMD Radeon RX 9060 XT de 8 GB (`gfx1200`).

El modelo subyacente es una arquitectura Mixture of Experts de Liquid AI con 32 expertos, de los que 1,5B estan activos por token, y 8,34B parametros totales segun los metadatos del Hub. La compilacion anade presets de servicio (`chat` con 16K de contexto y `rows=4`, `chat-8gb` con 8K y `rows=1`) y una plantilla de chat sin modo pensamiento parcheada para buscar paridad exacta con el modelo original.

Su relevancia ahora es de nicho pero concreta: permite ejecutar un MoE de 8B en GPUs AMD consumer bajo el stack Loom (`loom-serve`), con cifras declaradas de 241,2 tok/s en generacion de codigo, 7.775 tok/s de prefill a 1K y 2,25 tok/s/W en una RX 9060 XT de 8 GB. El repositorio tiene 392 descargas, 0 likes y fue creado el 27 de diciembre de 2026, con la ultima actualizacion el mismo dia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (32 expertos) del modelo base LiquidAI/LFM2-8B-A1B; bundle compilado para HRX Loom v0.3.0 |
| Parametros totales | 8.339.930.560 (8,34B) segun metadatos del Hub |
| Parametros activos | 1,5B (un experto activo segun la model card del bundle) |
| Longitud de contexto | 16K con preset `chat` (rows=4); 8K con preset `chat-8gb` (rows=1); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (5,14 GB) |
| Idiomas soportados | no disponible |
| Licencia | other (no se detalla el texto de la licencia en la informacion disponible) |
| Formato de pesos | GGUF compilado en bundle HRX Loom (tag `gguf`, libreria `hrx-loom`); tamano del repo 5,0 GB |

Otros metadatos del Hub: pipeline no disponible, tags `hrx-loom`, `loom`, `loom-serve`, `amdgpu`, `rdna4`, `rdna3`, `rx-9060-xt`, `lemonade`, `lfm2`, `moe`, `endpoints_compatible`, `conversational`; modelo base `LiquidAI/LFM2-8B-A1B`.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mixture of Experts de Liquid AI: 32 expertos con enrutamiento disperso y 1,5B parametros activos por token sobre un total de 8,34B. Esta relacion de activacion (en torno al 18 % de los parametros totales) es lo que permite que un modelo de 8B en cuantizacion `Q4_K_M` mantenga un coste de computo por token mas proximo a un modelo denso de 1,5B, lo que explica las cifras de rendimiento declaradas en GPU consumer.

El bundle no aporta informacion sobre el entrenamiento del modelo base: no se indican tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones de atencion o decodificacion especulativa en la model card del bundle. La unica modificacion tecnica declarada por el autor es el parcheado de la plantilla de chat a una variante "non-thinking" para lograr paridad exacta con el comportamiento del modelo base.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` y el pipeline de chat del bundle confirman soporte de dialogos multi-turno.
- Generacion de codigo: el autor reporta 241,2 tok/s en su benchmark de codigo sobre RX 9060 XT (Loom `@rdna4`).
- Tool calling y JSON estructurado: el informe declarado indica 7/8 en la prueba de JSON/Tools.
- Razonamiento multi-paso y uso como agente: el bundle esta marcado como `endpoints_compatible`, pensado para servirse mediante `loom-serve` como endpoint.
- Recuperacion en contexto largo: 3/3 en la prueba NIAH (needle in a haystack) declarada a 8K de contexto.
- Modo no-pensamiento: la plantilla de chat esta parcheada deliberadamente para desactivar el modo pensamiento y buscar paridad exacta con el original.
- Capacidades multimodales (vision, audio) y cobertura multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con GPU AMD consumer: sirve mediante `loom-serve` con el preset `chat` (16K de contexto) para dialogos multi-turno sin depender de la nube, aprovechando el soporte `@rdna4`/`@rdna3`.
- Generacion de codigo asistida en el editor: los 241,2 tok/s declarados en generacion de codigo sobre RX 9060 XT permiten autocompletado y generacion de funciones con latencia interactiva fuera de GPU NVIDIA.
- Automatizacion de llamadas a herramientas (tool calling): el resultado de 7/8 en JSON/Tools lo hace adecuado para pipelines donde el modelo debe emitir JSON valido y llamar a funciones expuestas por el host.
- Resumen y consulta de documentos de hasta 8K-16K tokens: el 3/3 en NIAH a 8K soporta tareas de extraccion de informacion en contexto medio-largo sin ventana deslizante.
- Prototipado de agentes con restriccion de memoria: el preset `chat-8gb` (8K, `rows=1`) esta disenado para caber en 8 GB de VRAM, lo que permite ejecutar agentes ligeros en tarjetas de gama media.
- Despliegue en entornos de bajos requisitos energeticos: la eficiencia declarada de 2,25 tok/s/W interesa en despliegues con presupuesto de consumo o en cabinas locales de desarrollo.
- Evaluacion y benchmarking de stacks AMD: el bundle incluye un informe interactivo y benchmarks en `lemoncream.paniclab.org`, util para comparar rendimiento de `loom-serve` frente a otros runtimes en la misma GPU.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card del bundle, medidos en una AMD Radeon RX 9060 XT de 8 GB (`gfx1200`) con Loom `@rdna4`. No se proporcionan comparativas con otro hardware ni con otros modelos.

| Metrica | Resultado |
|---|---|
| Generacion de codigo (RX 9060 XT, Loom `@rdna4`) | 241,2 tok/s |
| Eficiencia energetica en generacion de codigo | 2,25 tok/s/W |
| Prefill a 1K de contexto | 7.775 tok/s |
| Usabilidad (agregado del informe) | 15/18 |
| JSON / Tools | 7/8 |
| NIAH a 8K de contexto | 3/3 |

No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 5,14 GB de pesos en `Q4_K_M`, mas overhead de contexto KV; el preset `chat-8gb` (`rows=1`) esta pensado para caber en 8 GB.
- GPU verificada: AMD Radeon RX 9060 XT de 8 GB (`gfx1200`, RDNA 4). La compilacion declara soporte tambien para RDNA 3 (`@rdna3`), pero los benchmarks solo se verifican en la RX 9060 XT.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible; el bundle esta orientado a AMDGPU bajo HRX Loom, no hay datos de rendimiento en NVIDIA.
- Cabe en GPU consumer: si, en la RX 9060 XT de 8 GB con el preset `chat-8gb`; el preset `chat` (`rows=4`, 16K) se ha verificado en el mismo hardware.
- Opciones de despliegue: `loom-serve` (HRX Loom v0.3.0) y el cliente `lemonade` mediante `lemonade pull Kawlyn/lfm2-8b-a1b-q4_k_m-loom`. Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: 241,2 tok/s de generacion y 7.775 tok/s de prefill a 1K en RX 9060 XT con Loom `@rdna4`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kawlyn/lfm2-8b-a1b-q4_k_m-loom | 8,34B | 1,5B | 16K / 8K segun preset | Bundle HRX Loom sobre GGUF Q4_K_M | other | Hub; 392 descargas |
| LiquidAI/LFM2-8B-A1B | 8,34B | 1,5B | no disponible | Pesos originales del modelo base | no disponible | Hub (modelo base declarado) |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa solida que se puede establecer es frente al modelo base `LiquidAI/LFM2-8B-A1B`: comparten parametros y arquitectura, pero el bundle anade cuantizacion `Q4_K_M`, compilacion para RDNA 3/4 y los presets de servicio de HRX Loom, con la contrapartida de un runtime especifico y no estandarizado.

## Limitaciones y advertencias

- Dependencia fuerte del runtime: los pesos son un bundle compilado para HRX Loom `v0.3.0`; no hay evidencia de carga en llama.cpp, Ollama, vLLM o TGI, por lo que el despliegue fuera de Loom no esta garantizado.
- Rendimiento verificado en un unico hardware: RX 9060 XT de 8 GB (`gfx1200`). El soporte para RDNA 3 esta declarado en las etiquetas, pero no hay cifras publicadas para esas tarjetas.
- Contexto practico limitado a 16K en el mejor preset y 8K en el preset de 8 GB; el contexto nativo del modelo base no se documenta.
- Licencia `other` sin texto de licencia incluido en la informacion disponible: es imprescindible consultar los terminos del modelo base `LiquidAI/LFM2-8B-A1B` antes de cualquier uso comercial, ya que las restricciones del bundle dependen de las del original.
- Capacidades multimodales y multilingues no documentadas: la cobertura de idiomas figura como no disponible, por lo que no debe asumirse un rendimiento multilingue fiable en produccion.
- Riesgo de alucinacion y sesgos: no hay informacion proporcionada sobre evaluaciones de sesgo o de seguridad; al tratarse de un MoE de 8B con 1,5B activos, la fiabilidad factual en tareas sin verificacion debe validarse por el usuario.
- La plantilla de chat esta parcheada a modo no-pensamiento: esto puede reducir la calidad en tareas de razonamiento que se beneficien de cadenas de pensamiento.
- Datos de benchmark autoinformados por el autor del bundle y no reproducidos de forma independiente; las metricas de usabilidad (15/18), JSON/Tools (7/8) y NIAH (3/3) provienen de su propio informe.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kawlyn/lfm2-8b-a1b-q4_k_m-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM2-8B-A1B
- Informe interactivo y benchmarks: https://lemoncream.paniclab.org/
- Runtime y cliente mencionados en la model card: `loom-serve` y `lemonade` (sin enlaces directos en la informacion proporcionada)
- Paper, blog tecnico y demo: no disponible
