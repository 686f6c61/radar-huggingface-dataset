# kingjones777/Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-GGUF

## Resumen
Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-GGUF es una escalera de cuantizaciones en formato GGUF (seis ficheros, entre 18,64 GB y 36,39 GB) para el modelo MoE Ornith-1.5-35B-A3B, derivada de la variante "abliterated" de huihui-ai que elimina los rechazos reforzados por el entrenamiento. La sube el usuario kingjones777 (repositorio Super Roc) y su valor diferencial no está en el modelo, sino en el formato de cuantización ROCmFP4/ROCmFPX, diseñado específicamente para GPUs AMD y pensado para la APU Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada.

El modelo base tiene 34.660.610.688 parámetros totales y una activación aproximada de 3B (arquitectura MoE con nombre A3B). El contexto medido en las pruebas del autor es de 131.072 tokens. Se distribuye bajo licencia Apache-2.0 y está etiquetado como modelo conversacional y compatible con endpoints. Es relevante ahora porque permite ejecutar un MoE de 35B en hardware AMD de consumo/entusiasta con un motor de inferencia (Super Roc) que unifica los backends HIP (ROCm) y Vulkan en un mismo binario, y porque demuestra empíricamente que la elección del backend importa mucho más que la del nivel de cuantización.

La documentación del autor indica que en esta APU se obtienen 1783,0 tok/s de prefill (prompt de 1k), 1847,1 tok/s de prefill con prompt de 8k, 73,2 tok/s de generación y 73,8 tok/s en generación de código, con un tiempo de carga de 20 s y una caché de prompt que reutiliza 6962 de 6986 tokens en el segundo turno.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), con capas recurrentes y expertos compartidos; routers en FP32 |
| Parametros totales | 34.660.610.688 |
| Parametros activos | A3B segun el nombre del modelo (no se detalla cifra exacta) |
| Longitud de contexto | 131.072 tokens (contexto cargado en las mediciones del autor) |
| Tipos de cuantizacion | ROCmFP4 4.25 bits (un escala por 32 pesos) y 4.5 bits (dos escalas por 32 pesos); ROCmFPX 6.5 y 8.25 bits; Q6_K (6.56 bits); Q8_0 (8.5 bits); sino tambien un mmproj en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con tipos de tensor ROCmFP4/ROCmFPX; Hugging Face aun no los reconoce) |

## Arquitectura y entrenamiento
Ornith-1.5-35B-A3B es un modelo de mezcla de expertos de 34,66 B de parámetros y unos 3 B activos por token. Los ficheros publicados conservan las capas recurrentes, la atención, el embedding de entrada, los expertos y los expertos compartidos en cuantización de baja precisión, mientras que los routers se mantienen en FP32 para no degradar la selección de expertos. El head de salida se guarda en Q6_K (6,56 bits) o Q8_0 (8,5 bits) según el fichero. Según el autor, ROCmFP4 es un formato de 4 bits con escalas de granularidad 1/32 (4,25 bits/peso) y 2/32 (4,5 bits/peso), derivado del trabajo de ROCmFPX sobre llama.cpp.

No se dispone de datos de entrenamiento (composición del dataset, número de tokens, fases de SFT, RLHF o DPO) para el modelo base Ornith-1.5-35B-A3B ni para la variante abliterated. Lo que sí documenta el repositorio es el proceso de cuantización: se parte del BF16 GGUF de PocketAiHub, generado a partir del modelo ornith-ai y abliterado por huihui-ai. El "abliteration" es una técnica de ablación direccional de las direcciones de rechazo, que produce versiones "uncensored" del modelo; no se han publicado evaluaciones de cuánto afecta a la calidad o a la seguridad.

