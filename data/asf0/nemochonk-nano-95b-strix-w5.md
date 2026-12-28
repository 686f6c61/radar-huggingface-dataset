# asf0/NemoChonk-Nano-95B-Strix-W5

## Resumen

NemoChonk-Nano-95B-Strix-W5 es una cuantizacion especializada del modelo MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario asf0 y orientada exclusivamente al silicio AMD Strix Halo (arquitectura `gfx1151`) mediante la libreria `libstrix`. El modelo combina una cuantizacion W5A16 (pesos en 5 bits, activaciones en 16 bits) con detalles tecnicos propios de esta familia: backward analitico en formato MXFP4 para los pesos y QAD (quantization-aware distillation) con KL divergencia sobre dos GPU en esquema 1F1B.

El resultado ocupa 56,0 GiB en disco (el repositorio de Hugging Face ocupa 59,1 GB) y reduce significativamente el peso del checkpoint base, que originalmente contiene 95 mil millones de parametros totales con 7 mil millones activos por token, algo habitual en modelos MoE de ese tamano. La propuesta es permitir ejecutar un modelo de 95B en un portatil o mini-PC con Ryzen AI Max (Strix Halo) aprovechando kernels especificos Hadamard-128, LUT16 y W5, ademas de aceleracion de prefill en la NPU XDNA2.

La relevancia radica en dos puntos: primero, demostrar que es viable llevar modelos MoE de gran tamano a hardware consumer AMD con cuantizacion agresiva sin perder demasiada calidad; segundo, ofrecer metricas concretas de prefill y decode en un entorno real (2.557 tok/s de prefill en 2k, 41,1 tok/s de decode en 2k y hasta 141,6 tok/s con decodificacion especulativa en n=8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida del modelo base, no especificada formalmente en la model card) |
| Parametros totales | 95B (segun nombre del modelo base) |
| Parametros activos | 7B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W5A16 (pesos 5 bits, activaciones 16 bits), calibracion desde MXFP4, overlay opcional LUT16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos del ecosistema `libstrix` con `strix_overlay_v1` (repo de 59,1 GB, pesos en disco 56,0 GiB); no se indica si son safetensors o GGUF |

## Arquitectura y entrenamiento

El modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` es un MoE con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token. Esta ficha se centra en la cuantizacion W5A16 realizada por asf0 sobre ese checkpoint, no en el entrenamiento del modelo base. La receta de cuantizacion se describe como calibracion directa desde el checkpoint nativo MXFP4 usando backward analitico O(1) seguido de 160 pasos de KL-QAD (quantization-aware distillation basada en divergencia KL) en un esquema 1F1B sobre dos GPU.

Elementos tecnicos destacables: kernels fusionados Hadamard-128, formatos LUT16 y W5, soporte de `strix_overlay_v1`, comprobacion con `smoke.py` y `kv_pressure.py` bajo preemption, y prefill acelerado por NPU XDNA2 activado automaticamente. Los tags de la ficha indican tambien `gsq-rco` (aparentemente la familia de metodos de cuantizacion reproducible usada por el autor en la coleccion GSQ-RCO).

## Capacidades

- Generacion de texto autoregresiva como tarea principal (`pipeline_tag: text-generation`).
- Razonamiento y matematicas: el checkpoint se evalua con GSM8K greedy con `n=250` y modo thinking desactivado, por lo que hay soporte para modo thinking (etiquetas think) aunque la evaluacion se haga sin él.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling, uso de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Decodificacion especulativa: soportada via `libstrix`, con metricas de speedup a n=1, n=4 y n=8.
- Option de aceleracion de prefill por NPU XDNA2 (auto-activada).
- No se menciona vision, audio ni otras modalidades.

## Casos de uso

- Inferencia local en equipos Strix Halo: un desarrollador con un portatil o mini-PC basado en Ryzen AI Max puede desplegar un MoE de 95B en 56 GiB de disco y ejecutarlo con `docker compose -f docker/recipes/nemochonk-95b-strix-w5.yaml up -d`. Es el escenario principal para el que existe este checkpoint.
- Prototipado de agentes con ventana de contexto amplia: aunque la longitud de contexto no esta documentada, los tests `kv_pressure.py` bajo preemption indican uso intensivo de cache KV; util para servir sesiones largas en local antes de pasar a un cluster.
- Evaluacion de cuantizacion agresiva en hardware AMD: el modelo incluye metricas de WikiText-2 con `depth=2048` y GSM8K comparables, lo que sirve como referencia para investigadores que miden la perdida de calidad de W5A16 frente al checkpoint MXFP4 original.
- Servicio de generacion de texto en produccion con vLLM sobre ROCm: al integrarse en `strix-vllm` y usar kernels W5/LUT16, se puede exponer un endpoint compatible con el cliente OpenAI (`endpoints_compatible` en los tags) para aplicaciones internas.
- Batch offline de generacion de texto con decodificacion especulativa: los numeros de speed a n=4 y n=8 (hasta 141,6 tok/s) permiten plantear tareas de resumen o analisis documento a documento con mayor throughput que el decode greedy plano (41,1 tok/s a 2k).
- Benchmarking de NPU XDNA2 para prefill: el modelo reporta 2.557 tok/s en 2k y 3.137 tok/s en 8k con la NPU al 59,1% de ocupacion, util como banco de pruebas para validar kernels y drivers ROCm/gfx1151.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Prefill en NPU XDNA2, 2k | 2.557 tok/s (+16,1%) |
| Prefill en NPU XDNA2, 8k | 3.137 tok/s (+18,1%, 59,1% NPU busy) |
| Decode greedy a 2k | 41,1 tok/s |
| Speed speculative decode, n=1 | 57,0 tok/s (59,9 con overlay LUT16 opcional) |
| Speed speculative decode, n=4 | 114,7 tok/s (115,1 con overlay LUT16) |
| Speed speculative decode, n=8 | 141,6 tok/s (139,8 con overlay LUT16) |
| Calidad | WikiText-2 hold-out, depth=2048, token `<bos>`, y GSM8K greedy emparejado con n=250, thinking off; los valores numericos concretos de calidad no aparecen en la informacion proporcionada |

No se han publicado resultados numericos de MMLU, HumanEval ni otras metricas estandar en la informacion disponible.

## Requisitos de hardware

- Inferencia: el checkpoint ocupa 56,0 GiB en disco; en inferencia se necesita VRAM o RAM unificada del orden de esa cifra mas margen para cache KV. Strix Halo ofrece memoria unificada (hasta 128 GB en configuraciones de escritorio), por lo que el modelo encaja.
- GPU/hardware: exclusivamente AMD Strix Halo `gfx1151` mediante `libstrix`. No es utilizable en NVIDIA ni en otras familias AMD con vLLM estandar; el autor redirige a la coleccion GSQ-RCO Universal W4A16 (vLLM) para GPU de esas otras plataformas.
- No cabe en GPU consumer con VRAM dedicada de 8/12/16/24 GB; requiere plataformas de memoria unificada de gran capacidad.
- Despliegue: `strix-vllm` (imagen Docker de `asf0/libstrix`), con recipe YAML oficial `nemochonk-95b-strix-w5.yaml`. No se menciona soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: los valores del apartado de benchmarks aplican en Strix Halo con `strix-vllm` y prefill en NPU XDNA2 activado.
- NPU XDNA2: se activa automaticamente para prefill; en 8k alcanza el 59,1% de ocupacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Notas | Licencia |
|---|---|---|---|---|
| NemoChonk-Nano-95B-Strix-W5 | 95B totales / 7B activos | no disponible | Cuantizacion W5A16 para Strix Halo, 56 GiB en disco | Apache 2.0 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | Checkpoint base en MXFP4, sin cuantizar | Apache 2.0 (heredada) |
| Coleccion GSQ-RCO Universal W4A16 (vLLM) del mismo autor | no disponible | no disponible | Alternativa para vLLM estandar en NVIDIA/AMD, W4A16 | no disponible |

## Limitaciones y advertencias

- Dependencia fuerte del stack `libstrix` y `strix-vllm`: no funciona con vLLM upstream, llama.cpp ni Ollama tal cual. Cualquier despliegue serio obliga a usar la imagen Docker y los kernels Hadamard-128 y LUT16/W5 provistos por el autor.
- Exclusivo de `gfx1151` (AMD Strix Halo). No portabilidad a NVIDIA ni a otras generaciones AMD sin receta propia.
- Los numeros de calidad para WikiText-2 y GSM8K se anuncian como evaluados pero los valores numericos concretos no aparecen en la ficha; no se debe asumir equivalencia con el checkpoint MXFP4 base.
- No se documentan idiomas soportados ni capacidades multilingues, vision, audio, tool calling o agentes.
- No se documenta la longitud de contexto; el uso en escenarios largos requiere validar la cache KV en el propio hardware.
- Riesgo de alucinacion generico de modelos generativos de gran escala, agravado por la cuantizacion a 5 bits en pesos.
- Publicacion muy reciente (28 de diciembre de 2026) con 0 descargas y 0 likes al momento de la ficha; el ecosistema y la validacion comunitaria son incipientes.
- Licencia Apache 2.0 heredada del modelo base; no se han indicado restricciones adicionales, pero conviene revisar la licencia del checkpoint original antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asf0/NemoChonk-Nano-95B-Strix-W5
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Libreria `libstrix`: https://github.com/asf0/libstrix
- Recipe de despliegue: https://github.com/asf0/libstrix/blob/main/docker/recipes/nemochonk-95b-strix-w5.yaml
- Coleccion GSQ-RCO Universal W4A16 (vLLM): https://huggingface.co/collections/asf0/gsq-rco-universal-w4a16-vllm-6b2b65be55a93c00ea0d837c
