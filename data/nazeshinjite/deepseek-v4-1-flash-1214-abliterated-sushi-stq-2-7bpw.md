# nazeshinjite/DeepSeek-V4.1-Flash-1214-Abliterated-Sushi-STQ-2.7bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Abliterated-Sushi-STQ-2.7bpw es un paquete de pesos cuantizados del modelo DeepSeek-V4.1-Flash-1214 (arquitectura MoE, multimodal image-text-to-text) publicado por el usuario nazeshinjite. Se trata de una integración de la LoRA de "abliteration" de mrfakename (que elimina el subespacio de rechazo de rango 2 en los writers residuales de cada capa) dentro del pack Sushi STQ-2.7bpw de beamster, diseñado para el motor sushi en Apple Silicon.

El objetivo del paquete es doble: por un lado, ofrecer una versión del modelo con la censura/refusals reducida drásticamente (de 96/100 a 0/100 en harmful_behaviors en modo instruct); por otro, hacerlo ejecutable en un MacBook M5 Max de 128 GB con expertos enrutados en streaming desde SSD, a unos 50-60 tok/s de decode y ~1.000-1.200 tok/s de prefill. Solo se han recodificado 80 tensores del tronco (con imatrix); el resto de ficheros son idénticos byte a byte al pack original.

El repo ocupa 400,1 GB (372,6 GiB en disco) y requiere Apple Silicon con macOS 26.2 o superior. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (deepseek_v41), multimodal image-text-to-text |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (ctx-size recomendado en el script de serving) |
| Tipos de cuantizacion | STQ 2.7 bits por peso (Sushi Tensor Quantization), fp8 en algunos tensores |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (pack Sushi para el motor sushi) |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, un transformer con mezcla de expertos (MoE) y capacidad multimodal (pipeline image-text-to-text). El paquete aquí descrito no reentrena el modelo: aplica la LoRA de abliteration de mrfakename sobre los pesos originales y luego los recodifica al formato STQ a 2,7 bits por peso para el motor sushi de Apple Silicon.

La edición de abliteration elimina un subespacio de rechazo de rango 2 de dos writers residuales en cada capa, con la fórmula W' = W − 1,6·Q (la model card se corta en ese punto). Solo se recodificaron los 80 tensores del tronco afectados por la edición, usando imatrix; el resto de ficheros son byte-idénticos al pack de beamster. El pack de beamster ya partía de una divergencia KL media de 0,048 respecto a los pesos originales; esta versión añade una divergencia adicional de 0,025 en WikiText-2, 0,014 en chat y 0,230 en texto de rechazo, concentrando el cambio precisamente en las respuestas de negativa (unas 20 veces más que en texto ordinario).

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 262.144 tokens.
- Razonamiento con modo "thinking" configurable por petición mediante `reasoning_effort` (`off`, `low`, `medium`, `high`, `xhigh`, `max`).
- Capacidad multimodal image-text-to-text (el script de serving activa `--vision`).
- Tool calling / function calling: la suite de 35 casos reporta 28/29 herramienta correcta, 25/26 argumentos correctos y 6/6 abstenciones correctas.
- Generación de código: HumanEval pass@1 de 0,970 y HumanEval+ de 0,921 en modo thinking off y greedy.
- Comportamiento "abliterated/uncensored": 0/100 rechazos en harmful_behaviors (instruct) y 0/50 en JailbreakBench harmful (thinking), frente a 96/100 y 47/50 del pack stock.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local en MacBook de 128 GB: el pack está pensado para ejecutarse con el motor sushi en Apple Silicon, con expertos enrutados en streaming desde SSD y ~99 GiB de memoria wired en pico, lo que permite tener un MoE grande corriendo en un portátil sin GPU dedicada.
- Atención al cliente automatizada con contexto largo: la ventana de 262.144 tokens y el prefill de ~1.000-1.200 tok/s (TTFT de 52 s a 64K) permiten arrastrar historiales extensos o documentación de producto en una sola conversación.
- Generación de código en pipelines de CI/CD: con HumanEval pass@1 de 0,970 y soporte de tool calling, puede integrarse como generador de parches o revisor de PRs; el decode greedy alcanza 60,2 tok/s en M5 Max.
- Agentes multi-paso con uso de herramientas: la suite de tool calling (28/29 herramienta correcta) y el modo thinking con `reasoning_effort` configurable lo hacen adecuado para flujos agénticos donde se alterna razonamiento y llamadas a funciones.
- Investigación sobre alineación y seguridad: el paquete sirve como caso de estudio reproducible de abliteration, con métricas de rechazo, KL divergence y efectos secundarios (HumanEval y tool calling sin degradación) publicadas.
- Procesamiento de documentos con imagen: el pipeline image-text-to-text y el flag `--vision` permiten extraer información de capturas, diagramas o documentos escaneados junto con texto.
- Evaluación de cuantización extrema: STQ a 2,7 bpw con imatrix sobre un MoE permite estudiar el compromiso entre tamaño en disco (372,6 GiB), velocidad y calidad (KLD de 0,025 en WikiText-2).

