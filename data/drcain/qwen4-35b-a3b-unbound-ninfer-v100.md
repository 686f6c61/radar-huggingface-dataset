# drcain/Qwen4-35B-A3B-Unbound-NInfer-V100

## Resumen

Qwen4-35B-A3B-Unbound-NInfer-V100 es un artefacto de inferencia cuantizado del modelo Qwen4-35B-A3B-Unbound (v1.2) de nokeep, empaquetado por el usuario drcain en formato nativo NInfer v3 y optimizado específicamente para GPU NVIDIA Tesla V100 de 32 GB (arquitectura Volta, `sm_70`). El modelo base es un fine-tune sin censura del Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, con capacidades multimodales (image-text-to-text).

La relevancia de este artefacto radica en que permite ejecutar un modelo MoE multimodal de 35B en hardware Volta, una generación de GPU que no dispone de soporte nativo para los formatos de cuantización de cuarta generación (NVFP4) ni para las instrucciones de las arquitecturas Blackwell. El autor resuelve esta limitación mediante una receta de cuantización W4A16 (`A16Only`) que ejecuta los expertos MoE en NVFP4 sobre las instrucciones `HMMA.884` de Volta, junto con decodificación especulativa (MTP y DFlash2) y una tabla n-gram PLE de 10 millones de filas alojada en RAM del host.

