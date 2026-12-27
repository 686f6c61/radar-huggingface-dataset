# kingjones777/LFM2.5-2.6B-ROCmFP4-COHERENT-GGUF

## Resumen

LFM2.5-2.6B-ROCmFP4-COHERENT-GGUF es una cuantización en formato ROCmFP4 del modelo LiquidAI/LFM2.5-2.6B, publicada por el usuario kingjones777 y orientada específicamente a las APU AMD Ryzen AI Max+ 395 (Radeon 8060S, arquitectura gfx1151, también conocida como Strix Halo). El modelo base es un transformer de la familia LFM2 de LiquidAI con 2.697.198.592 parámetros. Esta variante no es un modelo nuevo, sino un checkpoint cuantizado a 4 bits con un formato de precisión propio de ROCm que solo es compatible con el fork ROCmFPX de llama.cpp y con el motor Super Roc.

La relevancia de esta build es que se presenta como la primera cuantización ROCmFP4 publicada de un checkpoint LFM2.5, con un tamaño de 1,59 GB (1,48 GiB) y un promedio de 4,7 bits por peso. En una Ryzen AI Max+ 395 con 128 GB de memoria unificada, el autor reporta 3072,9 tok/s de procesamiento de prompt a 1024 tokens y 103-105 tok/s de generación con 131.072 tokens de contexto cargados. Es un nicho muy concreto: hardware AMD gfx1151 y stack ROCm, no GPUs NVIDIA ni despliegues estándar basados en CUDA.

Además, la model card documenta un resultado negativo útil: la decodificación especulativa DSpark que LiquidAI publica para este modelo degrada el rendimiento en este hardware (de 103,1 a 83,4 tok/s, un −19,1%) por problemas en el runtime lfm2.cpp, por lo que esta build no incluye drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer con capas recurrentes, según metadatos del GGUF `architecture: lfm2`) |
| Parametros totales | 2.697.198.592 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits por peso, 166 tensores), Q6_K en embedding de entrada (6,56 bits), F32 en capas recurrentes (99 tensores). Ftype `102` — `Q4_0_ROCMFP4_COHERENT`. Promedio 4,7 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como `other` en el Hub; enlace a la licencia del modelo base) |
| Formato de pesos | GGUF (llama.cpp / Super Roc), 1.593.894.944 bytes (1,48 GiB), 266 tensores |

Detalle de precisión por componente:

| Parte del modelo | Tipo | Bits por peso | Tamano |
|---|---|---:|---:|
| Capas feed-forward, recurrentes y atención | ROCmFP4 | 4,5 | 1,37 GB |
| Embedding de entrada | Q6_K | 6,56 | 0,21 GB |
| Capas recurrentes (tensores F32) | FP32 | 32 | 1 MB |

## Arquitectura y entrenamiento

El checkpoint deriva de LiquidAI/LFM2.5-2.6B, un modelo de 2,7 mil millones de parámetros con arquitectura LFM2. Según los metadatos del archivo GGUF (267 tensores, `architecture: lfm2`), el modelo es un transformer con capas recurrentes y capas de atención; el embedding de token está atado a la proyección de salida (no existe un `output.weight` separado). La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicó RLHF o DPO sobre el modelo base.

En esta build concreta, la innovación técnica es la cuantización: ROCmFP4 es un formato de 4 bits diseñado para GPUs AMD que usa dos escalas por cada 32 pesos, con un promedio de 4,5 bits por peso. Solo el fork ROCmFPX de llama.cpp y el motor Super Roc (construido sobre llama.cpp/ggml) entienden estos tipos de tensor; Hugging Face no los reconoce y puede mostrar una etiqueta de precisión distinta. El autor indica que todas las builds públicas previas de ese modelo (LiquidAI, unsloth y otros) usaban k-quants estándar. La variante COHERENT se distingue de la variante LEAN únicamente por el tipo del embedding de token (Q6_K frente a Q5_K).

## Capacidades

