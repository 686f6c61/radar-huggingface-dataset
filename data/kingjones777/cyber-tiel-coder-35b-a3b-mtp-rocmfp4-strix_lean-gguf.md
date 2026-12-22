# kingjones777/Cyber-Tiel-Coder-35B-A3B-MTP-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Cyber-Tiel-Coder-35B-A3B-MTP-ROCmFP4-STRIX_LEAN-GGUF es una cuantización GGUF publicada por el usuario kingjones777 de un modelo de mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, derivado de peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF-MTP y, en última instancia, de huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated. Está pensada para ejecutarse con Super Roc, un motor de inferencia optimizado para GPUs AMD (RDNA 3, RDNA 3.5 y RDNA 4), y en particular para el chip Strix Halo (Ryzen AI Max+ 395, gfx1151).

El repositorio empaqueta el checkpoint en un único archivo ROCmFP4 STRIX_LEAN de 18,29 GiB con un bloque MTP (multi-token prediction) embebido en precisión de 8 bits (Q8_0), lo que permite decodificación especulativa sin archivo drafter separado. Incluye además un proyector de visión BF16 (`mmproj-BF16.gguf`) para entrada de imagen. La arquitectura declarada es `qwen35moe`, de 40 capas, con licencia MIT y soporte de inglés y chino.

