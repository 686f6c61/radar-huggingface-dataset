# AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS

## Resumen

Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS es una cuantizacion NVFP4 (4 bits en formato FP4) del modelo AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16, una variante "abliterated" (sin mecanismos de rechazo) del Qwen3.6-27B multimodal. Lo publica el usuario AEON-7 y esta orientado a despliegue en GPUs Blackwell (RTX 5090, RTX PRO 6000, B100, B200, DGX Spark/GB10) con VRAM dedicada o memoria unificada de 32 GB.

El modelo combina arquitectura hibrida de atencion (con componentes tipo Mamba y Gated DeltaNet, segun las etiquetas), capacidades de vision y texto (pipeline image-text-to-text), soporte de tool calling y un modo de razonamiento con etiquetas think. Incluye cabezales MTP (multi-token prediction) para decodificacion especulativa nativa, y puede combinarse con un drafter externo DFlash (z-lab/Qwen3.6-27B-DFlash) para aumentar el throughput.

La relevancia actual radica en que ofrece un modelo multimodal de 27B en un empaquetado de ~20,6 GB de repositorio, disenable en hardware consumer de gama alta (RTX 5090 de 32 GB) y en estaciones Blackwell, con licencia Apache 2.0 y sin filtros de rechazo. El propio autor indica que esta ficha queda superada por su linea Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED, que recomienda para nuevos proyectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion y componentes Mamba / Gated DeltaNet (segun etiquetas del autor); multimodal image-text-to-text |
| Parametros totales | 27B (segun el nombre del modelo; recuento no verificado por el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiqueta "long-context"; el drafter DFlash usa ventana deslizante de 2048 tokens en 4 de sus 5 capas) |
| Tipos de cuantizacion | NVFP4 (4 bits FP4, modelopt), 8 bits mencionado en etiquetas, BF16 en el modelo base |
| Idiomas soportados | ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card describe el modelo como una variante multimodal de Qwen3.6-27B con arquitectura hibrida: atencion clasica combinada con capas tipo Mamba y Gated DeltaNet, segun las etiquetas `hybrid-attention`, `mamba` y `gated-deltanet`. El pipeline declarado es `image-text-to-text`, por lo que acepta imagenes y texto como entrada. La cuantizacion se realiza con NVIDIA ModelOpt en formato NVFP4 (4 bits FP4), con la particularidad de que se preserva la capa `conv1d` (etiqueta `conv1d-preserved`), detalle relevante en arquitecturas hibridas con componentes convolucionales.

El modelo base es AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16, una version "abliterated" (se ha eliminado el comportamiento de rechazo) del Qwen3.6-27B. Incluye cabezales MTP (multi-token prediction) para decodificacion especulativa nativa, y el autor recomienda combinarlo con el drafter externo z-lab/Qwen3.6-27B-DFlash para obtener mayores ganancias de throughput. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento mediante etiquetas think (parser `qwen3` en vLLM).
- Capacidades multimodales de vision: entrada de imagen y video (la receta de vLLM limita a 4 imagenes y 2 videos por prompt).
- Tool calling y function calling (parser `qwen3_coder`, con `--enable-auto-tool-choice`).
- Soporte de agentes y razonamiento multi-paso (etiquetas `tool-calling`, `reasoning`).
- Capacidades multilingues: ingles, chino y otros idiomas.
- Decodificacion especulativa nativa via cabezales MTP y compatible con drafter externo DFlash.
- Comportamiento sin rechazo (uncensored / abliterated): el modelo no aplica filtros de negativa por defecto.
- Contexto largo (etiqueta `long-context`; longitud exacta no disponible).

## Casos de uso

