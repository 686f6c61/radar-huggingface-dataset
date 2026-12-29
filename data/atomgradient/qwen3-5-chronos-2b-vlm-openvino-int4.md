# AtomGradient/Qwen3.5-Chronos-2B-VLM-OpenVINO-INT4

## Resumen

Qwen3.5-Chronos-2B-VLM-OpenVINO-INT4 es un paquete de modelo `llm_vlm` cuantizado en INT4 con OpenVINO, publicado por el usuario AtomGradient sobre una base Qwen3.5 de 2B parametros y empaquetado dentro del ecosistema Chronos v0.8.0. Segun la model card, el paquete incluye un "bridge" continuo de manifold de roles firmado de 256 dimensiones (`v9rk` / `v9pp`) y enrutamiento `AUTO` entre backends (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`) con latencias declaradas inferiores a 2 ms, asi como arbitraje sin texto ("zero-text Tier-2 VSP1") y relay Path B.

El modelo esta orientado a inferencia on-device y a aprendizaje continuo, con un repositorio de 2,5 GB. La relevancia actual radica en la combinacion de cuantizacion INT4 con formato OpenVINO para despliegue en hardware de consumo y en el enfasis del autor en enrutamiento de baja latencia entre dispositivos. No obstante, la informacion publicada es muy escasa en cuanto a arquitectura, datos de entrenamiento, benchmarks e idiomas, y la licencia es fuente disponible pero no OSI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como `qwen3_5` y `llm_vlm`; se infiere base Qwen3.5 con capacidades de vision-lenguaje, sin detalles publicados) |
| Parametros totales | 2B (segun el nombre del modelo; no se detalla en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (OpenVINO); no se indican otras variantes |
| Idiomas soportados | No disponible |
| Licencia | `mitnc-1.1-no-claude` (MITNC-1.1 + addendum No-Anthropic; fuente disponible, no OSI) |
| Formato de pesos | OpenVINO (INT4); se mencionan artefactos firmados `.v9rk` / `.v9pp` para los bridges de manifold |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento mas alla de las etiquetas `qwen3_5`, `llm_vlm`, `chronos`, `on-device` y `continual-learning`. Por el nombre y las etiquetas se trata de un modelo vision-lenguaje de 2.000 millones de parametros derivado de Qwen3.5, convertido a OpenVINO y cuantizado a INT4. El paquete incorpora componentes propietarios del framework Chronos v0.8.0: un bridge de manifold de roles de 256 dimensiones firmado, enrutamiento `AUTO` entre aceleradores con latencia declarada inferior a 2 ms, arbitraje `VSP1` de Tier 2 sin texto y relay Path B.

No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del modelo base. Tampoco se detalla la metodologia de cuantizacion INT4 (calibracion, precision por capa, etc.).

## Capacidades

- Generacion de texto y capacidades de vision-lenguaje segun la etiqueta `llm_vlm` (sin lista detallada de tareas).
- Enrutamiento `AUTO` entre backends `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN` y `CPU_SIMD` con latencia declarada inferior a 2 ms.
- Arbitraje `VSP1` de Tier 2 sin texto y relay Path B, propios del framework Chronos.
- Bridge de manifold de roles continuo de 256 dimensiones firmado (`.v9rk` / `.v9pp`).
- Aprendizaje continuo, segun la etiqueta `continual-learning`.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Inferencia on-device en portatiles y equipos de sobremesa: el paquete OpenVINO INT4 de 2,5 GB permite ejecutar un VLM de 2B en CPU y GPU integradas mediante los backends `CPU_SIMD` y `OPENVINO`, lo que encaja en escenarios sin conectividad o con requisitos de privacidad.
- Enrutamiento multiacelerador en aplicaciones heterogeneas: el enrutamiento `AUTO` con latencia declarada inferior a 2 ms permite seleccionar `APPLE_METAL`, `CUDA`, `VULKAN` u `OPENVINO` segun el hardware disponible, util en productos distribuidos a usuarios con equipos heterogeneos.
- Procesamiento de imagenes con descripcion textual en local: la etiqueta `llm_vlm` y la cuantizacion INT4 hacen viable la descripcion, etiquetado o extraccion de informacion de imagenes en dispositivos sin GPU dedicada.
- Experimentacion con aprendizaje continuo: la etiqueta `continual-learning` y los bridges de manifold de roles apuntan a pipelines de investigacion que actualizan representaciones de rol o comportamiento sin reentrenar el modelo base.
- Integracion en herramientas de desarrollo de Chronos: el quickstart con `chronos-learn==0.8.0` y `chronos-infer==0.8.0` sugiere uso como modelo de referencia dentro de ese ecosistema para pruebas de arbitraje y relay.
- Prototipado de agentes con arbitraje sin texto: el mecanismo `VSP1` de Tier 2 sin texto puede emplearse en pipelines donde la seleccion de acciones o roles no requiera texto intermedio, reduciendo latencia.
- Evaluacion de licencias restrictivas en I+D: util para equipos que quieran analizar el impacto practico de una licencia fuente disponible con clausulas de exclusion por parte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 2,5 GB de repositorio y pesos INT4, la huella de pesos ronda los 1-1,5 GB, pero el autor no publica cifras de consumo.
- GPU recomendadas: no disponibles; el enrutamiento `AUTO` menciona `CUDA`, `APPLE_METAL` y `VULKAN`, lo que sugiere compatibilidad con GPU NVIDIA, Apple Silicon y GPUs con Vulkan.
- Cabe en GPU de consumo: probablemente si, dado el tamano de 2B en INT4, aunque no se publica la VRAM minima; tambien contempla ejecucion en CPU via `CPU_SIMD` y `OPENVINO`.
- Opciones de despliegue: OpenVINO (formato nativo del paquete), `chronos-infer==0.8.0` y `chronos-learn==0.8.0`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor declara latencia de enrutamiento inferior a 2 ms; no se publican cifras de generacion (tokens/s) ni de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-2B-VLM-OpenVINO-INT4 | 2B | No disponible | No publicado | MITNC-1.1 + No Claude (fuente disponible) | Hugging Face (62 descargas) |
| Qwen3.5 base (2B) | 2B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |
| Otros VLM INT4 OpenVINO de ~2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La documentacion publicada es muy escasa: no hay datos de arquitectura, contexto, idiomas, datos de entrenamiento ni benchmarks, lo que impide evaluar el rendimiento real.
- La licencia `MITNC-1.1-no-claude` es fuente disponible, no OSI Open Source, e incluye exclusiones explicitas a Anthropic, Claude, Claude Code, ClaudeBot y otros actores; conviene revisar `LICENSE`, `NOTICE.md` y `LICENSE-weights.txt` antes de uso comercial o corporativo.
- El paquete depende de librerias especificas del ecosistema Chronos (`chronos-learn==0.8.0`, `chronos-infer==0.8.0`); no se documenta compatibilidad con runtimes estandar como vLLM o llama.cpp.
- La cuantizacion INT4 puede degradar precision en tareas de vision y razonamiento; no se publica evaluacion del impacto de la cuantizacion.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de robustez.
- El enrutamiento inferior a 2 ms se refiere a la seleccion de backend, no a la inferencia completa; no debe interpretarse como latencia de generacion.
- Repositorio con solo 62 descargas y 0 likes; comunidad muy reducida y soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-2B-VLM-OpenVINO-INT4
- Licencia: `LICENSE` dentro del repositorio
- Atribucion de pesos: `NOTICE.md` y `LICENSE-weights.txt` dentro del repositorio
