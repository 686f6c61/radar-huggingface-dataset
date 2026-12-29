# deep1024/dimbench-drawing-to-cad-qwen3-vl-4b-lora

## Resumen

DimReader-CAD-4B (hasta diciembre de 2026 conocido como `dimbench-drawing-to-cad-qwen3-vl-4b-lora`) es un adaptador LoRA de investigación desarrollado por `deep1024` que convierte dibujos técnicos de mecanizado en programas CadQuery listos para ejecutar. Se construye sobre el modelo base `deep1024/DimReader-4B`, un modelo de visión-lenguaje derivado de la familia Qwen3-VL de 4.000 millones de parámetros de activación (probable 4B totales), que ya sabía leer dibujos pero apenas generaba código CAD.

Resuelve una tarea concreta: extraer dimensiones, cotas y geometría de vistas ortográficas (alzado, planta, perfil) e interpretarlas como una secuencia de operaciones CadQuery (extrusiones, cortes, taladros) que reconstruye la pieza en 3D. Es relevante porque en 2026 la automatización drawing-to-CAD sigue siendo un cuello de botella en la industria: el adaptador demuestra que con un LoRA y algo más de 0,1 GB se puede pasar de usos experimentales a un 65% de acierto exacto en ocho familias de piezas sintéticas (235 de 360), lo que lo sitúa como base de estudio para pipelines de fabricación y no como herramienta lista para producción.

