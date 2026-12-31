# BH-Language-AI/bh-vision-2-8b-cura

## Resumen

BH-Vision-2-8B-CURA es un adaptador LoRA de codigo abierto para el modelo Qwen/Qwen3.5-9B, orientado a tareas de computer-use: grounding visual en interfaces graficas y emision de acciones ejecutables (tap, click, type, scroll) en JSON estricto. Lo desarrolla BH-Language-AI y forma parte de su coleccion BH-Vision (Gen 2), tras modelos anteriores dedicados a OCR, documentos y tablas.

El adaptador aporta a Qwen3.5-9B la capacidad de recibir una captura de pantalla de 2-4 MP junto con una intencion en texto, y devolver una llamada de herramienta que un ejecutor puede correr directamente sin postprocesado. Se entrenó sobre 4.165 pantallas capturadas en un cluster LUMI-G (8 GPU MI250X), y los benchmarks publicados alcanzan un 64,71 % en ScreenSpot-Pro (1.581 items) con resolucion nativa.

Es relevante ahora por su especializacion en agentes GUI y porque la arquitectura Qwen3.5-9B + LoRA r64 (unos 465 MB de adaptador) reduce el coste de despliegue frente a modelos densos equivalentes. La licencia Apache 2.0 y el soporte oficial de cuatro idiomas (bosnio, croata, serbio e ingles) la hacen util para experimentacion e integracion en productos regionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: encoder Qwen3.5-VL + LLM Qwen3.5-9B + adaptador LoRA r64 |
| Parametros totales | ~9B (base Qwen3.5-9B) + adaptador LoRA (~465 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo adaptador en safetensors; GGUF no disponible) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base model Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

La arquitectura encaja un encoder de vision Qwen3.5-VL sobre Qwen3.5-9B. La captura de pantalla (2-4 MP) entra al encoder, la instruccion en texto entra al LLM; el LLM emite una cadena JSON con la accion y un ejecutor (tap / click / type / scroll) la aplica. El loop se realimenta con una nueva captura. El adaptador es un LoRA r64, learning rate 2e-6, 200 pasos, inicializado desde el adaptador Stage-2 anterior (lumi-vl-8b-cua). El entrenamiento corrio el 24 de noviembre de 2026 en LUMI-G con 8xMI250X y 4.165 pantallas cosechadas. La distribucion de acciones en los datos es tap 3.639, click 623, scroll 355 y type 76.

El grounding se hereda del modelo Stage-2 sin degradacion significativa (caida de 1,18 pp en ScreenSpot-Pro, dentro del error estandar). Las coordenadas salen normalizadas en rango 0-1000 y en JSON estricto; el modo thinking se desactiva en inferencia. La innovacion practica principal es la emision directa de la llamada de herramienta, que evita etapas intermedias de parsing.

## Capacidades

- Grounding sobre capturas de pantalla de interfaces graficas: devuelve coordenadas 0-1000 dentro de la bounding box objetivo.
- Emision de acciones en JSON estricto: tap, click (con boton izquierdo), scroll (direccion) y type (texto).
- Razonamiento guiado por intencion en lenguaje natural (prompt del usuario).
- Loop de agente multi-paso realimentado por capturas sucesivas.
- Soporte multilingue en bosnio, croata, serbio e ingles (contenido de prompt y de interfaz).
- Compatible con pipelines de tool calling: la salida es una llamada a herramienta ejecutable sin postprocesado.
- No soporta audio; solo imagen + texto (pipeline image-text-to-text).

## Casos de uso

- Automatizacion de escritorio: un agente captura la pantalla, el modelo emite tap/click sobre el control objetivo y un ejecutor lo aplica; el loop permite resecuenciar acciones hasta completar la tarea.
- Pruebas de UI sobre navegador y aplicaciones de escritorio: el grounding sobre capturas permite validar flujos de usuario sin selectores DOM.
- Asistentes de accesibilidad: interpretacion de capturas y ejecucion de acciones guiadas por voz o texto (con los tres idiomas regionales bs/hr/sr).
- RPA ligero: sustitucion de scripts basados en coordenadas fijas por un agente que localiza controles en funcion de la intencion.
- Agentes de formularia digital: el modelo puede devolver type/campo y tap/siguiente; util cuando el estado del formulario no se expone por API.
- Prototipado de interfaces de automatizacion domesticas (escritorio, escritorio remoto, entornos virtualizados) con coste reducido gracias al LoRA.
- Evaluacion de pipelines de agentes GUI en investigacion: al ser un adaptador PEFT ligero, permite comparar variaciones de prompt y de ejecutor con bajo coste.

## Benchmarks y rendimiento

