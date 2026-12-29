# azhu050/Agent-Venus-35BA3B-Radiance-IQR-V4-DFlash2

## Resumen

Agent-Venus-35BA3B-Radiance-IQR-V4-DFlash2 es una cuantizacion en formato Radiance (`.rad`) del modelo inclusionAI/Agent-Venus-35BA3B, un fine-tune agentico de la familia Qwen4 con arquitectura MoE de 35B parametros totales y 3B parametros activos. La publica el usuario azhu050 y aplica la receta IQ4R-V4 del proyecto Radiance (StillDeadcode), re-calibrada de forma nativa sobre los pesos BF16 del modelo base, e incorpora un drafter especulativo DFlash2 de incoai para acelerar la decodificacion.

El paquete resultante ocupa 40,52 GiB en un unico fichero `.rad` e incluye la torre de vision y el modelo borrador, lo que permite ejecutar generacion de texto, tool calling nativo y vision en equipos con 20 GiB de VRAM y 64 GiB de RAM mediante colocacion por niveles de expertos. Es relevante porque demuestra la viabilidad de servir un MoE de 35B con contexto de hasta 204.800 tokens en GPU de consumo AMD de gama alta, algo que con pesos BF16 requeriria alrededor de 70 GB de memoria.

La licencia es Apache-2.0, heredada del modelo base, y el motor de inferencia es `stilldeadcode/radiance:2.13.0`. No hay informacion publicada sobre el numero de descargas ni sobre evaluaciones de calidad del modelo cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (Qwen4-35B-A3B) con torre de vision y drafter especulativo DFlash2 |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | Hasta 204.800 tokens (verificado en configuracion de ejemplo); 131K tambien verificado |
| Tipos de cuantizacion | IQ4R-V4: expertos enrutados en `u4` con TCQ-16 y transformada FWHT-128; tronco y expertos compartidos en `i8` (grupo 128); tabla PLE en `fp8_e4m3`; drafter en `fp4_e2m1` con cabeza `u2`; 32 expertos super-outlier protegidos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (Radiance), fichero unico de 40,52 GiB; incluye `.recipe` y `.rad.sha256` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parametros totales y 3B activos de la familia Qwen4, afinado para tareas agenticas por inclusionAI. La cuantizacion Radiance IQ4R-V4 se aplica sobre los pesos BF16 originales con una calibracion de 448 documentos y 1.338.165 tokens (conjuntos `calib_v3_768k` y `calib_train_512k`), capturando Hessians `RADGRAM2` en las 40 capas del tronco, los expertos agrupados y los expertos por capa en `ffn_down_exps` y `ffn_gate_up_exps`. Los 32 expertos con mayor energia segun `trace(X^T X)` se mantienen en BF16 para preservar los super-outliers.

Los expertos enrutados usan codigos `u4` con TCQ de 16 niveles, transformada FWHT-128, bloque `1x*`, escala `f32` y amortiguacion 0.01. El tronco y los expertos compartidos se cuantizan en `i8` con grupo 128, FWHT-128 y escala BF16, mientras que `output.weight` queda en `i8` sin rotacion. La tabla n-gram PLE se ajusta en `fp8_e4m3` con `scale_value=0.005126953125` (absmax verificado de 2,296875). El drafter especulativo es `incoai/Qwen4-35B-A3B-DFlash2`, con lineales en `fp4_e2m1` y cabeza de borrador `u2`. No se dispone de informacion sobre el proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Generacion de texto autoregresiva con decodificacion especulativa (hasta 15 tokens de borrador, ventana adaptativa y acoplamiento activado).
- Tool calling nativo, verificado en la prueba del autor.
- Vision mediante torre de vision incluida, colocada en RAM (`vision-tower-placement: ram`).
- Razonamiento agentico y multi-paso, por el fine-tune agentico del modelo base.
- Contexto largo de hasta 204.800 tokens con cache KV en `i8` y cache de prefijo de 2.560 MiB.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito: no disponible.

## Casos de uso

