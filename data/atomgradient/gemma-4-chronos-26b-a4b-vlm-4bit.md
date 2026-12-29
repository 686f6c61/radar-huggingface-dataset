# AtomGradient/Gemma-4-Chronos-26B-A4B-VLM-4bit

## Resumen

Gemma-4-Chronos-26B-A4B-VLM-4bit es un paquete de modelo multimodal (texto e imagen, etiquetado como `llm_vlm`) derivado de la familia Gemma 4, publicado por AtomGradient y cuantizado a 4 bits. El nombre sugiere un modelo base de 26 000 millones de parametros con aproximadamente 4000 millones activos (patron tipico de arquitectura MoE), aunque el autor no detalla la arquitectura ni confirma el alcance del recuento de parametros, por lo que los tamanos deben considerarse no verificados.

Su rasgo diferencial no es el modelo en si, sino la capa de orquestacion que lo acompana: un puente continuo de rol (`256d`) firmado en formato `.v9rk` / `.v9pp` para el runtime Chronos v0.8.0, que ofrece enrutado `AUTO` en menos de 2 ms sobre `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN` y `CPU_SIMD`, ademas de una capa de arbitraje `VSP1` sin texto y un mecanismo de relego "Path B". El paquete se orienta a inferencia en dispositivo y aprendizaje continuo.