La versión actual, v3 (24 de diciembre de 2026), se entrenó con fichas corregidas y ha mejorado de forma sustancial sobre v2 y v1: 235 dibujos exactos frente a 69 de v2 en los 360 del conjunto de test, con «exactamente correcto» definido como error de material inferior al 0,01% del volumen de la pieza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen3-VL de 4B) con adaptador LoRA PEFT |
| Parametros totales | ~4.000 millones (base `deep1024/DimReader-4B`) |
| Parametros activos | no disponible (no es MoE según la info disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible explícitamente; la model card recomienda fp16 (`dtype=torch.float16`) para evaluación |
| Idiomas soportados | inglés (`en`) únicamente según metadatos |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (LoRA PEFT, repo ~0,1 GB) |
| Pipeline | image-text-to-text |
| Librería | PEFT (`peft`) |
| Modelo base | `deep1024/DimReader-4B` |
| Versiones disponibles | v1, v2 y v3 (v3 es la activa) |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de PEFT acoplado al backbone `deep1024/DimReader-4B`, un vision-language model derivado de Qwen3-VL de 4B parámetros. El backbone procesa dos imágenes (el dibujo original en 1400 px de ancho y una segunda vista rotada 90 grados en sentido horario para leer textos vertidos) más un prompt en texto, y el LoRA ajusta la cabeza generadora para producir código Python con CadQuery.

El entrenamiento de la v3 se realizó sobre dibujos sintéticos de ocho familias de piezas (bloque fresado, eje torneado, placa ranurada, brida, buje, escuadra en L, bloque escalonado y cubo pequeño), con 40-80 ejemplos por familia y 360 de test. El diseño experimental está pre-registrado en el repositorio `Deepesh1024/DimBench-RL/drawing_to_cad/version3/PREREG.md`, con preguntas, dibujos y umbrales de aprobado fijados antes del entrenamiento. No se proporciona en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

Como innovaciones técnicas, destacan la corrección del sesgo de proyección por ángulo: v1 y v2 aprendieron una vista superior invertida de los bloques, y v3 se reentrenó con fichas corregidas, consiguiendo 23 de 43 bloques en primer ángulo (first-angle) correctos y 20 de 37 en tercer ángulo (third-angle). También se documenta una estrategia de «ocho intentos» (eight tries): genera ocho respuestas y selecciona la primera cuyas líneas caen todas sobre el dibujo, una comprobación que no requiere clave de respuestas, lo que mejora de 202 a 219 exactos en 320 casos (p = 0,0076).

## Capacidades

- Generación de código CadQuery (Python) a partir de dibujos técnicos 2D de mecanizado.
- Interpretación de vistas ortográficas con proyección de primer y tercer ángulo.
- Lectura de cotas, diámetros, taladros roscados (a diámetro de broca) y textos laterales mediante la segunda vista rotada.
- Reconocimiento de ocho familias de piezas: bloque fresado, eje torneado, placa ranurada, brida, buje, escuadra en L, bloque escalonado y cubo pequeño.
- Conversión de unidades: multiplica por 25,4 si el dibujo está en pulgadas.
- Salida en Python estricta («code only»), sin prosa, en variable `result`.
- Capacidades heredadas del backbone Qwen3-VL-4B (descripción de imágenes, VQA genérica) atenuadas por el ajuste LoRA hacia la tarea CAD.
- No soporta tool calling ni modos de razonamiento extendido documentados; es un modelo especializado, no un agente generalista.

## Casos de uso

- **Digitalización de planos de taller**: dado un PDF o imagen escaneada de una pieza mecánica, el modelo produce el programa CadQuery que genera el sólido 3D, ahorrando a ingenieros la reconstrucción manual en FreeCAD u OpenCascade.
- **Prototipado rápido en impresión 3D**: conversión de bocetos cotados en archivos STL directamente ejecutando el código generado, válido para piezas de las ocho familias entrenadas.
- **Generación automática de libraries de piezas estándar**: bridas, bujes y escuadras en L con dimensiones variables extraídas del dibujo, útiles para catálogos paramétricos.
- **Validación de pipelines CAD**: el código generado puede ejecutarse en un sandbox y compararse contra el STEP de referencia, sirviendo como generador sintético de pares (dibujo, código) para entrenar modelos mayores.
- **Pre-procesamiento en manufactura**: alimentar un CAPP (computer-aided process planning) con la geometría reconstruida para estimar volumen de material, peso y tiempo de mecanizado aproximados.
- **Herramienta de asistencia en formación**: estudiantes de ingeniería pueden ver el código CadQuery equivalente a un dibujo y compararlo con su propia solución, ya que el modelo devuelve el programa completo con operaciones explícitas (box, polyline, extrude, cut).
- **Benchmark interno de modelos VLM**: el conjunto público de 360 dibujos sintéticos con código de referencia permite comparar nuevos VLM (GPT-5, Gemini, etc.) en la tarea drawing-to-CAD.

## Benchmarks y rendimiento

Resultados publicados en la model card (v3, greedy, fp16, un intento por dibujo, prompt fijo):

| Tipo de pieza | Dibujos | v3 exactos | v3 detalle | v2 exactos |
|---|---|---|---|---|
| Bloque fresado | 80 | 43 | 71,4% | 37 |
| Eje torneado | 40 | 34 | 97,6% | 32 |
| Placa ranurada | 40 | 19 | 63,7% | 0 |
| Brida | 40 | 29 | 92,7% | 0 |
| Buje | 40 | 29 | 85,6% | 0 |
| Escuadra en L | 40 | 28 | 92,3% | 0 |
| Bloque escalonado | 40 | 20 | 86,6% | 0 |
| Cubo pequeño | 40 | 33 | 91,8% | 0 |
| **Total tipos entrenados** | **360** | **235 (65%)** | n/a | **69** |
| Escuadra en U (no entrenada) | 40 | 0 | 53,7% | 0 |

- «Exactamente correcto» = error de material (sobrante + faltante) < 0,01% del volumen de la pieza.
- «Detalle» = 100% para la pieza correcta y 0% para su stock sin mecanizar.
- Estrategia de ocho intentos: 219 de 320 exactos frente a 202 en una pasada (p = 0,0076).
- Primer ángulo: 23 de 43 bloques exactos; tercer ángulo: 20 de 37.
- En un dibujo real de un cubo de polea, v3 reconstruye correctamente el disco pero coloca mal los cuatro taladros.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~8-9 GB en fp16 para el modelo base de 4B más el LoRA (~0,1 GB); inferior si se cuantiza a 4-bit (~2,5-3 GB), aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100 (uso de investigación); en consumo, RTX 4090 24 GB, RTX 4080 16 GB, RTX 4060 Ti 16 GB ofrecen margen sobrado en fp16.
- Cabe en GPU de consumo con 8-12 GB: RTX 4070 12 GB, RTX 3060 12 GB, incluso RTX 4060 8 GB en 4-bit.
- Opciones de despliegue: `transformers` + `peft` (referencia), vLLM con soporte de adaptadores LoRA, llama.cpp si se convierte la base a GGUF (no documentado en la info disponible), TGI con soporte LoRA. La demo online está en Hugging Face Spaces (`deep1024-dimbench-rl-demo.hf.space`).
- Latencia y throughput: no disponibles explícitamente; el demos ejecuta en espacio gratuito y la model card recomienda `dtype=torch.float16, device_map="auto"`.
- Para la demo online, el modelo no ejecuta código Python generado; interpreta únicamente una lista corta de pasos de dibujo del tipo CadQuery.

## Comparativa con modelos similares

No hay resultados publicados de benchmarks en la información disponible para comparar contra otros modelos de drawing-to-CAD, por lo que la comparativa se presenta con alternativas de la misma categoría de VLM de 4B:

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DimReader-CAD-4B (este) | ~4B (LoRA sobre DimReader-4B) | no disponible | Drawing-to-CAD (CadQuery) | Apache-2.0 | Hugging Face, demo online |
| deep1024/DimReader-4B | ~4B | no disponible | Lectura de dibujos (VQA técnica); apenas genera CAD | no disponible en la info | Hugging Face |
| Qwen3-VL-4B (base arquitectónica) | ~4B | no disponible | Visión-lenguaje general | no disponible en la info | Hugging Face (Alibaba) |
| GPT-4o / Gemini (VLM propietarios) | no disponible | no disponible | Visión-lenguaje general | propietaria | APIs |

Caveat: la comparación con Qwen3-VL-4B es arquitectónica, no de rendimiento; no hay número comparable de aciertos drawing-to-CAD publicado para los otros modelos en la información disponible.

## Limitaciones y advertencias

- **No está listo para dibujos reales**: sobre un dibujo real de cubo de polea el modelo falla en la colocación de cuatro taladros; la familia «cubo» se modeló sobre ese dibujo, por lo que incluso un acierto no demostraría capacidad de generalización real.
- **Dominio cerrado**: solo reconoce ocho familias de piezas entrenadas; en la familia no entrenada (escuadra en U) logra 0 de 40 exactos.
- **Prompt y preprocesado obligatorios**: la model card advierte explícitamente que hay que usar «exactamente esta pregunta y ambas vistas» y dibujos de 1400 px de ancho, porque así se entrenó. Cualquier desviación degrada el rendimiento.
- **Tasa de acierto del 65%**: 125 de 360 fallos en el conjunto de test; errores de colocación de taladros, omisión de features o volumen fuera de tolerancia son habituales y deben validarse por ingeniería.
- **Ejecución de código no segura**: el modelo devuelve Python que debe ejecutarse en sandbox; la demo online no ejecuta código y «se niega a todo lo demás» por seguridad.
- **Idioma único**: solo inglés en metadatos; no se ha entrenado en castellano ni otros idiomas.
- **Riesgo de alucinación de cotas**: al ser un VLM, puede inventar dimensiones no presentes en el dibujo; el error del 0,01% de material es solo sobre los aciertos, no hay métrica global de confianza.
- **Sesgo geométrico**: v1 y v2 aprendieron vista superior invertida en bloques; v3 corrige con reentrenamiento pero el desbalance entre first-angle (23/43) y third-angle (20/37) sigue existiendo.
- **Licencia Apache-2.0**: permite uso comercial sin restricciones, pero la documentación de la model card no detalla las obligaciones de atribución del modelo base `deep1024/DimReader-4B`, cuya licencia específica no está en la información disponible.
- **Caveat de producción**: la propia model card indica «not ready for real drawings»; se recomienda usarlo como research baseline y no como sistema productivo sin validación humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deep1024/dimbench-drawing-to-cad-qwen3-vl-4b-lora
- Modelo base DimReader-4B: https://huggingface.co/deep1024/DimReader-4B
- Repositorio DimBench-RL: https://github.com/Deepesh1024/DimBench-RL
- Resultados y código de v3: https://github.com/Deepesh1024/DimBench-RL/tree/main/drawing_to_cad/version3
- Pre-registro (PREREG.md) de v3: https://github.com/Deepesh1024/DimBench-RL/blob/main/drawing_to_cad/version3/PREREG.md
- Demo online: https://deep1024-dimbench-rl-demo.hf.space/?tab=3d
- CadQuery: https://github.com/CadQuery/cadquery
