# kingjones777/Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-GGUF

## Resumen

Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-GGUF es una distribución de cuantizaciones GGUF en formato ROCmFP4/ROCmFPX del modelo MoE Ornith-1.5-35B-A3B en su variante "abliterated" (sin rechazo), publicada por el usuario kingjones777. El modelo original pertenece a ornith-ai; la versión abliterated la produce huihui-ai y la cuantización BF16 de partida es de PocketAiHub. Este repositorio añade únicamente la escalera de cuantizaciones ROCmFP4/ROCmFPX, el binario de doble backend (HIP/ROCm y Vulkan) y las mediciones de rendimiento.

El interés principal es que está optimizado específicamente para el AMD Ryzen AI Max+ 395 con gráfica integrada Radeon 8060S (Strix Halo, gfx1151), un SoC con 128 GB de memoria unificada. Con 34.660.610.688 parámetros en los pesos completos (35B en nomenclatura comercial, 3B activos por token según el sufijo A3B), el modelo cabe holgadamente en memoria unificada y ofrece contexto de 131.072 tokens según la configuración documentada.

La relevancia actual radica en que demuestra que en hardware AMD Strix Halo la elección de backend (Vulkan frente a ROCm) pesa aproximadamente diez veces más que la elección de cuantización: las tres variantes de 4 bits quedan dentro del 1,5 % entre sí, mientras que Vulkan gana entre un 8,6 % y un 14,4 % en decodificación y ROCm entre un 45 % y un 67 % en prefill.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), abliterated |
| Parametros totales | 34.660.610.688 (35B) |
| Parametros activos | 3B (sufijo A3B del nombre) |
| Longitud de contexto | 131.072 tokens (configuración cargada y medida) |
| Tipos de cuantizacion | ROCmFP4 (Q4_0_COHERENT, Q4_0_FAST, Q4_0_STRIX_LEAN), ROCmFPX (Q6_0_AGENT, Q8_0_AGENT, Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) de tipo transformer, con 34.660.610.688 parámetros totales y 3B activos por token. El sufijo "abliterated" indica que se ha aplicado una técnica de abliteración (eliminación de la dirección de rechazo en los pesos) sobre el modelo base Ornith-1.5-35B-A3B de ornith-ai, trabajo realizado por huihui-ai. Esta técnica busca reducir la tendencia del modelo a rechazar peticiones, a costa de posibles efectos sobre la alineación y la calidad en ciertos dominios.

La información disponible no detalla los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí está documentado es el proceso de cuantización de este repositorio: parte de un GGUF BF16 de PocketAiHub y aplica formatos ROCmFP4 y ROCmFPX, desarrollados por el equipo ROCmFPX (Carlo Pasquale y colaboradores), sobre el trabajo previo de llama.cpp/ggml. El repositorio incluye también una torre de visión heredada del repositorio fuente (`mmproj-Ornith-1.5-35B-A3B-Abliterated-F16.gguf`), aunque el build medido indica que la visión no está soportada en esa configuración concreta.

## Capacidades

- Generación de texto conversacional y de propósito general en formato de chat (pipeline text-generation, endpoints_compatible).
- Razonamiento en modo "thinking" opcional: las etiquetas think se activan por petición mediante `chat_template_kwargs.enable_thinking`; en el comando de ejemplo se desactiva con `--think off`.
- Generación de código: se han medido 73,8 tok/s en dos prompts de código (media).
- Tool calling / function calling: medido con 7/8 en modo requerido y 7/8 en modo automático.
- Capacidad de agente y enrutamiento de herramientas, con cuantizaciones específicas de 6 y 8 bits etiquetadas AGENT para este fin.
- Soporte de contexto largo: 131.072 tokens cargados, con caché de prompt observada de 6.962 tokens cacheados sobre 6.986 en el segundo turno.
- Capacidad multimodal (visión) heredada mediante el archivo mmproj, aunque no soportada en el build medido.
- Multilingüe: no disponible (no se documentan idiomas).

## Casos de uso

- Asistente conversacional local en Strix Halo: el modelo cabe en los 128 GB de memoria unificada del Ryzen AI Max+ 395 y con la cuantización Q4_0_ROCMFP4_COHERENT ofrece hasta 64,5 tok/s en decodificación con Vulkan, suficiente para chat interactivo multi-turno con contexto largo (131.072 tokens) y caché de prompt eficiente.
- Agentes con uso de herramientas: las variantes Q6_0_ROCMFPX_AGENT y Q8_0_ROCMFPX_AGENT están pensadas para enrutamiento de herramientas; el modelo obtiene 7/8 en tool calls requeridos y automáticos, lo que lo hace apto para bucles agénticos de varios pasos en local.
- Generación de código en local: con 73,8 tok/s en prompts de código y soporte de plantilla Jinja (`--jinja`), puede integrarse en asistentes de programación o pipelines de revisión de código en entornos sin GPU NVIDIA.
- Procesamiento de documentos largos y RAG: el backend ROCm/HIP ofrece entre un 45 % y un 67 % más de velocidad en prefill (hasta 1.783–1.847 tok/s con prompts de 1k y 8k), lo que lo hace adecuado para ingerir documentos extensos y consultas sobre ellos con contexto de 131.072 tokens.
- Despliegue de servidor de inferencia local con API compatible: el servidor llama-server expone un endpoint HTTP (`--host 0.0.0.0 --port 8080`) con soporte de plantilla de chat y penalizaciones configurables, apto para servir a aplicaciones locales o de red interna.
- Investigación sobre modelos sin censura: al tratarse de una variante abliterated, es útil para estudios de alineación, evaluación de sesgos y comparativas entre modelos con y sin mecanismos de rechazo.
- Integración con Lemonade: el repositorio documenta el uso mediante Lemonade (`lemonade pull` y `lemonade chat`), lo que facilita la adopción por usuarios de escritorio con hardware AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de inferencia en Ryzen AI Max+ 395 (128 GB, Super Roc 0.20.0, una petición a la vez, 2026-11-23):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 20 s |
| Prompt tok/s (p1k) | 1783,0 |
| Prompt tok/s (p8k) | 1847,1 |
| Generacion tok/s (p1k) | 73,2 |
| Generacion tok/s (p8k) | 67,25 |
| Generacion de codigo tok/s | 73,8 (media de 2 prompts) |
| Tool calls (requerido / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / prompt) | 6962 / 6986 |
| Contexto cargado | 131.072 tokens |
| Vision | no soportada en este build |
| Drafter | desactivado |