Es relevante porque combina una cuantizacion agresiva (4 bits) con una infraestructura de despliegue portable entre aceleradores, algo poco comun en modelos de este tamano. No obstante, la informacion publicada es escasa en aspectos criticos (contexto, idiomas, benchmarks) y la licencia `MITNC-1.1-no-claude` no es OSI Open Source, con exclusiones nominales de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `llm_vlm`; el nombre sugiere MoE tipo A4B, no confirmado) |
| Parametros totales | 26B segun el nombre del modelo (recuento sin verificar; no inferible del tamano de pesos) |
| Parametros activos | A4B segun el nombre, aprox. 4B (no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (`4bit`); no se detallan esquemas (GPTQ, AWQ, NF4, etc.) |
| Idiomas soportados | no disponible |
| Licencia | `mitnc-1.1-no-claude` (`LicenseRef-MITNC-1.1-NoClaude`; licencia de codigo abierto de fuente disponible, no OSI) |
| Formato de pesos | safetensors; artefactos adicionales `.v9rk` / `.v9pp` firmados |

## Arquitectura y entrenamiento

El paquete parece ser una adaptacion de un modelo base Gemma 4 multimodal (lenguaje y vision) con parametros cuantizados a 4 bits, complementada con un "puente de manifold de rol continuo" de 256 dimensiones (`256d`) firmado y empaquetado como artefactos `.v9rk` / `.v9pp`. Segun la model card, este puente funciona como el mecanismo que permite al runtime Chronos v0.8.0 enrutar peticiones entre backends en menos de 2 ms, con una capa de arbitraje denomanda `VSP1` que opera sin texto y un flujo de relego denominado "Path B".

La model card no ofrece informacion sobre la arquitectura interna del transformer, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF, DPO u otras fases de alineacion. Tampoco se documentan innovaciones tecnicas mas alla de la propia capa Chronos y la cuantizacion a 4 bits. La etiqueta `continual-learning` sugiere que el modelo o su runtime estan pensados para actualizacion continua, pero no se detalla el procedimiento.

## Capacidades

- Generacion de texto multimodal (pipeline declarado `llm_vlm`), lo que implica soporte de entrada de imagen y texto, aunque no se especifican tareas de vision concretas.
- Etiquetado como apto para "on-device", es decir, despliegue local en dispositivos con aceleracion variada.
- Enrutado automatico entre backends (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`) mediante el runtime Chronos con latencia de enrutado declarada inferior a 2 ms.
- Arbitraje `VSP1` sin texto y mecanismo de relego "Path B" integrados en el paquete.
- Capacidades de aprendizaje continuo por etiqueta y por diseno del runtime Chronos (`continual-learning`), sin metodologia detallada.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingues: no disponible en la informacion publicada.

## Casos de uso

- Asistente multimodal local en estaciones de trabajo macOS con Apple Silicon: el runtime Chronos enruta a `APPLE_METAL` y el modelo 4 bits cabe en equipos de gama alta, permitiendo consultas de texto e imagen sin enviar datos a la nube.
- Despliegue en servidores con CUDA y aceleracion de inferencia: el enrutado `AUTO` debe seleccionar la ruta CUDA automaticamente, simplificando la integracion en pipelines existentes.
- Inferencia en dispositivos perifericos con Vulkan u OpenVINO: para portatiles y equipos con GPU integrada que no tienen CUDA, el soporte de `VULKAN` y `OPENVINO` reduce la dependencia de frameworks especificos.
- Prototipos de aprendizaje continuo: la etiqueta `continual-learning` y el runtime `chronos-learn` permiten experimentar con actualizacion incremental del modelo en investigacion aplicada, siempre que se valide la metodologia no documentada.
- Escenarios de privacidad estricta: la ejecucion on-device evita transmitir documentos o imagenes a terceros, algo relevante en entornos sanitarios o juridicos.
- Evaluacion comparativa de cuantizacion 4 bits: util para equipos que miden perdida de calidad frente al modelo base en tareas de vision-lenguaje, con el caveat de que no hay benchmarks publicados.
- Integracion en pipelines de arbitraje de peticiones: la capa `VSP1` sin texto y el relego "Path B" pueden emplearse en sistemas que requieran separar decision de enrutado de contenido, aunque su semantica no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el tamano del repositorio es de 30,8 GB, lo que da una cota superior de almacenamiento, pero el autor advierte que no se debe inferir el tamano de pesos ni la VRAM a partir del recuento de parametros.
- GPU recomendadas: no disponibles; el runtime declara soporte para `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN` y `CPU_SIMD`.
- Cabe en GPU de consumo: no se puede confirmar sin datos de VRAM real; el repo de 30,8 GB sugiere que la descarga y el almacenamiento son significativos incluso en cuantizacion 4 bits.
- Opciones de despliegue: el paquete esta disenado para `chronos-infer==0.8.0` y `chronos-learn==0.8.0` (instalables via pip). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se declara una latencia de enrutado inferior a 2 ms; no hay datos de latencia de generacion ni de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados (contexto, benchmarks, licencia y disponibilidad de alternativas equivalentes de 26B/A4B multimodales cuantizados a 4 bits) en la informacion proporcionada, por lo que la comparativa se considera no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-Chronos-26B-A4B-VLM-4bit | 26B (no verificado) | no disponible | sin benchmarks | MITNC-1.1 + No Claude | Hugging Face, 52 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia `MITNC-1.1-no-claude` es de fuente disponible, pero no OSI Open Source, y excluye explicitamente a Anthropic, PBC, Claude, Claude Code, ClaudeBot y a laboratorios que practiquen restricciones asimetricas de investigacion. Es necesario revisar `LICENSE`, `NOTICE.md` y `LICENSE-weights.txt` antes de uso comercial o redistribucion.
- El recuento de parametros es no verificado; el propio autor advierte que no se infiera tamano de pesos ni VRAM a partir de el.
- No hay informacion sobre contexto maximo, idiomas soportados, datasets de entrenamiento ni metodologia de alineacion, lo que impide evaluar riesgos de sesgo y alucinacion con rigor.
- La cuantizacion a 4 bits introduce degradacion de calidad respecto al modelo base; no se publican metricas que cuantifiquen dicha perdida.
- El runtime Chronos (v0.8.0) es una dependencia externa con semantica poco documentada (`VSP1`, `Path B`, puente `256d`); su comportamiento en produccion no puede validarse solo con la model card.
- El modelo tiene un historial de uso minimo (52 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la madurez y el soporte comunitario son limitados.
- No se especifican restricciones de uso derivadas del modelo base Gemma 4; deben consultarse los terminos originales en `NOTICE.md` y `LICENSE-weights.txt`.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Gemma-4-Chronos-26B-A4B-VLM-4bit
- Licencia: LICENSE (referenciado en el repositorio)
- Atribucion del modelo base: NOTICE.md (referenciado en el repositorio)
- Terminos de pesos originales: LICENSE-weights.txt (referenciado en el repositorio)
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada
