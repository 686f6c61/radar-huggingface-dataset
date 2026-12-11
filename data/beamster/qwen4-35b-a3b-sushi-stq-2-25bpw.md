# beamster/Qwen4-35B-A3B-Sushi-STQ-2.25bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-2.25bpw es una cuantizacion mixta de precision del modelo Qwen4-35B-A3B (arquitectura MoE de la familia Qwen4) realizada por el usuario beamster con la herramienta Sushi, orientada especificamente a inferencia en Apple Silicon. No es un modelo entrenado desde cero, sino un empaquetado de pesos que reduce el modelo original a una huella de GPU residente de aproximadamente 11,85 GiB, manteniendo el tronco denso, el cabezal de salida y los expertos enrutados en formatos STQ (trellis quantization) de distinta tasa segun su sensibilidad.

La relevancia de esta ficha radica en que demuestra que un MoE de gran tamano (27.364 millones de parametros reales en safetensors, etiquetado comercialmente como 35B-A3B) puede ejecutarse en Macs de 24 GB de RAM unificada con 425k tokens de contexto, y en equipos de 128 GB con contexto completo de 1M de tokens. El paquete incluye ademas una capa MTP (multi-token prediction) para decodificacion especulativa, un modulo opcional de razonamiento recurrente (Looped) y una tabla N-gram PLE en BF16 que reside solo en SSD.

El modelo base pertenece a la serie Qwen4 de Alibaba, con arquitectura MoE y capacidad multimodal (torre de vision preservada en BF16). La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, siempre que se respeten las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con torre de vision y capa MTP; soporte opcional de razonamiento recurrente (Looped) |
| Parametros totales | 27.364.404.627 (dato real de safetensors; el nombre comercial indica 35B-A3B) |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) con kv-quant=8, mtp=on y vision=on; 425k tokens en Macs de 24 GB con vision off |
| Tipos de cuantizacion | STQ PAIR1 2.25 bpw (expertos enrutados), STQ SPEC1 K6.0 (tronco denso y lm_head), STQ PAIR1 K3.0 (expertos MTP), 8-bit affine (embed_tokens, HC, GDN gates, PLE projections, MTP dense), BF16/F32 (torre de vision, routers, norms), BF16 (tabla N-gram PLE) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (54 shards, 50,26 GiB en disco) para la libreria MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 40 capas y 256 expertos por capa, segun los detalles de cuantizacion del paquete. Esta cuantizacion no modifica la arquitectura: conserva la torre de vision en BF16, los routers y normas en BF16/F32, y aplica tasas de bits diferenciadas por sensibilidad. Los expertos enrutados se asignan a tres grupos (30% a K2.0, 40% a K2.25, 30% a K2.5) con alineacion KL de extremo a extremo, mientras que el tronco denso y el cabezal de salida usan trellis a 6.0 bpw.

El paquete incorpora una capa MTP (multi-token prediction) hiperconectada QSA+MoE, reentrenada y cuantizada a K3.0, que actua como borrador especulativo para acelerar la decodificacion. Ademas, incluye opcionalmente el adaptador Looped-Qwen4-35B-A3B v2.2 (recurrencia pura, sin LoRAs, 22,8 MiB) bajo el directorio `loop/`, con tres pasadas entrenadas y valores por defecto de omega=0.04 y ref=prev. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal de imagenes gracias a la torre de vision preservada en BF16 (576,1 MiB de pesos).
- Decodificacion especulativa mediante la capa MTP integrada, que acelera la generacion en Apple Silicon.
- Razonamiento recurrente opcional (Looped) con modo `--loop`, que incrementa la profundidad efectiva del calculo a costa de velocidad (aproximadamente 87% de la velocidad estandar con d=2).
- Contexto extendido de hasta 1M tokens con cuantizacion KV a 8 bits.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo puede generar y revisar codigo en un entorno totalmente offline, aprovechando la decodificacion MTP a 200-237 tok/s en un M5 Max de 128 GB y la cuantizacion de 2.25 bpw que reduce la huella a 11,85 GiB.
- Analisis de documentos largos: con hasta 1M tokens de contexto y kv-quant=8, se pueden procesar libros completos, expedientes o bases de codigo extensas en una sola pasada sin truncamiento.
- Procesamiento de imagenes y texto combinados: la torre de vision en BF16 permite tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados, manteniendo calidad completa en el modulo visual.
- Razonamiento profundo por lotes en estaciones de trabajo Apple: activando `--loop --loop-depth 3 --loopcd-omega 0.10`, el modelo gana profundidad efectiva para problemas de matematicas o logica, adecuado para entornos de investigacion que no requieren latencia minima.
- Despliegue en Macs de 24 GB: con vision desactivada y presupuesto de 20 GiB, el modelo cabe con 425k tokens de contexto, lo que permite asistentes personales de contexto largo en hardware de consumo.
- Prototipado de agentes conversacionales multi-turno: la ventana de contexto amplia y la velocidad de decodificacion sostenida (mas de 200 tok/s) permiten mantener conversaciones largas con historial extenso sin degradacion perceptible.
- Investigacion sobre cuantizacion: el paquete sirve como referencia reproducible de STQ con tasas mixtas, con metricas KLD publicadas (0,1759 en 8cat y 0,1327 en code8-prose8) que permiten evaluar el impacto de la compresion.

