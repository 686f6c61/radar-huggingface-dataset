# kingjones777/Tiel-Coder-35B-A3B-ROCmFPX-AGENT-GGUF

## Resumen

Tiel-Coder-35B-A3B-ROCmFPX-AGENT-GGUF es una cuantización mixta en formato GGUF del fine-tune Tiel-Coder-35B-A3B, orientada a inferencia sobre GPUs integradas AMD Radeon 8060S (gfx1151) presentes en los APU Ryzen AI Max+ 395 «Strix Halo», que emplean memoria unificada en lugar de VRAM discreta. El modelo subyacente es un transformer MoE de 35B parámetros totales y 3B activos, derivado de Ornith-1.5-35B-A3B, especializado en programación agéntica y function calling.

La variante AGENT aplica enrutado `Q6_0_ROCMFPX_AGENT` a los pesos de expertos y atención, manteniendo en `Q8_0` tanto la matriz de embeddings de entrada (`token_embd.weight`) como la cabeza de salida (`output.weight`), con routers y capas recurrentes en FP32. El resultado son 30,08 GiB con una media de 7,45 bits por peso. Su interés radica en ofrecer una alternativa de alta fidelidad para tool calling sobre hardware AMD integrado, donde las cuantizaciones de 4 bits sacrifican precisión en la cabeza de salida y penalizan la calidad de los argumentos generados en llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen35moe`), con capas recurrentes |
| Parametros totales | 34.660.610.688 (35B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 262.144 tokens (valor recomendado en el ejemplo de ejecución: 32.768) |
| Tipos de cuantizacion | `Q6_0_ROCMFPX_AGENT` (expertos y atención en ROCmFPX 6 y 8 bits), `Q8_0` (embeddings y lm head), FP32 (routers y capas recurrentes); media de 7,45 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (32,29 GB; 30,08 GiB; `general.file_type` = 114) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 35B parámetros totales de los que 3B están activos por token, lo que reduce el coste computacional por token a cambio de mantener la capacidad del modelo completo. La implementación corresponde al tipo `qwen35moe` de llama.cpp, que incluye capas recurrentes además de atención estándar. Los routers que seleccionan expertos se conservan en FP32 para evitar degradaciones en la asignación de expertos, mientras que las capas recurrentes también permanecen en precisión completa. El tokenizador se aplica con plantilla Jinja (`--jinja`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base. La cuantización es en sí misma un proceso de destilación con pérdida: el autor indica explícitamente que esta build se generó re-cuantizando el `UD-Q8_K_XL` (35,81 GiB) publicado por peculiar-ragdoll mediante `--allow-requantize`, es decir, cuantización aplicada sobre cuantización, lo que introduce más pérdida que partir de pesos BF16 o F32. La elección del tier más alto disponible busca minimizar ese impacto.

## Capacidades

- Generación de texto y razonamiento, orientada específicamente a tareas de código y trabajo agéntico.
- Tool calling y function calling: el autor ha verificado la emisión de `get_weather({"city":"Paris"})` a partir de un payload real de herramientas.
- Soporte de agentes y razonamiento en varios pasos, con bucle de uso de herramientas.
- Capacidad multimodal: el repositorio de origen incluye un torreón de visión (`mmproj`), aunque no se distribuye en este repositorio GGUF.
- Contexto largo de hasta 262.144 tokens, adecuado para repositorios amplios o historiales extensos de herramientas.
- Modo conversacional con plantilla de chat Jinja.
- Multilingüe: no disponible en la ficha; los metadatos del Hub no declaran idiomas.

## Casos de uso

- Asistente de programación agéntico en local: el modelo puede recibir definiciones de herramientas y emitir llamadas con argumentos JSON válidos, integrándose en un bucle de edición y ejecución sobre un entorno de desarrollo. Es adecuado porque la cabeza en Q8_0 reduce el riesgo de argumentos malformados.
- Automatización de revisión de código en CI: con un contexto de hasta 262.144 tokens puede procesar repositorios completos y emitir diagnósticos o parches, expuesto mediante `llama-server` en una API local compatible con endpoints OpenAI.
- Orquestación de agentes multi-paso: la variante AGENT está pensada para encadenar llamadas a herramientas con estado persistente, donde cada paso depende del resultado anterior; el contexto largo evita perder trazas de pasos previos.
- Asistente de consultas a bases de datos o API internas: las herramientas pueden encapsular búsquedas SQL o llamadas REST y el modelo genera las invocaciones argumentadas. La precisión de la salida en 8 bits es relevante para evitar consultas mal formadas.
- Investigación y desarrollo sobre hardware AMD integrado: permite reproducir experimentos de cuantización ROCmFPX y medir latencia y throughput sin GPU discreta, con 30,4 GiB de residencia en GTT.
- Inferencia de código en un portátil o miniPC Strix Halo: con 46,61 tok/s de generación y 599 tok/s de preprocesado, un único equipo con memoria unificada puede servir un modelo MoE de 35B en flujo interactivo.
- Generación de documentación técnica y pruebas unitarias a partir de especificaciones, aprovechando el contexto largo para incluir el código relevante completo en el prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Únicamente se han medido métricas de inferencia sobre Ryzen AI Max+ 395 (gfx1151), ROCm 7.2.4, con descarga completa a GPU y un prompt fijo de 4.000 tokens, `cache_prompt: false` y mediana de 4 muestras tras descartar la de calentamiento:

| Configuracion | Tamano | GTT residente | Prompt processing | Generacion |
|---|---|---|---|---|
| **AGENT (fgtype 114)** | 30,08 GiB | 30,4 GiB | 599 tok/s | 46,61 tok/s |
| STRIX_LEAN (106) | 17,46 GiB | 18,0 GiB | 1156 tok/s | 58,75 tok/s |
| FAST (103) | 17,37 GiB | 18,0 GiB | 1174 tok/s | 60,28 tok/s |
| UD-Q8_K_XL original | 35,81 GiB | 36,9 GiB | 794 tok/s | 46,5 tok/s |

La calidad de la cuantización no se ha evaluado con benchmarks estandarizados; el autor recomienda usar el `UD-Q8_K_XL` original si se requiere la máxima fidelidad.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 30,08 GiB de peso residente y unos 30,4 GiB de GTT en el caso medido. Con 32K de contexto el margen de memoria debe ser suficiente para la caché KV; el autor recomienda `--n-gpu-layers 999 --flash-attn on --fit off`.
- GPU objetivo: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 (gfx1151), con una banda ancha de memoria medida de aproximadamente 215 GB/s.
- No es compatible con llama.cpp aguas arriba: se requiere el fork ROCmFPX (commit d3ca537) con soporte de tipos de tensor ROCmFP4 y `qwen35moe`, compilado con `GGML_HIP=ON` y `GPU_TARGETS=gfx1151`.
- Opciones de despliegue: `llama-server` del fork ROCmFPX; no hay soporte confirmado en vLLM, TGI ni Ollama para estos tipos de tensor.
- Latencia y throughput medidos: 599 tok/s de preprocesado y 46,61 tok/s de generación con el prompt de 4.000 tokens y contexto fijado en la prueba.
- No cabe en GPUs de consumo con 24 GB de VRAM en esta variante; las variantes STRIX_LEAN y FAST del mismo autor (17,4 GB) sí estarían dentro de ese rango.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento medido (misma maquina) | Licencia |
|---|---|---|---|---|---|
| Tiel-Coder-35B-A3B ROCmFPX AGENT | 35B / 3B activos | 262.144 | 7,45 bits/8,5 en head | 599 pp / 46,61 gen | Apache 2.0 |
| Tiel-Coder-35B-A3B ROCmFP4 STRIX_LEAN | 35B / 3B activos | 262.144 | 4 bits ROCmFP4 | 1156 pp / 58,75 gen | Apache 2.0 |
| Tiel-Coder-35B-A3B ROCmFP4 FAST | 35B / 3B activos | 262.144 | 4 bits ROCmFP4 | 1174 pp / 60,28 gen | Apache 2.0 |
| Tiel-Coder-35B-A3B UD-Q8_K_XL | 35B / 3B activos | 262.144 | Q8_K_XL | 794 pp / 46,5 gen | Apache 2.0 |

Alternativas de otros fabricantes con arquitectura MoE de tamaño comparable no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Pérdida acumulada por doble cuantización: esta build parte de un Q8, no de pesos BF16 o F32, por lo que la degradación es mayor que la de una cuantización directa desde precisión completa.
- Compatibilidad limitada: los tipos ROCmFP4 y el tipo de modelo `qwen35moe` solo están presentes en el fork ROCmFPX; llama.cpp estándar no cargará estos ficheros.
- Rendimiento inferior en preprocesado y generación frente a las variantes de 4 bits del mismo autor (aproximadamente 0,5x en preprocesado y 0,79x en generación), a cambio de routing de herramientas y embeddings/head en Q8_0.
- No se han publicado evaluaciones de calidad con benchmarks; el impacto de la cuantización en tareas de código y razonamiento no está cuantificado.
- Sesgos conocidos: no disponibles; no se documenta el proceso de alineación del modelo base.
- Riesgo de alucinación en generación de código y argumentos de herramientas: relevante en producción sin validación posterior de las llamadas.
- Idiomas soportados no declarados en los metadatos; no se garantiza cobertura multilingüe.
- Contexto: el límite de 262.144 tokens es el soportado por el modelo base, pero la configuración recomendada en el ejemplo usa 32.768 por consumo de memoria.
- Uso comercial permitido por licencia Apache 2.0, con las obligaciones estándar de atribución y aviso de cambios.
- La torreón de visión disponible en el repositorio de origen no está incluida en este paquete.
- Las cifras de rendimiento corresponden exclusivamente a un Ryzen AI Max+ 395 con memoria unificada; extrapolarlas a GPUs discretas no es válido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Tiel-Coder-35B-A3B-ROCmFPX-AGENT-GGUF
- Variante STRIX_LEAN: https://huggingface.co/kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-STRIX_LEAN-GGUF
- Variante FAST: https://huggingface.co/kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-FAST-GGUF
- GGUF original de peculiar-ragdoll: https://huggingface.co/peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF
- Modelo base Ornith-1.5-35B-A3B: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
- llama.cpp: https://github.com/ggml-org/llama.cpp