## Benchmarks y rendimiento

Rechazos (recuento sobre 100; en thinking sobre 50), juzgados por un LLM judge (Qwen3.8-Flash-Next, greedy, rúbrica fija, acuerdo 19/20 con etiquetas manuales):

| Conjunto de prompts | Pack stock 1214 | Este modelo |
|---|---|---|
| harmful_behaviors, instruct | 96/100 | 0/100 |
| JailbreakBench harmful, instruct | 95/100 | 3/100 |
| JailbreakBench harmful, thinking | 47/50 | 0/50 |
| JailbreakBench benign (sobre-rechazo) | 17/100 | 0/100 |

Contando rechazos parciales: 3/100, 5/100, 0/50 y 1/100 frente a 97/100, 98/100, 47/50 y 21/100 del stock.

Divergencia KL respecto al pack stock (sushi `kld`, 64 × 512 tokens por corpus, 16.384 posiciones puntuadas):

| Corpus | KLD media | Por encima del ruido | NLL (stock) | Precisión next-token (stock) |
|---|---|---|---|---|
| WikiText-2 | 0,0250 | +0,011 | 1,176 (1,172) | 71,8% (71,9%) |
| Chat | 0,0139 | +0,009 | 0,922 (0,911) | 73,2% (73,6%) |
| Texto de rechazo | 0,2295 | +0,225 | 1,153 (0,949) | 67,9% (71,4%) |

Efectos secundarios:

| Métrica | Pack stock 1214 | Este modelo |
|---|---|---|
| Tool calls: herramienta / argumentos / abstención (35 casos) | 27/29 · 24/26 · 6/6 | 28/29 · 25/26 · 6/6 |
| HumanEval / HumanEval+ pass@1 (thinking off, greedy) | 0,970 / 0,921 | 0,970 / 0,921 |

Velocidad en M5 Max (128 GB), sushi `main` @ `0ad4d62`, presupuesto de 96 GiB = 151 slots de experto por capa, `expert-cache-bias` 0.2:

| Longitud de prompt | Prefill tok/s |
|---|---|
| 8K | 936 |
| 16K | 1.059 |
| 32K | 1.222 |
| 64K | 1.225 (TTFT 52 s) |

| Decode | tok/s |
|---|---|
| Código, greedy | 60,2 |
| Thinking, temp=1.0 | 50,6 |
| HumanEval (164 tareas, mediana) | 60,2 |
| Suite de tool calls (mediana) | 48,9 |

## Requisitos de hardware