El paquete incluye un encoder de visión de 27 capas, cabezas de propuesta especulativa y un servidor compatible con las APIs de OpenAI y Anthropic. La licencia es Apache 2.0, aunque el modelo base es un fine-tune sin censura que elimina las capas de seguridad del Qwen4 original, lo que impone advertencias claras para su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con componentes GDN, QSA, HC y MTP; encoder de vision de 27 capas |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 262.144 tokens (`--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados, W4A16 en V100), FP8 row-scaled (`fp8_e4m3fn_row_bf16`), NF4 paged (tabla PLE), q8_g32_fp16, q4/q5/q6_g64_fp16 (encoder de vision), BF16/FP32 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 (`.ninfer`, archivo unico de 31,86 GiB / 34.205.634.564 bytes, 1.361 objetos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-Unbound es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, desarrollado por nokeep como fine-tune sin censura del Qwen4-35B-A3B de Qwen. Incorpora componentes arquitectónicos denominados GDN, QSA y HC en la documentación del artefacto, además de una cabeza MTP (multi-token prediction) nativa de una capa y un encoder de visión de 27 capas que habilita la entrada image-text-to-text. El fine-tune elimina las capas de seguridad del modelo original, según declara el propio autor del modelo base.

El artefacto de drcain no reentrena el modelo, sino que lo cuantiza y empaqueta con la receta `qwen4_35b_a3b_a16` de NInfer. Los 40 bancos de expertos MoE principales más el banco MTP se almacenan en NVFP4 con escalas de bloque (`batched_block_scale_k16_m128x4_v1`); las proyecciones GDN/QSA/HC, el embedding de tokens y la cabeza de salida se guardan en FP8 con escalado por fila; la tabla PLE n-gram de 10 millones de filas (~10,73 GiB) se pagina en NF4 y se aloja en RAM del host. Se incluyen además una DFlash2 de 5 capas con ventana deslizante causal (~410 MiB) para decodificación especulativa sin pérdida, y una cabeza de propuesta de vocabulario completo en Q4 (~0,25 GiB). La versión v1.2 incorpora la cabeza MTP `1207` actualizada de Qwen, con perplejidad de 6,7691 en `wikitext/00.txt` (frente a 7,1356 en v1.0) y una tasa de aceptación MTP del 68,5% (3,02 tokens por ronda, 209,7 tok/s).

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo de hasta 262.144 tokens.
- Razonamiento y resolución de problemas, incluyendo modo de pensamiento (etiquetas think) preservable mediante `--preserve-thinking`.
- Generación de código, con ejemplos en la documentación como buffers ring lock-free en C++20.
- Capacidades multimodales de imagen a texto mediante el encoder de visión de 27 capas.
- Soporte multilingüe en inglés, chino y otros idiomas.
- Decodificación especulativa con dos motores alternativos: MTP (3 tokens de borrador) y DFlash2 (7 tokens de borrador), ambos sin pérdida.
- Servidor compatible con las APIs de OpenAI y Anthropic (`ninfer-serve`), lo que facilita la integración con clientes existentes.
- Reutilización de prefijo (`--prefix-reuse`) y gráficos CUDA para reducir latencia en producción.
- Fine-tune sin censura: sigue instrucciones que el Qwen4-35B-A3B original rechaza.

## Casos de uso

- Despliegue de un MoE de 35B en parques de GPU V100 existentes: permite reutilizar servidores con Tesla V100 de 32 GB que de otro modo quedarían fuera del soporte de modelos de cuarta generación, gracias a la ruta W4A16 sobre `HMMA.884`.
- Asistente conversacional de contexto largo: con 262.144 tokens de ventana, puede mantener conversaciones multi-turno con documentos extensos o historiales completos sin truncamiento, usando `--prefix-reuse` para acelerar turnos sucesivos.
- Generación de código en pipelines de CI/CD: el servidor compatible con OpenAI permite integrarlo como backend en herramientas de autocompletado o revisión de código, con decodificación especulativa MTP para reducir la latencia por token.
- Análisis de imágenes con descripción textual: el encoder de visión integrado permite tareas image-text-to-text con un presupuesto de memoria configurable (`--vision-memory-budget 1GiB`), adecuado para moderación de contenido visual o extracción de información de capturas.
- Investigación sobre alineación y seguridad: al ser un modelo sin censura, sirve para estudiar comportamientos que los modelos alineados rechazan, siempre en entornos controlados y con capas de moderación propias.
- Procesamiento por lotes con concurrencia moderada: con `--max-concurrency 4` y `--prefill-chunk 4096`, es viable para tareas de resumen o clasificación por lotes en una sola V100.
- Prototipado de agentes multimodales: la combinación de contexto largo, visión y API compatible con Anthropic/OpenAI facilita construir agentes que alternan texto e imagen en flujos de varios pasos.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son métricas internas de decodificación especulativa y perplejidad, no benchmarks estándar (MMLU, HumanEval, GSM8K):

| Metrica | v1.0 | v1.2 |
|---|---|---|
| Perplejidad (wikitext/00.txt) | 7,1356 | 6,7691 |
| Aceptación MTP | no disponible | 68,5% |
| Tokens por ronda (MTP) | no disponible | 3,02 |
| Throughput (MTP) | no disponible | 209,7 tok/s |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto completo ocupa 31,86 GiB en disco; en ejecución, los expertos MoE en NVFP4 y las proyecciones FP8 residen en VRAM, mientras que la tabla PLE (~10,73 GiB) se coloca en RAM del host con `--ple-placement auto`. Se recomienda una Tesla V100 de 32 GB como mínimo, con `--memory-headroom 512MiB`.
- GPU objetivo: NVIDIA Tesla V100 de 32 GB (`sm_70` / Volta). El formato también carga en objetivos Blackwell (RTX 5090, DGX Spark) mediante fallback W4A16, pero sin el rendimiento W4A4 óptimo.
- GPU consumer: no está pensado para GPU consumer de gama alta con arquitecturas posteriores; en Blackwell funciona pero con menor throughput de prefill y batching. No se documenta soporte para RTX 4090 u otras arquitecturas no Volta/Blackwell.
- Despliegue: exclusivamente mediante NInfer, con el port `drcain1/ninfer-volta` compilado para `sm_70`. Se ofrecen dos modos: servidor `ninfer-serve` (API OpenAI/Anthropic) y CLI de un solo disparo `ninfer`.
- Latencia y throughput: 209,7 tok/s con MTP y 3,02 tokens por ronda en la configuración documentada; el modo DFlash2 con 7 tokens de borrador se ofrece como alternativa sin datos de throughput publicados.
- Memoria de visión: presupuesto configurable de 1 GiB (`--vision-memory-budget 1GiB`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-NInfer-V100 (este) | 35B totales / 3B activos | 262.144 | Apache 2.0 | Hugging Face, formato NInfer | Optimizado para V100, sin censura, multimodal |
| nokeepai/Qwen4-35B-A3B-Unbound (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, BF16 | Modelo original sin cuantizar; requiere hardware con más VRAM |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face | Modelo alineado con capas de seguridad; el fine-tune Unbound las elimina |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | no disponible | no disponible | Hugging Face | Componente DFlash2 usado en este artefacto para decodificación especulativa |

## Limitaciones y advertencias

- Modelo sin censura: el fine-tune Unbound sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza y no reincorpora capa de seguridad alguna. No debe exponerse directamente a usuarios finales sin una capa de moderación propia.
- Riesgo de alucinación: inherente a los modelos de lenguaje de esta escala; no se documentan evaluaciones de fidelidad factual en la información disponible.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada; al derivar de un modelo entrenado principalmente en inglés y chino, es previsible un sesgo cultural y lingüístico hacia esos idiomas.
- Limitaciones de idioma: la model card declara inglés, chino y multilingüe, pero no se especifica el nivel de competencia en castellano ni en otras lenguas.
- Restricciones de hardware: el artefacto está atado a NInfer y al port `ninfer-volta`; no es compatible con vLLM, llama.cpp, Ollama ni TGI. En Blackwell funciona con fallback W4A16, pero pierde el rendimiento W4A4.
- Configuración frágil: en V100 es obligatorio usar `--proposal-head full`; `--proposal-head optimized` no es fiable según la documentación.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base carece de capas de seguridad, lo que traslada al desplegador toda la responsabilidad legal y ética sobre el contenido generado.
- Fecha de publicación futura (diciembre de 2026) y solo 349 descargas: ecosistema muy joven, con poca validación comunitaria independiente.

## Enlaces

- [Hugging Face: drcain/Qwen4-35B-A3B-Unbound-NInfer-V100](https://huggingface.co/drcain/Qwen4-35B-A3B-Unbound-NInfer-V100)
- [Modelo base: nokeepai/Qwen4-35B-A3B-Unbound](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound)
- [Componente DFlash2: RadixArk/Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
- [nokeep.ai](https://nokeep.ai)
- [nokeep labs: Qwen4-Unbound](https://nokeep.ai/labs/models/qwen4-unbound/)
- [Repositorio del port Volta: drcain1/ninfer-volta](https://github.com/drcain1/ninfer-volta)
