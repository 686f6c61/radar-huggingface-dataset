# kingjones777/Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF

## Resumen
Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen/Qwen3.8-27B, publicadas por el usuario kingjones777. El modelo base de 27B se distribuye aquí en formato ROCmFP4, un formato de 4 bits optimizado para GPU AMD, y en variantes ROCmFPX de 6 y 8 bits, orientadas al chip Strix Halo (Ryzen AI Max+ 395, gfx1151) con 128 GiB de memoria. El autor produce además una variante "uncensored" mediante técnica de abliteración, que elimina el comportamiento de rechazo de contenido.

La relevancia del artefacto reside en que reúne un modelo de 27B en un consumo de memoria de 14,3 a 24,85 GB, lo que permite ejecutarlo en un sistema con memoria unificada como Strix Halo, con soporte de decodificación especulativa mediante un drafter MTP y con un contexto configurado de 131.072 tokens. Incluye además un proyector multimodal (archivo mmproj Q8_0), aunque la variante de tiempo de ejecución Super Roc 0.20.0 citada por el autor declara que la visión no está soportada en esa build.

Se trata de un artefacto de investigación: según la propia model card, la abliteración elimina el contenido de rechazo pero no añade capacidades, y el repositorio alineado debe seguir siendo el valor por defecto en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformador de Qwen/Qwen3.8-27B; la model card menciona capas de feed-forward, atención y capas recurrentes) |
| Parametros totales | 26.895.998.464 (según metadatos del Hub para los pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (valor usado en la línea de comandos de ejemplo) |
| Tipos de cuantizacion | ROCmFP4 de 4 bits (4,25 bits por peso en FAST; 4,34 bits por peso en STRIX_LEAN); ROCmFPX de 6 bits (6,5 bits por peso); ROCmFPX mixto de 6 y 8 bits (7,39 bits por peso); Q6_0 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (variantes para llama.cpp / Super Roc); archivos auxiliares mmproj Q8_0/FP16 y drafter MTP Q4_0 |

Detalle de los archivos principales, según la cabecera de los propios ficheros:

| Archivo | Cuantizacion | Bits por peso (media) | Tamano |
|---|---|---:|---:|
| Qwen3.8-27B-Uncensored-ROCmFP4-FAST.gguf | 4-bit | 4,25 | 14,3 GB |
| Qwen3.8-27B-Uncensored-ROCmFP4-STRIX_LEAN.gguf | 4-bit | 4,34 | 14,58 GB |
| Qwen3.8-27B-Uncensored-Q6_0_ROCMFPX_LEAN.gguf | 6-bit | 6,5 | 21,86 GB |
| Qwen3.8-27B-Uncensored-Q6_0_ROCMFPX_AGENT.gguf | mixto 6 y 8-bit | 7,39 | 24,85 GB |

Archivos auxiliares: `mmproj-Qwen3.8-27B-Q8_0.gguf` (Q8_0/FP16, 0,63 GB) y `mtp-Qwen3.8-27B-Q4_0.gguf` (Q4_0, 1,67 GB, drafter MTP). Las normas y escalas se mantienen en FP32.

## Arquitectura y entrenamiento
La información disponible no detalla el entrenamiento del modelo base Qwen/Qwen3.8-27B; este repositorio es una cuantización del mismo sobre el que se ha aplicado abliteración. La model card menciona que las capas están organizadas en feed-forward, atención, capas recurrentes, embedding de entrada y cabeza de salida, lo que apunta a una arquitectura híbrida del modelo base, aunque no se especifica la proporción de capas de cada tipo ni el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Las innovaciones técnicas documentadas en este artefacto son de cuantización e inferencia: ROCmFP4 es un formato de 4 bits específicamente diseñado para GPU AMD, con 4,25 bits por peso usando una escala por cada 32 pesos, o 4,5 bits por peso con dos escalas por cada 32 pesos. Se acompaña de ROCmFPX para las variantes de 6 y 8 bits. Además, se distribuye un drafter MTP para decodificación especulativa (el ejemplo usa `--spec-draft-n-max 4`, es decir, 4 tokens de borrador por paso) y se menciona el uso de prompt lookup. El formato ROCmFP4 no es conocido por Hugging Face, por lo que la etiqueta que muestra el Hub para el repositorio puede diferir de los bits reales leídos de las cabeceras.

## Capacidades
- Generación de texto conversacional, con plantilla de chat y control de modo de razonamiento mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Generación de código: el autor reporta velocidad de decodificación de 42,80 tok/s en código frente a 23,08 tok/s en prosa con la variante FAST 103 y MTP.
- Razonamiento de varios pasos y llamadas a herramientas: la tabla de mediciones incluye un resultado de 7/8 en tool calls en modo required y 7/8 en modo auto.
- Contexto largo: 131.072 tokens cargados en las mediciones.
- Soporte experimental de visión mediante el archivo `mmproj-Qwen3.8-27B-Q8_0.gguf`; sin embargo, la build medida de Super Roc 0.20.0 declara la visión como no soportada.
- Multilingüe: no disponible (no se especifican idiomas en los metadatos ni en la model card).
- Decodificación especulativa con drafter MTP y prompt cache entre turnos (6.962 de 6.986 tokens de prompt sirvieron desde caché en el segundo turno).

## Casos de uso
- Asistente local con contexto largo en equipos Strix Halo: con 14,3 a 14,58 GB de peso de modelo en un sistema de 128 GiB de memoria unificada, permite cargar 131.072 tokens de contexto y mantener conversaciones de 14.400 a 22.200 tokens con procesamiento de prompt de 720 tok/s según el autor.
- Generación de código en local: la variante FAST 103 con MTP alcanza 42,80 tok/s en prompts de código, suficiente para completado interactivo en el propio portátil o equipo de sobremesa sin GPU dedicada.
- Flujos de agentes con llamadas a herramientas: el resultado de 7/8 en tool calling sugiere que el formato de conversación del modelo soporta herramientas; el tamaño de 14,3 GB permite encajar modelo y gestor de contexto en memoria unificada junto con el resto del sistema.
- Investigación sobre alineación y seguridad: el artefacto permite estudiar el comportamiento de un modelo tras abliteración, comparando sus salidas con el repositorio alineado que el autor recomienda como valor por defecto.
- Evaluación de cuantizaciones de 4 bits en GPU AMD: la disponibilidad de variantes FAST 103, STRIX_LEAN 106 y Q6 permite medir el impacto de la cuantización en perplejidad y velocidad; el autor reporta para STRIX_LEAN 106 alineado 13,59 GiB y PPL 5,8871.
- Servicio de texto con API compatible con OpenAI: el repositorio incluye la etiqueta `endpoints_compatible` y el motor Super Roc expone `superroc serve --port 8080`, lo que facilita integración en scripts y pipelines internos.
- Procesamiento de documentos muy largos: aunque la visión no funcione en la build medida, el contexto de 131.072 tokens permite resumir, clasificar o extraer información de documentos extensos en una sola pasada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Las mediciones que sí figuran son de rendimiento de inferencia, no de calidad:

| Componente | Medida | Resultado |
|---|---|---:|
| Super Roc 0.26.6 en Lemonade, Ryzen AI Max+ 395, 128 GiB, MTP con 4 tokens de borrador | Prompt processing (prompts de 14.400 a 22.200 tokens) | 720 tok/s |
| Super Roc 0.26.6 en Lemonade, mismo sistema | Generación | 44,4 tok/s |
| Super Roc 0.20.0, misma máquina | Prompt tok/s (p1k / p8k) | 610,8 / 626,0 |
| Super Roc 0.20.0, misma máquina | Generación tok/s (p1k / p8k) | 14,73 / 14,06 |
| Super Roc 0.20.0, misma máquina | Generación de código tok/s (media de 2 prompts) | 14,8 |
| Unc FAST 103, decode @8K con MTP | Prosa / código | 23,08 / 42,80 tok/s |
| Unc STRIX_LEAN 106, decode @8K con MTP | Prosa / código | 24,73 / 42,70 tok/s |
| Alineado STRIX 105, MTP n=4 (publicado) | Decode | 30,30 tok/s |
| Alineado STRIX_LEAN 106 (publicado) | Tamaño / perplejidad | 13,59 GiB / PPL 5,8871 |

Condiciones declaradas: Ryzen AI Max+ 395, Radeon 8060S, gfx1151, 128 GB, ROCm 7.2.4, una petición a la vez, sin caché de prompt en la medición de 0.26.6, y tiempo de carga de 4 segundos.

## Requisitos de hardware
- VRAM o memoria unificada estimada: 14,3 GB (FAST), 14,58 GB (STRIX_LEAN), 21,86 GB (Q6_0 LEAN) y 24,85 GB (Q6_0 AGENT), más 0,63 GB del mmproj y 1,67 GB del drafter MTP.
- GPU objetivo: AMD Strix Halo (Ryzen AI Max+ 395, iGPU Radeon 8060S, gfx1151) con 128 GiB de memoria unificada y ROCm 7.2.4.
- Otras GPU AMD: build de previsualización para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). No hay velocidades publicadas para esos chips; el autor pide que se reporten los resultados.
- Cabe en GPU de consumo: las variantes de 4 bits de 14,3 a 14,58 GB podrían caber en tarjetas con 16 GB o más (por ejemplo, RTX 4090 o 5080), pero estas cuantizaciones ROCmFP4 están pensadas para AMD y no se publican medidas en GPU NVIDIA. En GPUs con menos memoria que el modelo, se pueden mantener algunas capas en memoria del sistema a costa de velocidad.
- Motores de despliegue: Super Roc (motor propio para Strix Halo), con integración en Lemonade (`lemonade pull` y `lemonade chat`). El formato GGUF permite también llama.cpp, aunque las cuantizaciones ROCmFP4 no sean reconocidas por el Hub de Hugging Face.
- Latencia y throughput: 44,4 tok/s de generación y 720 tok/s de prompt con Super Roc 0.26.6 y MTP; 14,73 tok/s de generación con Super Roc 0.20.0 sin drafter; 42,80 tok/s en código con MTP y contexto de 8K. Tiempo de carga de 4 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF (este) | 26.895.998.464 | 131.072 tokens | 44,4 tok/s generación y 720 tok/s prompt (Super Roc 0.26.6, MTP) | apache-2.0 | GGUF en Hugging Face, 7.218 descargas, 9 likes |
| kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF (alineado) | mismos pesos base | 131.072 tokens | 30,30 tok/s con MTP n=4; STRIX_LEAN 106 con PPL 5,8871 | apache-2.0 | GGUF en Hugging Face; recomendado por el autor como valor por defecto |
| Qwen/Qwen3.8-27B (base) | 27B (pesos completos 26.895.998.464) | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento de razonamiento o código frente a modelos de la misma categoría. La única comparación cuantitativa sólida es entre variantes del mismo modelo: la versión sin drafter rinde 14,73 tok/s de generación, la versión con MTP sube a 30,30 tok/s (alineado) y a 42,70-42,80 tok/s en código (uncensored), lo que supone entre 2 y 3 veces más velocidad de decodificación.

