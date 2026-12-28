# deep1024/dimbench-gdt-qwen3-vl-8b-lora

## Resumen

DimBench GD&T (Qwen3-VL-8B, LoRA) es un adaptador LoRA de tipo PEFT sobre el modelo vision-language Qwen/Qwen3-VL-8B-Instruct, publicado por el usuario deep1024. Su tarea es leer planos de ingenieria (tanto vistas 3D como dibujos tecnicos 2D imprimidos y escaneados) y extraer las tolerancias geometricas GD&T, es decir, los marcos de control de caracteristicas (feature control frames), devolviendo un JSON con tipo, zona, valor de tolerancia, modificadores y datums por cada linea de marco. Resuelve la extraccion automatica y estructurada de informacion tecnica de planos que normalmente requiere revision manual especializada.

El adaptador se entrena en dos fases: ajuste supervisado con 300 pasos y una segunda fase de aprendizaje por refuerzo con GRPO de 400 pasos, usando 3.000 planos generados con 17.933 lineas de marco y una mezcla del 10% de planos reales del NIST. Sobre el conjunto de prueba principal de 25 planos reales del NIST obtiene un 79,1% de puntuacion parcial, frente al 55,3% del modelo base sin entrenar, aunque solo 3 de las 25 hojas quedan completamente correctas.

La relevancia actual del modelo es que demuestra que un adaptador LoRA relativamente ligero (r = 16 en atencion, unido a r = 32) sobre un VLM de 8B puede mejorar sustancialmente la extraccion estructurada de planos tecnicos con refuerzo, pero sigue siendo un modelo de investigacion: el autor recomienda explicitamente revision humana de cada marco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-VL-8B-Instruct; red neuronal transformer multimodal imagen-texto |
| Parametros totales | No disponible (adaptador LoRA de r = 16 unido a r = 32; tamano de repo 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos de referencia se sirven en bf16, unos 17,5 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT), con script auxiliar Python |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo vision-language Qwen3-VL-8B-Instruct y se limita a la atencion de la parte de lenguaje. Ambas fases entrenan un LoRA con r = 16, que en el repositorio aparece unido en un unico adaptador con r = 32 equivalente efectivo (comprobado matriz a matriz). La entrada de inferencia consta de cinco imagenes simultaneas (la hoja completa y sus cuatro cuadrantes ampliados) mas el texto detectado por un motor de OCR (rapidocr_onnxruntime); la inferencia para evaluar se realizo con vLLM tras fusionar el adaptador en el modelo base.

Los datos son 3.000 hojas generadas con 17.933 lineas de marco (vistas 3D con marcos en planos de la pieza y dibujos 2D, algunos imprimidos y escaneados), generadas con semillas fijas mediante make_gdt.py; se mezclaron al 10% cinco hojas reales del NIST de otras tres piezas. La fase 1 (supervisionado) usa 300 pasos, batch 8, learning rate 2e-5, sobre 2.000 hojas. La fase 2 (refuerzo) usa 400 pasos de GRPO con TRL y perdida DAPO (upper clip 0,28), 2 prompts x 4 respuestas por paso, learning rate 1e-5, sobre las 1.000 hojas restantes. La recompensa es la puntuacion con credito parcial mas 0,1 si el formato de respuesta es correcto. El entrenamiento se hizo en una NVIDIA A100 de 80 GB compartida. El plan del test principal se fijo el 14 de diciembre de 2026 antes del entrenamiento (pre-registro).

## Capacidades

- Extraccion de marcos de control de caracteristicas (GD&T) de planos de ingenieria a JSON estructurado.
- Clasificacion de 14 tipos de tolerancia: position, profile_surface, profile_line, flatness, straightness, roundness, cylindricity, perpendicularity, parallelism, angularity, circular_runout, total_runout, coaxiality y symmetry.
- Deteccion de zona de tolerancia: "dia" para signo de diametro, "sph" para diametro esferico, null en el resto.
- Revision de tolerancias impresas y modificadores circulares (por ejemplo, M) y datums en orden (por ejemplo, A, B(M), C).
- Entrada multimodal: la hoja completa mas cuatro cuadrantes ampliados, junto con texto OCR.
- Capacidad multilingue: limitada al ingles segun la tarjeta.
- No esta soportado: indicar a que caracteristica apunta cada marco, notas como "4X INDIVIDUALLY", alturas de zona proyectada ni simbolos de datum feature.
- No es un modelo orientado a generacion libre: su uso previsto es la extraccion estructurada de GD&T.

## Casos de uso

- Digitalizacion de planos historicos en PDF: renderizar la pagina a unos 2.000 px de ancho, generar las imagenes complete + cuadrantes y pasar el JSON de tolerancias a un sistema de gestion documental (PLM/MES).
- Servicio de triaje en revision de calidad: procesar automaticamente lotes de dibujos de fabricacion para detectar marcos de GD&T, marcando cada frame como "a verificar" para revision humana.
- Construccion de datasets de GD&T etiquetados: el modelo extrae lineas de marco en formato JSON para alimentar modelos o catalogos internos, con chequeo manual de los errores.
- Asistencia a inspeccion metrologica: extraer las tolerancias de un plano de pieza mecanizada y volcarlas a plantillas de inspeccion (CMM), revisando cada valor.
- Automatizacion de la validacion de planos proveedores: verificar que los frames extraidos conforman la plantilla de requisitos de GD&T de la empresa.
- Investigacion y benchmarking: punto de partida reproducible para comparar mejoras de extraccion de planos con VLM o para evaluar adaptadores LoRA sobre Qwen3-VL-8B.
- Integracion en pipelines con vLLM: tras fusionar el adaptador en el modelo base, servir la tarea como un endpoint de vision-lenguaje para extraccion estructurada.

