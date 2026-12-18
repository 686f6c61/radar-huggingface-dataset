# geoffsym/OS-Software_Qwen4-35B-A3B-Uncensored-Heretic-v3-basalt

## Resumen

`geoffsym/OS-Software_Qwen4-35B-A3B-Uncensored-Heretic-v3-basalt` es un empaquetado cuantizado en formato Basalt (packs NVFP4 y MXFP8) del modelo `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3`, un fine-tune sin censura de `Qwen/Qwen4-35B-A3B`. Lo publica el usuario geoffsym y su proposito es ofrecer pesos optimizados para el motor de inferencia Basalt sobre GPUs NVIDIA Blackwell (arquitectura `sm_120`), reduciendo el peso en disco de 192,5 GB (repositorio completo) a 32,02 GiB en NVFP4 o 57,62 GiB en MXFP8.

El modelo subyacente es un transformer de mezcla de expertos (MoE) de 35B parametros totales con 3B activos por token, segun se deduce de la nomenclatura `35B-A3B`, y con capacidad multimodal de entrada (pipeline `image-text-to-text`). Incluye pesos MTP (multi-token prediction) actualizados y un drafter DFlash 2 para decodificacion especulativa, lo que permite alcanzar velocidades de decodificacion de 88-174 tokens/s en una GPU consumer de 16 GB mediante streaming de expertos desde RAM del sistema.