- Generación de texto conversacional en formato de chat (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento activable por petición mediante las etiquetas think del chat template (`chat_template_kwargs.enable_thinking`).
- Tool calling / function calling: el autor indica 7/8 en llamadas obligatorias y 7/8 en automáticas en su batería de pruebas.
- Ventana de contexto larga de 131.072 tokens, con caché de prompt verificada: en el segundo turno, 4815 de 4854 tokens servidos desde caché.
- Generación de código: 106,3 tok/s en la media de dos prompts de código.
- Capacidades multilingües: no disponible en la información proporcionada.
- Vision y audio: no disponibles.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explícita en la model card más allá del tool calling.

## Casos de uso

- Asistentes conversacionales locales en Strix Halo: el modelo ocupa 1,48 GiB y cabe de sobra en la memoria unificada de una Ryzen AI Max+ 395, con 131.072 tokens de contexto para conversaciones multi-turno extensas sin salir del equipo.
- Automatización de agentes con herramientas: el soporte de function calling (7/8 en las pruebas del autor) permite construir flujos de agente con invocación de herramientas dentro del motor Super Roc o desde Lemonade.
- Generación de código y autocompletado en IDE local: los 106,3 tok/s de generación de código y el prompt processing de hasta 3072,9 tok/s a 1024 tokens hacen viable la asistencia de código interactiva en un equipo de escritorio con APU AMD.
- Análisis de documentos largos: la ventana de 131.072 tokens permite resumir o consultar documentos extensos; la caché de prompt verificada (4815/4854 tokens en el turno 2) reduce el coste de conversaciones con prefijo compartido.
- Inferencia de bajo consumo en escritorio o mini-PC: al no requerir una GPU dedicada, el modelo sirve para escenarios de privacidad donde los datos no deben salir de la máquina.
- Laboratorio de cuantización e investigación en ROCm: es útil como referencia para evaluar formatos de baja precisión (ROCmFP4 frente a k-quants) y el comportamiento del runtime lfm2.cpp en gfx1151.
- Pruebas de degradación de precisión en modo razonamiento: comparar la variante COHERENT (embedding Q6_K) con la variante LEAN (Q5_K) permite medir el impacto del embedding en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo reporta métricas de rendimiento del runtime en Ryzen AI Max+ 395 (128 GB), Super Roc 0.20.1 y ROCm 7.13.0:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 1 |
| Prompt tok/s (p1k) | 3072,9 |
| Prompt tok/s (p8k) | 2172,9 |
| Generacion tok/s (p1k) | 103,17 |
| Generacion tok/s (p8k) | 88,7 |
| Generacion de codigo tok/s | 106,3 (media de 2 prompts) |
| Llamadas a herramientas (requeridas / automaticas) | 7/8 / 7/8 |
| Cache de prompt turno 2 (en cache / tokens de prompt) | 4815 / 4854 |
| Contexto cargado | 131072 tokens |
| Drafter | desactivado |

Mediciones adicionales publicadas: 104,7 tok/s con `llama-cli -ngl 999 -fa on -c 512 -n 64` y 103,1 tok/s en un benchmark de 3 repeticiones a `-c 2048 -n 512` sin drafter.

Comparación del efecto de la decodificación especulativa DSpark:

| Configuracion | Generacion | Efecto |
|---|---:|---:|
| Sin drafter | 103,1 t/s | — |
| `--spec-type draft-dspark --spec-draft-n-max 8` | 83,4 t/s | −19,1% |

Longitud media aceptada de 2,58 con tamaño de bloque 9. El efecto fue negativo en los tres tamaños de LFM2.5: −28,4% (1.2B), −19,1% (2.6B) y −38,0% (8B-A1B). Causas identificadas por el autor: `lfm2.cpp`/`lfm2moe.cpp` no rellenan `t_layer_inp[]`, lo que provoca el aborto `GGML_ASSERT(t_layer_inp[il] != nullptr)` sin parche, y (el segundo motivo no aparece completo en la información proporcionada).

## Requisitos de hardware

- VRAM/memoria necesaria: el archivo ocupa 1,48 GiB; en hardware con memoria unificada (Strix Halo) se reparte entre CPU y GPU mediante la memoria compartida. No se publica un requisito mínimo de VRAM dedicada.
- GPU objetivo principal: Radeon 8060S (gfx1151) en Ryzen AI Max+ 395 con 128 GB o 125 GB de memoria unificada. El motor está optimizado para ese chip.
- Otras GPU AMD soportadas en modo preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante la build AMD Preview 1 de Super Roc. No hay velocidades publicadas para estas GPUs.
- Si la GPU tiene menos memoria que el modelo, puede mantener capas en memoria del sistema a menor velocidad.
- GPUs NVIDIA (A100, H100, RTX 4090): no aplica; el formato ROCmFP4 solo existe en el fork ROCmFPX de llama.cpp y en Super Roc.
- Opciones de despliegue: Super Roc (`superroc serve`), Lemonade con la configuración `llamacpp.rocm_bin=/opt/superroc/lemonade`, y build AMD Preview 1 para otras GPU AMD. vLLM, Ollama y TGI no soportan este formato.
- Latencia y throughput estimados: 1 s de carga, 103,17 tok/s de generación a 1024 tokens de prompt y 88,7 tok/s a 8192; 3072,9 tok/s de procesamiento de prompt a 1024 tokens y 2172,9 tok/s a 8192, con una sola petición concurrente.

Comando de ejecución publicado:

```sh
superroc serve --host 127.0.0.1 --port 8080 llm --model LFM2.5-2.6B-Q4_0_ROCMFP4_COHERENT.gguf --served-model-name lfm2.5-2.6b-coherent-rerun --context 131072 -t 0 --presence-penalty 0 --think off
```

## Comparativa con modelos similares

No se dispone de resultados de benchmarks de calidad para establecer una comparativa numérica. La información disponible permite comparar solo la build cuantizada frente a otras builds del mismo modelo base:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kingjones777/LFM2.5-2.6B-ROCmFP4-COHERENT-GGUF | 2,7B | 131.072 | GGUF ROCmFP4/ Q6_K embedding (1,59 GB) | lfm1.0 | Requiere Super Roc o ROCmFPX; GPUs AMD gfx1151 y preview en RDNA 3/3.5/4 |
| kingjones777/LFM2.5-2.6B-ROCmFP4-LEAN-GGUF | 2,7B | 131.072 | GGUF ROCmFP4 / Q5_K embedding | lfm1.0 | Igual que la anterior |
| Builds oficiales de LiquidAI/LFM2.5-2.6B (k-quants) | 2,7B | 131.072 | GGUF con k-quants estándar | lfm1.0 | llama.cpp estándar; sin requisito de ROCmFPX |
| Builds de terceros (unsloth y otros) del mismo modelo | 2,7B | 131.072 | GGUF con k-quants estándar | lfm1.0 | llama.cpp estándar |

## Limitaciones y advertencias

- Compatibilidad muy restringida: ROCmFP4 es un formato de tensor que solo existe en el fork ROCmFPX de llama.cpp y en Super Roc. Las herramientas estándar de GGUF, incluidas las subidas de Ollama y el llama.cpp upstream, no interpretan estos tensores sin soporte específico.
- No apto para GPUs NVIDIA ni para backends CUDA; la model card no menciona ningún despliegue en vLLM, TGI o hardware no AMD.
- Enchufe de hardware muy específico: las velocidades publicadas son solo para Ryzen AI Max+ 395 (gfx1151) y no hay datos para otras GPUs AMD soportadas en preview.
- Decodificación especulativa DSpark: degrada el rendimiento (−19,1% en 2.6B) y además requiere un parche en `lfm2.cpp` para no abortar por `GGML_ASSERT(t_layer_inp[il] != nullptr)`. No usar salvo que se resuelva el runtime.
- Licencia lfm1.0 (etiquetada como `other`): es la licencia del modelo base, no una licencia abierta estándar; conviene revisar las condiciones de uso comercial en el archivo LICENSE de LiquidAI antes de producción.
- Idiomas y sesgos no documentados: la model card no informa de idiomas soportados ni de sesgos conocidos; el riesgo de alucinación en un modelo base de 2,7B es relevante en tareas factuales y no hay evaluación publicada que lo acote.
- Verificación de coherencia: el propio autor señala que la comparación con otras builds (LiquidAI, unsloth) se basa en el contenido del repositorio y no en la ejecución de esas builds, por lo que las afirmaciones sobre el resto de cuantizaciones no están validadas por pruebas.
- El nombre "COHERENT" no viene acompañado de resultados de calidad; la diferencia frente a LEAN es solo el tipo del embedding (Q6_K frente a Q5_K).

## Enlaces

- [Repositorio en Hugging Face: kingjones777/LFM2.5-2.6B-ROCmFP4-COHERENT-GGUF](https://huggingface.co/kingjones777/LFM2.5-2.6B-ROCmFP4-COHERENT-GGUF)
- [Modelo base: LiquidAI/LFM2.5-2.6B](https://huggingface.co/LiquidAI/LFM2.5-2.6B)
- [Licencia LFM1.0 del modelo base](https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE)
- [Motor Super Roc](https://github.com/kingjones30/superroc)
- [Release AMD Preview 1 de Super Roc](https://github.com/kingjones30/superroc/releases/tag/amd-preview-1)
- [Documentación de Lemonade en Super Roc](https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md)
- [Issue #4 de Super Roc (reportes en otras GPUs AMD)](https://github.com/kingjones30/superroc/issues/4)
- [Fork ROCmFPX de llama.cpp](https://github.com/charlie12345/ROCmFPX)
- [Toolboxes de Strix Halo de kyuz0 (builds de ROCmFPX)](https://github.com/kyuz0)
