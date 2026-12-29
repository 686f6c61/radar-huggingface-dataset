# AtomGradient/Qwen3.5-Chronos-4B-VLM-OpenVINO-INT4

## Resumen

Qwen3.5-Chronos-4B-VLM-OpenVINO-INT4 es un paquete de modelo multimodal (`llm_vlm`) cuantizado a INT4 en formato OpenVINO, publicado por AtomGradient el 17 de diciembre de 2026. Deriva de una base Qwen 3.5 de 4 000 millones de parametros y se distribuye junto con un «puente» de manifold continuo de 256 dimensiones firmado (`.v9rk` / `.v9pp`) para el runtime Chronos v0.8.0, con enrutamiento `AUTO` declarado en menos de 2 ms entre backends Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD.

El objetivo del paquete es la inferencia en dispositivo (on-device) con un stack propietario de aprendizaje continuo (`chronos-learn` + `chronos-infer`). No es un checkpoint estandar de transformers: requiere instalar los paquetes del proyecto y descargar el repositorio de 3,9 GB. La model card no documenta datos de entrenamiento, benchmarks, idiomas ni la arquitectura interna mas alla de la etiqueta `qwen3_5`.

Su relevancia es limitada y experimental: 52 descargas y 0 likes en el momento de la consulta, licencia no OSI (MITNC-1.1 con addendum anti-Anthropic) y ausencia total de metricas publicadas. Es un artefacto a evaluar con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `qwen3_5`; el autor no detalla la arquitectura interna) |
| Parametros totales | 4B (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (formato OpenVINO); artefactos adicionales `.v9rk` y `.v9pp` |
| Idiomas soportados | No disponible |
| Licencia | MITNC-1.1 + addendum «No Claude» (`SPDX-License-Identifier: LicenseRef-MITNC-1.1-NoClaude`); source-available, no OSI |
| Formato de pesos | OpenVINO INT4; bridge de manifold firmado `.v9rk` / `.v9pp` |

Otros datos del repositorio: tamano de 3,9 GB, 52 descargas, 0 likes, creado el 2026-12-17 y actualizado el 2026-12-28. No se declara pipeline de Hugging Face.

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura mas alla de las etiquetas `qwen3_5` y `llm_vlm`, que apuntan a una base Qwen 3.5 multimodal de 4B cuantizada a INT4 para el runtime OpenVINO. El autor menciona un «lockless `llm_vlm` model package» y un «signed `256d` continuous role-manifold bridge» para Chronos v0.8.0, con enrutamiento `AUTO` entre Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD en menos de 2 ms, ademas de arbitraje «zero-text Tier-2 `VSP1`» y un mecanismo de «Path B relay». El significado tecnico de ese manifold, del enrutamiento y del arbitraje `VSP1` no se explica en la model card ni aparece documentado en los datos proporcionados.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO o aprendizaje continuo efectivo, ni sobre innovaciones de atencion o decodificacion especulativa. La etiqueta `continual-learning` sugiere que el proyecto incluye esa funcion, pero no se aporta ninguna metrica ni descripcion del mecanismo.

## Capacidades

- Generacion de texto y, por la etiqueta `llm_vlm`, presumiblemente procesamiento de imagenes; no se detallan tareas de vision concretas.
- Soporte de tool calling / function calling: no disponible (no se menciona).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Capacidades multilingues: no disponibles (no se enumeran idiomas).
- Aprendizaje continuo: etiqueta `continual-learning`; el flujo de trabajo depende de `chronos-learn` y `chronos-infer`.
- Enrutamiento entre backends (`APPLE_METAL / CUDA / OPENVINO / VULKAN / CPU_SIMD`) con latencia declarada inferior a 2 ms para la seleccion `AUTO`.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en portatiles con CPU y GPU integrada: la cuantizacion INT4 en OpenVINO y el enrutamiento a CPU SIMD o Apple Metal permiten ejecutar un modelo de 4B sin GPU dedicada, orientado a prototipos de asistencia offline.
- Procesamiento de documentos e imagenes en dispositivo: por su condicion de `llm_vlm`, encaja en pipelines de extraccion de informacion de capturas o escaneos donde no se puede enviar datos a la nube.
- Experimentacion con aprendizaje continuo: el paquete incluye el bridge de manifold y los paquetes `chronos-learn`, lo que permite probar actualizaciones incrementales sobre la base sin reentrenar desde cero, siempre que se valide la calidad del mecanismo.
- Integracion en aplicaciones de escritorio con backend Vulkan: el soporte declarado de Vulkan amplia el despliegue a equipos Windows/Linux sin CUDA, util para demos de chatbots locales.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas para medir el enrutamiento `AUTO` entre CUDA, OpenVINO y CPU SIMD en menos de 2 ms declarados.
- Uso interno en investigacion no restringida por la clausula de partes excluidas: equipos que no sean Anthropic ni laboratorios con gating asimetrico pueden usar el paquete comercialmente segun la licencia MITNC-1.1 con su addendum.

No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni tareas con requisitos de fiabilidad, porque no hay benchmarks, contexto declarado ni garantias de calidad publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,9 GB; con pesos INT4 de un modelo de 4B, la huella de inferencia deberia situarse en el orden de 3-5 GB, aunque no se publica una cifra oficial.
- GPU recomendadas: no disponibles. El autor declara compatibilidad con Apple Metal, CUDA, Vulkan y CPU SIMD via OpenVINO, sin modelos concretos (A100, H100, RTX 4090 u otros).
- GPU de consumo: previsiblemente cabe en GPUs de consumo con 6-8 GB de VRAM por la cuantizacion INT4, pero es una estimacion no confirmada por el autor.
- Opciones de despliegue: `chronos-infer==0.8.0` y `chronos-learn==0.8.0`; OpenVINO como backend principal. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se declara latencia de enrutamiento `AUTO` inferior a 2 ms; no hay cifras de tokens por segundo ni de latencia de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-4B-VLM-OpenVINO-INT4 | 4B | No disponible | MITNC-1.1 + No Claude (no OSI) | OpenVINO INT4 + bridge `.v9rk`/`.v9pp` | 52 descargas, 0 likes |
| Qwen3-VL 4B (familia Qwen 3.5) | ~4B | No disponible en esta ficha | Apache 2.0 tipica de la familia Qwen | Safetensors, GGUF, etc. | Ampliamente distribuido |
| Gemma 3 4B | ~4B | No disponible en esta ficha | Gemma Terms of Use | Safetensors, GGUF | Ampliamente distribuido |
| Phi-4-mini / modelos 4B equivalentes | ~4B | No disponible en esta ficha | MIT o similar | Safetensors, GGUF | Ampliamente distribuido |

La comparativa es cualitativa: no hay datos de benchmarks ni de contexto para el modelo de Chronos, por lo que no se puede afirmar superioridad ni equivalencia frente a las alternativas. La diferencia principal es de licencia y formato: Chronos usa una licencia source-available con exclusión explicita de Anthropic y un stack de inferencia propio, mientras que las alternativas se distribuyen en pesos estandar con licencias permisivas o de terminos conocidos.

## Limitaciones y advertencias

- Ausencia total de benchmarks, contexto declarado e idiomas: no es posible evaluar su calidad frente a la base Qwen 3.5 sin ejecutarlo uno mismo.
- Licencia no OSI (`MITNC-1.1` + addendum): prohbida la captura y el uso por Anthropic, Claude, Claude Code, ClaudeBot y laboratorios con restricciones asimetricas; revisar `LICENSE`, `NOTICE.md` y `LICENSE-weights.txt` antes de uso comercial.
- Dependencia de un runtime propietario (`chronos-learn`, `chronos-infer`) y de un bridge firmado `.v9rk`/`.v9pp`: limita la portabilidad a vLLM, llama.cpp, Ollama u otras herramientas estandar.
- Riesgo de alucinacion: inherente a un modelo de 4B y agravado por la cuantizacion INT4; no hay informacion de mitigaciones.
- Muy baja adopcion (52 descargas, 0 likes, 1 dia de antiguedad del ultimo commit): mantenimiento y soporte comunitario no contrastados.
- Trazabilidad de las afirmaciones del autor («< 2 ms AUTO routing», «zero-text Tier-2 VSP1 arbitration», «Path B relay») no verificable: no hay documentacion tecnica ni articulos que las respalden.
- La mera etiqueta `llm_vlm` no garantiza el soporte de vision: no se indica el codificador de imagen ni tareas evaluadas.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-4B-VLM-OpenVINO-INT4
- Licencia (en el repo): LICENSE
- Atribucion de pesos: NOTICE.md y LICENSE-weights.txt (referenciados en la model card, no se incluyen URL directas)
- Repositorio GitHub de Chronos: no disponible
- Paper o blog del modelo: no disponible
- Demo: no disponible