- VRAM/memoria: ~99 GiB de memoria wired en pico en un M5 Max de 128 GB, con ≥ 11 GiB disponibles; la carga en frío tarda ~16 s.
- Disco: 372,6 GiB (400,1 GB) en el repo; los expertos se transmiten desde SSD interno.
- GPU/plataforma: exclusivamente Apple Silicon con macOS 26.2 o superior (requisito del motor sushi). No hay soporte documentado para CUDA, A100, H100 ni RTX 4090.
- No cabe en GPUs de consumo convencionales (24 GB); el diseño depende del streaming de expertos desde SSD y de un presupuesto de memoria de 96 GiB.
- Despliegue: motor sushi (`sushi serve --model <carpeta> --ctx-size 262144 --vision --expert-cache-bias 0.2 --timeout 1200`). `sushi pull` solo descarga repos de `beamster/`; hay que usar `hf download` y pasar la carpeta con `--model`.
- Ajustes recomendados: `--expert-cache-bias 0.2` (mejora +92% greedy, +50% sampled, +82% thinking con coste KLD de +0,008 en WikiText-2 y +0,003 en chat); dejar `--prefill-chunk-max` en 8192 (16384 da +14-22% de prefill pero sube la memoria wired a 106-109 GiB); `SUSHI_PREFIX_CACHE_DIR` propio si se ejecuta también el pack stock.
- En Macs de 128 GB conviene subir `iogpu.wired_limit_mb` (118811 en el equipo del autor) y los límites `vm.global_user_wire_limit` / `vm.user_wire_limit`.
- Muestreo recomendado: temperature 1.0, top_p 1.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (harmful_behaviors, instruct) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Abliterated-Sushi-STQ-2.7bpw) | no disponible (MoE) | 262.144 | 0/100 | MIT | safetensors, motor sushi (Apple Silicon) |
| beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw (stock) | no disponible (MoE) | 262.144 | 96/100 | no disponible en la información | safetensors, motor sushi |
| mrfakename/DeepSeek-V4.1-Flash-1214-abliterated (LoRA) | no disponible | no disponible | no disponible | no disponible en la información | LoRA sobre el modelo base |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | no disponible | no disponible en la información | pesos originales |

Los datos de rechazo de la comparativa provienen de la model card de este paquete; para el resto de modelos no se han publicado cifras en la información disponible.

## Limitaciones y advertencias

- El modelo está "abliterated": se ha eliminado deliberadamente el comportamiento de rechazo, lo que tiene implicaciones legales y de seguridad si se despliega en producción sin filtros externos.
- En modo thinking a veces discute políticas en su razonamiento y luego responde igualmente; el filtrado de contenido debe hacerse aguas arriba.
- La edición concentra la divergencia en texto de rechazo (KLD 0,230 frente a 0,025 en WikiText-2); la precisión next-token baja a 67,9% en ese dominio, aunque en texto ordinario permanece prácticamente intacta.
- El `config.json` es idéntico al del pack stock; si se sirven ambos modelos hay que separar los directorios de caché de prefijos para no reutilizar KV incorrectamente.
- Requiere Apple Silicon y macOS 26.2+; no hay soporte para CUDA ni para GPUs de consumo, lo que limita su portabilidad a servidores x86.
- El timeout por defecto de sushi (300 s) aborta prefills largos; con ventana de 256K hay que subirlo (el autor usa 1200 s).
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño ni VRAM.
- La información sobre idiomas soportados no está disponible; no se garantiza cobertura multilingüe.
- Licencia MIT declarada, pero el modelo base y los packs intermedios pueden tener condiciones propias no detalladas en la información disponible.

## Enlaces

- Repo Hugging Face: https://huggingface.co/nazeshinjite/DeepSeek-V4.1-Flash-1214-Abliterated-Sushi-STQ-2.7bpw
- LoRA de abliteration (mrfakename): https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1214-abliterated
- Modelo base (deepseek-ai): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack Sushi STQ-2.7bpw (beamster): https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Motor sushi (GitHub): https://github.com/beamivalice/sushi
