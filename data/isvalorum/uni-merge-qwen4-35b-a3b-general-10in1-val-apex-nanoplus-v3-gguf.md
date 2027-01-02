# IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3-GGUF

## Resumen

Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3-GGUF es una cuantización GGUF publicada por IsValorum sobre el modelo base inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1. Se trata de un modelo multimodal (pipeline image-text-to-text) de arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos, pensado para ejecutarse localmente con llama.cpp y motores compatibles en GPU de consumo.

La variante NanoPlus de la serie APEX ocupa 11,58 GiB más el componente NGRAM que elija el usuario, e incluye un mapa de cuantización quirúrgica por tensores auditado desde el propio GGUF, con `output.weight` en Q6_K y `token_embd.weight` en Q5_K. El repositorio es de 105,5 GB porque aloja las cuatro variantes de la familia (MiniPlus, NanoPlus, MicroPlus y PicoPlus), tanto en versión base como ablacionada.

Es relevante porque permite desplegar un modelo híbrido MoE multimodal de 35B en hardware modesto manteniendo un subconjunto de tensores en mayor precisión, algo poco habitual en cuantizaciones estándar. La licencia Apache 2.0 y el ecosistema de herramientas del autor (V-Agent, Strata/PolyStrata) facilitan su uso en flujos de agentes en escritorio Windows.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (etiquetas: moe, ple, mtp, ngram) |
| Parametros totales | 35B (según nombre del modelo: 35B-A3B) |
| Parametros activos | 3B (según nombre del modelo: 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF quirúrgico APEX con imatrix; tensores globales en Q5_K y Q6_K; mapa completo por tensor en tensor-map.tsv |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (incluye mmproj para multimodal, NGRAM opcional) |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos (MoE) multimodal de la familia Qwen4 (etiquetas `qwen4`, `qwen4exp`) con 35B de parámetros totales y 3B activos, bajo pipeline image-text-to-text. Las etiquetas de la model card apuntan a componentes PLE (per-layer embeddings), MTP (multi-token prediction) y soporte de NGRAM, y el repositorio incluye proyector `mmproj` para entrada de imagen. No se detallan en la información disponible los tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La aportación propia de este repositorio es la cuantización: IsValorum audita los tensores del GGUF físico y asigna precisión por grupo, manteniendo `output.weight` en Q6_K y `token_embd.weight` en Q5_K, con un mapa completo publicado en `tensor-map.tsv`. El resultado NanoPlus ocupa 11,58 GiB y se acompaña de un NGRAM seleccionable por el usuario. La cuantización se calculó con imatrix y se publica en cuatro niveles de huella (MiniPlus 14,39 GiB, NanoPlus 11,58 GiB, MicroPlus 9,94 GiB, PicoPlus 8,75 GiB), cada uno con variante ablacionada.

## Capacidades

- Generación de texto y razonamiento en modo generalista (variante "General-10in1" del modelo base).
- Entrada de texto e imagen (pipeline image-text-to-text, con proyector mmproj).
- Predicción multi-token (MTP) según las etiquetas del modelo.
- Uso de NGRAM opcional para reforzar la decodificación.
- Ejecución con llama.cpp (CUDA, Vulkan, CPU) y con los motores Strata/PolyStrata que soportan los GGUF del autor.
- Integración en flujos de agente con herramientas MCP a través de V-Agent.
- Capacidades multilingües: no disponibles en la model card.
- Tool calling / function calling: no especificado en la model card.
- Modo de razonamiento con etiquetas think: no especificado en la model card.

## Casos de uso

- Asistente local multimodal en escritorio Windows: el GGUF NanoPlus cabe en una GPU de consumo y se ejecuta en llama.cpp o en V-Agent, permitiendo describir imágenes o extraer texto de capturas sin salida a red.
- Agente de escritorio con herramientas: V-Agent expone siete servidores MCP (archivos, comandos, búsqueda web DuckDuckGo, navegador autónomo, descargas, Hugging Face) y este modelo actúa como cerebro local con aprobaciones por acción.
- Automatización de descargas de modelos: el agente puede buscar y descargar GGUF desde Hugging Face con verificación SHA-256, tarea en la que este mismo modelo puede guiar la selección según hardware.
- Revisión de código y comprobaciones sintácticas en local: V-Agent documenta comprobaciones de sintaxis y de runtime HTML; el modelo puede generar y corregir código en el bucle con llama.cpp sin telemetría.
- Privacidad para datos internos: la inferencia local no requiere cuenta de V-Agent ni envía telemetría, lo que permite usar la variante NanoPlus sobre documentos internos y capturas de pantalla.
- Despliegue con huella controlada: la familia ofrece variantes de 8,75 a 14,39 GiB, útil para elegir un punto de compromiso entre calidad y memoria en equipos de gama media con NGRAM opcional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,58 GiB para NanoPlus, 14,39 GiB para MiniPlus, 9,94 GiB para MicroPlus y 8,75 GiB para PicoPlus, más el NGRAM que se utilice y el proyector mmproj para imagen.
- Las variantes MicroPlus y PicoPlus son las que más se acercan a GPU de consumo de 12 GB; MiniPlus exige más margen para contexto y NGRAM.
- GPU recomendadas: no disponibles en la model card; por tamaño, una RTX 4090 o similar permite NanoPlus con holgura, y GPUs de 12 GB pueden negociar MicroPlus/PicoPlus.
- Motores de despliegue: llama.cpp (CUDA, Vulkan y CPU), Strata/PolyStrata, Strata Rust/RustingStrata y Project Maya opcional, todos integrados en V-Agent.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoPlus V3 (este) | 35B totales / 3B activos | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face, GGUF |
| MiniPlus V3 | 35B totales / 3B activos | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face, GGUF |
| MicroPlus V3 | 35B totales / 3B activos | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face, GGUF |
| PicoPlus V3 | 35B totales / 3B activos | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face, GGUF |

No se dispone de datos comparativos con modelos de otras familias en la información disponible.

## Limitaciones y advertencias

- No hay benchmarks publicados: la calidad frente a otras cuantizaciones de 35B no está verificada por el autor en la model card.
- El ajuste quirúrgico por tensores (Q5_K/Q6_K en tensores globales) puede degradar tareas sensibles a precisión en el resto de capas; no hay evaluación publicada de esa degradación.
- La variante NanoPlus ocupa 11,58 GiB, por lo que en GPU de 12 GB el margen para contexto, NGRAM y mmproj es limitado.
- Los idiomas soportados no están declarados; el multilingüe del modelo base no puede confirmarse.
- No se especifican tool calling ni modo think en la model card, así que su soporte debe validarse en tiempo de ejecución.
- El repositorio es de 105,5 GB: conviene descargar solo los archivos de la variante deseada.
- Existen variantes ablacionadas; no deben mezclarse archivos de variantes distintas.
- Licencia Apache 2.0: el uso comercial está permitido, pero se debe revisar la procedencia de los datos del modelo base y las dependencias (llama.cpp, V-Agent).
- No hay datos de sesgos ni de tasas de alucinación en la información disponible.

## Enlaces

- https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3-GGUF
- https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-GGUF
- https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-GGUF
- https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-GGUF
- https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3-GGUF/blob/main/tensor-map.tsv
- https://github.com/IsValorum/V-Agent
- https://github.com/IsValorum/V-Agent/releases/latest
- https://github.com/IsValorum/V-Agent/blob/main/README.md
- https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- https://ko-fi.com/isvalorum