## Benchmarks y rendimiento

Puntuacion media con credito parcial por hoja (cada linea de marco se evalua en cinco campos; los marcos faltantes e inventados penalizan):

| Test | Hojas | 8B sin entrenar | Este modelo |
|---|---|---|---|
| Hojas reales NIST, con OCR y cuadrantes ampliados | 25 | 55,3% | 79,1% |
| Hojas reales NIST, una sola imagen | 25 | 27,4% | 73,6% |
| Hojas generadas, con OCR y cuadrantes | 200 | 46,4% | 90,5% |

Deteccion de campos sobre 179 lineas de marco en las 25 hojas del NIST (una linea faltante cuenta como error):

| | type | zone | tolerance | modifiers | datums | whole line |
|---|---|---|---|---|---|---|
| 8B sin entrenar | 43% | 54% | 65% | 53% | 55% | 19% |
| Este modelo | 71% | 79% | 81% | 77% | 78% | 55% |

Estadisticas citadas en la tarjeta: en el test principal la mejora pre-registrada es de +23,8 puntos con p = 0,0002 (22 hojas mejores, 1 peor, 2 iguales); re-evaluado frente al 8B en la misma maquina (57,5%) el p = 0,0003. En el mismo test el 4B sin entrenar obtiene 21,9% y DimBench-RFQ 4B (que no entreno con frames) 30,3%. La fase 1 (supervisionada) aporta 74,4% en el test principal; la fase 2 (GRPO) aporta +4,7 puntos con p = 0,094 (no claramente significativo) y +15,8 puntos con una sola imagen (p = 0,00). En las 200 hojas generadas, 38 hojas quedan completamente correctas; en las 25 hojas NIST solo 3 quedan completamente correctas y el 45% de las lineas de marco tienen algun campo incorrecto. El archivo unido (r = 32) no ha sido puntuado de nuevo de forma separada.

## Requisitos de hardware

- Los pesos en bf16 ocupan aproximadamente 17,5 GB; el autor recomienda prever una GPU de 24 GB.
- El adaptador en si ocupa 0,1 GB en el repositorio; el coste real de inferencia lo marca el modelo base Qwen3-VL-8B-Instruct.
- GPU recomendadas: el autor no especifica tarjetas exactas; cualquier GPU con 24 GB o mas deberia ejecutar el modelo base en bf16. El entrenamiento se realizo en una NVIDIA A100 de 80 GB compartida.
- No se ha medido la tarjeta mas pequena en la que funciona.
- Opciones de despliegue: vLLM (metodo con el que se evaluo, tras fusionar el adaptador con serve/merge_lora.py), y el script read_gdt.py con transformers, accelerate y peft; requiere rapidocr_onnxruntime 1.4.4 y Python 3.10 a 3.12.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el test principal (hojas NIST) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DimBench GD&T Qwen3-VL-8B LoRA (este modelo) | Adaptador LoRA sobre 8B | No disponible | 79,1% (con OCR y cuadrantes) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-VL-8B-Instruct (base sin entrenar) | 8B | No disponible | 55,3% (57,5% re-medido) | Apache 2.0 | Hugging Face |
| qwen3-vl-4b, base (evaluado en el mismo test) | 4B | No disponible | 21,9% | No disponible | Hugging Face (Qwen3-VL) |
| DimBench-RFQ 4B (sin entrenar en frames) | Adaptador sobre 4B | No disponible | 30,3% | No disponible | Hugging Face (deep1024) |

Nota: los dos modelos de 4B solo se evaluaron en el test principal; el resto de comparativas con otros modelos de extraccion de GD&T no esta disponible.

## Limitaciones y advertencias

- Es un modelo de investigacion: aunque la puntuacion por hoja es 79,1%, el 45% de las lineas de marco tiene algun campo incorrecto y solo 3 de las 25 hojas NIST son completamente correctas; el autor recomienda que una persona revise cada marco contra el plano.
- No identifica la caracteristica geometrica a la que apunta un marco y omite notas como "4X INDIVIDUALLY", alturas de zona proyectada y simbolos de datum feature.
- Riesgo de alucinacion: se penalizan los marcos inventados, de modo que el 45% de lineas erroneas incluye tanto faltantes como invenciones; los resultados son significativamente peores con una sola imagen (73,6%) o sin el script read_gdt.py (entrada en lenguaje natural).
- La mejora de la fase de GRPO no es estadisticamente significativa en el test principal (p = 0,094); el archivo unido r = 32 no se ha re-puntuado.
- Sesgos e idiomas: solo se evalua y declara ingles; no hay evaluacion de sesgos en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero condicionada al cumplimiento de sus terminos y a la licencia del modelo base Qwen3-VL-8B-Instruct, que no se detalla en la tarjeta.
- Caveats de produccion: el requisito de ~17,5 GB en bf16 y la necesidad de fusionar el adaptador para vLLM; no se recomienda el despliegue en produccion sin revision humana y sin evaluar el modelo base y la fusion en la propia infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/deep1024/dimbench-gdt-qwen3-vl-8b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio de entrenamiento: https://github.com/Deepesh1024/DimBench-RL
- Plan pre-registrado del test: https://github.com/Deepesh1024/DimBench-RL/blob/main/PREREG_GDT.md
- Resultados detallados: RESULTS_GDT8B.md (en el repositorio)
- Script de inferencia: read_gdt.py (incluido en el repositorio de Hugging Face)
- Script de fusion para vLLM: https://github.com/Deepesh1024/DimBench-RL/blob/main/serve/merge_lora.py
- Script de generacion de datos: make_gdt.py (en el repositorio)
- Modelo relacionado: https://huggingface.co/deep1024/dimbench-rfq-qwen3-vl-4b-grpo
