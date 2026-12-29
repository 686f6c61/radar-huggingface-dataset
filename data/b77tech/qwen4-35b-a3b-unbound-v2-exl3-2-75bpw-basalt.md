# b77tech/Qwen4-35B-A3B-Unbound-v2-EXL3-2.75bpw-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-v2-EXL3-2.75bpw-Basalt es una cuantizacion de 2,75 bits por peso (bpw) en formato EXL3 con codebook `mul1`, empaquetada en el contenedor `.basalt` por el usuario b77tech. Parte del modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE multimodal de Alibaba Cloud) y de su ajuste fino sin censura nokeepai/Qwen4-35B-A3B-Unbound v2.0. El objetivo es ejecutar un modelo MoE de 35B parametros totales con unos 3B activos en GPUs NVIDIA Blackwell de 12 GB de VRAM mediante el motor de inferencia Basalt.

El paquete ocupa 26,53 GiB (28.482.926.152 bytes, 15 secciones) e incluye codificador de vision, tabla PLE n-gram en `IQ4_NL`, `lm_head` cuantizado a `Q8_0` y un drafter especulativo `dflash2` de 0,51 GiB. La cuantizacion se realizo con ExLlamaV3 v1.7.6 sobre una A100-SXM4-40GB de Google Colab durante aproximadamente 5 horas.

Su relevancia radica en que demuestra la viabilidad de servir un MoE multimodal de 35B en hardware de consumo con 12 GB de VRAM, sacrificando precision en las capas expertas (2,5-3,0 bpw) pero manteniendo proyecciones densas a 6 bpw y `lm_head` en BF16 antes del empaquetado. Al ser una derivacion "uncensored", elimina mecanismos de rechazo, lo que exige controles externos en cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con capas QSA full-attention y GDN, mas tabla PLE n-gram |
| Parametros totales | 35B (segun nombre del modelo; no se detalla desglose) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nombre del modelo) |
| Longitud de contexto | Hasta 600.064 tokens con KV `int8` en la configuracion verificada; 131.072 tokens en el arranque de referencia |
| Tipos de cuantizacion | EXL3 codebook `mul1` a 2,750 bpw de media en expertos enrutados (20 capas a 3,0 bpw y 20 a 2,5 bpw); proyecciones densas y expertos compartidos a 6 bpw (`Q6_K`); `lm_head` a 16 bpw (BF16) convertible a `Q8_0`; embeddings y vision a 16 bpw; PLE n-gram en `IQ4_NL` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con ficheros LICENSE y NOTICE del upstream) |
| Formato de pesos | `.basalt` (empaquetado propio del motor Basalt; los shards EXL3 safetensors intermedios no se publican) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen4-35B-A3B, un MoE multimodal de 35B parametros totales con aproximadamente 3B activos. La arquitectura combina capas de atencion completa QSA en diez posiciones concretas (L03, L07, L11, L15, L19, L23, L27, L31, L35, L39) y capas GDN (gated delta network) en el resto, hasta 40 capas. El modelo incorpora una tabla PLE (n-gram) y un codificador de vision ViT, lo que le confiere la pipeline `image-text-to-text`.

