# BH-Language-AI/lumi-vl-8b-cua-actions-v1

## Resumen

BH-Vision-2-8B-CURA (publicado originalmente como `lumi-vl-8b-cua-actions-v1`) es un adaptador LoRA de tipo vision-language orientado a computer-use, desarrollado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B. Su funcion es convertir una captura de pantalla junto con una intencion textual en una llamada a herramienta estricta en JSON (`tap`, `click`, `type`, `scroll`) que un ejecutor puede aplicar directamente sobre la interfaz. Es la continuacion del modelo de grounding de etapa 2 `lumi-vl-8b-cua`, al que anade acciones mas alla del simple senalamiento de coordenadas.

El adaptador tiene un tamano de repositorio de 0,5 GB (LoRA de rango 64, unos 465 MB) y se distribuye bajo licencia Apache-2.0. El pipeline declarado es `image-text-to-text` y los idiomas soportados son bosnio, croata, serbio e ingles. La relevancia actual reside en que los agentes de computer-use requieren salidas estructuradas y fiables; este modelo apuesta por JSON estricto con coordenadas normalizadas 0-1000 y un procedimiento de inferencia reproducible (thinking desactivado, 4 MP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3.5-VL encoder + Qwen3.5-9B LLM) con adaptador LoRA r64 |
| Parametros totales | ~9B en el modelo base; adaptador LoRA de ~465 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite bfloat16) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo combina el encoder de vision de Qwen3.5-VL con el LLM Qwen3.5-9B y un adaptador LoRA de rango 64 inicializado a partir del adaptador de etapa 2. La inferencia se realiza con thinking desactivado, imagenes de 4 MP, salida JSON estricta y coordenadas en el rango 0-1000. El entrenamiento se llevo a cabo en LUMI-G (8xMI250X) el 24.11.2026 con 4.165 capturas de pantalla recolectadas, learning rate 2e-6 y 200 pasos.

La distribucion de acciones en los datos de entrenamiento es muy desigual: 3.639 ejemplos de `tap`, 623 de `click`, 355 de `scroll` y solo 76 de `type`. Esta asimetria explica directamente las debilidades observadas en las acciones menos representadas. El modelo sigue un bucle de agente: captura, genera accion JSON, el ejecutor la aplica y se obtiene una nueva captura.

## Capacidades

- Generacion de acciones JSON estrictas para interfaces graficas: `tap`, `click`, `type` y `scroll`.
- Grounding visual sobre capturas de pantalla de 2-4 MP con coordenadas normalizadas 0-1000.
- Salida JSON valida en el 100 % de los casos evaluados.
- Accion `tap` estable (heredada de la etapa 2) y `scroll` fiable (100 % en 14 muestras).
- Soporte multilingue en bosnio, croata, serbio e ingles.
- Integracion en bucles de agente computer-use de varios pasos mediante ejecutor externo.
- No dispone de modo thinking en produccion (se recomienda desactivado).

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo recibe una captura y una intencion ("abrir ajustes") y devuelve un `tap` con coordenadas; el ejecutor lo aplica y repite el bucle hasta completar la tarea.
- Rellenado de formularios web: combinando `tap` para enfocar campos y `type` para introducir texto, aunque `type` es debil y requiere validacion adicional o datos extra.
- Navegacion de menus y listas largas: la accion `scroll` permite desplazarse por interfaces con contenido extenso de forma fiable.
- Testing automatizado de interfaces: el modelo puede generar secuencias de acciones para pruebas de regresion sobre aplicaciones de escritorio.
- Asistentes de accesibilidad: traduccion de instrucciones en lenguaje natural a acciones concretas sobre la pantalla para usuarios con movilidad reducida.
- Agentes de soporte remoto: interpretacion de capturas de pantalla de un usuario para sugerir o ejecutar pasos de resolucion de problemas.
- Pipelines de RPA con verificacion visual: sustitucion de selectores fragiles por grounding visual basado en capturas.

## Benchmarks y rendimiento

