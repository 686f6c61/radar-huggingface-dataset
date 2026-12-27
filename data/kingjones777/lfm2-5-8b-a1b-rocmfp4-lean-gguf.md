# kingjones777/LFM2.5-8B-A1B-ROCmFP4-LEAN-GGUF

## Resumen

LFM2.5-8B-A1B-ROCmFP4-LEAN-GGUF es una cuantización de 4 bits en formato ROCmFP4 del modelo LiquidAI/LFM2.5-8B-A1B, publicada por el usuario kingjones777 con el objetivo de ejecutar el modelo en GPUs AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151). El modelo base es un Mixture-of-Experts de 8.467.856.832 parámetros totales con aproximadamente 1.000 millones de parámetros activos por token, arquitectura `lfm2moe` y 256 tensores, optimizada por Liquid AI para generación de texto con razonamiento activable mediante "etiquetas think".

La relevancia de esta build está en el formato: ROCmFP4 es un formato de tensor de 4 bits específico para GPUs AMD, con 4,5 bits por peso de media y dos escalas por cada 32 pesos. El archivo final ocupa 4.809.862.624 bytes (4,48 GiB) e incluye el embedding de entrada en Q5_K y los routers de expertos en FP32, lo que permite cargar 128.000 tokens de contexto en un equipo con 128 GB de memoria unificada. Es la primera build ROCmFP4 publicada de un checkpoint LFM2.5, y solo funciona en el fork ROCmFPX de llama.cpp y en el motor Super Roc, ambos orientados a gfx1151.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `lfm2moe` (Mixture-of-Experts, etiqueta de arquitectura del archivo GGUF) |
| Parámetros totales | 8.467.856.832 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 128.000 tokens (contexto cargado en las pruebas; el archivo declara 128,000) |
| Tipos de cuantización | ROCmFP4 (4,5 bits por peso, 4,5 bits por peso medio en 4,54 bpp); embedding de entrada en Q5_K; routers en FP32; ftype 101 `Q4_0_ROCMFP4_LEAN` |
| Idiomas soportados | no disponible |
| Licencia | LFM1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (256 tensores; 132 en ROCmFP4, 123 en F32, 1 en Q5_K) |
| Tamaño del archivo | 4.809.862.624 bytes (4,48 GiB) |
| Tamaño del repositorio | 4,8 GB |
| Descargas | 405 |
| Likes | 0 |
| Creado | 2026-08-22 |
| Actualizado | 2026-12-27 |
| Pipeline | text-generation |
| Librería | gguf |

## Arquitectura y entrenamiento

El archivo corresponde a la arquitectura `lfm2moe`, un Mixture-of-Experts de 8.467.856.832 parámetros totales según los metadatos del Hub. El repositorio no publica detalles sobre el número de expertos, la dimensión de las capas recurrentes, el número de tokens de entrenamiento ni el procedimiento de alineación (RLHF/DPO) del modelo base LiquidAI/LFM2.5-8B-A1B; toda esa información debe consultarse en la model card del checkpoint original.

La particularidad de esta build es la cuantización. Los expertos, las capas recurrentes y las capas feed-forward se almacenan en ROCmFP4 a 4,5 bits por peso (4,62 GB), el embedding de entrada en Q5_K a 5,5 bits por peso (0,18 GB) y los routers que seleccionan los expertos en FP32 (6 MB). El modelo ata su proyección de salida a `token_embd.weight`, por lo que no existe un `output.weight` separado. Existen dos variantes con tensores idénticos salvo el embedding: LEAN (ftype 101, Q5_K) y COHERENT (ftype 102, Q6_K). ROCmFP4 es un formato de tensor en tiempo de ejecución que solo existe en el fork ROCmFPX de llama.cpp; Hugging Face no reconoce estos tipos de tensor, por lo que su etiqueta automática puede mostrar un número distinto al real.

## Capacidades

