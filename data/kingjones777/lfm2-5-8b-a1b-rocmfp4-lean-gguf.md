# kingjones777/LFM2.5-8B-A1B-ROCmFP4-LEAN-GGUF

## Resumen
LFM2.5-8B-A1B-ROCmFP4-LEAN-GGUF es una cuantización en 4 bits (formato ROCmFP4) del modelo base LiquidAI/LFM2.5-8B-A1B, publicada por el usuario kingjones777. Está pensada específicamente para GPUs AMD de arquitectura RDNA 3.5, en particular el Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) de Strix Halo, y se ejecuta mediante Super Roc, un motor de inferencia local derivado de llama.cpp/ggml y del fork ROCmFPX.

El archivo pesa 4,48 GiB (4.809.862.624 bytes) y emplea una precisión media de 4,54 bits por peso: los expertos, capas recurrentes y feed-forward van en ROCmFP4 (4,5 bits/peso), el embedding de entrada en Q5_K (5,5 bits/peso) y los routers en FP32 (32 bits/peso). La arquitectura declarada es `lfm2moe` con 256 tensores y una ventana de contexto configurable de 128.000 tokens.

Su relevancia radica en ser la primera cuantización ROCmFP4 conocida de un checkpoint LFM2.5 y en ofrecer métricas medidas de velocidad de prompt processing (hasta 6.941 tok/s en prompts de 14.757 a 20.802 tokens) y generación (hasta 159,4 tok/s en peticiones cortas de código) sobre Strix Halo con 128 GiB de memoria unificada. No es un modelo nuevo: es una variante de despliegue optimizada para hardware AMD concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2moe (MoE sobre LFM2, según la arquitectura declarada en el GGUF) |
| Parametros totales | 8.467.856.832 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens (configurado en Super Roc) |
| Tipos de cuantizacion | 4 bits, 4,54 bits por peso en promedio; ROCmFP4 (4,5 bpp), Q5_K (5,5 bpp), FP32 (32 bpp) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 ("other", con enlace al LICENSE de LiquidAI/LFM2.5-8B-A1B) |
| Formato de pesos | GGUF (ftype 101, `Q4_0_ROCMFP4_LEAN`), 256 tensores |

Detalle de precisión leído de las cabeceras del archivo:

| Parte del modelo | Almacenamiento | Bits por peso | Tamano |
|---|---|---|---:|
| Expertos, capas recurrentes y feed-forward | ROCmFP4 | 4,5 | 4,62 GB |
| Embedding de entrada | Q5_K | 5,5 | 0,18 GB |
| Routers (seleccionan expertos) | FP32 | 32 | 6 MB |

Histograma de tipos de tensor: ROCmFP4 x132, F32 x123, Q5_K x1. La variante LEAN (ftype 101) y la variante COHERENT (ftype 102) solo difieren en el tipo del embedding de tokens (Q5_K frente a Q6_K). El modelo enlaza su proyección de salida con `token_embd.weight`, por lo que no existe un `output.weight` separado.

## Arquitectura y entrenamiento
El modelo base es LiquidAI/LFM2.5-8B-A1B, un modelo de la familia LFM2 de Liquid AI con arquitectura etiquetada en el GGUF como `lfm2moe`, es decir, una mezcla de expertos con capas recurrentes y capas feed-forward. La ventana de contexto configurada por el autor es de 128.000 tokens. Los routers que seleccionan expertos se conservan en FP32 para no degradar la elección de expertos tras la cuantización, mientras que el resto de pesos se cuantiza a 4 bits ROCmFP4.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del conjunto de datos ni si hubo fases de RLHF, DPO u otro ajuste por refuerzo del modelo base. Tampoco se detallan innovaciones del entrenamiento original. La innovación relevante de esta ficha es de despliegue: ROCmFP4 es un formato de tensor de 4 bits diseñado para GPUs AMD (4,5 bits por peso con dos escalas para bloques de 32 pesos), implementado en el fork ROCmFPX de llama.cpp. El autor indica haberlo comprobado el 2026-08-22 frente a los GGUF públicos de este modelo (LiquidAI, unsloth y otros), que según la model card usan k-quants estándar, mediante comparación del contenido del repositorio, sin ejecutar ni analizar builds de terceros. Existe además un modo de pensamiento controlable por petición mediante `chat_template_kwargs.enable_thinking`.

