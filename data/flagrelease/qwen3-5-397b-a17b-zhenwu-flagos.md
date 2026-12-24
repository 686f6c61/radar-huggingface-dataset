# FlagRelease/Qwen3.5-397B-A17B-zhenwu-FlagOS

## Resumen

Qwen3.5-397B-A17B-Zhenwu-FlagOS es una variante de despliegue del modelo multimodal Qwen3.5-397B-A17B, publicado por Alibaba Cloud el 16 de febrero de 2026 y adaptado por la comunidad Zhongzhi FlagOS para su ejecución sobre chips PPU (Zhenwu) mediante su pila de software unificada FlagOS. El modelo original combina una arquitectura híbrida de Gated Delta Networks con Mixture-of-Experts disperso, con 397.000 millones de parámetros totales y 17.000 millones activos por token, e introduce una base visión-lenguaje unificada entrenada con fusión temprana de tokens multimodales.

La relevancia de esta variante concreta es la portabilidad entre fabricantes de aceleradores: FlagOS ofrece una adaptación cross-chip de día 0 que permite servir el modelo sobre hardware no NVIDIA con vLLM y plugins específicos (FlagGems, FlagTree), algo crítico en un contexto de escasez de GPUs y de diversificación de infraestructura. La model card reporta paridad o mejora frente a la pila nativa de NVIDIA en varios benchmarks, con MMLU de 93,86 y Math_500 de 98,00 en la validación de texto de diciembre de 2026.

El repositorio en Hugging Face ocupa 806,8 GB en formato safetensors y está orientado a despliegues de producción multi-nodo, no a entornos de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated Delta Networks + Mixture-of-Experts disperso (tipo `qwen3_5_moe`), multimodal visión-lenguaje con fusión temprana |
| Parametros totales | 403.397.928.944 (metadatos del Hub); la denominación comercial indica 397B |
| Parametros activos | 17B (A17B) |
| Longitud de contexto | No disponible en la model card; la configuración de ejemplo de vLLM usa `--max-model-len 65536` |
| Tipos de cuantizacion | BF16 en los pesos publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | 201 idiomas y dialectos según la model card; los metadatos del Hub declaran zh y en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que combina Gated Delta Networks —una familia de capas con estado recurrente eficiente— con capas de Mixture-of-Experts disperso. Este diseño busca alto throughput de inferencia con baja latencia y menor coste por token frente a un transformer denso de tamaño equivalente. La base es multimodal: el entrenamiento con fusión temprana de tokens de visión y texto produce un único modelo que, según el autor, iguala a Qwen3 en razonamiento, código, agentes y comprensión visual y supera a los Qwen3-VL en esos mismos benchmarks.

El entrenamiento incluye escalado de reinforcement learning sobre entornos con millones de agentes y distribuciones de tareas progresivamente más complejas. La infraestructura de entrenamiento se describe con una eficiencia multimodal cercana al 100 % respecto a entrenamiento solo de texto, junto con frameworks de RL asíncrono para orquestación masiva de entornos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases específicas de RLHF o DPO.

La variante Zhenwu añade la adaptación de ejecución: pila FlagOS compuesta por FlagTree 0.7.0 (backend Triton 3.6.0 para PPU), FlagGems 5.5.0-dev y vllm-plugin-FL 0.5.0-dev sobre vLLM 0.32.0, con particionado tensor-parallel 8 y pipeline-parallel 2 sobre 16 aceleradores PPU-ZW810E de 96 GB.

## Capacidades

- Generación de texto y razonamiento complejo, con modo de razonamiento configurable mediante `--reasoning-parser qwen3` y etiquetas think.
- Generación y comprensión de código, con evaluación reportada en benchmarks de coding (paridad declarada con Qwen3).
- Matemáticas de alta dificultad: AIME 93,33 y Math_500 98,00 en la validación reportada.
- Comprensión visual: evaluación en Mmbench_en, MmStar y ERQA.
- Capacidades de agente y razonamiento multi-paso, con RL entrenado sobre entornos multi-agente.
- Soporte multilingüe amplio: 201 idiomas y dialectos según la model card.
- Inferencia de alto throughput gracias al MoE disperso con 17B parámetros activos.
- Despliegue optimizado para chips PPU Zhenwu mediante software FlagOS, con imagen Docker preconfigurada.