## Capacidades
- Generación de texto conversacional multi-turno, con caché de prompt efectiva (6962 de 6986 tokens reutilizados en el segundo turno).
- Modo de razonamiento opcional, activable por petición con `enable_thinking` en `chat_template_kwargs` y desactivado por defecto mediante `--think off` en la línea de comandos.
- Soporte de tool calling, verificado por el autor con 7/8 en modalidad required y 7/8 en automática.
- Generación de código, con 73,8 tok/s medidos sobre dos prompts de código.
- Capacidad de contexto largo verificada hasta 131.072 tokens con prefill de 8k a 1847,1 tok/s.
- Visión: los ficheros incluyen un `mmproj` en FP16 de 0,9 GB, pero la build documentada declara que la visión no está soportada.
- Multilingüe: sin datos en la información disponible.

## Casos de uso
- Asistente local de larga conversación sobre APU AMD: la ventana de 131.072 tokens permite mantener un historial extenso de documentos y diálogo sin re-embeddings externos; el prefill sostenido a ~1,8k tok/s sobre Strix Halo hace viables prompts de miles de tokens en segundos.
- Copiloto de código offline: con 73,8 tok/s de generación de código y tool calling funcional en 7 de 8 intentos, es utilizable en editores que invocan herramientas de fichero o de búsqueda desde un único motor local con backend Vulkan o ROCm.
- Agentes de varios pasos con herramientas: el soporte auto y required de tool calling permite construir bucles de agente que consulten APIs locales o bases de datos, siempre que se acepte que la tasa de acierto observada no es total.
- Clasificación y extracción sobre lotes largos: el throughput de prefill de 1847,1 tok/s con prompt de 8k lo hace apto para procesar documentos de decenas de miles de tokens en tareas de extracción estructurada.
- Prototipado de asistentes sin filtros en entornos cerrados: la variante abliterated evita rechazos en dominio técnico (exploits, seguridad defensiva, contenido sensible de investigación), adecuada solo para despliegues controlados y con revisión humana.
- Despliegue en una estación de trabajo con Ryzen AI Max+ 395: la cuantización Q4_0 ROCmFP4 STARX_LEAN (18,73 GB) o FAST (18,64 GB) deja margen en 128 GB de memoria unificada para el KV cache completo de 131k y otros procesos.
- Inferencia local en variedad de GPUs AMD RDNA 3 / 3.5 / 4: la build de vista previa descrita en el repositorio cubre gfx1100 a gfx1201 además de gfx1151, con la advertencia de que quien tenga menos memoria que el modelo descargará capas a memoria de sistema a menor velocidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K o similares) en la información disponible. Lo que el autor sí publica son mediciones de rendimiento de inferencia en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0, una petición cada vez, medidas el 23 de noviembre de 2026:

| Métrica | Valor |
|---|---:|
| Tiempo de carga (s) | 20 |
| Prompt tok/s (p1k) | 1783.0 |
| Prompt tok/s (p8k) | 1847.1 |
| Generación tok/s (p1k) | 73.2 |
| Generación tok/s (p8k) | 67.25 |
| Generación de código tok/s | 73.8 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Caché de prompt turno 2 (cached / prompt) | 6962 / 6986 |
| Contexto cargado | 131072 tokens |
| Visión | no soportada en esta build |
| Drafter | off |

Comparativa de backends documentada por el autor en este modelo: Vulkan es +8,6 % a +14,4 % superior en decodificación, mientras que ROCm es +45 % a +67 % superior en prefill; las tres escalas de 4 bits quedan dentro del 1,5 % entre sí. No hay datos de otros chips AMD publicados.

