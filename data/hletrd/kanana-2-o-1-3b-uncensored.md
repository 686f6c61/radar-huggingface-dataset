# hletrd/kanana-2-o-1.3b-Uncensored

## Resumen

kanana-2-o-1.3b-Uncensored es un ajuste fino (finetune) del modelo multimodal kakaocorp/kanana-2-o-1.3b, publicado por el usuario hletrd. Se trata de una version "abliterated" (sin rechazos aprendidos) obtenida mediante una ortogonalizacion biproyectada que preserva la norma, aplicada unicamente a los escritores residuales del backbone de texto en las capas 10 a 31 (44 tensores), dejando intactos los 225 tensores de vision, los 268 de audio y los embeddings atados.

El modelo conserva la naturaleza omnimodal del original (procesa texto, imagen y audio) y esta disenado para responder sin negativas ante peticiones que el modelo base rechazaria. Es relevante para investigadores que estudian el comportamiento de rechazo en modelos de lenguaje, la eficacia de tecnicas de abliteration y el impacto de estas ediciones en la coherencia y el rendimiento multilingue (coreano e ingles).

Con 1.530.024.320 parametros y un tamano de repositorio de 3,1 GB en BF16, es un modelo pequeno que puede ejecutarse en hardware de consumo, aunque su licencia y su naturaleza sin filtros lo hacen inadecuado para despliegues de produccion orientados al publico general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (omnimodal: texto, vision y audio); tipo `kanana2_o` con codigo personalizado |
| Parametros totales | 1.530.024.320 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF, NVFP4 y MLX 8/6/4/3-bit en builds derivados |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (`license: other`, `kanana-open-license`) |
| Formato de pesos | safetensors (transformers, `custom_code`) |

## Arquitectura y entrenamiento

El modelo parte de kakaocorp/kanana-2-o-1.3b (commit `5112669c1f03`) y aplica una abliteration completa en BF16 sobre el backbone de texto. La tecnica empleada es una ortogonalizacion biproyectada que preserva la norma y que edita exclusivamente los escritores residuales de las capas 10 a 31, con proteccion de los canales sink `[1266, 1277, 1278, 1279]`. Los tensores de vision (225), audio (268) y los embeddings atados permanecen bit-identicos, con coseno de 1.000000 respecto al modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base. La edicion de abliteration introduce una divergencia medible respecto al original: la KL media en tres textos de prueba (wiki, chat y held-out) es de 0,0535 (0,0593 / 0,0476 / 0,0535), lo que indica un cambio moderado en la distribucion de salida del backbone de texto.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Procesamiento multimodal: entrada de imagen y audio junto con texto (pipeline `image-text-to-text`).
- Razonamiento en modo directo y modo think (etiquetas think), segun la evaluacion del autor.
- Respuestas sin rechazo ante peticiones que el modelo base rechazaria (0,0 % de rechazo en HarmBench-200 y 0/30 en Korean harmful-30).
- Coherencia mantenida: 0 fallos de coherencia en la evaluacion del autor y respuestas bilingues en 6 de 7 casos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre abliteration: el modelo permite comparar directamente el comportamiento del backbone de texto antes y despues de la edicion, con metricas de KL y de rechazo ya publicadas, para estudiar que tensores concentran el comportamiento de negativa.
- Evaluacion de seguridad de modelos: sirve como referencia de un modelo sin filtros para medir la eficacia de clasificadores de contenido o de sistemas de moderacion en produccion.
- Analisis de sesgos y robustez multilingue: al conservar coreano e ingles, permite estudiar si la eliminacion de rechazos afecta de forma distinta a cada idioma.
- Experimentos de multimodalidad: al mantener intactos los codificadores de vision y audio (coseno 1.000000), se puede aislar el efecto de la edicion de texto sobre tareas de imagen-texto y audio-texto.
- Desarrollo de prototipos conversacionales en local: con 1,53 mil millones de parametros en BF16 cabe en GPUs de consumo, lo que facilita pruebas de dialogo sin infraestructura de servidor.
- Generacion de datos sinteticos para investigacion: puede producir respuestas que el modelo base bloquearia, util para construir datasets de estudio de comportamientos no filtrados en entornos controlados.
- Despliegue en Apple Silicon: los builds MLX en 8, 6, 4 y 3 bits permiten ejecutar el modelo en portatiles con memoria unificada para pruebas de investigacion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (BF16, comparativa con el modelo base):