El ajuste fino "Unbound" v2.0 de nokeepai elimina el comportamiento de rechazo (uncensored), partiendo de los pesos BF16 publicados con licencia Apache-2.0. La cuantizacion a EXL3 se realizo con ExLlamaV3 v1.7.6 aplicando un receta de bitrate custom (`-rcp`): 20 capas clave a 3,0 bpw (adyacentes al PLE, todas las QSA y las GDN finales) y 20 capas GDN intermedias a 2,5 bpw, con calibracion de Hessian ponderado por routing MoE (`-mae 0.01 -mar 262144`, `-cr 320 -cc 2048` sobre unos 655K tokens de calibracion, `--out_scales auto` y `--scaled_hessian`). El empaquetado final se hizo con Basalt `tools/convert/convert.py`, reutilizando las secciones vision, PLE y el drafter `dflash2` del paquete base `Qwen4-35B-A3B-Unbound-NVFP4.basalt` mediante las opciones `--sections-from` y `--ngram-from-base`. El MTP legado se omite, por lo que debe ejecutarse con `--drafter dflash2`. No se aportan datos sobre el numero de tokens de entrenamiento del modelo original ni sobre procesos de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento en contexto muy largo (hasta 600K tokens con KV `int8` segun el autor).
- Capacidades multimodales de imagen a texto mediante el codificador de vision ViT incluido en la seccion `vision/mmproj` (0,84 GiB).
- Generacion de codigo y matematicas: capacidades propias de la familia Qwen4, si bien no se publican evaluaciones especificas del paquete cuantizado.
- Admitida la decodificacion especulativa mediante el drafter `dflash2` incluido en el paquete (0,51 GiB), lo que acelera la generacion.
- Soporte de tabla PLE n-gram en `IQ4_NL` para mejorar la prediccion de tokens frecuentes.
- Modelo "uncensored": no incorpora negativas ni rechazos integrados, por lo que puede responder solicitudes que el modelo base rechazaria.
- No se documenta explicitamente soporte de tool calling o function calling en la informacion disponible.
- No se documentan capacidades de audio.

## Casos de uso

- Analisis de imagenes en local: el codificador de vision permite pasar capturas, diagramas o fotografias al modelo para tareas de descripcion, VQA o extraccion de informacion, desplegando en una RTX 5070 de portatil de 12 GB con Basalt.
- Procesamiento de documentos extensos: con hasta 600K tokens de contexto (KV `int8`) se pueden ingestar contratos, codigos base o informes completos para resumen y preguntas y respuestas sin troceado agresivo.
- Asistentes de desarrollo de codigo en entornos con GPU de consumo: el modelo puede generar y revisar codigo en pipelines locales con decodificacion especulativa (`--drafter dflash2`) para reducir latencia.
- Investigacion sobre modelos sin censura: el ajuste Unbound v2.0 permite estudiar comportamientos sin mecanismos de rechazo, util en red teaming, evaluacion de sesgos y estudios de alineacion, siempre con controles de seguridad externos.
- Prototipado de agentes multi-paso con contexto muy largo: la ventana de 131.072-600.064 tokens permite mantener historiales extensos de herramientas y resultados intermedios, aunque el soporte de tool calling no esta documentado.
- Despliegue en portatiles con GPU Blackwell: la configuracion verificada con residentes parciales en VRAM (6.359/10.240 experts al inicio, 5.073 con contexto completo) y 11,63 GiB de RAM del host hace viable servir el modelo en un RTX 5070 Laptop (12 GB VRAM) + 32 GB RAM.
- Cuantizacion y experimentacion con EXL3/Basalt: la receta publicada (bitrate por capa, calibracion Hessian, reutilizacion de secciones) sirve como plantilla para cuantizar otros MoE de la familia Qwen4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Si se conocen metricas operativas del autor en la configuracion verificada: `--kv int8 --max-context 131072 --ple-io direct --vision dynamic --drafter dflash2 --vram-reserve-mib 700 --gpu-plan`, con veredicto `ram` (residentes + spillover a RAM), 6.359/10.240 expertos residentes en VRAM al inicio (62,10 %), 5.073/10.240 con contexto completo (49,54 %) y 11,63 GiB de huella de RAM del host. No se reportan tokens por segundo ni latencias.

## Requisitos de hardware

