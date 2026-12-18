# geoffsym/OS-Software_Swift-Qwen4-35B-A3B-Uncensored-Heretic-basalt

## Resumen

`geoffsym/OS-Software_Swift-Qwen4-35B-A3B-Uncensored-Heretic-basalt` es un empaquetado cuantizado del modelo `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`, que a su vez es un fine-tune de `Qwen/Qwen4-35B-A3B`. Se distribuye en el formato propietario `.basalt` del motor de inferencia Basalt (desarrollado por jesdga95) y ofrece dos variantes de precisión: NVFP4 (32,02 GiB) y MXFP8 (57,62 GiB).

El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y unos 3.000 millones activos por token (segun la nomenclatura A3B), con capacidad multimodal de entrada imagen-texto y una ventana de contexto configurable de hasta 1.048.576 tokens en el ejemplo de despliegue. La variante "Uncensored Heretic" indica que el fine-tune ha eliminado o reducido las restricciones de contenido del modelo original.

Su relevancia practica radica en que permite ejecutar un MoE de 35B con contexto de un millon de tokens sobre una GPU Blackwell de consumo (RTX 5060 Ti de 16 GB) mediante streaming de expertos desde RAM del sistema, con decodificacion especulativa integrada (drafter DFlash 2 y capa MTP del checkpoint). El repositorio acumula 3.409 descargas y se publico en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion GDN y hyper-connections; multimodal imagen-texto |
| Parametros totales | 35B (segun nomenclatura del modelo) |
| Parametros activos | ~3B (nomenclatura A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuracion de ejemplo); 262.144 tokens tambien soportado |
| Tipos de cuantizacion | NVFP4, MXFP8; KV cache fp16 o int8; expertos compartidos Q8_0 o int8; hyper-connections hc8; head int8 |
| Idiomas soportados | No disponible (la model card no especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt; no safetensors ni GGUF) |
| Tamano del repositorio | 192,5 GB |
| Tamano NVFP4 | 34.384.266.535 bytes (32,02 GiB) |
| Tamano MXFP8 | 61.871.688.935 bytes (57,62 GiB) |
| Motor requerido | Basalt 0.7.0+ (NVFP4), Basalt 0.7.2+ (MXFP8) |
| Hardware requerido | NVIDIA Blackwell (`sm_120`) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `Qwen/Qwen4-35B-A3B`: un transformer MoE con proyecciones de atencion GDN (gated delta network), hyper-connections y expertos compartidos. El empaquetado Basalt anade una tabla de n-gramas (PLE) cuantizada en Q8_0 (`--ple-q q8_0`) y un head de salida en int8 (`head_i8`). Incluye pesos MTP (multi-token prediction) actualizados de Qwen, verificados byte a byte contra el empaquetado de referencia `jesdga/Qwen4-35B-A3B-Basalt`, y un drafter DFlash 2 (`RadixArk/Qwen4-35B-A3B-Dflash2`) para decodificacion especulativa.

El proceso de cuantizacion se documenta con comandos de conversion especificos. Para NVFP4, los expertos enrutados se redondean con escalas de minimos cuadrados en lugar de la calibracion oficial (`--expert-stats`), lo que segun el autor anade aproximadamente 0,007 KLD (0,4% top-1) respecto al empaquetado calibrado, pero sigue superando la regla por defecto de NVIDIA Model Optimizer. Para MXFP8, los expertos enrutados de todas las capas (0-39) se cuantizan a MXFP8 (tipo 46) redondeados una sola vez desde BF16. No se proporcionan datos sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base o del fine-tune.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con ~3B parametros activos.
- Capacidad multimodal de entrada imagen-texto (`pipeline_tag: image-text-to-text`, flag `--vision dynamic`).
- Contexto largo de hasta 1.048.576 tokens con KV cache int8.
- Decodificacion especulativa integrada mediante drafter DFlash 2 y capa MTP, con tasas de aceptacion del 54,9%-60,6% segun el benchmark.
- Modo de vision dinamica (`--vision dynamic`) para ajustar el uso de VRAM segun la carga visual.
- Fine-tune "Uncensored Heretic": reduccion o eliminacion de restricciones de contenido del modelo original.
- Soporte de tool calling y agentes: no disponible (no se documenta en la model card).
- Capacidades multilingues: no disponible (idiomas no especificados).
- Thinking mode: no disponible (no documentado).

## Casos de uso

- **Procesamiento de documentos extensos con imagenes**: el modelo admite entradas imagen-texto y hasta 1.048.576 tokens de contexto, lo que permite ingerir manuales, informes o expedientes completos con figuras y tablas en una sola pasada sin troceado.
- **Analisis de codigo en repositorios grandes**: con un millon de tokens de contexto y KV cache int8, se puede cargar un repositorio completo y razonar sobre el sin recuperacion por fragmentos, usando el MoE de ~3B activos para mantener el coste por token bajo.
- **Inferencia local en GPU de consumo**: el empaquetado NVFP4 (32 GiB) con streaming de expertos desde RAM del sistema cabe en una RTX 5060 Ti de 16 GB con 22,3 GiB de RAM, lo que permite desplegar un modelo de 35B en equipos domesticos con GPU Blackwell.
- **Generacion de contenido sin restricciones editoriales**: el fine-tune "Uncensored Heretic" esta orientado a casos donde las politicas de seguridad del modelo base resultan limitantes (ficcion, guiones, escenarios de red teaming), siempre dentro de la licencia Apache 2.0.
- **Asistentes de codigo con baja latencia**: los 184,2 tokens/s de decodificacion en NVFP4 con contexto de 1M y KV int8 permiten completar codigo y mantener conversaciones multi-turno con tiempos de respuesta interactivos.
- **Pipelines de vision por computador con razonamiento**: el flag `--vision dynamic` y el pipeline image-text-to-text permiten clasificar, describir y razonar sobre imagenes en flujos automatizados (inspeccion de documentos, moderacion de contenido, extraccion de datos de capturas).
- **Evaluacion de cuantizacion y motores de inferencia**: el repositorio documenta el proceso de conversion y los benchmarks de precision (KLD, top-1), por lo que sirve como referencia para comparar NVFP4 frente a MXFP8 en Blackwell.