## Limitaciones y advertencias
- La model card advierte explícitamente de que la abliteración elimina el rechazo de contenido pero no añade capacidades; es un artefacto de investigación y no debe usarse como opción por defecto en un producto.
- Un modelo sin mecanismos de rechazo puede producir contenido sensible, ofensivo o inseguro con mucha más facilidad que el modelo alineado; requiere filtros y controles propios si se expone a usuarios.
- El formato ROCmFP4 no está reconocido por Hugging Face, por lo que la etiqueta de cuantización que muestra el Hub puede no coincidir con los bits reales del archivo.
- La build de Super Roc 0.20.0 declara la visión como no soportada, pese a incluir el archivo mmproj; no se debe asumir capacidad multimodal sin verificar la build.
- Las velocidades publicadas corresponden casi todas a un único equipo (Ryzen AI Max+ 395, gfx1151, 128 GB, ROCm 7.2.4, una petición a la vez); no hay datos de rendimiento para otras GPU AMD ni para NVIDIA.
- No se especifican los idiomas soportados ni la composición del entrenamiento del modelo base, lo que dificulta evaluar el rendimiento multilingüe.
- El tamaño del repositorio es de 77,9 GB en total, muy superior al de un único archivo de pesos, por lo que hay que seleccionar descarga por archivo.
- La licencia apache-2.0 se declara tanto en el modelo base como en este repositorio, pero el uso comercial de una variante abliterada conlleva riesgos adicionales de gobernanza y responsabilidad.
- Las cuantizaciones de 4 bits introducen pérdida de precisión respecto al BF16; el autor solo publica perplejidad comparada para la variante alineada STRIX_LEAN 106 (PPL 5,8871), no para las uncensored.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio alineado del autor: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build de previsualización para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencia para reportar resultados en otras GPU: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Vídeo de demostración: https://huggingface.co/kingjones777/Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF/resolve/main/media/qwen3.8-27b-uncensored.mp4