| Test | Baseline (etapa 2) | actions-v1 | Delta |
|---|---|---|---|
| ScreenSpot-Pro (593 de 4.743, 26 apps) | 67,28 % | 66,10 % | -1,18 pp |
| ScreenSpot-Pro completo (1.581 items, nativo) | no disponible | 64,71 % (1.023/1.581) | no disponible |
| ScreenSpot-Pro texto (nativo) | no disponible | 76,05 % (743/977) | no disponible |
| ScreenSpot-Pro icono (nativo) | no disponible | 46,36 % (280/604) | no disponible |
| ScreenSpot-Pro 400 items @ 4 MP | 64,5 % (258/400) | 64,25 % (257/400) | -1 item |
| Validez JSON | 100 % | 100 % | = |
| `scroll` (eval propia) | — | 100 % (14/14) | nuevo |
| `tap` con prompt de acciones | — | 16,7 % como `tap` (resto `click`) | — |
| `click` (posicion) | — | posicion aproximada, `button` no emitido | debil |
| `type` | — | 0 % | debil |

El ScreenSpot-Pro completo del modelo de etapa 2 publicado alcanza 67,05 % (4.743 items, thinking activado). La regla de evaluacion exige que el punto caiga dentro del bbox sin tolerancia.

## Requisitos de hardware

- VRAM estimada: el modelo base de 9B en bfloat16 requiere aproximadamente 18-20 GB; el adaptador LoRA anade unos 465 MB.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de 24 GB (RTX 4090) con cuantizacion del base.
- Cabe en consumer GPU de 24 GB si el base se cuantiza a 8 bits o 4 bits; en bfloat16 completo no cabe en 24 GB.
- Opciones de despliegue: transformers + PEFT (procedimiento oficial documentado), vLLM con soporte de adaptadores LoRA, TGI. No se documenta soporte GGUF/llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Vision-2-8B-CURA | ~9B + LoRA r64 | no disponible | ScreenSpot-Pro 66,10 % (593 items) | Apache-2.0 | Hugging Face |
| lumi-vl-8b-cua (etapa 2) | ~9B | no disponible | ScreenSpot-Pro 67,28 % (593 items) | no disponible | Hugging Face |
| BH-Vision-2-27B-CUA | 27B | no disponible | no disponible | no disponible | Hugging Face |

El modelo de etapa 2 mantiene un grounding ligeramente superior (-1,18 pp, dentro del ruido) pero carece de acciones extendidas. El modelo de 27B de la misma familia esta orientado a la misma tarea con mayor tamano.

## Limitaciones y advertencias

- Las acciones estan limitadas por los datos: `type` (76 muestras) y clic derecho (86) son demasiado raros frente a 3.639 `tap`; se estima necesario ~10x mas datos para esas acciones.
- `click` emite posicion pero a menudo no emite el campo `button`.
- `type` obtiene 0 % en la evaluacion propia.
- El grounding se mantiene en el nivel de la etapa 2; para produccion se recomienda usar el prompt de etapa 2 para grounding e incluir acciones segun necesidad.
- Riesgo de alucinacion en coordenadas sobre elementos poco visibles o iconos (46,36 % en iconos frente a 76,05 % en texto).
- Idiomas limitados a bs, hr, sr y en; no se declara soporte para espanol.
- Los espejos en GitCode, CSDN y similares no se actualizan; la unica version oficial es la de Hugging Face (correcciones como el tokenizer de 2026-12-05 pueden faltar en espejos).
- Licencia Apache-2.0 permite uso comercial tanto del base como del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-actions-v1
- Coleccion BH-Vision: https://huggingface.co/collections/BH-Language-AI/bh-vision
- Modelo relacionado BH-Vision-2-27B-CUA: https://huggingface.co/BH-Language-AI/bh-vision-2-27b-cua
- Modelo de etapa 2: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Predicciones ScreenSpot-Pro nativo (1.581 items): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones ScreenSpot-Pro 4 MP (400 items): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset ScreenSpot-Pro: https://huggingface.co/datasets/likaixin/ScreenSpot-Pro
