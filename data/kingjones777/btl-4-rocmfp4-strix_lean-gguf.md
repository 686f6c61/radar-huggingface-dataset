# kingjones777/BTL-4-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

BTL-4-ROCmFP4-STRIX_LEAN-GGUF es una cuantización en formato ROCmFP4 del modelo multimodal BTL-4 (badtheorylabs/BTL-4), publicada por el usuario kingjones777 y optimizada específicamente para el APU AMD Ryzen AI Max+ 395 (arquitectura Strix Halo, gfx1151). Se distribuye como GGUF de 17,32 GiB con un archivo mmproj en fp16 para entrada de imagen, y requiere un fork de llama.cpp con soporte de tipos de tensor ROCmFP4 (ROCmFPX o Super Roc), ya que el llama.cpp estándar no puede cargar estos tensores.

El modelo base es un MoE multimodal de tipo `Qwen3_5MoeForConditionalGeneration` con 34.660.610.688 parámetros totales (70,2 GB en bf16 según la model card), 40 capas, 256 expertos con 8 activos, dimensión oculta 2048 y vocabulario de 248.320 tokens. Esta build concreta reduce el peso a 4,29 bits por peso reales (BPW), un 12 % menos en disco y un 12 % más rápida en decodificación que una cuantización Q4_K_M de control, con calidad igual o superior según las mediciones del autor.

