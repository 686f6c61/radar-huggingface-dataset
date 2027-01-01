# kataguru/Mistral-5-Nano-95B-Basalt

## Resumen

Mistral-5-Nano-95B-Basalt es un modelo multimodal de tipo imagen-texto a texto publicado por kataguru, derivado del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` y distribuido en un contenedor propio con extensión `.basalt` (56 GiB en disco, 59,4 GB de tamaño total del repositorio). Emplea una arquitectura Mixture of Experts (MoE) con 512 expertos y aproximadamente 7.000 millones de parámetros activos, junto con un encoder de visión nativo y una cabeza de decodificación especulativa MTP (multi-token prediction).

El modelo está optimizado para ejecutarse en hardware de consumo de gama alta: con 48 GB de VRAM (por ejemplo, una RTX 5070 Ti y dos RTX 5060 Ti) alcanza entre 170 y 211 tokens por segundo con una ventana de contexto práctica de 131k a 256k tokens. Su propuesta diferencial es incluir un runtime empaquetado, el Basalt Cockpit v2, con controles experimentales de ajuste del enrutador de expertos (los presets «Max» al 15 % y «Prose» al 75 %) que modifican el comportamiento del modelo sin reentrenarlo.

Es relevante ahora porque demuestra que un MoE de casi 100.000 millones de parámetros totales puede desplegarse íntegro en un equípo de escritorio con 48 GB de VRAM, manteniendo contexto largo, visión y decodificación especulativa en un único archivo de pesos, algo poco habitual en esta categoría de tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con enrutador latente, vision encoder nativo y cabeza MTP de decodificación especulativa |
| Parametros totales | 95B (según nomenclatura del modelo; no se detalla el desglose) |
| Parametros activos | ~7B (A7B), con 512 expertos y 0 % de pruning |
| Longitud de contexto | Hasta 256K tokens (práctica: 131k en 48 GB de VRAM, 256k completa con 64 GB o más) |
| Tipos de cuantizacion | El contenedor `.basalt` se distribuye en formato propio; KV cache en FP8. Existe una variante GGUF separada (`kataguru/Mistral-5-Nano-95B-QuantWise-v4.1-GGUF`) |
| Idiomas soportados | Inglés, finlandés, alemán, francés, italiano y multilingüe |
| Licencia | `mistral-5-ecosystem-open-weight-license` (licencia «other» con condiciones propias) |
| Formato de pesos | `.basalt` (contenedor propio de 56 GiB); GGUF disponible en repositorio aparte |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture of Experts con enrutador latente, 512 expertos y alrededor de 7.000 millones de parámetros activos por token, sin poda de expertos (0 % de pruning). Incorpora un encoder de visión nativo que permite entrada de imagen y texto, y una cabeza MTP para decodificación especulativa, con tasas de aceptación declaradas del 58 al 78 % en inglés y código. El modelo deriva del base `mistralai/NemoChonk-Nano-95B-A7B-Preview` y se distribuye cuantizado respecto a este.

La card menciona controles experimentales de inferencia sobre el enrutador: los presets «Max» (15 %) y «Prose» (75 %) ajustan parámetros como `T_rtr`, `G_rtr` y `J_rtr`, con una ganancia de enrutador compensada por norma (`G_rtr`) que evita la reducción de norma de la rama enrutada al elevar `T_rtr`. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí se menciona `reasoning_effort` como parámetro de inferencia y una compuerta de medición con las etiquetas think en modo razonamiento.

## Capacidades

- Generación de texto y razonamiento de largo alcance (GPQA-Diamond 198 con un 84,34 % de acierto en modo «Max»).
- Comprensión de imágenes: pipeline `image-text-to-text` con encoder de visión nativo.
- Generación de código y tareas STEM, con ajuste de esfuerzo de razonamiento (`reasoning_effort`).
- Decodificación especulativa MTP para reducir la latencia de generación (hasta 211 tokens por segundo en tres GPU Blackwell).
- Escritura creativa y prosa literaria, potenciada con el preset «Prose» (riqueza léxica MATTR-50 de 0,908 a 0,946 en sondas en finlandés e inglés).
- Multilingüismo en inglés, finlandés, alemán, francés e italiano.
- Escritura con restricciones (tareas deterministas de reglas en inglés y finlandés).
- No se indica soporte explícito de tool calling ni de agentes en la información disponible.

## Casos de uso

- Asistente de uso diario en escritorio con GPU de consumo: el modelo cabe en 48 GB de VRAM y sostiene 170 a 211 tokens por segundo, lo que permite conversaciones interactivas con contexto de 131k a 256k tokens sin depender de la nube.
- Análisis de documentos extensos con imágenes: informes, contratos o diapositivas de cientos de páginas pueden procesarse de una sola pasada gracias a la ventana de 256K tokens y a la entrada de imagen.
- Generación de código en pipelines locales: el modo «Max» al 15 % está orientado a código y STEM, y el contenedor `.basalt` puede cargarse directamente con el runtime upstream `jesdga95/basalt` v0.11.0+ para integrarlo en herramientas de desarrollo.
- Escritura creativa y narrativa multilingüe: el preset «Prose» al 75 % con `reasoning_effort = low` produce prosa más rica en finlandés e inglés manteniendo unos 170 tokens por segundo; útil para generación de relatos y guiones.
- Evaluación lingüística en finlandés: los datos del modelo sobre Kotus-Unseen-200 (74,5 %) lo hacen adecuado para pruebas de comprensión y generación en finlandés, un idioma con pocos modelos de este tamaño.
- Investigación sobre enrutamiento de expertos: los sliders manuales (`T_rtr`, `G_rtr`, `J_rtr`, `T_think`, `T_answer`) y el bloqueo persistente permiten experimentación reproducible con A/B testing sobre el comportamiento del MoE sin reentrenar pesos.
- Despliegue en laboratorio con múltiples GPU de consumo: el gradiente de hardware documentado (16 GB + 2×16 GB) sirve como referencia para montajes de bajo presupuesto con visión y contexto largo.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en una configuración de una RTX 5070 Ti 16 GB y dos RTX 5060 Ti 16 GB, con KV en FP8 y decodificación greedy determinista (`T = 0.0`) salvo indicación contraria:

| Benchmark | Condiciones | Resultado |
|---|---|---:|
| GPQA-Diamond 198 | `effort = low`, `max_tokens = 4096`, 198 preguntas | 80,81 % (0 %) → 84,34 % (167/198, «Max» 15 %) |
| Kotus-Unseen-200 | `effort = none`, `seed = 42`, 200 tareas | 74,5 % (149/200, 0 CJK) |
| Escritura con restricciones | 20 tareas EN+FI × 4 semillas | 31,25 % (0 %) → 38,75 % («Max» 15 %) |
| Prosa literaria (MATTR-50) | Finlandés e inglés, `effort = low` | 0,837 (0 %) → 0,908–0,946 («Prose» 75 %) |
| Throughput en vivo | MTP activo, 0 % frente a 15 % | 179,4 → 211,3 tok/s |

La card indica además significación estadística de McNemar con p = 0,118 para la mejora en GPQA y una tasa de acierto en VRAM del 91 al 96 %. No se han publicado resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM: el archivo `.basalt` ocupa 56 GiB en disco. Con 48 GB de VRAM y 32 GB o más de RAM se usan unos 42 GiB de VRAM y 14 GiB de RAM, con unos 6 GiB de KV cache disponible en FP8 y contexto práctico de 131k a 256k.
- Con 64 GB de VRAM (por ejemplo, 2× RTX 5090) el modelo entra casi al completo y permite contexto de 256k con unos 8 GiB de KV.
- Con 96 GB de VRAM (por ejemplo, RTX PRO 6000) sobran unos 40 GiB para KV cache.
- El modelo no cabe en una única GPU de consumo de 16 o 24 GB; la configuración mínima documento es de 48 GB repartidos entre tres GPU Blackwell de 16 GB.
- Despliegue: runtime Basalt Cockpit v2 empaquetado (Linux x86_64, licencia MIT) y runtime upstream `jesdga95/basalt` v0.11.0+. Para `llama.cpp` o LM Studio existe la variante GGUF en repositorio aparte.
- Rendimiento: 179,4 tok/s con el preset base y 211,3 tok/s con «Max» al 15 %, con MTP activo. La latencia no se detalla por separado.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| Mistral-5-Nano-95B-Basalt | 95B / ~7B (512 expertos) | Hasta 256K | mistral-5-ecosystem-open-weight-license | Visión nativa, MTP, contenedor `.basalt`, controles de enrutador experimentales |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (modelo base) | 95B / ~7B | No disponible | No disponible | Misma arquitectura base; el Basalt es una versión cuantizada con runtime y controles |
| `kataguru/Mistral-5-Nano-95B-QuantWise-v4.1-GGUF` | 95B / ~7B | No disponible | No disponible | Variante GGUF para `llama.cpp` y LM Studio |
| Otros híbridos MoE de 220B a 685B | 220–685B | No disponible | No disponible | La card indica que son unas 5 veces más lentos en el mismo escritorio; sin datos verificables adicionales |

No se dispone de datos de benchmarks públicos de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento se limita al throughput declarado por el autor.

## Limitaciones y advertencias

- La licencia `mistral-5-ecosystem-open-weight-license` no es una licencia open source estándar; es necesario revisar `LICENSE.md` antes de cualquier uso comercial o de redistribución.
- Riesgo de alucinación no cuantificado en la card; los benchmarks de razonamiento en GPQA son de opción múltiple y no miden tasas de error factual.
- En prosa no inglesa la propia card advierte de posibles fugas de palabras en inglés (por ejemplo, en finlandés); sugiere ajustar `T_ans` entre 0,78 y 0,85 en modo manual.
- Los presets «Max» y «Prose» se describen como experimentales y los resultados creativos varían entre ejecuciones; no hay garantía de reproducibilidad con temperatura no nula.
- La ganancia en GPQA-Diamond (p = 0,118) no alcanza significación estadística convencional con la muestra de 198 preguntas.
- La ventana de 256K solo es alcanzable con 64 GB o más de VRAM; con 48 GB el límite práctico baja a 131k.
- El runtime incluido es solo para Linux x86_64; no se documenta soporte para macOS, Windows nativo ni ARM.
- No se describe soporte de tool calling ni de uso agéntico; la ausencia de datos al respecto debe tratarse como carencia no verificada.
- Los datos de rendimiento proceden de pruebas del autor sin replicación independiente.
- La fecha de creación del repositorio y el número de descargas (0) hacen que no exista todavía validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Mistral-5-Nano-95B-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante GGUF: https://huggingface.co/kataguru/Mistral-5-Nano-95B-QuantWise-v4.1-GGUF
- Runtime upstream Basalt: https://github.com/jesdga95/basalt
- Licencia: `LICENSE.md` en el propio repositorio de Hugging Face
- Papers, blogs y demos: no disponibles