| Prueba | Baseline (Stage-2) | BH-Vision-2-8B-CURA | Comentario |
|---|---|---|---|
| ScreenSpot-Pro (593 de 4.743, 26 apps, 4 MP, thinking off) | 67,28 % | 66,10 % | caida de 1,18 pp (< 1 EE) |
| ScreenSpot-Pro completo (1.581 items, resolucion nativa) | — | 64,71 % (1.023/1.581) | text 76,05 % (743/977), icon 46,36 % (280/604) |
| ScreenSpot-Pro 400 items @ 4 MP | — | 64,25 % (257/400) | dentro del ruido frente al 64,5 % de la tarjeta original |
| Validez JSON | 100 % | 100 % | sin cambios |
| scroll | — | 100 % (14/14) | aprendido |
| click | — | posicion OK, boton no siempre emitido | debil |
| type | — | 0 % | debil (solo 76 muestras) |
| ScreenSpot-Pro completo (modelo Stage-2 publicado) | 67,05 % (4.743 items, thinking ON) | — | referencia historica |

Los resultados se generaron con el mismo procedimiento de produccion (thinking off, 4 MP). La regla de evaluacion exige que el punto caiga dentro de la bounding box, sin tolerancia.

## Requisitos de hardware

- VRAM estimada para inferencia: ~18 GB en bf16 para el modelo base Qwen3.5-9B + encoder VL, mas ~1-2 GB de overhead de activaciones en funcion de la resolucion de la imagen (4 MP).
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX 4090 (24 GB justo para bf16).
- GPU de consumo: cabe en RTX 4090 24 GB; en GPUs con menos VRAM conviene cuantizar el base a 8 bits (~10 GB) o 4 bits (~6 GB), pero el adaptador fue entrenado en bf16 y la cuantizacion del base puede degradar el grounding.
- Opciones de despliegue: transformers + PEFT (inferencia base), vLLM (con adaptador PEFT o fusionado), TGI; llama.cpp/Ollama no soportado directamente mientras no haya GGUF publicado.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; el procedimiento habitual usa max_new_tokens=64 y do_sample=False, lo que sugiere latencias cortas por accion individual.
- Nota: el repo solo contiene el adaptador (~465 MB), no el modelo fusionado ni GGUF; para produccion hay que fusionar o cargar el base y el adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Vision-2-8B-CURA | ~9B + LoRA (~465 MB) | no disponible | 64,71 % (1.581 items, nativo) | Apache 2.0 | HF (adaptador PEFT) |
| BH-Language-AI/bh-vision-2-27b-cua | no disponible | no disponible | no disponible | no disponible en la informacion | HF, referencia en la model card |
| lumi-vl-8b-cua (Stage-2) | ~8B | no disponible | 67,05 % (4.743 items, thinking ON) | no disponible | HF |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | no disponible | no disponible | HF |

## Limitaciones y advertencias

- Las acciones estan fuertemente limitadas por los datos: type (76 muestras) y click derecho (86) son escasisimos frente a 3.639 taps, por lo que el modelo colapsa hacia tap/click. El autor estima que hace falta ~10x mas datos para type y click derecho.
- scroll funciona (100 % en 14 muestras) pero la muestra es pequena.
- click suele no emitir el campo button (el campo no aparece en muchas salidas pese a estar en el esquema).
- El grounding se mantiene al nivel Stage-2 (caida 1,18 pp); para produccion se recomienda usar el Stage-2 para grounding y el CURA para acciones.
- El repo solo contiene el adaptador LoRA; no hay peso fusionado ni GGUF, lo que anade una etapa de fusion o carga dual en el despliegue.
- La tokenizer puede haber cambiado (aviso de 2026-12-05); los mirrors automaticos (GitCode/AtomGit, CSDN) no se actualizan y pueden quedar desincronizados.
- Riesgo de alucinacion y de grounding incorrecto en pantallas con elementos muy pequenos o de baja resolucion; el icono en ScreenSpot-Pro solo alcanza 46,36 %.
- Sesgos linguisticos y de dominio: entrenado con 4.165 pantallas, sin documentacion de composicion (sistemas operativos, resoluciones, idiomas de la interfaz) mas alla de los idiomas indicados. No se han publicado evaluaciones de sesgo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia del modelo base Qwen/Qwen3.5-9B, no detallada en la informacion.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bh-vision-2-8b-cura
- Coleccion BH-Vision: https://huggingface.co/collections/BH-Language-AI/bh-vision
- Modelo Stage-2 (lumi-vl-8b-cua): https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Modelo hermano 27B: https://huggingface.co/BH-Language-AI/bh-vision-2-27b-cua
- Predicciones per-item (ScreenSpot-Pro nativo, 1.581 items): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones per-item (400 items @ 4 MP): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Evaluacion ScreenSpot-Pro: https://huggingface.co/datasets/likaixin/ScreenSpot-Pro
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