## Capacidades
- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Modo de pensamiento ("thinking") activable o desactivable por petición; la orden de ejemplo lo deja desactivado (`--think off`).
- Soporte de tool calling: la model card reporta 7/8 y 5/8 en las pruebas de "tool calls (required / auto)".
- Caché de prompt: en el turno 2 registra 4.815 tokens cacheados frente a 4.855 de prompt.
- Gran contexto: 128.000 tokens cargados en la configuración de ejemplo.
- Capacidad multilingüe: no disponible (los idiomas no se declaran en los metadatos).
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso
- Asistente local de código en una estación Strix Halo: con 157,8 tok/s medidos en dos prompts de código y tool calling funcional, el modelo puede autocompletar y explicar código en un flujo de desarrollo local sin depender de la nube.
- Procesamiento de documentos largos: los 128.000 tokens de contexto y una velocidad de preprocesado de 6.337 a 6.941 tok/s en prompts de 14.757 a 20.802 tokens permiten resumir o responder preguntas sobre documentación extensa en segundos.
- Chat conversacional autónomo: la caché de prompt (4.815 de 4.855 tokens reutilizados en el segundo turno) reduce el coste de conversaciones multi-turno en un entorno de memoria unificada de 125 GB.
- Integración en Lemonade: el archivo se instala con `lemonade pull LFM2.5-8B-A1B-ROCmFP4-LEAN` y se usa con `lemonade chat`, lo que lo hace adecuado como backend local en herramientas de escritorio compatibles con Lemonade.
- Agentes con llamadas a herramientas sobre hardware AMD: el soporte de tool calling y el modo de pensamiento permiten construir flujos de varios pasos en inferencia local, con la salvedad de la tasa de acierto reportada (5/8 en modo automático).
- Servidor compatible con API de OpenAI: con `superroc serve --served-model-name lfm2.5-8b-lean-rerun`, puede sustituir a un endpoint remoto en pruebas integradas.
- Experimentación en GPUs AMD RDNA 3, 3.5 y 4: la build de vista previa (AMD Preview 1) sirve para evaluar la compatibilidad en gfx1100, gfx1101, gfx1102, gfx1103, gfx1150, gfx1152, gfx1200 y gfx1201, aunque no hay velocidades publicadas para estos chips.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos medidos que publica el autor son de velocidad y fiabilidad operativa:

| Metrica | Valor | Contexto de la medicion |
|---|---|---|
| Prompt processing (prompts de 14.757-20.802 tokens) | 6.941 tok/s | Super Roc 0.26.6, Ryzen AI Max+ 395, 128 GiB, `-t 0 --prompt-lookup --recipe tuned` |
| Generacion (peticiones cortas de codigo) | 159,4 tok/s | Misma configuracion, mediana de tres primeras peticiones sin caché |
| Prompt tok/s (p1k) | 3.732,2 | Super Roc 0.20.1, 2026-11-23 |
| Prompt tok/s (p8k) | 2.941,5 | Super Roc 0.20.1 |
| Generacion tok/s (p1k) | 152,62 | Super Roc 0.20.1 |
| Generacion tok/s (p8k) | 129,08 | Super Roc 0.20.1 |
| Generacion de codigo | 157,8 tok/s (media de 2 prompts) | Super Roc 0.20.1 |
| Tool calls (required / auto) | 7/8 / 5/8 | Super Roc 0.20.1 |
| Caché de prompt (turno 2) | 4.815 / 4.855 tokens | Super Roc 0.20.1 |
| Tiempo de carga | 6 s | Super Roc 0.20.1 |

Comparación del mismo archivo y la misma máquina con borrador de decodificación especulativa desactivado (Super Roc 0.21.3 frente a llama.cpp build ROCm):

| Prueba | Super Roc 0.21.3 | llama.cpp | Ratio |
|---|---:|---:|---:|
| Prompt ~2K tokens | 6.654 tok/s | 3.224 tok/s | 2,1x |
| Prompt ~16K tokens | 6.337 tok/s | 2.988 tok/s | 2,1x |
| Generacion de codigo corto | 156,8 tok/s | 152,1 tok/s | 1,03x |
| Generacion a 16K de contexto | 127,1 tok/s | 133,8 tok/s | inferior en Super Roc |

