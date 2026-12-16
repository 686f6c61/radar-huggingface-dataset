# kingjones777/Cyber-Tiel-Coder-35B-A3B-MTP-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Cyber-Tiel-Coder-35B-A3B-MTP-ROCmFP4-STRIX_LEAN-GGUF es una cuantización GGUF de un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos, derivado de `peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF-MTP`, que a su vez parte de `huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated`. Lo publica el usuario `kingjones777` bajo licencia MIT y está orientado a ejecución local en hardware AMD con soporte ROCm, en concreto en el APU Ryzen AI Max+ 395.

Su rasgo diferencial es el formato de cuantización ROCmFP4 `STRIX_LEAN`, que comprime el checkpoint a unos 18,29 GiB manteniendo el bloque MTP (multi-token prediction) embebido a 8 bits (`Q8_0`), de modo que el modelo puede actuar como su propio drafter en decodificación especulativa sin fichero auxiliar. Incluye además el proyector de visión en BF16 (`mmproj-BF16.gguf`), lo que habilita entrada de imagen.

Es relevante ahora porque demuestra que un MoE de 35B con contexto declarado de 131.072 tokens puede servirse en un equipo de consumo de gama alta con 128 GB de memoria unificada, alcanzando cifras de generación de 91,6 tok/s en texto y 119,6 tok/s en código con el drafter MTP activo, con una pérdida de perplejidad de solo el 0,90 % frente al checkpoint de origen en Q8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35moe` (transformer MoE), 40 capas |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 131.072 tokens (según el comando de servicio del autor) |
| Tipos de cuantizacion | ROCmFP4 `STRIX_LEAN` para el modelo (4,4235 bits por peso en 753 tensores), bloque MTP embebido en `Q8_0`, proyector de visión en BF16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamano del repositorio | 20,5 GB |
| Fichero principal | `Cyber-Tiel-Coder-35B-A3B-MTP-Q4_0_ROCMFP4_STRIX_LEAN.gguf` (18,29 GiB) |
| Proyector de vision | `mmproj-BF16.gguf` (0,84 GiB) |
| Pipeline | image-text-to-text |
| Descargas | 919 |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos de 40 capas con 35B parámetros totales y 3B activos por token, identificado en los metadatos como `qwen35moe`. Esta proporción de activación (menos del 10 % de los parámetros) es lo que permite que la inferencia sea viable en memoria unificada de un APU, ya que solo se cargan y computan los expertos seleccionados por token.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Sí se indica que el modelo base es una versión "abliterated" de `Huihui-Ornith-1.5-35B-A3B`, es decir, un ajuste que elimina o atenúa los mecanismos de rechazo del modelo original. La innovación técnica destacable en esta publicación es la cuantización y el empaquetado: cuantización ROCmFP4 `STRIX_LEAN` construida con `superroc-quant` sin imatrix, con el bloque MTP (multi-token prediction) embebido en precisión de 8 bits para servir de drafter especulativo propio, más un proyector de visión BF16 separado.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarado `image-text-to-text`.
- Entrada de imagen mediante el proyector `mmproj-BF16.gguf` (verificado en la release 0.22.8 con el drafter MTP `-d 2` cargado).
- Tool calling / function calling: el autor reporta 7/7 llamadas correctas tanto con `tool_choice` en modo `required` como en `auto`, con y sin drafter.
- Decodificación especulativa nativa mediante el bloque MTP embebido, con tasas de aceptación de tokens redactados del 80,0 % (`-d 2`) y del 69,2 % (`-d 3`) en pruebas de generación de código.
- Generación de código, con rendimiento medido superior al de texto general (119,6 tok/s frente a 91,6 tok/s).
- Soporte multilingüe limitado a inglés y chino según los metadatos.
- Modo de razonamiento desactivable mediante el parámetro `--think off` en el servidor de referencia.
- Reutilización de caché de prefijo en conversaciones de dos turnos (1.090/1.115 tokens, 97,8 %).

## Casos de uso

- Asistencia de programación en local: el modelo alcanza 119,6 tok/s medios en generación de código con el drafter MTP, lo que lo hace adecuado para autocompletado y generación de funciones en un IDE sin depender de la nube, siempre que el equipo tenga memoria suficiente para los 18,29 GiB del fichero.
- Agentes con tool calling: los 7/7 aciertos en llamadas a herramientas con `tool_choice` obligatorio y automático permiten integrarlo en flujos de agente que consultan APIs o ejecutan funciones, aunque conviene validar el comportamiento en producción con pruebas propias.
- Procesamiento de documentos largos: con contexto declarado de 131.072 tokens y un rendimiento de 1.769,5 tok/s en preprocesado de prompts de 26.821 tokens, es viable el análisis de contratos, informes o bases de código extensas en una sola pasada.
- Atención al cliente automatizada: la combinación de conversación multi-turno, caché de prefijo con 97,8 % de reutilización y tool calling permite construir bots que mantienen contexto entre turnos y consultan sistemas internos.
- Análisis de capturas y diagramas: con el proyector `mmproj-BF16.gguf` puede procesar imágenes junto a texto, por ejemplo para describir diagramas de arquitectura o extraer información de capturas de pantalla en documentación técnica.
- Despliegue en estación de trabajo AMD: el formato ROCmFP4 está pensado para el Ryzen AI Max+ 395 con 128 GB de memoria unificada, lo que permite servir el modelo en local con `superroc serve` sin GPU discreta de datacenter.
- Experimentación con decodificación especulativa: al incluir el bloque MTP embebido, sirve como banco de pruebas para medir ganancias de throughput con distintos valores de `-d` y comparar con `--speculative off`.

## Benchmarks y rendimiento

Mediciones del autor en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, release 0.22.8, temperatura 0 y caché de prompt en frío:

| Medicion | MTP `-d 2` | MTP `-d 3` | Sin drafter |
|---|---:|---:|---:|
| Preprocesado, prompt de 1.566 tokens | 1.750,5 tok/s | 1.761,6 tok/s | 1.751,4 tok/s |
| Generacion tras prompt de 1.566 tokens | 91,6 tok/s | 88,4 tok/s | 75,8 tok/s |
| Preprocesado, prompt de 13.384 tokens | 1.815,5 tok/s | 1.836,7 tok/s | 1.860,5 tok/s |
| Generacion tras prompt de 13.384 tokens | 75,5 tok/s | 80,2 tok/s | 68,5 tok/s |
| Preprocesado, prompt de 26.821 tokens | 1.769,5 tok/s | 1.773,4 tok/s | 1.779,9 tok/s |
| Generacion tras prompt de 26.821 tokens | 79,5 tok/s | 78,8 tok/s | 63,1 tok/s |
| Generacion de codigo, 6 prompts, media | 119,6 tok/s | 119,5 tok/s | 75,7 tok/s |
| Tokens redactados aceptados | 934/1167 (80,0 %) | 1007/1455 (69,2 %) | no aplica |
| Tool calls correctas (`required` / `auto`) | 7/7 / 7/7 | 7/7 / 7/7 | 7/7 / 7/7 |

Calidad medida como perplejidad en `long6k` (`n_ctx` 4096, 4.094 tokens evaluados):

| Fichero | Perplejidad | Delta frente al origen |
|---|---:|---:|
| `Cyber-Tiel-Coder-35B-A3B-MTP-UD-Q8_K_XL.gguf` (origen) | 8,21256 | línea base |
| `Cyber-Tiel-Coder-35B-A3B-MTP-Q4_0_ROCMFP4_STRIX_LEAN.gguf` | 8,28668 | +0,07412 (+0,90 %) |

El autor reporta además que, en doce prompts de prueba a temperatura 0, las respuestas con `--speculative mtp -d 2 --min-draft-tokens 1 --prompt-lookup` son idénticas byte a byte a las obtenidas con `--speculative off` (12/12). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el fichero principal ocupa 18,29 GiB; con el proyector de visión (0,84 GiB) y la caché KV para contexto largo, el autor usa un equipo con 128 GB de memoria unificada.
- GPU recomendadas: el autor valida en AMD Ryzen AI Max+ 395 con gráficos Radeon 8060S (gfx1151) y ROCm 7.2.4. No hay datos de funcionamiento en GPU NVIDIA (A100, H100, RTX 4090) ni en Apple Silicon.
- Cabe en GPU de consumo: no hay datos que confirmen su ejecución en tarjetas de consumo con 24 GB o menos; el formato ROCmFP4 está orientado a hardware AMD con ROCm.
- Opciones de despliegue: el autor documenta `superroc serve` (release 0.22.8) con los parámetros `--context 131072 --think off --speculative mtp -d 2 --min-draft-tokens 1 --prompt-lookup` y `--mmproj` para entrada de imagen. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 91,6 tok/s de generación en texto y 119,6 tok/s en código con `-d 2`; 1.750,5 tok/s de preprocesado en prompts de 1.566 tokens.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Los únicos puntos de referencia internos son el checkpoint de origen en Q8 (`UD-Q8_K_XL`, perplejidad 8,21256) y la propia ejecución sin drafter especulativo (75,8 tok/s frente a 91,6 tok/s en generación de texto, y 75,7 tok/s frente a 119,6 tok/s en código).

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Tiel-Coder-35B-A3B-MTP-ROCmFP4-STRIX_LEAN | 35B totales / 3B activos | 131.072 (declarado) | MIT | GGUF (ROCmFP4) | Hugging Face |
| Cyber-Tiel-Coder-35B-A3B-MTP-UD-Q8_K_XL (origen) | 35B totales / 3B activos | no disponible | no disponible en la ficha | GGUF (Q8) | Hugging Face |
| Huihui-Ornith-1.5-35B-A3B-abliterated (base) | 35B totales / 3B activos | no disponible | no disponible en la ficha | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo deriva de una versión "abliterated", lo que implica que los mecanismos de rechazo del modelo original están atenuados; en producción conviene añadir filtros y políticas de contenido propias.
- Riesgo de alucinación no cuantificado: no hay datos de benchmarks de razonamiento o fidelidad en la información disponible.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La arquitectura MoE con 3B parámetros activos puede degradarse en tareas que requieran conocimiento factual amplio frente a modelos densos del mismo tamaño total.
- La cuantización a 4,4 bits por peso introduce una pérdida de calidad medible (perplejidad +0,90 % frente al Q8 de origen), aceptable pero no nula.
- Las mediciones de rendimiento se han realizado en un único equipo (Ryzen AI Max+ 395 con ROCm 7.2.4) y con un solo servidor de inferencia (`superroc`); no hay validación en otros backends ni en NVIDIA.
- El contexto de 131.072 tokens está declarado en el comando de servicio, pero las pruebas de perplejidad se hicieron con `n_ctx` 4096; el comportamiento real a contexto completo no está verificado.
- La licencia MIT del repositorio no necesariamente cubre los derechos del modelo base; conviene revisar la licencia de `huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated` antes de un uso comercial.
- El repositorio tiene 0 likes y 919 descargas, lo que indica una validación comunitaria escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/Cyber-Tiel-Coder-35B-A3B-MTP-ROCmFP4-STRIX_LEAN-GGUF
- Checkpoint de origen: https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF-MTP
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
