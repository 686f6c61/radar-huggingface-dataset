# BH-Language-AI/bh-vision-2-8b-cura

## Resumen

BH-Vision-2-8B-CURA es un adaptador LoRA de tipo computer-use (CUA) desarrollado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B. Su funcion es convertir una captura de pantalla y una intencion textual en una llamada a herramienta en JSON estricto (`tap`, `click`, `type`, `scroll`) que un ejecutor puede aplicar directamente sobre la interfaz grafica. Es la continuacion del modelo de grounding de segunda etapa `lumi-vl-8b-cua`, ampliando el repertorio de acciones mas alla del simple `tap`.

El adaptador ocupa aproximadamente 465 MB (el repositorio completo, 0,5 GB) y se distribuye como pesos PEFT en safetensors, con licencia Apache-2.0. El modelo esta orientado a idiomas bosnio, croata, serbio e ingles, y se evalua sobre el benchmark ScreenSpot-Pro de grounding en GUI. Su relevancia actual radica en que permite construir agentes de escritorio que operan interfaces reales sin necesidad de reentrenar un VLM completo: basta cargar el adaptador sobre Qwen3.5-9B con PEFT.

La ficha refleja unicamente los datos publicados en la model card y en los metadatos del repositorio; los campos no documentados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM Qwen3.5-9B (encoder de vision Qwen3.5-VL + LLM Qwen3.5-9B) con adaptador LoRA r64 |
| Parametros totales | No disponible (el adaptador LoRA ocupa ~465 MB; el modelo base Qwen3.5-9B no detalla su recuento en la informacion disponible) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card solo documenta inferencia en bfloat16) |
| Idiomas soportados | bs (bosnio), hr (croata), sr (serbio), en (ingles) |
| Licencia | Apache-2.0 (base y adaptador) |
| Formato de pesos | PEFT / safetensors (adaptador LoRA sobre Qwen/Qwen3.5-9B) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 sobre el VLM `Qwen/Qwen3.5-9B` (pipeline `image-text-to-text`). El flujo de inferencia es: captura de pantalla de 2-4 MP entra por el encoder de vision Qwen3.5-VL, se concatena con la instruccion textual y el LLM Qwen3.5-9B con el LoRA genera un JSON de accion `{tool, args}` que un ejecutor aplica (`tap`, `click`, `type`, `scroll`) antes de capturar una nueva pantalla y repetir el bucle.

El entrenamiento se realizo en el cluster LUMI-G (8x MI250X) el 24 de noviembre de 2026, con 4.165 capturas de pantalla recolectadas y 200 pasos de entrenamiento a una tasa de aprendizaje de 2e-6, inicializando el adaptador desde el adaptador de la etapa 2. La distribucion de acciones de entrenamiento es muy desigual: `tap` 3.639, `click` 623, `scroll` 355 y `type` 76. En inferencia se recomienda thinking desactivado, resolucion de 4 MP, salida JSON estricta y coordenadas normalizadas en el rango 0-1000. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Grounding en GUI: localizacion de elementos de interfaz (texto e iconos) sobre capturas de pantalla de 2-4 MP, con coordenadas normalizadas 0-1000.
- Generacion de acciones en JSON estricto: `tap` (x, y), `click` (x, y, button), `type` (text) y `scroll` (direction).
- Bucle de agente computer-use: screenshot + intencion textual -> JSON de accion -> ejecucion -> nuevo screenshot.
- Validez de JSON del 100 % en las pruebas publicadas.
- Accion `scroll` aprendida y fiable (100 % sobre 14 muestras).
- Multilingue en bosnio, croata, serbio e ingles.
- No se documentan capacidades de tool calling generico, razonamiento multi-paso fuera del bucle de acciones, vision general ni audio.

## Casos de uso

- Automatizacion de escritorio RPA: el modelo recibe una captura y una intencion ("pulsa el boton de guardar") y devuelve `{"tool":"tap","args":{"x":..,"y":..}}`, que un ejecutor aplica directamente; su utilidad reside en que la salida es JSON estricto y valido al 100 %.
- Agente de soporte que navega aplicaciones internas: con un bucle screenshot-accion-screenshot, el modelo localiza botones y campos en interfaces conocidas para completar flujos de formularios, siempre que la accion dominante sea `tap` o `click`.
- Pruebas de regresion de UI automatizadas: el adaptador puede generar acciones de clic sobre elementos identificados en capturas de 4 MP, integrandose en pipelines de QA que validan que los controles siguen presentes y en la misma region.
- Navegacion y desplazamiento en listas largas: la accion `scroll` (100 % en 14 muestras) permite avanzar por documentos o paneles largos antes de un `tap` posterior.
- Asistencia a usuarios en idiomas eslavos del sur: al soportar bs, hr, sr y en, el modelo puede interpretar instrucciones en croata, serbio o bosnio sobre interfaces en ingles.
- Prototipado rapido de agentes CUA: al ser un adaptador LoRA de 465 MB sobre Qwen3.5-9B, se puede cargar con PEFT sobre el modelo base sin reentrenar, lo que reduce el coste de iteracion.
- Extraccion de coordenadas para anotacion: el grounding del modelo puede usarse para preanotar bounding boxes de elementos de interfaz en datasets propios antes de una revision humana.

