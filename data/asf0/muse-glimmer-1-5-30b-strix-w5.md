# asf0/Muse-Glimmer-1.5-30B-Strix-W5

## Resumen

Muse-Glimmer-1.5-30B-Strix-W5 es una cuantizacion de 5 bits en precision mixta (W5A16) del modelo zai-org/Muse-Glimmer-1.5-30B, publicada por el usuario asf0. Se trata de un checkpoint denso (no MoE) de 30.000 millones de parametros, disenado de forma exclusiva para el acelerador AMD Strix Halo (arquitectura gfx1151, APU con NPU XDNA2) mediante la libreria libstrix, que aporta kernels propios de Hadamard-128 y LUT16/W5 sobre ROCm.

El modelo base es un transformer denso orientado a generacion de texto conversacional, con soporte declarado de entrada imagen-texto en las etiquetas del repositorio. La cuantizacion combina calibracion GSQ-RCO con 160 pasos de KL-QAD y ocupa 27,0 GiB en disco (el repositorio completo, 28,0 GB). Su relevancia actual es que demuestra una ruta de inferencia local de un modelo de 30B sobre hardware APU de AMD, alcanzando velocidades de prefill de 898-994 tok/s en la NPU XDNA2, aunque con decodificacion lenta (8,7 tok/s a 2k de contexto).

La licencia es Apache 2.0 y el checkpoint se distribuye en formato safetensors para transformers, aunque su ejecucion practica requiere la imagen Docker strix-vllm de libstrix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tag "dense") |
| Parametros totales | 30B (segun nombre del modelo; recuento de parametros no verificado por el autor) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (evaluado con depth=2048 y 8k en prefill) |
| Tipos de cuantizacion | W5A16 (5 bits pesos, 16 bits activaciones), precision mixta 5/8 bits, Hadamard-128 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (27,0 GiB en disco; repo de 28,0 GB) |

## Arquitectura y entrenamiento

