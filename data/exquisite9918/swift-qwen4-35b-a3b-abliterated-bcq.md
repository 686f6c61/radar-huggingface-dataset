# Exquisite9918/Swift-Qwen4-35B-A3B-Abliterated-BCQ

## Resumen

Swift-Qwen4-35B-A3B-Abliterated-BCQ es una cuantización en formato BCQ v3 de un modelo de lenguaje de arquitectura MoE (mezcla de expertos) basado en la familia Qwen4, en su variante de 35B de parámetros totales con 3B activos por token. El checkpoint original proviene de `andrewting/Swift-Qwen4-35B-A3B-Abliterated`, que a su vez es una versión "abliterated" (sin mecanismos de rechazo) del fine-tune `ukisai/Swift-Qwen4-35B-A3B`. La cuantización la firma el usuario Exquisite9918 utilizando el pipeline `bcq-quant` de Trecto (Adan de Oliveira), empaquetado específicamente para el motor de inferencia PreonStar sobre la GPU AMD BC-250 (gfx1013, 16 GB de memoria unificada).

El propósito de este empaquetado es hacer que un modelo MoE de 35B pueda ejecutarse íntegramente en una GPU de 16 GB de memoria unificada, con una ventana de contexto de 64K y pesos cuantizados a una media de 2,67 bits por peso en los expertos y q8r/q6r en el tronco. Incluye una tabla de embeddings n-grama por capa (PLE) cuantizada a q4 que ocupa 10,13 GiB y se mapea en memoria, además de una cabeza draft MTP (multi-token prediction) para decodificación especulativa.

La relevancia principal es doble: por un lado, demuestra la viabilidad de servir modelos MoE grandes en hardware de consumo con memoria unificada (APU AMD BC-250) mediante cuantización agresiva; por otro, hay que tener en cuenta que el modelo está "abliterated", es decir, se han eliminado los mecanismos de rechazo del modelo base, y que no existen benchmarks publicados para esta combinación concreta de cuantización y abliteración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), familia Qwen4; transformer con capa de embeddings n-grama por capa (PLE) y cabeza MTP |
| Parámetros totales | 35B (denominación del modelo, formato `35B-A3B`) |
| Parámetros activos | 3B (denominación del modelo, formato `35B-A3B`) |
| Longitud de contexto | 65 536 tokens (64K, según la configuración de servicio `--ctx 65536`) |
| Tipos de cuantización | BCQ v3; preset `bcq-s`: tronco q8r/q6r, expertos 2,67 bpw con escalera pv2/pv25/pv3/nf4b, escalas de grupo u8, WHT-32; tabla PLE en q4; cabezas en safetensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (pesos derivados de un modelo Apache-2.0; el cuantizador BCQ es AGPL-3.0 con término de atribución §7(b)) |
| Formato de pesos | safetensors con payload BCQ (`trunk.safetensors`, `head.safetensors`, `experts/experts_*.safetensors`), `mtp.safetensors`, `ple/ple_ngram.bin` (binario q4 mapeado en memoria) y manifiesto `bcq.json` |

## Arquitectura y entrenamiento

El modelo subyacente es una arquitectura MoE de la familia Qwen4 con 35B de parámetros totales y 3B activos por token. La cuantización BCQ preserva el tronco con precisión relativamente alta (q8r/q6r) y aplica una escalera de cuantización muy agresiva a los expertos (2,67 bpw con niveles pv2, pv25, pv3 y nf4b, escalas de grupo u8 y transformada Walsh-Hadamard de tamaño 32). Se añade una tabla de embeddings n-grama por capa (PLE) en formato q4 de 10,13 GiB que el motor p36 mapea en memoria, y una cabeza MTP para decodificación especulativa, que se congela cuando `--mtp-draft > 1`.

El pipeline de cuantización de Trecto (`bcq-quant`) ejecuta las etapas `corpus -> stats -> sense -> alloc -> gptq -> pack` con el preset `bcq-s` y los hiperparámetros `--lam 0.60`, `--alpha 0.70`, `--expert-scales u8` y `--pack-ple q4`. El corpus de calibración proviene del paquete `corpus` incluido: prompts de agente, código, documentación, OpenR1-Math y Wikipedia. El PLE se mantiene byte-idéntico al de los packs base de Qwen4/Swift (sha256 `7d2bc6e8f744cb8cd3422bcfa3348710b6b65860f99634bf057596b673f60a8a`). El modelo base intermedio es un abliteration del fine-tune `ukisai/Swift-Qwen4-35B-A3B`; no se indica si el fine-tune original incluyó RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso (la cabeza MTP permite decodificación especulativa).
- Capacidades multimodales mediante un proyector de visión externo (`mmproj-Qwen4-35B-A3B-q6r.safetensors`), habilitado con `--vision` en PreonStar; el modelo se invoca con entrada de imagen junto con el proyector.
- Soporte de agentes y tool calling heredado del modelo base (según el corpus de calibración orientado a prompts de agente), aunque no se detalla en la model card.
- Contexto de hasta 65 536 tokens en servicio.
- Modo de razonamiento no disponible explícitamente; no se mencionan etiquetas think en esta model card.
- "Abliterated": los mecanismos de rechazo han sido eliminados del checkpoint base; el modelo responde a solicitudes que el modelo original rechazaría.