Comparativa de cuantizaciones (rendimiento relativo):

| Archivo | ftype | Tamano | BPW | Mejor para |
|---|---:|---:|---:|---|
| Q4_0_ROCMFP4_COHERENT | 102 | 18,5 GiB | 4,58 | Mejor decodificación en Vulkan (64,5 tok/s) |
| Q4_0_ROCMFP4_FAST | 103 | 17,4 GiB | 4,30 | Mejor decodificación y prefill en ROCm (57,4 / 426) |
| Q4_0_ROCMFP4_STRIX_LEAN | 106 | 17,5 GiB | 4,33 | Equilibrado; mayor consistencia en Vulkan |
| Q6_0_ROCMFPX_AGENT | 114 | 30,1 GiB | 7,45 | Enrutamiento de agentes/herramientas en 6 bits |
| Q8_0_ROCMFPX_AGENT | 115 | 33,9 GiB | 8,40 | Enrutamiento de agentes/herramientas en 8 bits |
| Q8_0_ROCMFPX | 111 | 33,4 GiB | 8,27 | Mayor precisión general en 8 bits |

Diferencia de backend: Vulkan es entre un 8,6 % y un 14,4 % más rápido en decodificación; ROCm es entre un 45 % y un 67 % más rápido en prefill. Las tres variantes de 4 bits quedan dentro del 1,5 % entre sí. Estabilidad verificada: 0 generaciones truncadas en 48 en Vulkan y 0 en 48 en ROCm.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: entre 17,4 GiB (Q4_0_ROCMFP4_FAST) y 33,9 GiB (Q8_0_ROCMFPX_AGENT), más el archivo mmproj F16 si se usa visión.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo, gfx1151), con 128 GB de memoria unificada.
- Otras GPU AMD en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el build AMD Preview 1; sin velocidades publicadas.
- GPU con menos memoria: puede mantener algunas capas en memoria del sistema a menor velocidad.
- Cabe en GPU de consumo: sí, en el SoC Strix Halo con memoria unificada; no se documenta compatibilidad con GPU NVIDIA.
- Opciones de despliegue: Super Roc (motor de inferencia local para Strix Halo), llama-server (llama.cpp) con backend HIP/ROCm o Vulkan seleccionable con `-dev`, y Lemonade (`lemonade pull` / `lemonade chat`).
- Latencia y throughput: 73,2 tok/s de generación y 1.783 tok/s de prompt con contexto de 1k; 67,25 tok/s de generación y 1.847 tok/s de prompt con contexto de 8k; carga en 20 s.
- Requisito adicional: se necesita un build de ROCmFPX (el README indica "You need a ROCmFPX build", texto que queda cortado en la información disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-GGUF (este) | 35B totales, 3B activos (MoE) | 131.072 tokens | 73,2 tok/s gen / 1.783 tok/s prompt en Strix Halo | Apache 2.0 | GGUF en Hugging Face |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B totales, 3B activos (MoE) | no disponible | no disponible | no disponible | Hugging Face |
| huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated | 35B totales, 3B activos (MoE) | no disponible | no disponible | no disponible | Hugging Face |
| PocketAiHub/Ornith-1.5-35B-A3B-Abliterated-GGUF | 35B totales, 3B activos (MoE) | no disponible | no disponible | no disponible | GGUF en Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base y predecesores en la información proporcionada, por lo que la comparativa se limita a la relación de derivación y a los formatos de distribución.

## Limitaciones y advertencias

- Alucinación: no hay datos de evaluación de calidad o de tasas de alucinación en la información disponible; al ser un modelo abliterated, la eliminación de la dirección de rechazo puede degradar la fiabilidad en dominios sensibles.
- Sesgos conocidos: no disponibles; la abliteración puede amplificar sesgos o contenido no deseado al reducir los mecanismos de rechazo.
- Limitaciones de contexto o idioma: se documenta contexto de 131.072 tokens, pero no se especifican idiomas soportados ni calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser una obra derivada de modelos base cuyas licencias no se detallan en la información disponible, conviene verificar las licencias de ornith-ai, huihui-ai y PocketAiHub antes de uso comercial.
- Caveats para producción: el modelo está optimizado para Strix Halo (gfx1151); en otras GPU AMD el soporte es de vista previa y sin velocidades publicadas. La visión no está soportada en el build medido. Se requiere un build de ROCmFPX. El rendimiento medido es con una sola petición concurrente.
- El repositorio ocupa 162,7 GB, aunque cada archivo individual es mucho menor; conviene descargar solo la cuantización necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-GGUF
- Modelo base (PocketAiHub): https://huggingface.co/PocketAiHub/Ornith-1.5-35B-A3B-Abliterated-GGUF
- Modelo abliterated (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Modelo original (ornith-ai): https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