- Agente de codigo en local: el modelo puede ejecutar ciclos de tool calling nativo contra un entorno de desarrollo y mantener contexto de hasta 204.800 tokens, suficiente para repositorios medianos, en una GPU de 20 GiB con expertos en RAM.
- Automatizacion de navegador y escritorio: el fine-tune agentico y la vision integrada permiten interpretar capturas de pantalla y emitir acciones, con la torre de vision en RAM para no competir por VRAM.
- Atencion al cliente con contexto largo: la ventana de 204.800 tokens admite historiales extensos y documentos de referencia sin truncar, con cache KV en `i8` para reducir huella.
- Analisis de documentos con imagenes: la combinacion de vision y contexto largo permite procesar informes con graficos y tablas en una sola pasada.
- Servidor de inferencia de bajo coste: el formato `.rad` con colocacion `expert_tiered` y pool de host de 4.096 MiB permite servir un MoE de 35B en hardware de consumo AMD (verificado en RX 7900 XT, `gfx1100`).
- Prototipado de agentes multi-paso con decodificacion especulativa: el drafter DFlash2 reduce la latencia por token en generaciones largas, adecuado para bucles de razonamiento con muchas llamadas a herramientas.
- Evaluacion de tecnicas de cuantizacion: el paquete incluye receta y hashes SHA-256, util para reproducir experimentos de calibracion IQ4R sobre modelos Qwen4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta verificacion funcional: carga limpia sin advertencias (`FINDINGS -- 0 warnings`) en AMD RX 7900 XT (20 GiB VRAM, `gfx1100`) con 64 GiB de RAM, a 131K de contexto (16,46 GiB de VRAM y 1,90 GiB de expertos en RAM) y a 204,8K (15,50 GiB de VRAM, 2,85 GiB de expertos en RAM, 0 B de contenedor en disco y 19,07 GiB de PLE mapeado). Se verificaron generacion de texto en streaming, tool calling nativo y vision. No hay datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: 15,5-16,5 GiB para el modelo con contexto de 131K-204,8K, segun la verificacion del autor; el fichero completo ocupa 40,52 GiB en disco.
- RAM de host: 64 GiB recomendados; el ejemplo usa un pool de host de 4.096 MiB para expertos, 19,07 GiB de PLE mapeado y la torre de vision en RAM.
- GPU recomendadas: AMD RX 7900 XT (20 GiB, `gfx1100`) es la unica verificada; no hay datos de otras GPU.
- GPU de consumo: si cabe en una RX 7900 XT de 20 GiB; no se ha verificado en GPU NVIDIA de consumo.
- Despliegue: motor `stilldeadcode/radiance:2.13.0` con fichero `radiance.yaml`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la configuracion de ejemplo usa `max-num-seqs: 1`, `max-num-batched-tokens: 2048` y 15 tokens especulativos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-Radiance-IQR-V4-DFlash2 | 35B totales / 3B activos | Hasta 204.800 | `.rad` (IQ4R-V4) | Apache-2.0 | Cuantizacion con drafter DFlash2 incluido; verificada en RX 7900 XT |
| inclusionAI/Agent-Venus-35BA3B | 35B totales / 3B activos | No disponible | No disponible | Apache-2.0 | Modelo base sin cuantizar; requiere aproximadamente 70 GB en BF16 |
| StillDeadcode/qwen4-35b-a3b-iqr-v4 | 35B totales / 3B activos | No disponible | Radiance | No disponible | Receta IQ4R-V4 original sobre Qwen4-35B-A3B, sin el fine-tune agentico |
| incoai/Qwen4-35B-A3B-DFlash2 | Drafter especulativo | No disponible | No disponible | No disponible | Modelo borrador usado por esta cuantizacion |

## Limitaciones y advertencias

- No hay evaluaciones de calidad publicadas: se desconoce la degradacion de precision frente al modelo base BF16.
- El modelo base es un fine-tune agentico de Qwen4; no se documentan sesgos conocidos ni composicion del dataset de entrenamiento.
- Riesgo de alucinacion no cuantificado; el contexto largo de 204.800 tokens puede aumentar la probabilidad de errores en generaciones extensas.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- La verificacion se limita a una unica GPU AMD (RX 7900 XT, `gfx1100`) con `max-num-seqs: 1`; el rendimiento en concurrencia y en GPU NVIDIA no esta documentado.
- El formato `.rad` solo es compatible con el motor Radiance 2.13.0; no hay conversion a GGUF ni safetensors documentada.
- La licencia Apache-2.0 del modelo base se mantiene, pero el paquete no incluye informacion sobre restricciones adicionales del drafter DFlash2.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azhu050/Agent-Venus-35BA3B-Radiance-IQR-V4-DFlash2
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Receta IQ4R-V4: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Drafter especulativo: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Motor Radiance: https://radiance.stilldeadco.de/
- Perfil de StillDeadcode: https://huggingface.co/StillDeadcode