- Generación de texto conversacional y de código; se han medido solicitudes cortas de código a 157,8 tok/s de media en dos prompts.
- Modo de razonamiento activable por petición mediante `chat_template_kwargs.enable_thinking`; en el comando de ejemplo se desactiva con `--think off`.
- Tool calling: en las pruebas del autor se obtuvieron 7/8 llamadas correctas en modo requerido y 5/8 en modo automático.
- Procesamiento de prompts largos: 14.757 a 20.802 tokens en las pruebas de Super Roc.
- Se sirve como endpoint compatible con la API de chat (`endpoints_compatible` en las etiquetas del Hub).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistente local de programación en un Ryzen AI Max+ 395: con 128.000 tokens de contexto cargados y 157,8 tok/s de generación en código, el modelo puede mantener el historial completo de un repositorio pequeño y responder con latencia de milisegundos por token.
- Análisis de documentos largos en local: el procesamiento de prompts de 14.757 a 20.802 tokens a 6.941 tok/s en Super Roc permite indexar y preguntar sobre contratos, informes o expedientes de decenas de miles de tokens sin salir de la máquina.
- Agente con tool calling en un flujo de trabajo de escritorio: el soporte de llamadas a funciones (7/8 en modo requerido) permite conectarlo a herramientas locales como terminal, sistema de archivos o APIs internas mediante el endpoint compatible con servicios de chat.
- Chat multi-turno con caché de prompt: la caché reutiliza 4.815 de 4.855 tokens en el segundo turno, lo que reduce drásticamente el coste de prompt en conversaciones largas y hace viable un asistente de atención al usuario con historial extenso.
- Evaluación e investigación de modelos MoE en hardware AMD: sirve como banco de pruebas para medir el impacto de ROCmFP4 frente a k-quants estándar en la misma tarjeta (Radeon 8060S) y comparar los motores Super Roc y llama.cpp ROCm.
- Despliegue en equipos con memoria unificada de 128 GB: el archivo de 4,48 GiB deja margen para el contexto de 128.000 tokens y otros procesos, algo imposible con cuantizaciones de mayor precisión en la misma máquina.
- Integración en Lemonade: el modelo está publicado en la lista de Super Roc y se instala con `lemonade pull LFM2.5-8B-A1B-ROCmFP4-LEAN`, lo que permite usarlo desde una interfaz de chat local sin configurar llama.cpp a mano.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Ryzen AI Max+ 395 con 128 GB, un solo request a la vez:

| Métrica | Super Roc 0.26.6 | llama.cpp ROCm (drafting off) |
|---|---:|---:|
| Prompt tok/s (~2K tokens) | 6.654 | 3.224 (2,1×) |
| Prompt tok/s (~16K tokens) | 6.337 | 2.988 (2,1×) |
| Generación corta de código (tok/s) | 156,8 | 152,1 (1,03×) |
| Generación a 16K de contexto (tok/s) | 127,1 | 133,8 |

Medición de Super Roc 0.20.1 (Ryzen AI Max+ 395, 128 GB, 2026-11-23):

| Métrica | Valor |
|---|---:|
| Tiempo de carga (s) | 6 |
| Prompt tok/s (p1k) | 3.732,2 |
| Prompt tok/s (p8k) | 2.941,5 |
| Generación tok/s (p1k) | 152,62 |
| Generación tok/s (p8k) | 129,08 |
| Generación de código tok/s | 157,8 (media de 2 prompts) |
| Llamadas a herramientas (requerido / auto) | 7/8 / 5/8 |
| Caché de prompt, turno 2 (cacheado / tokens de prompt) | 4.815 / 4.855 |
| Contexto cargado | 128.000 tokens |
| Drafter | off |