## Benchmarks y rendimiento

Medidos en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt `0.7.3.573.gaaec0942c`:

| Pack | Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion de draft | VRAM (GiB) | RAM (GiB) | Flags |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| NVFP4 | 262.144 | fp16 | 2.048 | 2209,4 | 180,4 | 57,3% | 13,99 | 22,32 | `--vision dynamic` |
| NVFP4 | 1.048.576 | int8 | 2.048 | 2166,2 | 184,2 | 54,9% | 13,99 | 22,31 | `--vision dynamic` |
| MXFP8 | 262.144 | fp16 | 2.048 | 760,8 | 87,1 | 56,3% | 13,94 | 33,49 | `--vision dynamic` |
| MXFP8 | 1.048.576 | int8 | 2.048 | 772,4 | 92,2 | 60,6% | 13,95 | 33,60 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor reporta que el empaquetado NVFP4 anade aproximadamente 0,007 KLD (0,4% top-1) respecto a la calibracion oficial.

## Requisitos de hardware

- **GPU**: exclusivamente NVIDIA Blackwell (`sm_120`). Basalt rechaza modos multi-GPU peer y layer-split al arrancar; el empaquetado MXFP8 solo funciona en una GPU Blackwell.
- **VRAM**: 13,99 GiB en NVFP4 y 13,94-13,95 GiB en MXFP8 con `--vram-reserve-mib 1024` y streaming de expertos. Cabe en una RTX 5060 Ti de 16 GB; no hay datos para otras GPU Blackwell de gama superior.
- **RAM del sistema**: 22,31-22,32 GiB en NVFP4; 33,49-33,60 GiB en MXFP8. El autor indica que en tarjetas de 16 GB los expertos se transmiten desde RAM sin desbordamiento a SSD con 64 GB de RAM de host.
- **Almacenamiento**: el repositorio ocupa 192,5 GB (incluye ambas variantes y artefactos); el pack NVFP4 pesa 32,02 GiB y el MXFP8 57,62 GiB.
- **Motor de despliegue**: Basalt 0.7.0+ para NVFP4 y 0.7.2+ para MXFP8, mediante `basalt-inference serve`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: prefill de 2166-2209 t/s (NVFP4) y 760-772 t/s (MXFP8); decode de 180-184 t/s (NVFP4) y 87-92 t/s (MXFP8), medidos con prompt de 2048 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Este modelo (NVFP4/MXFP8) | 35B MoE (~3B activos) | Hasta 1.048.576 tokens | `.basalt` | Apache 2.0 | NVIDIA Blackwell, single-GPU |
| `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` | 35B MoE (~3B activos) | No disponible | Pesos originales del fine-tune | Apache 2.0 | No disponible |
| `Qwen/Qwen4-35B-A3B` | 35B MoE (~3B activos) | No disponible | No disponible | Apache 2.0 | No disponible |
| `jesdga/Qwen4-35B-A3B-Basalt` | 35B MoE (~3B activos) | No disponible | `.basalt` | No disponible | NVIDIA Blackwell |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | Drafter (no es modelo completo) | No disponible | No disponible | No disponible | Usado como drafter de decodificacion especulativa |

La comparativa se limita a los modelos referenciados en la model card; no se dispone de datos de benchmarks de calidad para contrastar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- **Sesgos y alucinacion**: el fine-tune "Uncensored Heretic" elimina restricciones de contenido, lo que aumenta el riesgo de generar material sesgado, ofensivo o inapropiado; no se documentan evaluaciones de seguridad ni de sesgo.
- **Dependencia de hardware**: requiere NVIDIA Blackwell (`sm_120`) y el motor Basalt; no es ejecutable en GPU Ampere, Ada ni en CPU, ni mediante vLLM, llama.cpp, Ollama o TGI.
- **Single-GPU obligatorio**: Basalt rechaza los modos multi-GPU peer y layer-split; no se puede escalar horizontalmente con este formato.
- **Cuantizacion no calibrada en NVFP4**: los expertos enrutados usan escalas de minimos cuadrados en lugar de la calibracion oficial (`--expert-stats`), con una perdida reportada de ~0,007 KLD (0,4% top-1).
- **Idiomas y capacidades no documentados**: la model card no especifica idiomas soportados, soporte de tool calling, agentes ni thinking mode; no se debe asumir su disponibilidad en produccion sin validacion.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune deben cumplir sus propias condiciones; no se detallan restricciones adicionales en la model card.
- **Formato propietario**: los pesos `.basalt` no son portables a otros motores; la conversion requiere los scripts `tools/convert/convert.py` de Basalt y el checkpoint BF16 original.
- **Benchmarks de calidad ausentes**: solo se publican metricas de rendimiento (t/s, VRAM, RAM, aceptacion de draft); no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones multimodales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geoffsym/OS-Software_Swift-Qwen4-35B-A3B-Uncensored-Heretic-basalt
- Modelo base (fine-tune): https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Empaquetado Basalt de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt (GitHub): https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Benchmarks de precision de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