## Casos de uso

- Atención al cliente multilingüe: el modelo cubre 201 idiomas y dialectos y puede gestionar conversaciones multi-turno; en el ejemplo de despliegue se configura una ventana de 65.536 tokens, suficiente para historiales largos y documentos adjuntos.
- Asistente de código en pipelines de CI/CD: con 17B parámetros activos, el coste por token es bajo incluso en despliegues multi-nodo, lo que permite revisar pull requests o generar tests en volúmenes altos.
- Análisis de documentos con imágenes: la fusión temprana de tokens visuales permite extraer información de capturas, diagramas o PDF renderizados dentro del mismo modelo que razona sobre el texto.
- Agentes autónomos de múltiples pasos: el entrenamiento con RL sobre entornos de millones de agentes está orientado a tareas con planificación y uso de herramientas en dominios reales.
- Razonamiento matemático y científico asistido: los resultados en AIME (93,33) y Math_500 (98,00) lo hacen adecuado para tutoría o verificación de cálculos en dominios técnicos.
- Despliegue soberano sobre hardware no NVIDIA: la variante Zhenwu permite servir un modelo frontera sobre PPU-ZW810E con vLLM, útil en organizaciones que necesitan diversificar proveedores de aceleradores o cumplir requisitos de soberanía tecnológica.
- Evaluación comparativa de pilas de software: el paquete incluye validación de consistencia frente a la pila nativa de NVIDIA, por lo que sirve como referencia para medir el rendimiento de FlagOS en cargas MoE multimodales.

## Benchmarks y rendimiento

| Metrica | Qwen3.5-397B-A17B-Nvidia-Origin | Qwen3.5-397B-A17B-Zhenwu-FlagOS |
|---|---:|---:|
| Math_500 | no disponible | 98,00 |
| MMLU | no disponible | 93,86 (macro 93,95) |
| Mmbench_en | 91,6 | 92 |
| MmStar | 73,33 | 74,17 |
| ERQA | no disponible | 67,33 |
| AIME | no disponible | 93,33 |

