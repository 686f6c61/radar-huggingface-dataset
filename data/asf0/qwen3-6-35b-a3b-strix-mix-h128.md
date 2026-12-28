# asf0/Qwen3.6-35B-A3B-Strix-Mix-H128

## Resumen

Qwen3.6-35B-A3B-Strix-Mix-H128 es una cuantizacion especializada del modelo Qwen/Qwen3.6-35B-A3B creada por el autor asf0, disenada en exclusiva para el hardware AMD Strix Halo (arquitectura gfx1151) mediante la libreria libstrix. El modelo resultante ocupa 24,0 GiB en disco y emplea una combinacion de técnicas de compresion: rotacion Hadamard-128 con LUT16-g32 en los expertos enrutados, capas MoE con valores atipicos en W8 y una superposicion densa W8-g32+H128 al 100%.

El objetivo principal es ofrecer una alternativa cuantizada de alta fidelidad al modelo base para ejecutarse en APUs Strix Halo con aceleracion por NPU XDNA2 y GPU integrada Radeon (gfx1151), un escenario donde las cuantizaciones genericas W4A16 no aprovechan los kernels especificos de la plataforma. Incluye un ajuste de destilacion KL-QAD de 160 pasos frente al profesor en BF16 para preservar la calidad.

Es relevante ahora porque demuestra que una cuantizacion agresiva con rotacion Hadamard y tablas de busqueda LUT puede igualar o superar a FP8 en tareas de razonamiento (GSM8K: 238/250 frente a 235/250 en FP8) manteniendo una divergencia KL de solo 0,01715 respecto al BF16 a 2k de contexto, con velocidades de decodificacion de 63-66 tok/s y prefill en NPU de hasta 4.982 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen3_5_moe) con rotacion Hadamard-128 en expertos enrutados |
| Parametros totales | no disponible (nominal 35B segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (nominal A3B ~3B segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LUT16-g32 + Hadamard-128 (expertos enrutados), W8 en 3 capas MoE con valores atipicos, overlay denso W8-g32+H128 al 100%; 24,0 GiB en disco |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un modelo MoE del que no se detallan aqui hiperparametros internos (cabezas, dimensiones, ni distribucion de expertos). La cuantizacion aplica rotacion Hadamard-128 sobre los expertos enrutados y tablas de busqueda LUT16 con grupos de 32 parametros (LUT16-g32), lo que permite reducir el espacio de pesos manteniendo baja distorsion. Ademas, tres capas MoE que concentran valores atipicos se mantienen en W8, y se hornea una superposicion densa W8-g32+H128 al 100%, de modo que las capas densas no dependen de kernels LUT.

El entrenamiento de cuantizacion consistio en 160 pasos de destilacion KL-QAD (Knowledge-Aware Distillation con cuantizacion) frente a un profesor en BF16. La verificacion se realizo en AMD Strix Halo (gfx1151) con strix-vllm: a 2k de contexto sobre WikiText-2 se obtiene una BOS-KLD de 0,01715 (p95 = 0,0698), un 95,39% de coincidencia top-1 y un incremento de perplejidad de 3,660 a 3,698 (+1,04%). El modelo requiere la libreria asf0/libstrix (imagen Docker strix-vllm) para cargar strix_overlay_v1 y ejecutar los kernels Hadamard-128 fused y LUT16/W5.

## Capacidades

- Generacion de texto y conversacion multimodal de imagen a texto (pipeline image-text-to-text segun la metadata).
- Razonamiento y matematicas: validado en GSM8K con 238/250 (95,2%) en modo thinking off.
- Cuantizacion optimizada para inferencia en AMD Strix Halo con NPU XDNA2 y GPU Radeon gfx1151.
- Compatibilidad con endpoints y despliegue mediante vLLM (variante libstrix).
- Razonamiento de multiples pasos con etiquetas think del modelo base (modo thinking desactivable en las evaluaciones).
- Soporte de tool calling y capacidades agenticas: no se detallan en la informacion disponible; hereda lo que aporte el modelo base Qwen3.6-35B-A3B.
- Idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico en local: el modelo supera a FP8 en GSM8K (238/250) y puede usarse para resolver problemas aritmeticos y algebraicos en estaciones Strix Halo sin GPU dedicada.
- Asistente multimodadl de imagen a texto: al declarar el pipeline image-text-to-text, encaja en aplicaciones de descripcion de imagenes, extraccion de informacion de capturas y QA visual en local.
- Inferencia de baja latencia en APUs: con 63-66 tok/s en decodificacion a 2k y prefill en NPU de hasta 4.982 tok/s a 8k, es adecuado para chatbots interactivos y procesamiento de prompts largos en portatiles y mini-PCs con Strix Halo.
- Servidor local de desarrollo con vLLM: la receta Docker de libstrix facilita levantar un endpoint compatible para pruebas de agentes y pipelines internos.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de LUT16+Hadamard-128 frente a FP8 y BF16 mediante las métricas publicadas (BOS-KLD, top-1, PPL, McNemar).
- Prototipado de soluciones edge con licencia Apache-2.0: su licencia permisiva facilita la integracion en productos comerciales que corran en hardware AMD Strix Halo.
- Investigacion en tecnicas KL-QAD: sirve como caso practico de destilacion de cuantizacion frente a BF16 con datos verificables.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| BOS-KLD @ 2k (STRIX_NPU=1, vs BF16) | 0,01715 (p95 = 0,0698) |
| Top-1 coincidencia vs BF16 | 95,39% |
| Perplejidad (WikiText-2, depth=2048) | 3,660 -> 3,698 (+1,04%) |
| GSM8K emparejado (n=250, thinking off) | 238/250 (95,2%) frente a FP8 235/250 (McNemar p = 0,4531) |
| Prefill NPU XDNA2 (banks3, 2k) | 4.017 tok/s |
| Prefill NPU XDNA2 (banks3, 8k) | 4.982 tok/s (+22,8% frente a GPU) |
| Decode a 2k | 63,3-66,4 tok/s |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio: 24,0 GiB en disco para los pesos cuantizados.
- Hardware objetivo: AMD Strix Halo (gfx1151) con NPU XDNA2 y GPU Radeon integrada; no es una cuantizacion portable a NVIDIA ni a GPUs AMD discreta con vLLM estandar.
- Consumo en GPU consumer: disenado para APUs Strix Halo con memoria unificada; no se indica compatibilidad con RTX 4090, A100 ni H100.
- Despliegue: imagen Docker strix-vllm de asf0/libstrix mediante la receta qwen3.6-35b-strix-mix-df2.yaml; para vLLM estandar en NVIDIA/AMD se recomienda la coleccion GSQ-RCO Universal W4A16 del mismo autor.
- Rendimiento medido: 63,3-66,4 tok/s en decode a 2k y 4.017-4.982 tok/s en prefill con NPU XDNA2 (banks3).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / formato | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Strix-Mix-H128 | 35B totales (nominal), A3B (nominal) | LUT16-g32 + H128, W8, 24,0 GiB | no disponible | GSM8K 238/250; KLD 0,01715 @ 2k | Apache-2.0 | Hugging Face, requiere libstrix |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35B totales (nominal), A3B (nominal) | BF16 | no disponible | Profesor BF16 de referencia | Apache-2.0 | Hugging Face |
| Version FP8 del modelo base | no disponible | FP8 | no disponible | GSM8K 235/250 (referencia de la comparativa) | no disponible | no disponible |
| GSQ-RCO Universal W4A16 (vLLM) | no disponible | W4A16 para vLLM estandar | no disponible | no disponible | no disponible | Coleccion HF de asf0 |

## Limitaciones y advertencias

- Dependencia fuerte de plataforma: requiere asf0/libstrix y strix-vllm; no funciona con vLLM estandar, llama.cpp, Ollama ni TGI en NVIDIA/AMD discreta.
- Compatibilidad limitada a gfx1151 (Strix Halo); no hay datos de rendimiento en otro hardware.
- El recuento de parametros no esta verificado; el nombre 35B-A3B es nominal y no debe usarse para inferir tamanos exactos de pesos ni VRAM adicional.
- Idiomas soportados y longitud de contexto no disponibles en la documentacion.
- Riesgo de alucinacion y sesgos heredados del modelo base; no se documentan evaluaciones de sesgo en la informacion.
- Las evaluaciones publicadas son limitadas (WikiText-2 a 2k y GSM8K con n=250) y no cubren codigo, tool calling, vision ni tareas agenticas.
- La licencia Apache-2.0 aplica al modelo base; el autor no indica restricciones adicionales, pero conviene verificar los terminos de libstrix para uso comercial.
- El estado del repositorio (0 descargas, 0 likes, creado el 2026-12-28) sugiere que es un artefacto reciente sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/Qwen3.6-35B-A3B-Strix-Mix-H128
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio libstrix: https://github.com/asf0/libstrix
- Receta de despliegue: https://github.com/asf0/libstrix/blob/main/docker/recipes/qwen3.6-35b-strix-mix-df2.yaml
- Coleccion GSQ-RCO Universal W4A16 (vLLM): https://huggingface.co/collections/asf0/gsq-rco-universal-w4a16-vllm-6b2b65be55a93c00ea0d837c