- Asistente multimodal en estacion de trabajo Blackwell: con ~20,6 GB de pesos en NVFP4, cabe en una RTX 5090 de 32 GB o en un DGX Spark (GB10) con memoria unificada, permitiendo inferencia local de un modelo de 27B con vision.
- Atencion al cliente automatizada con imagenes: el pipeline image-text-to-text permite adjuntar capturas o fotos de producto y mantener conversaciones multi-turno; el modo de razonamiento con etiquetas think ayuda en consultas complejas.
- Generacion de codigo con tool calling: el parser `qwen3_coder` y `--enable-auto-tool-choice` permiten integrar el modelo en pipelines de CI/CD o IDE como asistente que invoca herramientas.
- Agentes autonomos multi-paso: el soporte de tool calling y razonamiento multi-paso lo hace adecuado para tareas de planificacion y ejecucion con llamadas a APIs.
- Procesamiento de documentos con vision: extraccion de informacion de imagenes y videos (hasta 4 imagenes y 2 videos por prompt en la receta de vLLM) para clasificacion o resumen.
- Servicio de alto throughput con decodificacion especulativa: combinado con el drafter DFlash y el contenedor `aeon-vllm-ultimate`, el modelo escala a concurrencia alta (la receta usa `--max-num-seqs 64`) con prefix caching y chunked prefill.
- Investigacion sobre modelos sin filtros: util para estudios de seguridad, alineacion y comportamiento de modelos abliterated, dado que el rechazo ha sido eliminado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a su repositorio de GitHub (github.com/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-DFlash) como fuente de verdad para benchmarks medidos, pero no se incluyen cifras en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 20,6 GB en NVFP4; con overhead de KV cache y activaciones, el autor recomienda `--gpu-memory-utilization` de 0,65 en DGX Spark (memoria unificada) y 0,69 si se comparten servicios. En memoria unificada advierte de que por encima de ~0,8 se produce page-thrashing.
- GPUs objetivo (segun etiquetas y model card): RTX 5090 (sm_120, 32 GB), RTX PRO 6000, B100, B200 (sm_100), DGX Spark / GB10 (sm_121a). Requiere arquitectura Blackwell para NVFP4.
- GPU consumer: si, cabe en RTX 5090 de 32 GB; no en GPUs consumer de 24 GB o menos sin cuantizacion adicional.
- Opciones de despliegue: vLLM 0.23.0 mediante el contenedor `ghcr.io/aeon-7/aeon-vllm-ultimate:latest` (DGX Spark/GB10) o `ghcr.io/aeon-7/aeon-vllm-ultimate-rtx:latest` (RTX discreta). La receta usa `--quantization modelopt`, `--mamba-cache-dtype float32`, `--enable-chunked-prefill`, `--enable-prefix-caching` y `--trust-remote-code`. El ENTRYPOINT del contenedor es `/bin/bash`, por lo que hay que usar `--entrypoint vllm` y luego `serve`.
- Latencia y throughput: no se proporcionan cifras concretas; el autor afirma que con el drafter DFlash externo se obtienen "grandes ganancias de throughput" frente al camino MTP nativo, y que la version completa (no XS) corre a "paridad de velocidad" con mejores puntuaciones de calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS (este) | 27B | no disponible | NVFP4 (4 bits) | Apache 2.0 | Version XS, menor huella; recomendada con VRAM ajustada |
| Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP | 27B | no disponible | NVFP4 (4 bits) | Apache 2.0 | Version completa, "ligeramente" mas grande, paridad de velocidad y mejores evals; recomendada para DGX Spark |
| AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED | 27B | no disponible | NVFP4 + FP8 (mixta) | no disponible en la informacion | Linea sucesora recomendada por el autor; metodologia de cuantizacion mixta mas refinada |
| AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16 | 27B | no disponible | BF16 | Apache 2.0 (heredada) | Modelo base sin cuantizar del que deriva esta ficha |

No se dispone de datos de benchmarks para comparar rendimiento numerico entre estas variantes.

## Limitaciones y advertencias

- Modelo "abliterated" / uncensored: el rechazo ha sido eliminado deliberadamente; puede generar contenido inapropiado o danino y no es apto para despliegues orientados al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: como todo LLM, puede inventar hechos, especialmente en modo de razonamiento con etiquetas think; no se han publicado evaluaciones de fiabilidad.
- La model card indica que esta ficha esta superada por la linea Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED, con mejor metodologia de cuantizacion y capacidades superiores; se mantiene solo por historial y descargas existentes.
- Restriccion de hardware: NVFP4 requiere GPUs Blackwell (sm_100/sm_120/sm_121a); no funciona en arquitecturas anteriores sin recompilar o recuantizar.
- En DGX Spark (memoria unificada) hay que mantener `--gpu-memory-utilization` entre 0,6 y 0,7; por encima de ~0,8 se produce page-thrashing y bloqueo del sistema.
- El drafter DFlash externo usa atencion de ventana deslizante (2048 tokens en 4 de 5 capas); versiones antiguas del contenedor lo ejecutaban como atencion completa y el drafting colapsaba mas alla de ~2048 tokens de contexto.
- El recuento de parametros (27B) no ha sido verificado por el autor; no debe inferirse tamano de pesos ni VRAM a partir de el.
- No se detallan sesgos conocidos, composicion del dataset ni evaluaciones de seguridad en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el comportamiento sin filtros traslada al operador la responsabilidad sobre el contenido generado.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS
- Modelo base BF16: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16
- Version completa NVFP4-MTP: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP
- Linea sucesora recomendada: https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED
- Repositorio de recetas y benchmarks: https://github.com/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-DFlash
- Repositorio del contenedor vLLM: https://github.com/AEON-7/vllm-ultimate-dgx-spark
- Drafter DFlash: https://huggingface.co/z-lab/Qwen3.6-27B-DFlash
- Contenedor DGX Spark/GB10: ghcr.io/aeon-7/aeon-vllm-ultimate:latest
- Contenedor RTX discreta: ghcr.io/aeon-7/aeon-vllm-ultimate-rtx:latest
- Recetas para Qwen3.8 (operador): https://github.com/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED
