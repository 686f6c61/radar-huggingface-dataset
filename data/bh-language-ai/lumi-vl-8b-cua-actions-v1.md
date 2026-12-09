# BH-Language-AI/lumi-vl-8b-cua-actions-v1

## Resumen

BH-Vision-2-8B-CURA (publicado originalmente en Hugging Face como `lumi-vl-8b-cua-actions-v1`) es un adaptador LoRA de tipo vision-language orientado a computer-use, desarrollado por BH-Language-AI. El modelo toma una captura de pantalla junto con una instruccion textual en lenguaje natural y devuelve una llamada a herramienta en JSON estricto que un ejecutor puede correr directamente: `tap`, `click`, `type` o `scroll`. Es la continuacion del modelo de grounding de Stage-2 `lumi-vl-8b-cua`, al que anade acciones mas alla del simple senalado de coordenadas.

La arquitectura parte de `Qwen/Qwen3.5-9B` (pipeline `image-text-to-text`) con un adaptador LoRA de rango 64 entrenado sobre 4.165 capturas de pantalla recolectadas. El adaptador pesa aproximadamente 465 MB y el repositorio completo ocupa 0,5 GB. La inferencia se realiza con thinking desactivado, resolucion de 4 MP, salida JSON estricta y coordenadas normalizadas en el rango 0-1000.

El modelo es relevante porque cubre el hueco entre el grounding puro (localizar un elemento en pantalla) y la ejecucion de acciones sobre interfaces graficas, un componente clave en pipelines de agentes que operan escritorios y aplicaciones reales. Su licencia Apache-2.0 tanto en la base como en el adaptador facilita el uso comercial, y su soporte de idiomas incluye bosnio, croata, serbio e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen3.5-VL como encoder visual + LLM Qwen3.5-9B) con adaptador LoRA r64 |
| Parametros totales | No disponible (adaptador LoRA de ~465 MB sobre base Qwen3.5-9B; el nombre comercial indica 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Bosnio (bs), croata (hr), serbio (sr), ingles (en) |
| Licencia | Apache-2.0 (base y adaptador) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo combina un encoder visual Qwen3.5-VL que procesa capturas de pantalla de 2 a 4 MP con el LLM Qwen3.5-9B, sobre el que se aplica un adaptador LoRA de rango 64. El entrenamiento se realizo en el superordenador LUMI-G con 8 aceleradores MI250X el 24 de noviembre de 2026, con una tasa de aprendizaje de 2e-6, 200 pasos y inicializacion desde el adaptador de Stage-2. El conjunto de entrenamiento consta de 4.165 capturas de pantalla recolectadas.

La distribucion de acciones en los datos de entrenamiento esta fuertemente desbalanceada: 3.639 muestras de `tap`, 623 de `click`, 355 de `scroll` y solo 76 de `type`. Esta composicion explica el comportamiento observado en evaluacion, donde las acciones minoritarias rinden peor. La inferencia se ejecuta con thinking desactivado, resolucion de 4 MP, salida JSON estricta y coordenadas en escala 0-1000. El bucle de agente es iterativo: captura de pantalla, generacion de accion JSON, ejecucion y nueva captura.

## Capacidades

- Grounding visual en interfaces graficas: localizacion de elementos en capturas de pantalla con coordenadas normalizadas 0-1000.
- Generacion de llamadas a herramienta en JSON estricto, con validez del 100 % segun la model card.
- Accion `tap`: estable, heredada del modelo de Stage-2.
- Accion `click` con boton: la posicion se estima correctamente, pero el campo `button` a menudo no se emite.
- Accion `scroll`: aprendida y fiable, con 100 % de acierto sobre 14 muestras de evaluacion propia.
- Accion `type`: debil, con 0 % de acierto en evaluacion (solo 76 muestras de entrenamiento).
- Soporte multilingue en bosnio, croata, serbio e ingles.
- Capacidad de operar en bucle de agente multi-paso (captura, accion, nueva captura).
- No se documentan capacidades de audio ni de razonamiento extendido con thinking activado.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo recibe una captura de pantalla y una intencion ("abre el menu de ajustes") y devuelve una accion `tap` o `click` con coordenadas que el ejecutor aplica directamente, permitiendo encadenar pasos en un bucle de agente.
- Testing de interfaz grafica automatizado: integrado en un pipeline de CI que captura pantallas de la aplicacion bajo prueba, el modelo localiza controles y genera acciones para recorrer flujos de usuario sin guiones predefinidos.
- Asistencia a usuarios en aplicaciones locales: un agente que observa la pantalla y sugiere o ejecuta clics y desplazamientos para completar formularios o navegar menus, con soporte de instrucciones en croata, serbio o bosnio.
- Extraccion de datos de pantallas: combinado con el grounding de Stage-2, el modelo permite senalar regiones concretas de tablas o documentos renderizados en pantalla para su posterior OCR o captura.
- Automatizacion de navegacion web con scroll: la accion `scroll` con direccion, fiable al 100 % en las pruebas del autor, permite a un agente recorrer paginas largas antes de localizar el siguiente elemento.
- Prototipado de agentes de computer-use en investigacion: al ser un adaptador LoRA ligero sobre una base abierta con licencia Apache-2.0, resulta adecuado para experimentar con politicas de accion sobre GUI sin reentrenar el modelo completo.
- Despliegue en entornos con recursos limitados: el adaptador de ~465 MB se carga sobre la base Qwen3.5-9B, lo que permite servir el modelo en infraestructura moderada frente a alternativas de mayor tamano.

## Benchmarks y rendimiento

| Test | Baseline (Stage-2) | actions-v1 | Delta |
|---|---|---|---|
| ScreenSpot-Pro (593 de 4.743, 26 apps) | 67,28 % | 66,10 % | -1,18 pp (< 1 SE) |
| Validez JSON | 100 % | 100 % | = |
| `scroll` (evaluacion propia) | — | 100 % (14/14) | nuevo |
| `tap` con prompt de accion | — | 16,7 % como `tap` (el resto `click`, semanticamente equivalente) | — |
| `click` (posicion) | — | posicion estimada, `button` no emitido | debil |
| `type` | — | 0 % | debil |

Datos adicionales de la model card: el ScreenSpot-Pro completo del modelo Stage-2 publicado alcanza 67,05 % (4.743 items, thinking activado). Una remedicion independiente del 7 de diciembre de 2026 sobre el test completo de ScreenSpot-Pro (1.581 items, resolucion nativa) reporta 64,71 % (1.023/1.581), con 76,05 % en texto (743/977) y 46,36 % en iconos (280/604). Sobre los mismos 400 items a 4 MP se obtiene 64,25 % (257/400) frente al 64,5 % (258/400) de la model card, una diferencia de un solo item. La regla de evaluacion exige que el punto caiga dentro del bounding box sin tolerancia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar la base Qwen3.5-9B en bfloat16 se requiere aproximadamente 18-20 GB de VRAM, mas el adaptador LoRA de ~465 MB.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de gama alta con 24 GB o mas (RTX 4090, RTX 3090) para la base en bfloat16.
- Cabe en GPU consumer: si, en RTX 4090 o RTX 3090 con 24 GB, siempre que se use bfloat16 o cuantizacion; en GPUs de 16 GB seria necesaria cuantizacion adicional (no documentada por el autor).
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`), tal como muestra la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entrenamiento: realizado en LUMI-G con 8 MI250X, lo que da una referencia del hardware usado para el ajuste, no para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Vision-2-8B-CURA | Base 9B + LoRA r64 | No disponible | 66,10 % (593 items) | Apache-2.0 | Hugging Face |
| lumi-vl-8b-cua (Stage-2) | Base 9B + LoRA | No disponible | 67,28 % (593 items) / 67,05 % (4.743, thinking ON) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | No disponible | No disponible | Hugging Face |

La comparativa con modelos de computer-use de otros autores no esta disponible en la informacion proporcionada. El competidor mas directo documentado es el propio modelo Stage-2 del mismo autor, que mantiene un rendimiento de grounding ligeramente superior a costa de no ofrecer acciones extendidas.

## Limitaciones y advertencias

- Las acciones estan condicionadas por los datos: `type` (76 muestras) y clic derecho (86) son demasiado raras frente a las 3.639 de `tap`, por lo que el modelo tiende a elegir `click` o `tap`. El autor estima que se necesitan aproximadamente 10 veces mas datos para estas acciones.
- La accion `type` obtiene 0 % en la evaluacion del autor; no debe usarse en produccion sin validacion adicional.
- En `click`, el campo `button` a menudo no se emite, aunque la posicion se estima correctamente.
- El grounding se mantiene al nivel de Stage-2 con una perdida de 1,2 pp, dentro del ruido estadistico; para produccion el autor recomienda usar el prompt de Stage-2 para grounding e incluir acciones solo cuando sea necesario.
- Riesgo de alucinacion en coordenadas: la evaluacion exige que el punto caiga dentro del bounding box sin tolerancia, y el rendimiento en iconos (46,36 %) es notablemente inferior al de texto (76,05 %).
- Cobertura linguistica limitada a bosnio, croata, serbio e ingles; no se documenta soporte de castellano.
- Los espejos en GitCode, CSDN y sitios similares no se actualizan; solo la version de Hugging Face es oficial y puede incluir correcciones (por ejemplo, el tokenizer del 5 de diciembre de 2026).
- No se documentan sesgos especificos ni evaluaciones de seguridad.
- La licencia Apache-2.0 permite uso comercial tanto de la base como del adaptador, pero deben respetarse las condiciones de la licencia del modelo base Qwen3.5-9B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-actions-v1
- Modelo Stage-2 de grounding: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Coleccion BH-Vision: https://huggingface.co/collections/BH-Language-AI/bh-vision
- Predicciones ScreenSpot-Pro nativo (1.581 items): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones ScreenSpot-Pro 4 MP (400 items): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Benchmark GUI-grounding (DOI): https://doi.org/10.5281/zenodo.24732632
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de evaluacion ScreenSpot-Pro: https://huggingface.co/datasets/likaixin/ScreenSpot-Pro
