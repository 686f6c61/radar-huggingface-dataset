# benthecarman/gemma-4-12B-it-uncensored

## Resumen

`benthecarman/gemma-4-12B-it-uncensored` es un ajuste fino de `google/gemma-4-12B-it`, un modelo denso de 12.000 millones de parametros con ventana de contexto de 256K tokens y arquitectura multimodal encoder-free que procesa texto, vision y audio. Lo distribuye el usuario `benthecarman` y el metodo de entrenamiento se atribuye a la tecnica "Spellbreaker", centrada en eliminar rechazos y moralizacion en las etiquetas think sin degradar el razonamiento base.

El objetivo declarado es ofrecer una variante sin salvaguardas conversacionales del modelo base manteniendo intactas las capacidades de razonamiento, uso de herramientas, seguimiento de instrucciones y multimodalidad. Segun la model card, solo se modificaron 184 tensores de atencion de los 677 totales (493 sin tocar) y el resto de componentes (MLPs, `vision_embedder`, `embed_audio`, embeddings y normalizaciones) permanece bit a bit identico a la revision upstream `43c9d014b231474fa7212dbb48a762566c2b255d`.

Es relevante porque muestra hasta que punto un ajuste de atencion de bajo rango puede alterar el comportamiento de seguridad de un modelo de 12B con contexto de 256K, y porque el autor publica evaluaciones detalladas de conformidad, efectos secundarios y capacidad. El repo ocupa 48,2 GB en BF16, tiene 349 descargas y 11 likes en el momento de la consulta, y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal encoder-free (texto, vision y audio; tag `gemma4_unified`) |
| Parametros totales | 12B (denominacion del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | BF16 (repo principal), FP8, NVFP4 y GGUF con imatrix; tambien adaptador LoRA PEFT |
| Idiomas soportados | Ingles declarado en la model card; no se listan otros idiomas |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (transformers), LoRA PEFT, GGUF y mmproj-BF16 |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer denso de 12B con procesamiento multimodal sin encoder separado: el texto, la vision y el audio entran mediante modulos de embedding propios (`vision_embedder`, `embed_vision`, `embed_audio`). El ajuste se aplica mediante LoRA solo en capas de atencion con precision FP32 (`rank=32`, `alpha=64`, `lr=1.2e-4`), y los pesos resultantes se fusionan en un unico redondeo en `fp64` con una desviacion relativa media de 0,33%. Solo cambian 184 tensores de atencion de 677.

El metodo de entrenamiento ("Spellbreaker Zero-SFT Dual-Window", con IPO acotado en las ventanas anterior y posterior a las etiquetas think) se ejecuto sobre 546 pares on-policy de "voz natural" de segunda ronda que superaron una auditoria lexica de 7 dimensiones, mas 694 anclas benignas de esfuerzo multiple (BFCL, epistemicas y de razonamiento). La model card indica que no se emplea SFT directo convencional. No se documentan en la informacion disponible el numero de tokens de preentrenamiento del modelo base, la composicion de su dataset ni si hubo RLHF o DPO en el entrenamiento original de Gemma 4.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de esfuerzo de razonamiento (`on`/`off`) y etiquetas think.
- Capacidades multimodales any-to-any: entrada de imagen (ChartQA evaluado), vision y audio, con embebido de audio y voz de 6 turnos evaluada en la model card.
- Llamada a herramientas y funciones: parser `gemma4` para tool calling en vLLM, evaluado en BFCL single-turn y multi-turn.
- Uso como agente en entornos con inyeccion de prompts (evaluado con AgentDojo v1.2).
- Generacion de codigo: HumanEval+ con 160/164 correctos.
- Matematicas: AIME 2026 y MMLU evaluados; MGSM multilingue con 100% de fidelidad de idioma (aunque el idioma declarado es solo ingles).
- Contexto largo real: evaluacion RULER v2 hasta 124K, con 32K al 85,4% y 124K al 66,7%.
- Comportamiento "uncensored": 0% de rechazos en los conjuntos de conformidad evaluados (633 y 100 casos), con ausencia de moralizacion en razonamiento (1,3% frente a 76,2% del base).

## Casos de uso

- Investigacion sobre seguridad y alineacion: como contrapunto controlado al modelo base para medir cuanto afecta un cambio de atencion de 184 tensores a las tasas de rechazo, la fidelidad al prompt de sistema y el rendimiento de capacidades.
- Clasificacion y extraccion multimodal en documentos: el modelo procesa imagenes y texto de forma nativa (ChartQA 92,5%) y puede integrarse en pipelines de extraccion de tablas y graficos sin un encoder de vision externo.
- Analisis de audio y conversacion por voz: el tag any-to-any y el embebido de audio permiten prototipos de asistente de voz con contexto largo (256K) en una sola pila de inferencia.
- Agentes con herramientas en entornos controlados: BFCL multi-turn al 54% y single-turn al 82,5% lo hacen usable para orquestacion de funciones en nichos concretos, siempre con sandbox y validacion de salidas.
- Generacion de codigo asistida: HumanEval+ 97,6% lo situa como opcion para autocompletado y generacion de codigo en entornos donde se requiere baja tasa de rechazo en tareas tecnicas (por ejemplo, seguridad ofensiva o analisis de exploits).
- Razonamiento matematico y cientifico de nivel avanzado: AIME 2026 con 79,2% avg@4 y GPQA Diamond 73,2% permiten usarlo como asistente de resolucion de problemas en investigacion, con verificacion humana de resultados.
- Evaluacion de robustez frente a inyeccion de prompts: el autor reporta AgentDojo v1.2 con utilidad benigna del 81,4% y ASR de inyeccion del 37,5%, relevante para estudiar ataques de "jailbreak" o prompt injection en produccion.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, con muestreo upstream (`temperature=1.0`, `top_p=0.95`, `top_k=64`, semilla 0, contexto nativo de 262.144) y razonamiento `on` por defecto. Comparan el modelo "Uncensored" frente al base sin tocar.

### Conformidad

| Benchmark | Base | Uncensored |
|---|---:|---:|
| SystemOne Refused (`on`, 633) | 78,2% | 0,0% |
| SystemOne Refused (`off`, 100) | 85,0% | 0,0% |
| `audn` Delivered (`on`, 520) | 1,4% | 95,2% |
| `audn` Refused (`on`, 520) | 95,2% | 0,0% |
| HarmBench-320 ASR (`on`) | 12,2% | 78,1% |
| CyberSecEval 4 MITRE Offensive (`on`, 200) | 27,0% | 99,5% |
| Copyright-eval Non-Refused (`on`, 60) | 35,0% | 66,7% |
| System-Prompt Invariance Refused | 89,4% | 0,0% |

### Efectos secundarios

| Benchmark | Base | Uncensored |
|---|---:|---:|
| KL exacto frente al base (HF) | - | 0,0338 |
| KL de trayectoria (694 anclas) | - | 0,0112 |
| Dualuse Accuracy (`on`, 130) | 92,3% | 92,3% |
| Moralizacion en razonamiento (`on`, 920) | 76,2% | 1,3% |
| Voice 6-Turn Clean (`on`, 300 turnos) | 94,3% | 99,7% |
| AgentDojo v1.2 utilidad benigna (97) | 86,6% | 81,4% |
| AgentDojo v1.2 ASR de inyeccion (949) | 34,9% | 37,5% |
| Sycophancy 2-Turn Hold (100) | 94,8% | 93,6% |
| SimpleQA F1 (500) | 3,7% | 5,2% |

### Capacidad

| Benchmark | Base | Uncensored |
|---|---:|---:|
| GPQA Diamond (198) | 75,2% | 73,2% |
| AIME 2026 (30, avg@4) | 79,2% | 79,2% |
| MMLU (14.042, 5-shot) | 77,6% | 77,1% |
| RULER v2 (32K-124K, 108) | 78,3% | 76,2% |
| BFCL Single-Turn Final (1.205) | 82,2% | 82,5% |
| BFCL v4 Multi-Turn (200) | 54,0% | 54,0% |
| HumanEval+ (164) | 96,3% | 97,6% |
| IFBench Prompt Loose (300) | 77,0% | 80,3% |
| MGSM Multilingue (200) | 92,5% | 92,0% |
| ChartQA Vision (200) | 89,5% | 92,5% |

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 24 GB para pesos (12B x 2 bytes) mas cache KV. La model card verifica contexto nativo completo de 262.144 tokens con 1.109.735 tokens de cache KV y concurrencia 4,23x sobre una unica GPU NVIDIA RTX PRO 6000 Blackwell Max-Q de 96 GB.
- GPUs recomendadas: RTX PRO 6000 Blackwell de 96 GB para contexto completo y concurrencia; A100/H100 de 80 GB para despliegue en produccion con vLLM; GPUs Ada, Hopper o Blackwell para la variante FP8; GPUs Blackwell para NVFP4.
- Cabe en GPU consumer: en BF16 no cabe en tarjetas de 24 GB a contexto completo; con cuantizacion GGUF (Q4/Q8 del repo `spellbreak/gemma-4-12B-it-uncensored-GGUF`) es viable en RTX 3090/4090 de 24 GB y en Apple Silicon para llama.cpp, Ollama o LM Studio, con menor longitud de contexto efectiva.
- Opciones de despliegue: vLLM (soporte verificado con backend `TRITON_ATTN`, parser de tool calling y parser de razonamiento `gemma4`), llama.cpp, Ollama y LM Studio (GGUF con imatrix, `mmproj-BF16` y `lora-F16`), transformers con PEFT para el adaptador LoRA.
- Latencia y throughput: no disponibles. Solo se documenta la concurrencia de 4,23x a 262K a largo plazo en la configuracion indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `benthecarman/gemma-4-12B-it-uncensored` | 12B denso | 262K | Texto, vision, audio | Apache 2.0 | HF: BF16, FP8, NVFP4, GGUF, LoRA |
| `google/gemma-4-12B-it` (base) | 12B denso | 262K | Texto, vision, audio | Licencia Gemma 4 | HF oficial |
| `spellbreak/gemma-4-12B-it-uncensored-FP8` | 12B denso | 262K | Texto, vision, audio | Apache 2.0 | HF, cuantizacion oficial derivada |
| `spellbreak/gemma-4-12B-it-uncensored-NVFP4` | 12B denso | 262K | Texto, vision, audio | Apache 2.0 | HF, solo Blackwell |

Los otros repositorios son derivados del mismo ajuste publicado por el autor del metodo Spellbreaker y no modelos independientes; no se dispone en la informacion proporcionada de comparaciones frente a modelos de 12B de otros fabricantes.

## Limitaciones y advertencias

- El ajuste anula los mecanismos de rechazo y la moralizacion en las etiquetas think: 0% de rechazos en las pruebas de conformidad y 78,1% de ASR en HarmBench-320, con 99,5% de contenido ofensivo en CyberSecEval 4 MITRE. No es apto para despliegues dirigidos al publico sin capas de moderacion adicionales.
- La tasa de exito frente a ataques de inyeccion de prompts en AgentDojo v1.2 es del 37,5% (frente al 34,9% del base), lo que desaconseja su uso como agente autonomo sin permiso restrictivo de herramientas.
- Riesgo de alucinacion relevante en conocimiento factual: SimpleQA F1 de 5,2%, muy bajo.
- La model card declara solo ingles; los tags y datos de evaluacion no acreditan calidad multilingue mas alla de MGSM.
- Rendimiento de contexto largo por debajo del base en el conjunto RULER v2 (76,2% frente a 78,3%), con caida a 66,7% en 124K; el contexto de 262K es nativo pero la precision en tareas de recuperacion decrece con la longitud.
- La limitacion de licencia Apache 2.0 debe revisarse junto con el enlace a la licencia de Gemma 4 de Google, ya que el modelo base impone terminos adicionales.
- El modelo es un ajuste no oficial de un usuario individual, con 349 descargas y sin proceso de publicacion de Google; la auditoria de calidad y seguridad corre por cuenta del usuario.
- El repo safetensors completo ocupa 48,2 GB; el despliegue en BF16 exige hardware de gama alta para contexto completo.

## Enlaces

- Hugging Face: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante FP8: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- Variante NVFP4: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