## Requisitos de hardware
- Memoria: los ficheros ocupan 18,64 GB (Q4_0 ROCmFP4 FAST), 18,73 GB (Q4_0 ROCmFP4 STARX_LEAN), 19,84 GB (Q4_0 ROCmFP4 COHERENT), 32,27 GB (Q6_0 ROCmFPX AGENT), 35,83 GB (Q8_0 ROCmFPX) y 36,39 GB (Q8_0 ROCmFPX AGENT). Hay que añadir el KV cache para el contexto que se configure (hasta 131.072 tokens) y 0,9 GB si se carga el mmproj.
- Capacidad probada: Ryzen AI Max+ 395 / Radeon 8060S (gfx1151, Strix Halo) con 128 GB de memoria unificada y 131k de contexto cargado.
- Otras GPUs AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). El autor advierte de que sin memoria suficiente parte de las capas pasan a memoria de sistema a menor velocidad y no publica mediciones para esos chips.
- GPUs NVIDIA: no se documentan; los formatos ROCmFP4/ROCmFPX son específicos de AMD y el motor recomendado es Super Roc.
- Despliegue: Super Roc 0.20.0 (backend HIP/ROCm o Vulkan elegido en tiempo de ejecución con `-dev`), con integración documentada para Lemonade (`lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`, `lemonade pull`, `lemonade chat`). No hay instrucciones para vLLM, TGI, Ollama o llama.cpp estándar, y Hugging Face no reconoce todavía los tipos de tensor ROCmFP4/ROCmFPX.
- Latencia y throughput: 1783,0 / 1847,1 tok/s de prefill (p1k / p8k) y 73,2 / 67,25 tok/s de generación en Strix Halo; carga en 20 s.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-GGUF | 34,66 B totales, ~3 B activos (A3B) | 131.072 tokens | 1783 tok/s prefill y 73,2 tok/s generación en Ryzen AI Max+ 395; sin benchmarks académicos | Apache-2.0 | GGUF cuantizado en ROCmFP4/ROCmFPX, 4670 descargas |
| PocketAiHub/Ornith-1.5-35B-A3B-Abliterated-GGUF (BF16) | Mismo modelo base | no disponible | no disponible | no disponible (heredada del modelo base) | GGUF BF16 |
| huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated | Mismo modelo base | no disponible | no disponible | no disponible | Pesos del modelo abliterated |
| ornith-ai/Ornith-1.5-35B-A3B | Mismo modelo base | no disponible | no disponible | Apache-2.0 | Modelo original |

Los tres ficheros listados como `base_model` son versiones del mismo modelo, no alternativas independientes; no consta en la información disponible ningún modelo comparable de otro proveedor con la misma arquitectura MoE A3B.

## Limitaciones y advertencias
- La variante "abliterated" elimina los mecanismos de rechazo del modelo base; puede generar contenido sensible o inseguro sin filtrar. No se aportan evaluaciones del impacto sobre la calidad ni sobre la seguridad.
- Riesgo de alucinación: no hay datos de evaluación del modelo base ni de la variante abliterated, por lo que no puede acotarse.
- La cuantización a 4,25–4,5 bits por peso introduce pérdida de precisión; el autor solo demuestra que las tres escalas de 4 bits rinden entre sí dentro del 1,5 %, no que mantengan la calidad del modelo en BF16.
- El licenciamiento Apache-2.0 se declara en la tarjeta del repositorio, pero las licencias de los eslabones (huihui-ai y ornith-ai) no se detallan en la información disponible; conviene verificarlas antes de un uso comercial.
- La visión no funciona en la build medida pese a incluirse el fichero `mmproj` en FP16.
- Los formatos ROCmFP4/ROCmFPX no están soportados por Hugging Face ni, presumiblemente, por motores genéricos como vLLM, TGI, Ollama o llama.cpp estándar; la etiqueta de cuantización que muestre la plataforma puede no coincidir con la real de los tensores.
- Las mediciones corresponden a una única petición simultánea y a una sola máquina (Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0 en su release candidate); no hay datos de concurrencia ni de latencia bajo carga.
- Las builds para RDNA 3, RDNA 3.5 y RDNA 4 son de vista previa, sin velocidades publicadas.
- El soporte de tool calling medido es 7 de 8 en ambas modalidades, es decir, no es perfecto; los agentes en producción deben incluir validación de las llamadas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Release de vista previa AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Modelo abliterated de huihui-ai: https://huggingface.co/huihui-ai
- GGUF BF16 de PocketAiHub: https://huggingface.co/PocketAiHub
- Modelo base de ornith-ai: https://huggingface.co/ornith-ai