- VRAM: con este paquete de 26,53 GiB se ha verificado en una RTX 5070 Laptop de 12 GB VRAM con residentes parciales y spillover a RAM; para residencia completa se recomienda 16 GB o mas (el autor lo indica).
- GPU recomendadas: NVIDIA Blackwell `sm_120` obligatoria (RTX 5070, 5070 Ti, 5080, 5090 son compatibles; la configuracion verificada es RTX 5070 Laptop). En la cuantizacion se uso una A100-SXM4-40GB, aunque el motor Basalt requiere `sm_120` para inferencia.
- Cabe en GPU de consumo: si, en RTX 5070 Laptop 12 GB (verificado) y modelos Blackwell superiores; en GPUs fuera de Blackwell no es compatible con Basalt.
- RAM del sistema: 32 GB recomendados (11,63 GiB del host usados con `--ple-io direct`).
- Motor de despliegue: Basalt v0.11.0+ (unico soportado para este formato). No se ofrecen pesos GGUF ni safetensors publicos para vLLM, llama.cpp o TGI.
- Latencia y throughput: no disponible; el paquete incluye `dflash2` para decodificacion especulativa.
- Contexto maximo lanzable: hasta 600.064 tokens con KV `int8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / Motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| b77tech/Qwen4-35B-A3B-Unbound-v2-EXL3-2.75bpw-Basalt | 35B totales / ~3B activos | Hasta 600K (KV int8) | `.basalt` / Basalt | Apache-2.0 | Repo publico, 0 descargas |
| nokeepai/Qwen4-35B-A3B-Unbound (v2.0) | 35B totales / ~3B activos | No disponible en ficha | BF16 safetensors | Apache-2.0 (+ NOTICE) | Repo publico |
| nokeepai/Qwen4-35B-A3B-Unbound-Basalt (NVFP4.basalt) | 35B totales / ~3B activos | No disponible en ficha | `.basalt` NVFP4 / Basalt | Apache-2.0 (+ NOTICE) | Repo publico; fuente de secciones vision, PLE y `dflash2` |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible en ficha | BF16 safetensors | Apache-2.0 | Repo oficial del modelo base |

El paquete de b77tech es el mas compacto de los cuatro (26,53 GiB), a costa de los 2,75 bpw en expertos; el NVFP4 y el BF16 ofrecen mayor precision por peso pero requieren mas VRAM. Los cuatro comparten arquitectura, licencia y modelo base, difiriendo en el ajuste (Unbound) y la cuantizacion.

## Limitaciones y advertencias

- Modelo uncensored: se eliminan los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido infractor o peligroso; requieren filtros y politicas externas en produccion.
- La cuantizacion a 2,75 bpw en expertos enrutados introduce perdida de calidad frente al BF16; no hay evaluaciones publicas que cuantifiquen dicha degradacion.
- Solo funciona con Basalt v0.11.0+ sobre GPUs NVIDIA Blackwell `sm_120`; no es compatible con vLLM, llama.cpp, Ollama o TGI en su formato actual.
- El drafter `dflash2` es obligatorio (el MTP legado se omite en el repack); ejecutar sin `--drafter dflash2` puede impedir la decodificacion especulativa.
- En 12 GB VRAM parte de los expertos residen en RAM (spillover), lo que penaliza la latencia frente a ejecucion 100 % en VRAM.
- Los pesos intermedios safetensors EXL3 no se publican; el repo distribuye unicamente el paquete `.basalt`.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue mas alla del modelo base Qwen4.
- Repo con 0 descargas y 0 likes: sin validacion comunitaria ni pruebas independientes publicadas.
- Riesgo de alucinacion propio de modelos generativos; el contexto muy largo no elimina el riesgo.
- Licencia Apache-2.0 con NOTICE y condiciones de atribucion: revisar las obligaciones de redistribucion al derivar o empaquetar.

## Enlaces

- Repo Hugging Face: https://huggingface.co/b77tech/Qwen4-35B-A3B-Unbound-v2-EXL3-2.75bpw-Basalt
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ajuste fino sin censura (BF16): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Paquete Basalt base (NVFP4): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Web del autor del ajuste: https://nokeep.ai
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Repositorio de ExLlamaV3: https://github.com/turboderp-org/exllamav3