Su relevancia radica en que demuestra que un modelo MoE de 35B puede servirse en una RTX 5060 Ti de 16 GB con contextos de hasta 1.048.576 tokens y KV cache en int8, algo impracticable con pesos en BF16. La licencia es Apache 2.0, heredada de la cadena de modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con pesos MTP y drafter DFlash 2 |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuracion de ejemplo con `--max-context 1048576`) |
| Tipos de cuantizacion | NVFP4 y MXFP8 (packs Basalt); KV cache fp16 o int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (NVFP4: 32,02 GiB; MXFP8: 57,62 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35B parametros totales y 3B activos por token, con proyecciones de atencion, GDN (gated delta network) y expertos compartidos, segun se desprende de la tabla de componentes del empaquetado. El pack MXFP8 cuantiza los expertos enrutados de las 40 capas (indices 0-39) a MXFP8 (tipo 46) redondeados una sola vez desde BF16; las proyecciones densas usan bloques Q8_0, las hyper-connections usan `hc8` (codigos int8 con escala fp16 cada 32 valores), la cabeza de salida usa filas int8 y la tabla n-gram usa Q8_0. El pack NVFP4 usa `--ple-q iq4_nl`, expertos en dispositivo CUDA, densos en int8 (`--dense-i8 only`), cabeza en int8 y hyper-connections en fp8.

La calibracion NVFP4 de los expertos se realizo con escalas de minimos cuadrados en lugar de la calibracion oficial (`--expert-stats`), ya que esta ultima requiere ejecutar los pesos en BF16 en vLLM, algo inviable en el hardware del autor. Segun la model card, esto anade aproximadamente 0,007 KLD (0,4% de top-1) respecto al pack calibrado, aunque sigue superando la regla NVFP4 por defecto de NVIDIA Model Optimizer. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el fine-tune sin censura.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B.
- Capacidad multimodal de entrada: el pipeline es `image-text-to-text` y la configuracion de servicio incluye `--vision dynamic`.
- Decodificacion especulativa mediante pesos MTP y drafter DFlash 2, con tasas de aceptacion de draft del 51,2% al 59,0% segun el pack y el contexto.
- Contexto largo de hasta 1.048.576 tokens con KV cache en int8.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento o thinking: no disponible.
- Fine-tune "uncensored": el autor lo etiqueta como sin censura, lo que implica menor rechazo a peticiones, sin detalles tecnicos del procedimiento.

## Casos de uso

- Atencion al cliente automatizada con contexto largo: el modelo puede mantener conversaciones multi-turno y procesar documentos extensos gracias a su ventana de hasta 1.048.576 tokens con KV cache int8, reduciendo la perdida de contexto en sesiones largas.
- Analisis de imagenes y documentos escaneados: al ser `image-text-to-text`, puede extraer informacion de capturas, formularios o graficos dentro de un flujo de procesamiento documental.
- Generacion de codigo asistida en local: un MoE de 3B activos con decodificacion especulativa (hasta 174 tokens/s en NVFP4) permite autocompletado y generacion de codigo en una estacion de trabajo con una unica GPU consumer.
- Despliegue en hardware limitado: con 16 GB de VRAM y 64 GB de RAM del sistema, los expertos se transmiten desde RAM sin desbordamiento a SSD, lo que habilita inferencia de un modelo de 35B en equipos de gama media.
- Procesamiento por lotes de textos largos: la combinacion de contexto de 1M tokens y prefill de 2.094-2.180 tokens/s en NVFP4 es adecuada para resumir o clasificar documentos extensos en pipelines offline.
- Investigacion sobre cuantizacion y decodificacion especulativa: los packs NVFP4 y MXFP8 con benchmarks publicados de KLD, aceptacion de draft y throughput sirven como referencia reproducible para estudiar el impacto de la cuantizacion en MoE.
- Prototipado de asistentes sin censura: para casos donde se requiere menor tasa de rechazo en dominios creativos o de analisis sensible, con la advertencia de revisar los sesgos y riesgos del fine-tune.

## Benchmarks y rendimiento

Rendimiento medido en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt `0.7.3.573.gaaec0942c`:

| Pack | Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion draft | VRAM (GiB) | RAM (GiB) |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| NVFP4 | 262.144 | fp16 | 2.048 | 2094,9 | 163,9 | 51,2% | 13,99 | 22,32 |
| NVFP4 | 1.048.576 | int8 | 2.048 | 2180,6 | 174,0 | 55,7% | 13,99 | 22,30 |
| MXFP8 | 262.144 | fp16 | 2.048 | 750,0 | 88,6 | 59,0% | 13,94 | 33,52 |
| MXFP8 | 1.048.576 | int8 | 2.048 | 792,9 | 88,1 | 54,2% | 13,95 | 33,68 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de calidad es la diferencia de calibracion NVFP4: aproximadamente 0,007 KLD (0,4% top-1) frente al pack calibrado oficialmente.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,94-13,99 GiB en ambos packs con `--vram-reserve-mib 1024` y vision dinamica, medidos en una GPU de 16 GB.
- RAM del sistema: 22,3 GiB para NVFP4 y 33,5-33,7 GiB para MXFP8, usada para streaming de expertos en tarjetas de 16 GB.
- GPU recomendadas: NVIDIA Blackwell (`sm_120`), como la RTX 5060 Ti de 16 GB usada en los benchmarks. MXFP8 requiere Basalt 0.7.2+; NVFP4 requiere Basalt 0.7.0+.
- Cabe en GPU consumer: si, en tarjetas Blackwell de 16 GB con streaming de expertos desde RAM del sistema (sin desbordamiento a SSD con 64 GB de host RAM).
- Restriccion importante: los packs MXFP8 de Basalt solo funcionan en una unica GPU Blackwell; los modos multi-GPU peer y layer-split se rechazan al arrancar.
- Opciones de despliegue: unicamente el motor Basalt (`basalt-inference serve`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 750-2.180 tokens/s y decode de 88-174 tokens/s segun pack y contexto (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geoffsym/OS-Software_Qwen4-35B-A3B-Uncensored-Heretic-v3-basalt | 35B totales / 3B activos | hasta 1.048.576 | `.basalt` (NVFP4, MXFP8) | Apache 2.0 | Hugging Face, 833 descargas |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | 35B totales / 3B activos | no disponible | pesos originales (BF16) | Apache 2.0 | Hugging Face (modelo base) |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | `.basalt` | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | pesos originales | Apache 2.0 | Hugging Face (modelo raiz) |

El pack de geoffsym se diferencia de `jesdga/Qwen4-35B-A3B-Basalt` en que parte del fine-tune sin censura en lugar del modelo oficial, y anade el drafter DFlash 2 con los pesos MTP actualizados del 7 de diciembre de 2026. No hay datos de benchmarks de calidad que permitan comparar el rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- El fine-tune esta etiquetado como "uncensored", lo que implica menor tasa de rechazo; en produccion debe evaluarse el riesgo de generar contenido inapropiado o danino.
- La calibracion NVFP4 no es la oficial: usa escalas de minimos cuadrados en lugar de `--expert-stats`, con una perdida de calidad de aproximadamente 0,007 KLD (0,4% top-1) frente al pack calibrado.
- Dependencia exclusiva del motor Basalt y de GPUs NVIDIA Blackwell (`sm_120`); no hay soporte documentado para otras arquitecturas ni motores de inferencia.
- Los packs MXFP8 solo funcionan en una unica GPU Blackwell; los modos multi-GPU se rechazan al arrancar.
- En tarjetas de 16 GB los expertos se transmiten desde RAM del sistema, por lo que el rendimiento depende de la memoria del host (22-34 GiB) y del ancho de banda de la conexion con la GPU.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni datos de entrenamiento del fine-tune.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune deben verificarse por separado para confirmar compatibilidad de terminos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geoffsym/OS-Software_Qwen4-35B-A3B-Uncensored-Heretic-v3-basalt
- Modelo base (fine-tune): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Modelo raiz: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack Basalt de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Benchmarks de precision de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
- Licencia Apache 2.0: https://huggingface.co/geoffsym/OS-Software_Qwen4-35B-A3B-Uncensored-Heretic-v3-basalt/blob/main/LICENSE