## Benchmarks y rendimiento

Datos publicados en la model card (procedimiento de produccion: thinking off, 4 MP, punto dentro del bbox sin tolerancia):

| Prueba | Baseline (Stage-2) | Actions-v1 | Delta |
|---|---|---|---|
| ScreenSpot-Pro (593 de 4.743, 26 apps) | 67,28 % | 66,10 % | -1,18 pp (< 1 SE) |
| Validez de JSON | 100 % | 100 % | = |
| `scroll` (evaluacion propia) | — | 100 % (14/14) | nueva |
| `tap` con prompt de acciones | — | 16,7 % como `tap` (el resto `click`, equivalente semantico) | — |
| `click` (posicion) | — | posicion correcta, `button` no se emite | debil |
| `type` | — | 0 % | debil |

Medicion independiente del 7 de diciembre de 2026 sobre ScreenSpot-Pro completo (1.581 items, `likaixin/ScreenSpot-Pro`, rev `210e78d38442`, resolucion nativa): 64,71 % (1.023/1.581), con texto 76,05 % (743/977) e icono 46,36 % (280/604). Sobre los mismos 400 items a 4 MP: 64,25 % (257/400), frente al 64,5 % (258/400) que declara la tarjeta (diferencia de 1 item). El ScreenSpot-Pro completo del modelo Stage-2 publicado es 67,05 % (4.743 items, thinking ON).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador LoRA ocupa ~465 MB y el modelo base Qwen3.5-9B en bfloat16 requiere memoria adicional no cuantificada en la informacion disponible.
- GPU recomendadas: no se indican; el entrenamiento se realizo en 8x AMD MI250X (LUMI-G).
- Cabe en GPU consumer: no disponible (depende del modelo base Qwen3.5-9B y de la cuantizacion, que no se documenta).
- Opciones de despliegue: transformers (`AutoModelForImageTextToText` + `PeftModel`) y PEFT; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GUI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Vision-2-8B-CURA | LoRA r64 sobre Qwen3.5-9B (~465 MB) | No disponible | ScreenSpot-Pro 66,10 % (593 items, 4 MP) / 64,71 % (1.581 items, nativo) | Apache-2.0 | Hugging Face (PEFT) |
| lumi-vl-8b-cua (Stage-2) | No disponible | No disponible | ScreenSpot-Pro 67,28 % (593 items) / 67,05 % (4.743 items, thinking ON) | No disponible | Hugging Face |
| BH-Vision-2-27B-CUA | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Las acciones estan limitadas por los datos: `type` (76 muestras) y el clic derecho (86 muestras) son demasiado raros frente a 3.639 `tap`, por lo que el modelo tiende a elegir `click`/`tap`; se estima que hacen falta unas 10 veces mas datos para `type` y clic derecho.
- `type` obtiene un 0 % en la evaluacion publicada y `click` no emite el campo `button`, por lo que estas acciones no son fiables en produccion.
- El grounding se mantiene en el nivel del Stage-2 (-1,2 pp, dentro del ruido); la recomendacion del autor es usar el prompt de Stage-2 para grounding e incluir acciones solo cuando se necesiten.
- Riesgo de alucinacion de coordenadas: el modelo puede devolver un JSON valido con una posicion incorrecta; la validez del JSON no garantiza el acierto del clic.
- Cobertura linguistica limitada a bs, hr, sr y en; no se documenta soporte de espanol.
- Los espejos en GitCode/AtomGit y CSDN no se actualizan; la unica version oficial es la de Hugging Face (incluye una correccion de tokenizer del 5 de diciembre de 2026).
- La licencia Apache-2.0 permite uso comercial, pero las limitaciones de `type` y `click` con boton hacen que esas acciones no deban usarse en produccion sin validacion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BH-Language-AI/bh-vision-2-8b-cura
- Modelo relacionado BH-Vision-2-27B-CUA: https://huggingface.co/BH-Language-AI/bh-vision-2-27b-cua
- Modelo Stage-2 lumi-vl-8b-cua: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Coleccion BH-Vision: https://huggingface.co/collections/BH-Language-AI/bh-vision
- Predicciones ScreenSpot-Pro (8b, nativo, 1.581 items): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones ScreenSpot-Pro (8b, 4 MP, 400 items): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de evaluacion: https://huggingface.co/datasets/likaixin/ScreenSpot-Pro