Notas de la model card: la línea base NVIDIA procede de FlagEval. Los valores de Math_500 y MMLU corresponden a una validación de texto del 23 de diciembre de 2026 con la pila estándar zhenwu (`v0.32.0-thead-ci` + plugin-FL 0.5.0-dev). Mmbench_en, MmStar, ERQA y AIME son valores de una réplica publicada el 9 de diciembre de 2026 y no se re-midieron en la última ronda. No se han publicado en la información disponible resultados de HumanEval, GSM8K ni otros benchmarks de código.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 807 GB de pesos, más memoria de activaciones y caché KV. El despliegue de referencia usa 16 aceleradores PPU-ZW810E de 96 GB cada uno (1.536 GB totales) con tensor-parallel 8 y pipeline-parallel 2 y `gpu-memory-utilization 0.8`.
- GPU recomendadas: en el ecosistema NVIDIA, configuraciones equivalentes de 8×H100/H200 de 80 GB o 8×B200 para BF16; no se documenta una configuración NVIDIA concreta en la model card.
- Consumer GPU: no cabe en GPUs de consumo; ni siquiera en una RTX 4090 (24 GB) ni en varias, dado el tamaño de pesos. No se publican cuantizaciones GGUF o de menor precisión que lo hicieran viable.
- Opciones de despliegue: vLLM 0.32.0 con vllm-plugin-FL 0.5.0-dev, FlagGems 5.5.0-dev y FlagTree 0.7.0 sobre la imagen `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:qwen3.5-397b-a17b-zhenwu-20261223` (69,1 GB). No se documentan despliegues con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración de referencia fija `--max-num-seqs 32`, `--max-model-len 65536` y compilación en modo `none` con CUDA graphs en fase de decodificación.
- Nota de compatibilidad: el script de arranque desactiva la librería de comunicación por InfiniBand (`NCCL_IB_DISABLE=1`) y define una lista negra de operadores FlagGems (`moe_align_block_size`, `index`, `nonzero`, `mm`, `bmm`, `addmm`, entre otros), lo que indica que esos kernels se resuelven por vías alternativas en esta combinación de versiones.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Arquitectura | Licencia | Contexto | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-397B-A17B-Zhenwu-FlagOS | ~403B | 17B | Híbrida Gated Delta + MoE, multimodal | Apache 2.0 | No disponible (ejemplo con 65.536) | Adaptación FlagOS para PPU Zhenwu |
| Qwen3.5-397B-A17B (original Alibaba Cloud) | ~397B–403B | 17B | Híbrida Gated Delta + MoE, multimodal | Apache 2.0 | No disponible | Línea base, pila nativa NVIDIA |
| Qwen3-VL (generación anterior) | No disponible | No disponible | Vision-language transformer | No disponible en la información | No disponible | Superado por Qwen3.5 en benchmarks declarados por el autor |
| Qwen3 (texto) | No disponible | No disponible | Densa/MoE según variante | No disponible en la información | No disponible | Paridad declarada con Qwen3.5 en razonamiento, código y agentes |

La comparativa se limita a los modelos citados en la model card; no hay datos en la información proporcionada sobre alternativas de otros fabricantes de tamaño comparable (tipo MoE de ~400B con 17B activos).

## Limitaciones y advertencias

- Riesgo de alucinación estándar en modelos de razonamiento de gran escala; los benchmarks de matemáticas son altos, pero el despliegue en producción requiere verificación o grounding.
- Sesgos: no se documentan análisis de sesgo ni evaluaciones de seguridad en la model card.
- Idiomas: aunque se declaran 201 idiomas, los metadatos del Hub solo etiquetan zh y en, y los benchmarks publicados son únicamente en inglés; el rendimiento real en castellano no está evaluado.
- Restricción de hardware severa: 807 GB de pesos en BF16 implican un mínimo de 16 aceleradores PPU-ZW810E según la configuración validada; no hay ruta documentada para GPUs de consumo.
- La pila de software es una combinación de versiones de desarrollo (`0.5.0-dev`, `5.5.0-dev0`, `0.7.0+ppu3.6`) y el propio script de arranque incluye una lista negra de operadores; esto puede implicar divergencias de comportamiento respecto a la pila nativa.
- Los valores de Mmbench_en, MmStar, ERQA y AIME proceden de una imagen del 9 de diciembre de 2026 y no se re-midieron el 23 de diciembre; conviene no tomarlos como medidos sobre la versión final.
- Licencia Apache 2.0: permite uso comercial y modificación sin regalías, con obligación de conservar avisos de copyright y exención de responsabilidad; no impone restricciones de campo de uso, a diferencia de licencias tipo community.
- La model card está parcialmente truncada en el bloque de instrucciones de arranque (`tmux new-sess`), por lo que los pasos completos de lanzamiento del servidor no están íntegros en la información disponible.
- Presencia muy baja en el Hub (7 descargas, 0 likes) en el momento de la consulta: se trata de un paquete de despliegue reciente con adopción aún no consolidada.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen3.5-397B-A17B-zhenwu-FlagOS
- FlagEval (línea base NVIDIA): https://flageval.baai.ac.cn/#/eval/detail?id=4043
- Imagen Docker: `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:qwen3.5-397B-A17B-zhenwu-20261223`
- ModelScope: entrada FlagRelease del mismo modelo (no se proporciona URL concreta en la información disponible)