## Requisitos de hardware
- VRAM/espacio: el archivo ocupa 4,48 GiB en disco; como el tamaño de los pesos es de aproximadamente 4,6 GB, la inferencia requiere al menos esa cantidad de memoria dedicada o compartida de la GPU, más el margen de caché KV para el contexto elegido (el autor configura 128.000 tokens de contexto en una máquina con 125-128 GB de memoria unificada).
- GPU recomendada: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) es el objetivo principal y el único con velocidades medidas.
- Otras GPU AMD admitidas en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). Con menos memoria que el modelo, algunas capas quedan en memoria del sistema con menor velocidad. No hay velocidades publicadas para estos chips.
- GPU de consumo: no hay datos para NVIDIA ni Apple; el formato ROCmFP4 es específico de GPUs AMD y requiere un motor que entienda sus tipos de tensor. El autor señala que Hugging Face todavía no reconoce esos tipos de tensor.
- Despliegue: Super Roc (orden `superroc serve`), Lemonade (configurando `llamacpp.rocm_bin=/opt/superroc/lemonade`) y llama.cpp como referencia frente a la que se compara. No se mencionan vLLM, TGI, Ollama ni llama.cpp estándar como vías de ejecución del formato.
- Latencia estimada: tiempo de carga de 6 s; generación de 129 a 159 tok/s según longitud de contexto y petición; preprocesado de 2.941 a 6.941 tok/s según la versión y la longitud del prompt.
- Mediciones registradas con ROCm 7.13.0, una petición a la vez, en una máquina en reposo, y con los indicadores `-ngl 999 -fa on -c 512 -n 64 --temp 0 --seed 1234` en las pruebas equivalentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kingjones777/LFM2.5-8B-A1B-ROCmFP4-LEAN-GGUF | 8.467.856.832 (total) | 128.000 en configuracion de ejemplo | ROCmFP4 4,54 bpp, GGUF ftype 101 | 6.941 tok/s prompt y 159,4 tok/s generacion en Strix Halo | lfm1.0 | Hugging Face, 4,8 GB, 532 descargas |
| Variante COHERENT del mismo autor (ftype 102) | 8.467.856.832 (total) | igual | ROCmFP4 con embedding Q6_K | no disponible | lfm1.0 | misma familia de repositorio |
| LiquidAI/LFM2.5-8B-A1B (modelo base) | 8.467.856.832 (total) | no disponible | pesos sin cuantizar | no disponible | lfm1.0 | Hugging Face |
| Otros GGUF publicos de LFM2.5-8B-A1B (LiquidAI, unsloth) | 8.467.856.832 (total) | no disponible | k-quants estandar | no disponible en esta busqueda | lfm1.0 | Hugging Face |

## Limitaciones y advertencias
- Formato propietario de facto: ROCmFP4 es un tipo de tensor que llama.cpp estándar y Hugging Face no reconocen; requiere Super Roc o el fork ROCmFPX, y el autor avisa de que la etiqueta de precisión del Hub puede mostrar un número distinto al real (4,54 bpp).
- Soporte limitado de hardware: las únicas mediciones publicadas son para Ryzen AI Max+ 395 / Radeon 8060S (gfx1151); el resto de GPU AMD está en fase de vista previa sin velocidades conocidas, y no hay soporte documentado para NVIDIA, Apple o CPU pura.
- Licencia lfm1.0: es una licencia "other" con términos propios; antes de usarla comercialmente hay que revisar el archivo LICENSE enlazado en LiquidAI/LFM2.5-8B-A1B, ya que no es una licencia permisiva estándar.
- Tool calling imperfecto: los datos del autor muestran 7/8 aciertos en modo obligatorio y solo 5/8 en modo automático, insuficiente para flujos de agentes críticos sin validación externa.
- Riesgo de alucinación no cuantificado: no hay evaluaciones de fidelidad, alucinación, sesgo ni calidad de texto publicadas para esta cuantización ni para el modelo base en la información disponible.
- Idiomas: no se declara cobertura idiomática, por lo que no se puede asegurar un rendimiento fiable fuera del idioma de entrenamiento del modelo base.
- Pérdida de calidad por cuantización: el paso a 4 bits con expertos y capas recurrentes a 4,5 bpp puede degradar el modelo frente a pesos completos; el autor ofrece una variante COHERENT con embedding Q6_K como alternativa, pero no publica comparación cuantitativa de perplejidad.
- Medidas sobre caché de prompt: las velocidades de generación se obtienen con peticiones que no proceden de la caché y en una máquina en reposo; el rendimiento en producción con concurrencia no está documentado, y las pruebas son de una sola petición simultánea.
- La comparación con llama.cpp inferior en generación a 16K de contexto (127,1 frente a 133,8 tok/s) implica que Super Roc no siempre es más rápido.
- La mención del "primer build ROCmFP4" se basa en comparación de contenido de repositorios, no en mediciones de las alternativas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kingjones777/LFM2.5-8B-A1B-ROCmFP4-LEAN-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B/blob/main/LICENSE
- Motor Super Roc: https://github.com/kingjones30/superroc
- Guia de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes en otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Vídeo de velocidad: https://huggingface.co/kingjones777/LFM2.5-8B-A1B-ROCmFP4-LEAN-GGUF/resolve/main/media/lfm2.5-8b-a1b.mp4
