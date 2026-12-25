# McG-221/NemoChonk-Nano-95B-A7B-Preview-LiberShift-oQ3e-fp16-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-LiberShift-oQ3e-fp16-mtp es una conversion a formato MLX del modelo base `akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift`, publicada por el usuario McG-221. Se trata de una cuantizacion de 3 bits en formato `oQ3e`, disenada especificamente para ejecutarse en Apple Silicon mediante la libreria `mlx` y `mlx-vlm`. El nombre del modelo indica una arquitectura Mixture-of-Experts (MoE) con aproximadamente 95.000 millones de parametros totales y unos 7.000 millones activos (sufijo A7B), aunque estos datos proceden unicamente de la nomenclatura, no de ficha tecnica verificada.

El modelo base parece derivar de la familia Mistral (la etiqueta `mistral_large5` aparece en los metadatos), pero la ficha oficial no detalla arquitectura, datos de entrenamiento ni evaluaciones. La relevancia de esta publicacion es operativa: permite ejecutar un modelo MoE de gran tamano en equipos Mac con memoria unificada, algo inviable en precisión completa en hardware de consumo. No obstante, al no existir documentacion del autor, informacion de licencia ni resultados de benchmarks, debe tratarse como un artefacto experimental sin garantias de produccion.

La ficha refleja exclusivamente la informacion disponible en los metadatos y la model card; los campos no documentados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del sufijo A7B; no confirmada en documentacion). Tag de familia: mistral_large5 |
| Parametros totales | ~95B (aprox., segun nombre del modelo) |
| Parametros activos | ~7B (aprox., segun sufijo A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (formato oQ3e); fp16/mtp referenciados en el nombre |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX (quantized, oQ3e) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna, el proceso de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La nomenclatura del modelo (NemoChonk-Nano-95B-A7B) sugiere una arquitectura Mixture-of-Experts con aproximadamente 95.000 millones de parametros totales y 7.000 millones activos, y el tag `mistral_large5` apunta a una posible base derivada de Mistral; sin embargo, ninguno de estos extremos esta confirmado en la documentacion.

La unica innovacion tecnica documentada es la cuantizacion a 3 bits en formato `oQ3e`, orientada a reducir el peso del modelo para ejecutarlo en Apple Silicon via `mlx-vlm`. El sufijo `fp16-mtp` podria referirse a componentes en fp16 y a multi-token prediction, pero no se especifica en la model card.

## Capacidades

- Generacion de texto y razonamiento segun la familia heredada del modelo base (no documentado en detalle).
- Posible soporte multimodal: el modelo se distribuye para `mlx-vlm`, biblioteca de vision-language models, lo que sugiere capacidades de vision, aunque no confirmadas.
- Capacidades de tool calling, agentes, codigo o matematicas: no disponibles en la informacion.
- Multiples idiomas: no disponible.

## Casos de uso

- Ejecucion local en Apple Silicon: el modelo esta cuantizado a 3 bits en formato MLX, lo que permite cargarlo en Macs con memoria unificada (series M) y ejecutar inferencia sin GPU dedicada. Adecuado para prototipado y experimentacion offline.
- Investigacion de tecnicas de cuantizacion: el formato `oQ3e` de 3 bits permite estudiar el equilibrio entre compresion y calidad frente a otras variantes (4, 5, 8 bits) del mismo modelo base.
- Desarrollo y pruebas de pipelines de vision-lenguaje: al soportarse en `mlx-vlm`, sirve como entorno de pruebas para integraciones VLM en macOS antes de migrar a despliegues en servidor.
- Generacion de texto y razonamiento en entornos privados: al ser un modelo de gran tamano ejecutable localmente, encaja en escenarios con requisitos de privacidad donde no se permite enviar datos a la nube.
- Evaluacion comparativa de modelos MoE sobre hardware de consumo: permite medir throughput y latencia de un MoE 95B/A7B en un Mac frente a alternativas cuantizadas en GGUF/llama.cpp.
- Educacion y demostraciones: apropiado para mostrar el funcionamiento de modelos cuantizados en Apple Silicon, aunque con las advertencias de calidad derivadas de la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con cuantizacion de 3 bits sobre ~95B de parametros totales, el peso se situa en torno a 35-40 GB, mas overhead de contexto y capas no cuantizadas en fp16. Se requiere memoria unificada del orden de 40-50 GB segun el contexto.
- GPU: disenado para Apple Silicon con memoria unificada suficiente (Mac Studio con M2/M3 Ultra de 64 GB o superior, MacBook Pro con M3 Max de 48-64 GB). No es compatible de forma nativa con GPU NVIDIA/AMD.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 48 GB o mas. En tarjetas graficas dedicadas de consumo (RTX 4090 de 24 GB) no cabe sin cuantizar mas o descargar capas a RAM.
- Opciones de despliegue: `mlx` y `mlx-vlm` (requisito de Apple Silicon); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview oQ3 | ~95B / ~7B activos | no disponible | no disponible | no disponible | MLX (Apple Silicon) |
| akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift (base) | ~95B / ~7B activos | no disponible | no disponible | no disponible | formato no especificado |
| Mistral Large (familia indicada por tag) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para una comparativa cuantitativa con alternativas; los datos de contexto, licencia y rendimiento del modelo no estan publicados.

## Limitaciones y advertencias

- El modelo carece de ficha tecnica detallada: no se documentan arquitectura, entrenamiento, idiomas, licencia ni evaluaciones.
- La licencia no esta indicada; el uso comercial no puede asumirse sin consultar la licencia del modelo base `akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift`.
- La cuantizacion a 3 bits introduce degradacion de calidad frente a precision completa o 8 bits, especialmente en tareas de razonamiento y generacion de codigo.
- La nomenclatura sugiere parametros (95B/A7B) no verificados; el consumo real de memoria puede diferir.
- No es compatible con entornos de despliegue en servidor heterogeneo (NVIDIA, TGI, vLLM); esta atado a Apple Silicon.
- Riesgo de alucinacion no evaluado; al no haber benchmarks ni descripcion de mitigaciones, el uso en produccion requiere validacion previa.
- Cero descargas y cero likes registrados: no existe evidencia publica de uso o validacion por terceros.
- La fecha de publicacion (2026-12-25) indica un artefacto muy reciente y sin historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/McG-221/NemoChonk-Nano-95B-A7B-Preview-LiberShift-oQ3e-fp16-mtp
- Modelo base: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