Medición en Lemonade (Super Roc 0.26.6, mediana de tres primeras peticiones sin caché de prompt, `-t 0 --prompt-lookup --recipe tuned`): 6.941 tok/s de procesamiento de prompt sobre prompts de 14.757 a 20.802 tokens y 159,4 tok/s de generación en solicitudes cortas de código.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el archivo pesa 4,48 GiB; con 128.000 tokens de contexto cargados se necesita margen adicional, por lo que se recomienda un equipo con 128 GB de memoria unificada como el Ryzen AI Max+ 395 empleado en las mediciones.
- GPU recomendadas: Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) es el hardware objetivo y el único con velocidades publicadas.
- Otras GPUs AMD: existe una build de vista previa (AMD Preview 1) para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas. Una GPU con menos memoria que el modelo puede mantener algunas capas en memoria del sistema a menor velocidad.
- GPU consumer: solo es directamente ejecutable en GPUs AMD con soporte ROCmFPX; no se documenta compatibilidad con GPUs NVIDIA ni con llama.cpp estándar, ya que ROCmFP4 es un formato de tensor exclusivo del fork ROCmFPX.
- Opciones de despliegue: Super Roc (`superroc serve ... --model LFM2.5-8B-A1B-Q4_0_ROCMFP4_LEAN.gguf --context 128000 -t 0`), Lemonade con el binario ROCm de Super Roc y el fork ROCmFPX de llama.cpp. No se indica compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput estimados: 6 s de carga; 159,4 tok/s de generación en solicitudes cortas y 6.941 tok/s de prompt processing en Super Roc 0.26.6 con decodificación especulativa y caché de prompt activadas; 129 a 152 tok/s de generación sin drafter en Super Roc 0.20.1.

## Comparativa con modelos similares

No se han publicado comparativas frente a cuantizaciones alternativas en la información disponible. El único dato aportado por el autor es que el resto de builds públicas de este modelo (la de LiquidAI, la de unsloth y otras) usan k-quants estándar y que ROCmFP4 no está disponible en ellas. La comparación de precisión y velocidad entre ROCmFP4 y los k-quants estándar no se ha medido en esta ficha.

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2.5-8B-A1B-ROCmFP4-LEAN-GGUF | 8.467.856.832 | 128.000 | LFM1.0 | GGUF para ROCmFPX/Super Roc |
| LiquidAI/LFM2.5-8B-A1B | no disponible | no disponible | LFM1.0 | no disponible |
| Otras builds GGUF del mismo modelo (LiquidAI, unsloth) | no disponible | no disponible | no disponible | k-quants estándar según el autor |

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo se ejecuta en el fork ROCmFPX de llama.cpp o en Super Roc; llama.cpp estándar, Ollama y los motores de inferencia convencionales no reconocen los tensores ROCmFP4.
- Las velocidades publicadas corresponden únicamente a gfx1151 (Ryzen AI Max+ 395); para el resto de GPUs AMD no hay datos de rendimiento.
- Las medidas dependen de ajustes concretos (`-t 0 --prompt-lookup --recipe tuned`, `--presence-penalty 0`); sin ellos, el throughput será distinto.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Idiomas soportados e idoneidad multilingüe: no disponibles.
- Licencia LFM1.0: es una licencia "other" con condiciones específicas; debe revisarse el enlace a LICENSE del modelo base antes de cualquier uso comercial.
- El autor señala que Hugging Face no reconoce los tipos de tensor ROCmFP4 y puede etiquetar el tamaño con otro número; la referencia válida es la tabla de precisión leída del propio archivo.
- La cuantización a 4,5 bits por peso puede degradar la calidad de generación y afectar la coherencia en tareas complejas; no se han publicado evaluaciones de calidad que cuantifiquen ese efecto.
- El think mode está desactivado por defecto en el comando de ejemplo; si no se activa explícitamente por petición, el modelo no genera trazas de razonamiento.
- La variante COHERENT (ftype 102, embedding Q6_K) es la alternativa si la calidad del embedding en Q5_K resulta insuficiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/LFM2.5-8B-A1B-ROCmFP4-LEAN-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Licencia LFM1.0: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B/blob/main/LICENSE
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build de vista previa AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Incidencia para reportar resultados en otras GPUs: https://github.com/kingjones30/superroc/issues/4
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Vídeo de rendimiento: https://huggingface.co/kingjones777/LFM2.5-8B-A1B-ROCmFP4-LEAN-GGUF/resolve/main/media/lfm2.5-8b-a1b.mp4