## Benchmarks y rendimiento

Calidad frente a la referencia BF16 (metrica KLD, menor es mejor):

| Fixture | KLD medio (hasta EOS) | Acuerdo Top-1 |
|---|---:|---:|
| 8cat (16x512) | 0,175900 | 88,06% |
| code8-prose8 (16x512) | 0,132691 (0,133878 completo) | 89,55% |

Rendimiento en Apple Silicon M5 Max de 128 GB (`--mtp --kv-quant 8 --mtp-head-kv-quant`):

| Contexto | Prefill (tok/s) | TTFT | Decodificacion (tok/s, MTP) |
|---|---:|---:|---:|
| 4k | 4.611 | 0,93 s | 200,8 |
| 8k | 4.250 | 1,04 s | 237,8 |
| 16k | 4.205 | 2,02 s | 204,8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM (RAM unificada en Apple Silicon): 11,85 GiB de pesos residentes en GPU; factura total de 14,75 GiB con prefill de 4096 filas, 13,08 GiB con prefill de 512 filas y vision activa, y 12,75 GiB con vision desactivada y presupuesto de 20 GiB.
- Contexto completo de 1M tokens: 30,68 GiB totales de GPU con kv-quant=8, mtp y vision activos.
- Almacenamiento: 50,26 GiB en disco (12,11 GiB de pesos del modelo y 38,15 GiB de shards N-gram PLE en BF16 que solo residen en SSD, con mmap y pread fragmentado).
- GPU compatibles: exclusivamente Apple Silicon (libreria MLX); no se soportan GPUs NVIDIA ni AMD con este paquete.
- Cabe en consumer: si, en Macs de 24 GB (con vision off y contexto de 425k) y en equipos de 128 GB para contexto completo.
- Opciones de despliegue: Sushi (`sushi serve`, `sushi bench`, `sushi memory-bill`, `sushi kld compare`); compatible con el ecosistema MLX.
- Latencia y throughput: prefill de 4.205-4.611 tok/s y decodificacion de 200,8-237,8 tok/s en M5 Max de 128 GB segun el contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-2.25bpw | 27,36B reales | Hasta 1M | Apache 2.0 | Hugging Face (MLX) | Cuantizacion para Apple Silicon con MTP y vision |
| Qwen4-35B-A3B (base) | No disponible | No disponible | Apache 2.0 | Hugging Face | Modelo original en BF16, sin cuantizar |
| Looped-Qwen4-35B-A3B | No disponible | No disponible | No disponible | Hugging Face | Adaptador de recurrencia opcional incluido en el paquete |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: el acuerdo Top-1 frente a BF16 es de 88,06% en 8cat y 89,55% en code8-prose8, con KLD de 0,1759 y 0,1327 respectivamente; no es equivalente al modelo original en tareas sensibles a la precision.
- El paquete esta disenado exclusivamente para Apple Silicon y la libreria MLX; no es portable a CUDA, ROCm ni a llama.cpp/Ollama sin conversion adicional.
- La tabla N-gram PLE ocupa 38,15 GiB en SSD y requiere acceso a disco; en almacenamiento lento la latencia de prefill puede degradarse.
- El modo Looped esta desactivado por defecto y su activacion reduce la velocidad (aproximadamente 87% de la velocidad estandar con d=2); no se han publicado evaluaciones independientes de su calidad.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento multilingue del modelo base en esta ficha.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la compresion de pesos; se recomienda validacion en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las condiciones del modelo base Qwen4-35B-A3B y de los componentes de terceros (Looped-Qwen4-35B-A3B).
- El nombre comercial "35B-A3B" no coincide con los 27,36B reales de parametros en safetensors; conviene verificar requisitos de memoria con la cifra real.
- No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que la evaluacion de capacidades debe hacerse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Sushi: https://github.com/beamivalice/sushi
- Adaptador Looped: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