El modelo base, zai-org/Muse-Glimmer-1.5-30B, es un transformer denso de 30.000 millones de parametros orientado a generacion de texto y conversacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica de este checkpoint reside en la cuantizacion: un esquema W5A16 de precision mixta (5 y 8 bits) con transformada de Hadamard de 128 dimensiones aplicada a las normas fusionadas, calibrado mediante GSQ-RCO y refinado con 160 pasos de KL-QAD (quantization-aware distillation). Los kernels LUT16 y W5 de libstrix permiten ejecutar estas operaciones en la NPU XDNA2 del Strix Halo con epilogo fusionado (fused_epi=True), saturando la NPU al 75,9% de ocupacion a 2k de contexto y al 72,8% a 8k.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking (las evaluaciones GSM8K se realizaron con thinking desactivado; la model card menciona etiquetas think).
- Capacidad declarada de image-text-to-text en las etiquetas del repositorio, aunque no se detalla su alcance.
- Ejecucion en vLLM mediante la imagen strix-vllm de libstrix, con carga strix_overlay_v1.
- Soporte de endpoints compatibles (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el modelo esta optimizado para ejecutarse en equipos con gfx1151 usando la NPU XDNA2, lo que permite desplegar un modelo de 30B sin GPU dedicada, con prefill de 898-994 tok/s.
- Asistentes conversacionales en local: su naturaleza conversacional y su licencia Apache 2.0 lo hacen adecuado para chatbots desplegados en entornos sin conexion donde no se quiera enviar datos a la nube.
- Procesamiento por lotes con prefill intensivo: la ventaja del modelo esta en el prefill (hasta 994 tok/s a 8k), por lo que escenarios de resumen o clasificacion de documentos largos donde el coste dominante es el prefill resultan mas favorables que la generacion larga.
- Evaluacion e investigacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible de GSQ-RCO + KL-QAD + Hadamard-128 para investigar cuantizacion W5A16.
- Prototipado de pipelines vLLM sobre ROCm: permite validar integraciones con vLLM y la capa strix_overlay_v1 en hardware AMD antes de pasar a GPUs dedicadas.
- Experimentacion con modelos multimodales ligeros: la etiqueta image-text-to-text sugiere uso en tareas de descripcion de imagenes o VQA, aunque no hay documentacion que lo confirme.

## Benchmarks y rendimiento

Datos publicados por el autor en AMD Strix Halo (gfx1151, strix-vllm), WikiText-2 held-out depth=2048 y GSM8K greedy emparejado (n=250, thinking off):

| Metrica | Valor |
|---|---|
| Prefill XDNA2 NPU (2k) | 898 tok/s (+47,4% frente a GPU: 609 tok/s) |
| Prefill XDNA2 NPU (8k) | 994 tok/s (+44,2% frente a GPU: 689 tok/s) |
| Decode plano @ 2k | 8,7 tok/s |
| Ocupacion NPU | 75,9% @ 2k; 72,8% @ 8k |
| smoke.py | PASS (con Muse-Glimmer-1.5-30B-assistant, NPU ON) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: el checkpoint ocupa 27,0 GiB en disco; en Strix Halo la memoria es unificada, por lo que se necesita un equipo con al menos ~28-32 GB de memoria compartida para cargar los pesos.
- Hardware objetivo: exclusivamente AMD Strix Halo (gfx1151) con NPU XDNA2 y ROCm; no es un checkpoint portable a GPUs NVIDIA ni a otras AMD sin recompilar o sin usar la coleccion GSQ-RCO Universal W4A16.
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB) en este formato, y ademas los kernels necesarios no existen para CUDA.
- Despliegue: imagen Docker strix-vllm de asf0/libstrix, con la receta glimmer-1.5-strix-w5-df2.yaml (`docker compose -f docker/recipes/glimmer-1.5-strix-w5-df2.yaml up -d`).
- Rendimiento estimado: prefill 898 tok/s a 2k y 994 tok/s a 8k; decode 8,7 tok/s a 2k. El decode es el cuello de botella para generacion larga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Strix-W5 | 30B denso | No disponible | Apache 2.0 | Solo Strix Halo / libstrix |
| zai-org/Muse-Glimmer-1.5-30B (base) | 30B denso | No disponible | Apache 2.0 | Generico (transformers) |
| GSQ-RCO Universal W4A16 (coleccion asf0) | Varios | No disponible | Apache 2.0 | vLLM en NVIDIA/AMD |

La comparativa con modelos de terceros de la misma categoria (por ejemplo, otros modelos densos de 30B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva de hardware: solo funciona en AMD Strix Halo (gfx1151) con libstrix; no es portable a CUDA ni a otras GPUs AMD sin cambios.
- Decodificacion lenta: 8,7 tok/s a 2k limita el uso interactivo y la generacion de respuestas largas.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad ni de fidelidad; al ser una cuantizacion de 5 bits, puede haber degradacion adicional respecto al modelo base.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingue.
- Recuento de parametros no verificado por el autor (aviso explicito de Hugging Face).
- El tag image-text-to-text no esta respaldado por documentacion de uso multimodal.
- Licencia Apache 2.0 permisiva para uso comercial, pero la dependencia de libstrix y de la imagen Docker anade requisitos operativos.
- Popularidad muy baja (15 descargas, 0 likes) y fecha de creacion reciente; el ecosistema de soporte es minimo.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/Muse-Glimmer-1.5-30B-Strix-W5
- Modelo base: https://huggingface.co/zai-org/Muse-Glimmer-1.5-30B
- Repositorio libstrix: https://github.com/asf0/libstrix
- Receta de despliegue: https://github.com/asf0/libstrix/blob/main/docker/recipes/glimmer-1.5-strix-w5-df2.yaml
- Coleccion GSQ-RCO Universal W4A16: https://huggingface.co/collections/asf0/gsq-rco-universal-w4a16-vllm-6b2b65be55a93c00ea0d837c
