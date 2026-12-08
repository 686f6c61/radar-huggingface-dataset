# cglab-org/Inkling-2-Mini-Q3-warpgrid

## Resumen

Inkling-2-Mini-Q3-warpgrid es una cuantización híbrida de 3.25 bits por peso del modelo thinkingmachines/Inkling-2-Mini, publicada por cglab-org. Se trata de una arquitectura MoE (mezcla de expertos) con capas de bucle interior, cuantizada específicamente para ejecutarse en Macs Apple Silicon de 16 GB mediante el motor de inferencia C++20/Metal denominado warpgrid. El objetivo declarado es reducir el peso en disco de 18 GiB a 12.85 GiB manteniendo el 93.8% de la capacidad de generación de código del original (90.0% frente a 96.0% en HumanEval Pass@1 sobre 50 problemas).

La cuantización emplea un esquema asimétrico por grupos de 64 pesos: 18 capas MoE en Q3 (3.5 bpp) y 6 capas interiores del bucle en Q2 (2.5 bpp), guiadas por una matriz de activación (imatrix) de 8.192 tokens de código y documentación. La torre de visión se elimina para maximizar el espacio de caché KV en equipos de 16 GB. Las capas de atención, controladores de bucle, embeddings, normas y router se preservan en su precisión original.

El modelo es relevante para desarrolladores que necesitan ejecutar un MoE con capacidades de código y razonamiento en hardware de consumo Apple, con contexto de hasta 131.072 tokens gracias a la caché KV INT4 y al motor warpgrid, y con decodificación especulativa opcional (DFlash 2) que reporta 25.45 tok/s, un 58% más que llama-server en el mismo hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capas de bucle interior (inkling2_loop), transformer híbrido |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (con --kv-int4 y --ssd-cache en warpgrid); 16.384 en configuraciones DFlash 2 |
| Tipos de cuantizacion | Q3_G64 (3.5 bpp) en 18 capas MoE; Q2_G64 (2.5 bpp) en 6 capas de bucle interior; media de 3.25 bpp; W8A16 FP8 E4M3 en proyecciones densas al cargar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensores propietarios de warpgrid: *_q3_lo, *_q3_hi, *_q3_scale, *_q3_min (U8/F16), *_q2_weight, *_q2_scale, *_q2_min; no es GGUF ni safetensors estándar |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con un patrón de bucle interior: capas prelude (L0–L5), entrada, parte media y salida del bucle (L6, L11–L12, L15–L17) y coda completa (L18–L23), con capas interiores del bucle en L7–L10 y L13–L14. La cuantización preserva las capas prelude y coda en Q3 por su mayor sensibilidad, mientras que las capas interiores del bucle se comprimen a Q2. Las capas L20–L23 estaban originalmente en MXFP8 y se mantienen en Q3. El esquema de cuantización usa un diseño bit-split 2+1 para Q3 (16 bytes de 2 bits bajos + 8 bytes de 1 bit alto + 2 bytes de escala FP16 + 2 bytes de mínimo FP16 = 28 bytes por 64 pesos) con refinamiento alternado Lloyd-Max guiado por una imatrix de activación de 8.192 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de esta cuantización no documenta el proceso de entrenamiento original, solo el proceso de cuantización. La innovación técnica destacable es el motor warpgrid, que permite mantener el modelo 100% residente en GPU en Macs de 16 GB, con caché KV INT4 de 1.56 GiB para 131K de contexto y decodificación especulativa DFlash 2 con k=6.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un MoE de propósito general; la cuantización conserva el 90.0% de Pass@1 en HumanEval (45/50) y razonamiento token a token idéntico en el test Canary 323.
- Generación de código: capacidad principal verificada, con 45/50 en HumanEval Pass@1 sobre los primeros 50 problemas, ejecutados contra los tests unitarios oficiales de OpenAI.
- Razonamiento multi-paso: el patrón de bucle interior de la arquitectura sugiere capacidad de razonamiento iterativo, aunque no se documentan benchmarks específicos de razonamiento en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no especifica idiomas soportados.
- Visión: la torre de visión se elimina en esta cuantización; warpgrid omite la visión cuando está ausente, pero los checkpoints completos sí soportan visión multimodal nativa.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local para desarrolladores con Mac de 16 GB: el modelo permite autocompletar y generar funciones Python con una tasa de acierto del 90% en HumanEval, ejecutándose íntegramente en la GPU del M4 sin conexión a la nube.
- Servidor de inferencia personal con contexto largo: con 131.072 tokens de contexto y caché KV INT4 de 1.56 GiB, se puede usar para analizar repositorios completos o documentos extensos en un Mac mini, manteniendo el modelo residente en GPU.
- Prototipado de agentes de código: la decodificación especulativa DFlash 2 (25.45 tok/s en coding Python) permite iteraciones rápidas en bucles de generación-evaluación sobre el mismo equipo, sin necesidad de GPU dedicada.
- Evaluación de cuantizaciones en Apple Silicon: sirve como referencia para medir la retención de capacidad (93.8%) y el impacto del esquema Q3/Q2 en tareas de código, útil para investigadores que comparan formatos de cuantización.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente en hardware Apple, los datos de código y documentación no salen del equipo, adecuado para empresas con políticas estrictas de confidencialidad.
- Pruebas de integración continua en macOS: el binario prebuilt de warpgrid y el script de receta (recipes/inkling/macmini-16gb-q3.sh) permiten levantar un endpoint de generación de texto en runners macOS para tests automatizados de código.
- Investigación sobre decodificación especulativa: el par modelo + DFlash 2 permite estudiar el impacto de k=6 y mean_a=4.65 tok/step en throughput real sobre Metal.