Su relevancia radica en que permite ejecutar un modelo MoE de visión de gran tamaño en hardware de consumo AMD con memoria unificada, alcanzando 77,21 tok/s de generación y 1841,2 tok/s de procesamiento de prompt en un Ryzen AI Max+ 395 con 128 GB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`Qwen3_5MoeForConditionalGeneration`), 40 capas, 256 expertos / 8 activos, hidden 2048, vocab 248320 |
| Parametros totales | 34.660.610.688 |
| Parametros activos | 8 de 256 expertos activos por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 131.072 tokens cargados en las mediciones del autor; el ejemplo de llama-server usa 32.768 |
| Tipos de cuantizacion | ROCmFP4 (variante Q4_0_ROCMFP4_STRIX_LEAN, 4,29 BPW reales); mmproj en f16 |
| Idiomas soportados | no disponible |
| Licencia | Hereda la licencia del modelo base `badtheorylabs/BTL-4` (no especificada en la información disponible) |
| Formato de pesos | GGUF (con tipos de tensor ROCmFP4, requiere build compatible de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base BTL-4 emplea una arquitectura Mixture-of-Experts multimodal con 40 capas, 256 expertos de los que se activan 8 por token, dimensión oculta de 2048 y un vocabulario de 248.320 tokens. El pipeline declarado es `image-text-to-text`, e incluye un codificador de visión cuyo proyector (mmproj) se distribuye en fp16 como archivo separado obligatorio para la entrada de imagen. Los detalles sobre datos de entrenamiento, número de tokens, composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La innovación técnica de esta build es la cuantización ROCmFP4, desarrollada en el proyecto ROCmFPX, que produce tensores de 4 bits con un esquema de escalado optimizado para el hardware gfx1151 de AMD. Según las mediciones del autor, esta cuantización logra 4,29 BPW reales frente a los 4,88 BPW de Q4_K_M, con un 12 % más de velocidad de decodificación y calidad igual o mejor. Nota importante: el modelo base declara `mtp_num_hidden_layers: 0`, por lo que no existen tensores MTP y la decodificación especulativa no está soportada; activar flags especulativos produce salida corrupta.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Jinja.
- Razonamiento con modo thinking opcional, activable por petición mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Generación de código: el autor midió 77,3 tok/s en prompts de código.
- Tool calling / function calling: 7/8 en llamadas requeridas y 7/8 en modo automático según las mediciones del autor.
- Capacidad multimodal de imagen a texto en el modelo base, aunque la build Super Roc 0.20.0 reporta visión no soportada; el mmproj se incluye para builds compatibles.
- Caché de prompt: 6962 de 6986 tokens reutilizados en el segundo turno.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local de programación en un Ryzen AI Max+ 395: con 77,3 tok/s de generación de código y 131.072 tokens de contexto, el modelo puede mantener sesiones largas de refactorización sobre repositorios completos sin salir del equipo.
- Agentes con tool calling en local: la tasa de 7/8 en llamadas a herramientas permite construir flujos agénticos (consulta de APIs, ejecución de comandos) en un entorno sin nube ni coste por token.
- Atención al cliente automatizada: la ventana de 131.072 tokens y la caché de prompt (6962/6986 tokens reutilizados en el segundo turno) hacen viable gestionar conversaciones multi-turno con historial extenso y baja latencia en turnos sucesivos.
- Procesamiento de documentos largos: análisis y resumen de informes o contratos de decenas de miles de tokens con procesamiento de prompt de 1841-1870 tok/s, lo que reduce el tiempo de prefill a segundos.
- Inferencia privada en el borde: al ejecutarse íntegramente en un APU con memoria unificada, es adecuado para entornos con requisitos de soberanía de datos donde no se permite enviar información a servicios externos.
- Evaluación y prototipado de cuantizaciones: la build sirve como referencia reproducible (BPW real, velocidades medidas, comparación con Q4_K_M) para investigadores que estudian el impacto de formatos de 4 bits en modelos MoE.

## Benchmarks y rendimiento

Mediciones del autor en Ryzen AI Max+ 395 (128 GB, gfx1151) con Super Roc 0.20.0, una petición a la vez, 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 20 s |
| Prompt tok/s (p1k) | 1841,2 |
| Prompt tok/s (p8k) | 1870,3 |
| Generación tok/s (p1k) | 77,21 |
| Generación tok/s (p8k) | 70,14 |
| Generación de código tok/s | 77,3 (media de 2 prompts) |
| Tool calls (requeridas / auto) | 7/8 / 7/8 |
| Caché de prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Visión | no soportada por esta build |
| Drafter | desactivado |

Comparativa de cuantizaciones del mismo modelo:

| Build | Tamano | BPW real | Decode | Calidad /10 |
|---|---:|---:|---:|---:|
| Q4_0_ROCMFP4_STRIX_LEAN | 17,32 GiB | 4,29 | +12 % | 9 |
| Q4_K_M (control, 2 pasadas) | 19,71 GiB | 4,88 | base | 8 / 8 |
| Q3_0_ROCMFPX | no disponible | 4,45 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 17,32 GiB para el GGUF principal más el mmproj f16; el autor lo ejecutó en un Ryzen AI Max+ 395 con 128 GB de memoria unificada (también probado en una máquina de 124 GB).
- GPU recomendadas: específicamente diseñado para AMD Strix Halo (gfx1151, Ryzen AI Max+ 395). No hay datos de funcionamiento en A100, H100 ni RTX 4090, y los tipos de tensor ROCmFP4 no cargan en llama.cpp estándar.
- GPU de consumo: viable en APUs AMD Strix Halo; en GPUs NVIDIA no está soportado con este formato.
- Despliegue: builds compatibles con ROCmFP4 de llama.cpp (ROCmFPX) o Super Roc; también accesible vía Lemonade (`lemonade pull BTL-4-ROCmFP4-STRIX_LEAN`). Requiere `HSA_OVERRIDE_GFX_VERSION=11.5.1` y `GGML_HIP_ENABLE_UNIFIED_MEMORY=1`.
- Latencia y throughput: 77,21 tok/s de generación y 1841,2 tok/s de prompt en p1k; 70,14 tok/s de generación en p8k; carga en 20 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BTL-4-ROCmFP4-STRIX_LEAN (esta build) | 34,66 B (MoE, 8/256 activos) | 131.072 | 77,21 tok/s gen (Strix Halo) | Hereda de BTL-4 | GGUF ROCmFP4, 166 descargas |
| BTL-4-ROCmFP4-STRIX | 34,66 B | no disponible | +11,4 % sobre Q4_K_M, calidad 10/10 | Hereda de BTL-4 | GGUF ROCmFP4, 17,38 GiB |
| BTL-4 Q4_K_M (control) | 34,66 B | no disponible | línea base, calidad 8/10 | Hereda de BTL-4 | GGUF, 19,71 GiB |

El autor señala que, según experiencia previa en esta familia de arquitecturas, la variante STRIX (no LEAN) es preferible para trabajos sensibles a la calidad. No se dispone de comparativas con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Visión no soportada en la build Super Roc 0.20.0 pese a incluir mmproj; verificar compatibilidad antes de depender de entrada de imagen.
- No usar decodificación especulativa: el modelo base tiene `mtp_num_hidden_layers: 0` y un flag especulativo produce salida corrupta sin aviso.
- La cuantización Q3 de esta arquitectura es una trampa: Q3_0_ROCMFPX declara 3,50 BPW pero mide 4,45 BPW reales, más grande que LEAN; comprobar siempre el BPW real con `--dry-run`.
- Requiere un build de llama.cpp con soporte ROCmFP4; el llama.cpp estándar no carga estos tensores.
- Licencia: hereda la de `badtheorylabs/BTL-4`, cuyo texto no está disponible en la información proporcionada; verificar antes de uso comercial.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no hay documentación disponible al respecto.
- Las mediciones de rendimiento son del autor en una única máquina (Ryzen AI Max+ 395, 128 GB) y no han sido replicadas de forma independiente.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/kingjones777/BTL-4-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/badtheorylabs/BTL-4
- Build hermana STRIX: https://huggingface.co/kingjones777/BTL-4-Q4_0_ROCMFP4_STRIX-GGUF
- ROCmFPX (fork de llama.cpp con formatos ROCm-FP4): https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia para Strix Halo): https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