Su relevancia radica en que ofrece una alternativa de despliegue local para hardware AMD con memoria unificada, con velocidades medidas de hasta 91,6 tok/s en generación y 1.750,5 tok/s en procesamiento de prompt sobre Strix Halo, manteniendo una perplejidad solo un 0,90% superior a la del checkpoint fuente en Q8_K_XL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35moe (MoE, 40 capas) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 131.072 tokens (configurado en el comando de ejemplo) |
| Tipos de cuantizacion | ROCmFP4 STRIX_LEAN (4,4235 bits por peso en 753 tensores), bloque MTP embebido en Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (modelo) + GGUF BF16 (proyector de visión) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos de 40 capas con 35B parámetros totales y 3B activos por token, identificado en los metadatos como `qwen35moe`. La cuantización se realizó con la herramienta `superroc-quant` en modo `ROCmFP4` `STRIX_LEAN` sin imatrix, almacenando el bloque MTP embebido en `Q8_0` (4,4235 bits por peso en 753 tensores). El checkpoint fuente es `Cyber-Tiel-Coder-35B-A3B-MTP-UD-Q8_K_XL.gguf` (revisión `04b28a94`) de peculiar-ragdoll, que a su vez parte de `huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la inclusión de un cabezal MTP (multi-token prediction) embebido que actúa como drafter para decodificación especulativa, con una tasa de aceptación medida del 80,0% en prompts de código con `-d 2` y del 69,2% con `-d 3`. En doce prompts de prueba a temperatura 0, las respuestas con decodificación especulativa MTP `-d 2` fueron idénticas byte a byte a las obtenidas sin drafter. El modelo también incorpora un proyector de visión BF16 para entrada de imagen.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Generación de código, con rendimiento medido de 119,6 tok/s en prompts de código.
- Razonamiento multi-turno con ventana de contexto de hasta 131.072 tokens.
- Soporte de tool calling / function calling: 7/7 llamadas correctas en modo `tool_choice` required y 7/7 en modo auto, tanto con drafter como sin él.
- Entrada de imagen mediante el proyector de visión `mmproj-BF16.gguf` (verificado con el drafter MTP `-d 2` cargado en la release 0.22.8).
- Decodificación especulativa integrada mediante cabezal MTP embebido, sin archivo drafter externo.
- Modo de razonamiento desactivable mediante el parámetro `--think off` en el servidor Super Roc.
- Reutilización de caché de prefijo en dos turnos: 1.090/1.115 tokens (97,8%).

## Casos de uso

- Asistente de código en local sobre hardware AMD Strix Halo: el modelo alcanza 119,6 tok/s en generación de código con el drafter MTP activo, lo que lo hace viable para autocompletado y generación de funciones en un entorno de desarrollo sin GPU NVIDIA.
- Atención al cliente multi-turno: la ventana de 131.072 tokens permite mantener conversaciones largas con historial extenso y documentos de referencia en contexto, con soporte de inglés y chino.
- Agentes con tool calling: los 7/7 aciertos en llamadas a herramientas en modo required y auto lo habilitan para pipelines de agentes que invocan APIs externas o funciones del sistema.
- Análisis de imágenes con texto asociado: el proyector BF16 permite tareas de image-text-to-text como descripción de capturas, extracción de información de diagramas o soporte a documentación técnica con imágenes.
- Despliegue en servidores con memoria unificada: al caber en 18,29 GiB más 0,84 GiB del proyector, puede ejecutarse en equipos con 32 GB o más de memoria unificada en Strix Halo, sin necesidad de GPU dedicada de gran VRAM.
- Procesamiento de prompts largos: con 1.750,5 tok/s en procesamiento de prompt de 1.566 tokens y 1.815,5 tok/s en 13.384 tokens, es adecuado para tareas de resumen o análisis sobre documentos extensos.
- Experimentación con decodificación especulativa: el bloque MTP embebido permite comparar configuraciones (`-d 2`, `-d 3`, sin drafter) sin gestionar archivos adicionales, útil para investigación en optimización de inferencia.

## Benchmarks y rendimiento

Rendimiento medido en Super Roc 0.22.8 sobre AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, una petición a la vez, temperatura 0, caché de prompt en frío:

| Medición | MTP `-d 2` | MTP `-d 3` | Sin drafter |
|---|---:|---:|---:|
| Procesamiento de prompt, 1.566 tokens | 1.750,5 tok/s | 1.761,6 tok/s | 1.751,4 tok/s |
| Generación tras prompt de 1.566 tokens (hasta 256 tokens) | 91,6 tok/s | 88,4 tok/s | 75,8 tok/s |
| Procesamiento de prompt, 13.384 tokens | 1.815,5 tok/s | 1.836,7 tok/s | 1.860,5 tok/s |
| Generación tras prompt de 13.384 tokens (hasta 256 tokens) | 75,5 tok/s | 80,2 tok/s | 68,5 tok/s |
| Procesamiento de prompt, 26.821 tokens | 1.769,5 tok/s | 1.773,4 tok/s | 1.779,9 tok/s |
| Generación tras prompt de 26.821 tokens (hasta 256 tokens) | 79,5 tok/s | 78,8 tok/s | 63,1 tok/s |
| Generación de código, 6 prompts, hasta 256 tokens, media (rango) | 119,6 tok/s (117,0-122,6) | 119,5 tok/s (115,9-125,2) | 75,7 tok/s (75,6-75,7) |
| Tokens draft aceptados en esos prompts | 934/1167 (80,0%) | 1007/1455 (69,2%) | sin drafter |
| Llamadas a herramienta correctas, `tool_choice` required / auto | 7/7 / 7/7 | 7/7 / 7/7 | 7/7 / 7/7 |

Calidad (perplejidad en `long6k`, `n_ctx` 4096, 4.094 tokens evaluados):

| Archivo | Perplejidad | Delta vs fuente |
|---|---:|---:|
| `Cyber-Tiel-Coder-35B-A3B-MTP-UD-Q8_K_XL.gguf` (fuente) | 8,21256 | baseline |
| `Cyber-Tiel-Coder-35B-A3B-MTP-Q4_0_ROCMFP4_STRIX_LEAN.gguf` | 8,28668 | +0,07412 (+0,90%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo del modelo ocupa 18,29 GiB y el proyector de visión 0,84 GiB; se requiere memoria suficiente para ambos más el contexto (el comando de ejemplo usa 131.072 tokens de contexto, lo que incrementa el uso de memoria).
- GPU recomendadas: el hardware de referencia es AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo) y 128 GB de memoria unificada.
- Otras GPUs AMD: hay una build preview (AMD Preview 1) que funciona en RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). No hay velocidades publicadas para estos chips. Si la GPU tiene menos memoria que el modelo, algunas capas pueden mantenerse en memoria del sistema a menor velocidad.
- GPUs consumer: no se proporcionan datos de compatibilidad con GPUs NVIDIA ni con GPUs AMD consumer de gama de escritorio; el modelo está orientado a hardware AMD con memoria unificada.
- Opciones de despliegue: Super Roc (`superroc serve`), con parámetros `--context 131072 --think off --speculative mtp -d 2 --min-draft-tokens 1 --prompt-lookup` y `--mmproj` para entrada de imagen. No se mencionan otras herramientas (llama.cpp, vLLM, Ollama, TGI) en la información disponible.
- Latencia y throughput: ver la tabla de benchmarks; en Strix Halo se miden hasta 91,6 tok/s de generación y 1.750,5 tok/s de procesamiento de prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Tiel-Coder-35B-A3B-MTP-ROCmFP4-STRIX_LEAN | 35B totales / 3B activos | 131.072 tokens | 91,6 tok/s generación, 1.750,5 tok/s prompt (Strix Halo) | MIT | Hugging Face (GGUF) |
| Cyber-Tiel-Coder-35B-A3B-MTP-UD-Q8_K_XL (fuente) | 35B totales / 3B activos | no disponible | Perplejidad 8,21256 en `long6k` | no disponible | Hugging Face |
| Huihui-Ornith-1.5-35B-A3B-abliterated (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una cuantización ROCmFP4 STRIX_LEAN sin imatrix, con una pérdida de calidad del 0,90% en perplejidad frente al checkpoint fuente Q8_K_XL; puede degradar tareas sensibles a precisión.
- El modelo base es una versión "abliterated", lo que implica que se han eliminado o reducido los mecanismos de rechazo; existe riesgo de generar contenido no deseado o inapropiado y de sesgos no documentados.
- Solo se declaran inglés y chino como idiomas soportados; no hay datos sobre calidad en otros idiomas.
- Las velocidades publicadas corresponden exclusivamente a Strix Halo (gfx1151); no hay mediciones para otras GPUs AMD ni para NVIDIA, y el soporte en otras arquitecturas AMD es una build preview sin cifras de rendimiento.
- La decodificación especulativa MTP está verificada como equivalente byte a byte solo a temperatura 0 en doce prompts; a temperaturas mayores la equivalencia no está garantizada.
- El despliegue depende de Super Roc, un motor específico; no se documenta compatibilidad con llama.cpp, vLLM, Ollama u otras herramientas.
- El recuento de parámetros (35B totales / 3B activos) proviene de la model card y no está verificado de forma independiente.
- La licencia MIT se aplica al repositorio de la cuantización; no se especifica la licencia del checkpoint base ni de los modelos intermedios.
- El tamaño del repositorio es de 20,5 GB, lo que puede limitar el despliegue en equipos con menos memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Cyber-Tiel-Coder-35B-A3B-MTP-ROCmFP4-STRIX_LEAN-GGUF
- Checkpoint fuente: https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF-MTP
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Release AMD Preview 1 de Super Roc: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de compatibilidad con GPUs AMD: https://github.com/kingjones30/superroc/issues/4