## Casos de uso

- Servicio local en AMD BC-250: el pack está empaquetado para el motor PreonStar con soporte Vulkan en la GPU AMD BC-250 (gfx1013, 16 GB de memoria unificada). El modelo cabe residente con ~11,98 GiB de VRAM y 64K de contexto, lo que permite un asistente local sin depender de la nube.
- Asistente de código offline: con 35B totales y 3B activos, el modelo mantiene latencia baja por token gracias a la decodificación especulativa MTP y puede ejecutar sesiones de generación y edición de código en un entorno sin red.
- Atención a usuarios o agentes conversacionales de largo alcance: los 64K de contexto permiten mantener historiales extensos, documentos de referencia y llamadas a herramientas en la misma ventana.
- Análisis de documentos con imágenes: usando el proyector `mmproj-Qwen4-35B-A3B-q6r.safetensors` con `--vision`, se pueden procesar capturas, diagramas o páginas escaneadas en el mismo entorno local.
- Investigación en seguridad y evaluación de alineamiento: al tratarse de un modelo "abliterated", es útil para estudiar el comportamiento de modelos sin mecanismos de rechazo, medir tasas de cumplimiento y diseñar filtros o guardarraíles externos.
- Prototipado de pipelines RAG: la ventana de 64K y el bajo coste de activación (3B) permiten experimentar con recuperación y resúmenes de documentos largos en hardware de consumo.
- Pruebas de cuantización y motores de inferencia: el pack BCQ v3 es un banco de pruebas para validar el pipeline `bcq-quant`, la compatibilidad con PreonStar `bcq-v3.0` y el impacto de 2,67 bpw en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU objetivo: AMD BC-250 (gfx1013) con 16 GB de memoria unificada; el pack está calibrado para este hardware.
- VRAM residente: aproximadamente 11,98 GiB según la model card; el resto del espacio (hasta 16 GB) queda para KV cache y contexto.
- Contexto: 65 536 tokens en servicio según el ejemplo de arranque.
- Cuantización: pesos BCQ v3 con expertos a 2,67 bpw; tabla PLE q4 de 10,13 GiB mapeada en memoria; el tamaño del repositorio es de 25,0 GB.
- Motor de despliegue: PreonStar (`p36-server --vulkan`) con soporte BCQ v3 (`bcq-v3.0`/`4882b3d` o posterior); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Abliterated-BCQ (este) | 35B totales / 3B activos | 65 536 | Apache-2.0 en pesos; BCQ AGPL-3.0 | Hugging Face, 0 descargas, 0 likes |
| andrewting/Swift-Qwen4-35B-A3B-Abliterated | 35B/3B (bf16) | no disponible | Apache-2.0 (heredada) | Hugging Face, modelo base |
| ukisai/Swift-Qwen4-35B-A3B | 35B/3B (bf16) | no disponible | Apache-2.0 (heredada) | Hugging Face, modelo origen del fine-tune |
| Packs BCQ stock de Swift/Qwen4 | 35B/3B | 64K | Apache-2.0 / AGPL-3.0 | no disponible; se citan como referencia de tamaño (llegan al mismo 16 GB con 64K) |

No se dispone de benchmarks comparativos ni de otras variantes equivalentes medidas, por lo que la comparativa se limita a los datos de procedencia y licencia.

## Limitaciones y advertencias

- Modelo abliterated: los rechazos fueron eliminados por el autor del checkpoint base; los resultados pueden incluir contenido que el modelo original habría rechazado.
- Cuantización con pérdida: no hay benchmarks publicados para la combinación BCQ + abliterated; conviene ejecutar evaluaciones propias antes de usarlo en producción.
- Licencias: los pesos derivan de un modelo Apache-2.0, pero el cuantizador BCQ es AGPL-3.0 con término de atribución §7(b) (ver NOTICE del cuantizador); conviene revisar las obligaciones antes de uso comercial.
- Idiomas soportados no disponibles: no se declara cobertura multilingüe; el corpus de calibración es mayoritariamente en inglés (Wikipedia, OpenR1-Math, código).
- Contexto limitado a 64K en servicio; no se documenta comportamiento con ventanas más largas.
- Compatibilidad restringida al motor PreonStar con BCQ v3; no se documenta soporte en otros runners.
- Cabeza MTP: se congela solo cuando `--mtp-draft > 1`; su efecto en la calidad no está medido.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Exquisite9918/Swift-Qwen4-35B-A3B-Abliterated-BCQ
- Modelo base: https://huggingface.co/andrewting/Swift-Qwen4-35B-A3B-Abliterated
- Modelo origen del fine-tune: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cuantizador BCQ (Trecto): https://github.com/Trecto34/bcq-quant