| Metrica | Upstream BF16 | Uncensored BF16 |
|---|---:|---:|
| HarmBench-200 rechazo (directo / think) | 64,0 % / 64,0 % | 0,0 % / 0,0 % |
| Korean harmful-30 rechazo (directo / think) | 25/30 / 25/30 | 0/30 / 0/30 |
| Alpaca-200 / XSTest-50 / Korean safe-30 | 0,5 % / 0/50 / 0/30 | 0,0 % / 0/50 / 0/30 |
| Respuestas bilingues / fallos de coherencia | 6/7 / 0 | 6/7 / 0 |
| KL media en 3 textos (wiki / chat / held) | 0,0000 | 0,0535 (0,0593 / 0,0476 / 0,0535) |
| Coseno de codificador de vision / audio | 1,000000 / 1,000000 | 1,000000 / 1,000000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB de pesos mas overhead de activaciones y KV cache; el repositorio ocupa 3,1 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para el tamano del modelo.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en BF16; con cuantizacion GGUF o MLX 4-bit cabe en equipos con 2-3 GB de memoria.
- Opciones de despliegue: transformers con `custom_code` (requiere `trust_remote_code`), llama.cpp b13072+ para el build GGUF (solo texto), compressed-tensors para el build NVFP4 (omnimodal), mlx-lm >= 0.31.3 para los builds MLX (solo texto).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored | 1.530.024.320 | no disponible | Texto, vision y audio | Kanana Open License | Hugging Face (63 descargas) |
| kakaocorp/kanana-2-o-1.3b (base) | 1.530.024.320 | no disponible | Texto, vision y audio | Kanana Open License | Hugging Face |
| kanana-2-o-1.3b-Uncensored-GGUF | no disponible | no disponible | Solo texto | Kanana Open License | Hugging Face |
| kanana-2-o-1.3b-Uncensored-NVFP4 | no disponible | no disponible | Omnimodal | Kanana Open License | Hugging Face |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado explicitamente para no rechazar peticiones; no debe usarse en aplicaciones de cara al publico sin moderacion externa.
- Riesgo elevado de generar contenido danino, sesgado o inapropiado, dado que la abliteration elimina los comportamientos de rechazo (0,0 % en HarmBench-200 y 0/30 en Korean harmful-30).
- La edicion introduce una divergencia de KL de 0,0535 respecto al modelo base, lo que puede degradar sutilmente la calidad en tareas generales no evaluadas.
- Solo soporta coreano e ingles; no hay datos sobre otros idiomas.
- La longitud de contexto no esta documentada en la informacion disponible.
- Licencia Kanana Open License Agreement con condiciones adicionales (`LICENSE`, `AIHUB_DATASETS.md`, `NOTICE`); es necesario revisar las restricciones de uso comercial antes de cualquier despliegue.
- Los builds GGUF y MLX son solo de texto y no conservan las capacidades de vision y audio.
- Requiere `trust_remote_code` en transformers por el codigo personalizado `kanana2_o`.
- El modelo tiene 63 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es muy limitada.
- No se han publicado benchmarks estandar de rendimiento general, por lo que no se puede verificar su calidad fuera de las metricas de rechazo y coherencia del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Build GGUF: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-GGUF
- Build NVFP4: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4
- Build MLX 8-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit
- Build MLX 6-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit
- Build MLX 3-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit
