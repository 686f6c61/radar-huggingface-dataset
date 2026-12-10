# devanxh/ClaimSense-Qwen3.5-4B

## Resumen

ClaimSense-Qwen3.5-4B es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario devanxh, orientado a la extracción estructurada de información a partir del texto OCR de documentos del seguro sanitario indio. Convierte facturas hospitalarias, resúmenes de alta, facturas de farmacia, informes de laboratorio y formularios de reclamación IRDAI en un único objeto JSON con datos de paciente, hospital, póliza, fechas, diagnósticos (con ICD-10 cuando aparece), procedimientos, líneas de detalle e importes.

El modelo resuelve un problema muy concreto del sector asegurador y sanitario en India: la digitalización fiable de documentos heterogéneos, muchos en inglés, hindi (devanagari) o hinglish, y con frecuencia con tipografías de caja de formulario IRDAI. No realiza OCR ni decide sobre la reclamación: solo extrae lo que el documento declara y devuelve `null` cuando el dato no está presente, lo que reduce el riesgo de datos inventados.

Es relevante por su enfoque de evaluación: el autor publica resultados sobre 82 documentos de test nunca vistos en entrenamiento, con comparación frente al modelo base y ablaciones que documentan qué aportó cada etapa de datos. El adaptador se distribuye con licencia Apache 2.0 y un tamaño de repositorio de 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen3.5-4B) |
| Parametros totales | 4B en el modelo base; adaptador LoRA de tamaño no especificado (repo de 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3.5-4B, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | en, hi (incluye hinglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parámetros. La carga se realiza con `AutoModelForImageTextToText` porque el adaptador se entrenó sobre la clase completa del modelo base, aunque la tarea es exclusivamente de texto (el modelo no procesa imágenes). La inferencia usa decodificación greedy y la plantilla de chat con `enable_thinking=False`. El prompt se compone de las instrucciones de sistema, la cadena `"\n\nDocument:\n"` y el texto del documento en un único turno de usuario. Antes de la inferencia se aplica el preprocesador `normalize_ocr.normalize()`, que corrige nombres en caja, errores de importes (incluido un error de factor 10) y trampas de formularios.

El conjunto de entrenamiento consta de 6.287 filas, publicado como devanxh/claimsense-health-claims. Se generó con Adaption Labs AutoScientist: 4.666 documentos generados en inglés, hindi y hinglish, más 921 filas dirigidas a casos difíciles y fuertemente en hindi, y 700 formularios IRDAI generados por plantilla. Las ablaciones muestran que corregir etiquetas por sí solo no aportó mejora medible; que añadir filas dirigidas mejoró la puntuación pero introdujo transliteración de nombres hindi (no deseada); y que filtrar 468 filas con nombres transliterados eliminó esa regresión manteniendo la ganancia. El preprocesador OCR por sí solo elevó la puntuación del conjunto difícil de 0,913 a 0,946, y los formularios generados redujeron la alucinación en ese conjunto del 10,6% al 3,0%. La validación se hizo con comprobaciones propias del autor.

## Capacidades

- Extracción de información estructurada a JSON a partir de texto OCR de documentos sanitarios y de seguros.
- Comprensión de facturas hospitalarias, resúmenes de alta, facturas de farmacia, informes de laboratorio, formularios de reclamación IRDAI y preautorizaciones cashless.
- Extracción de campos de paciente (nombre, edad, género), hospital (nombre, ciudad), números de póliza y reclamación, fechas de ingreso y alta, diagnósticos con ICD-10 cuando aparece, procedimientos, líneas de detalle con cantidades e importes, total, descuento, neto a pagar y moneda.
- Multilingüe: inglés, hindi en devanagari y hinglish, incluidos los caracteres en caja de los formularios IRDAI.
- Manejo de valores ausentes devolviendo `null` en lugar de inventar datos.
- Normalización de convenciones: títulos (Smt./श्रीमती) eliminados sin transliterar nombres; diagnósticos y procedimientos en inglés; diagnósticos con reservas prefijados con "Probable"; procedimientos limitados a quirúrgicos o intervencionistas; `net_payable` como total menos descuento, excluyendo anticipos, depósitos, TPA y saldos.
- No soporta tool calling, function calling ni razonamiento multi-paso declarados; no procesa imágenes ni audio.

## Casos de uso

- Digitalización de facturas hospitalarias: el modelo recibe el texto OCR de una factura y devuelve un JSON con líneas de detalle, importes y neto a pagar, listo para volcar en un sistema de gestión de siniestros; su F1 de 0,98 en líneas de detalle lo hace adecuado para este flujo.
- Procesamiento de formularios IRDAI: extrae los campos de los formularios de reclamación con casillas, donde el modelo base fallaba; la inclusión de 700 formularios generados por plantilla redujo la alucinación en el conjunto difícil del 10,6% al 3,0%.
- Triaje de reclamaciones en hindi y hinglish: con F1 de 0,984 en hindi y 0,969 en hinglish, permite procesar documentos que los sistemas basados solo en inglés no cubren.
- Extracción de diagnósticos y procedimientos para codificación clínica: devuelve diagnósticos en inglés con ICD-10 solo cuando el documento lo incluye y prefija "Probable" en diagnósticos con reservas, lo que facilita la revisión manual posterior.
- Conciliación de facturas de farmacia e informes de laboratorio: al normalizar líneas de detalle e importes, se puede contrastar el total facturado con el neto a pagar y detectar descuentos o cargos no declarados.
- Preautorizaciones cashless: extrae números de póliza, reclamación y fechas de ingreso/alta para alimentar el sistema de preautorización sin intervención manual en documentos legibles por OCR.
- Enriquecimiento de archivos históricos: al devolver `null` en campos ausentes y no inventar nombres ni ciudades (0% de nombres no escritos en el documento en el conjunto de 82 documentos), es apto para poblar bases de datos donde un dato inventado sería grave.

## Benchmarks y rendimiento

Resultados del autor sobre 82 documentos de test escritos a mano y nunca vistos en entrenamiento, con decodificación greedy en una Kaggle T4 y el preprocesador OCR activado. F1 micro a nivel de campo, contando cada campo y cada elemento de lista.

| Conjunto de test | Documentos | Qwen3.5-4B base | ClaimSense |
|---|---|---|---|
| Original: facturas, resúmenes, formularios, laboratorio y farmacia | 60 | 0,887 | 0,985 |
| Difícil: formularios IRDAI con casillas, facturas multipágina, resúmenes con OCR corrupto | 16 | 0,864 | 0,983 |
| Holdout: diseños de reclamación no usados en entrenamiento | 6 | 0,908 | 0,952 |
| Todos | 82 | 0,884 | 0,982 |

| Métrica sobre los 82 documentos | Base | ClaimSense |
|---|---|---|
| JSON válido | 100% | 100% |
| Valores inventados (rellenados donde la respuesta está vacía) | 7,5% | 1,8% |
| Nombres/ciudades no escritos en el documento | 5,6% | 0% |
| Inglés (39 documentos) | 0,944 | 0,988 |
| Hindi (20 documentos) | 0,782 | 0,984 |
| Hinglish (21 documentos) | 0,863 | 0,969 |

Comparación por pares: mejor en 63 documentos, peor en 3 y empate en 16. Intervalo bootstrap del 95% para la ganancia de F1: +7,4 a +12,4 puntos. Por campo (base → ClaimSense): líneas de detalle 0,78 → 0,98; neto a pagar 0,74 → 0,97; ciudad del hospital 0,79 → 0,99; nombre del hospital 0,83 → 0,98; idioma 0,71 → 0,99; número de reclamación 0,80 → 1,00; diagnósticos 0,92 → 0,96; total 1,00 → 1,00. Los resultados varían aproximadamente ±0,01 entre ejecuciones en Kaggle por el batching de GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo base de 4B en precisión completa se requieren del orden de 8-10 GB, y en cuantización de 4 bits alrededor de 3-4 GB, aunque el autor no publica cifras.
- GPU recomendadas: el autor validó en Kaggle T4 (16 GB), suficiente para el modelo base de 4B.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090 24 GB con el modelo base cuantizado; no confirmado por el autor.
- Opciones de despliegue: el adaptador se carga con `transformers>=4.57`, `peft` y `accelerate`; el autor no menciona vLLM, llama.cpp, Ollama ni TGI para este adaptador LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClaimSense-Qwen3.5-4B | 4B (base) + LoRA | no disponible | Extracción JSON de documentos de seguro sanitario indio | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista de texto | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor solo compara con el modelo base, que obtiene 0,884 de F1 frente a 0,982 del adaptador en los 82 documentos. No se han identificado en la información proporcionada otros adaptadores o modelos especializados en extracción de documentos de seguro sanitario indio para una comparación directa.

## Limitaciones y advertencias

- No realiza OCR: hay que proporcionarle texto, no imágenes.
- No decide sobre reclamaciones: solo extrae lo que el documento declara.
- Entrenado específicamente para el dominio del seguro sanitario indio; su rendimiento fuera de ese dominio no está evaluado.
- Idiomas limitados a inglés, hindi y hinglish; no cubre otras lenguas indias.
- Riesgo de alucinación residual: 1,8% de valores inventados en el conjunto de test, frente al 7,5% del modelo base; no es cero.
- La transliteración de nombres hindi fue un problema detectado en las ablaciones (run 4b); el filtrado de filas lo corrigió, pero conviene verificar nombres en producción.
- El adaptador se entrenó sobre la clase completa del modelo base y requiere cargarlo con `AutoModelForImageTextToText`, lo que puede complicar integraciones que esperan un modelo de texto estándar.
- Los resultados varían ±0,01 entre ejecuciones; el conjunto de test es de 82 documentos, tamaño reducido.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- El modelo se publicó en diciembre de 2026 en el contexto de un challenge (Adaption × HackCulture); no hay evidencia de uso en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devanxh/ClaimSense-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/devanxh/claimsense-health-claims
- Adaption Labs: https://adaptionlabs.ai
- Challenge: Adaptive Intelligence Challenge (Adaption × HackCulture, diciembre de 2026), sin URL proporcionada.