## Benchmarks y rendimiento

| Modelo | Tamano en disco | HumanEval Pass@1 (50) | Retencion de codigo | Canary 323 |
|---|---|---|---|---|
| Original (NVFP4/MXFP8) | 18.0 GiB | 48/50 (96.0%) | 100.0% | Baseline |
| Q3 (18×Q3_G64 + 6×Q2_G64, este modelo) | 12.85 GiB | 45/50 (90.0%) | 93.8% | Identico token a token |

Rendimiento en Apple M4 Mac mini (16 GB, 99.22 GB/s):

| Configuracion | Contexto | Prefill | Decode | Notas |
|---|---|---|---|---|
| llama-server (UD-IQ2_XXS.gguf, 7.9 GiB) | 16.384 | — | 16.1 tok/s | Baseline (14 formatos GGML) |
| warpgrid Q3 (residente, --no-hybrid --kv-int4) | 131.072 | 46.3 tok/s | 18.6 tok/s | 100% GPU residente + 1.56 GiB KV INT4 |
| warpgrid Q3 + DFlash 2 (k=6, coding Python) | 16.384 | — | 25.45 tok/s | +58% vs llama-server, mean_a = 4.65 tok/step |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks de razonamiento general en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12.85 GiB en disco; conjunto de trabajo GPU de 11.84 GiB en Apple M4 Mac mini de 16 GB.
- GPU recomendadas: Apple Silicon con 16 GB de memoria unificada (M4 Mac mini verificado); el motor warpgrid es específico de Metal y macOS.
- Cabe en GPU de consumo: sí, en Macs Apple Silicon de 16 GB. No se documenta soporte para GPUs NVIDIA o AMD en esta cuantización (los tensores son de formato propietario de warpgrid, no GGUF).
- Opciones de despliegue: warpgrid (C++20/Metal, binario prebuilt o compilado desde fuente); llama-server solo como baseline comparativo con un GGUF distinto (UD-IQ2_XXS), no con estos pesos.
- Latencia y throughput: prefill 46.3 tok/s y decode 18.6 tok/s con contexto 131K en modo residente; 25.45 tok/s con DFlash 2 en coding Python a 16K de contexto.
- Almacenamiento: se recomienda --ssd-cache para contexto de 131K; el modelo base completo ocupa 18 GiB frente a los 12.85 GiB de esta cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval (50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Q3-warpgrid (este) | no disponible (MoE) | 131.072 | 90.0% | Apache 2.0 | Hugging Face, motor warpgrid |
| Inkling-2-Mini original (NVFP4/MXFP8) | no disponible (MoE) | no disponible | 96.0% | Apache 2.0 | Hugging Face (thinkingmachines) |
| UD-IQ2_XXS GGUF (baseline llama-server) | no disponible | 16.384 | no disponible | no disponible | GGUF para llama.cpp |
| Inkling-2-Mini-DFlash2 (draft especulativo) | no disponible | no disponible | no aplica (es draft) | no disponible | Hugging Face (incoai) |

No se dispone de datos de benchmarks de modelos alternativos de otros autores en la información proporcionada; la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantización pierde un 6.2% de retención en código (96.0% a 90.0% en HumanEval), por lo que no es adecuada para tareas que exijan la máxima fidelidad del modelo original.
- La torre de visión se elimina por completo: esta variante no procesa imágenes, solo texto.
- Los pesos usan un formato propietario de warpgrid (tensores *_q3_lo, *_q2_weight, etc.), no compatibles con llama.cpp, vLLM, Ollama ni TGI; el despliegue queda atado al motor warpgrid y a macOS/Apple Silicon.
- El motor warpgrid es específico de Metal; no hay soporte documentado para CUDA, ROCm ni CPU x86.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual ni de sesgos en la información disponible; al ser una cuantización agresiva (3.25 bpp media), el riesgo de degradación en tareas de razonamiento general no está medido.
- Idiomas soportados no especificados: no se puede garantizar calidad multilingüe más allá de lo que ofrezca el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el motor warpgrid pueden tener condiciones adicionales no detalladas en esta ficha; conviene verificar la licencia de thinkingmachines/Inkling-2-Mini y de warpgrid antes de producción.
- Los benchmarks de HumanEval se limitan a 50 problemas (no al conjunto completo de 164), lo que reduce la significancia estadística de las cifras.
- El rendimiento reportado (18.6 tok/s decode, 46.3 tok/s prefill) es específico del M4 Mac mini con 99.22 GB/s de ancho de banda; en otros chips Apple los números variarán.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/cglab-org/Inkling-2-Mini-Q3-warpgrid
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor warpgrid (home/repo): https://warpgrid.cglab.com
- Última release de warpgrid: https://warpgrid.cglab.com/releases/latest
- Modelo draft DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
