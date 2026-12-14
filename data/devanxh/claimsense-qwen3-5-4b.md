# devanxh/ClaimSense-Qwen3.5-4B

## Resumen

ClaimSense-Qwen3.5-4B es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario devanxh, orientado a la extraccion estructurada de informacion a partir de texto OCR de documentos del sector sanitario y de seguros de India. El modelo convierte el texto de facturas hospitalarias, resumenes de alta, facturas de farmacia, informes de laboratorio, formularios de reclamacion IRDAI y autorizaciones previas en un unico objeto JSON con campos de paciente, hospital, poliza, fechas, diagnosticos, procedimientos e importes.

El modelo resuelve un problema concreto: la heterogeneidad de formatos y la mezcla de idiomas en la documentacion medica india, incluyendo ingles, hindi, marathi y hinglish, ademas de las mayusculas enmarcadas tipicas de los formularios IRDAI. Fue entrenado con Adaption Labs AutoScientist y validado con comprobaciones propias, y se construyo para el Adaptive Intelligence Challenge (Adaption x HackCulture, diciembre de 2026). No realiza OCR: recibe texto, no imagenes, y no decide reclamaciones, solo extrae lo que el documento dice.

El adaptador tiene un tamano de repositorio de 0,5 GB y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en que mejora de forma medible la extraccion sobre el modelo base, especialmente en hindi y marathi, y reduce la invencion de valores en campos vacios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.5-4B (adaptador PEFT) |
| Parametros totales | no disponible (adaptador LoRA; base de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, hi, mr (marathi anadido con Adaption Localize) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B, un transformer de 4 mil millones de parametros. El adaptador se entreno con Adaption Labs AutoScientist sobre datos generados con Adaptive Data y validado con comprobaciones propias del autor. El marathi se incorporo mediante Adaption Localize. El adaptador se entreno sobre la clase completa del modelo Qwen3.5, por lo que la carga se realiza con AutoModelForImageTextToText.

El entrenamiento se estructuro en varias iteraciones con ablaciones documentadas. La ejecucion 2 uso 4.961 filas generadas en tres idiomas; la 4a corrigio errores de etiquetado (titulos, genero adivinado, descuentos fantasma) sin mejora medible; la 4b anadio 1.216 filas dirigidas a casos dificiles y hindi fuerte; la 5 elimino 468 filas con nombres transliterados; la 6 sumo 700 formularios IRDAI generados por plantilla; y la 7 anadio 609 filas en marathi. El preprocesador OCR normalize_ocr.py forma parte del pipeline de inferencia y corrige nombres enmarcados y errores de importe de hasta 10x. La decodificacion es greedy con enable_thinking=False y el prompt se compone de instrucciones de sistema, la cadena "\n\nDocument:\n" y el texto del documento en un unico turno de usuario.

## Capacidades

- Extraccion de informacion estructurada a JSON a partir de texto OCR de documentos sanitarios y de seguros.
- Comprension de facturas hospitalarias, resumenes de alta, facturas de farmacia, informes de laboratorio, formularios de reclamacion IRDAI y autorizaciones previas cashless.
- Soporte multilingue de ingles, hindi, marathi y hinglish, incluido el texto en mayusculas enmarcadas de los formularios IRDAI.
- Deteccion del idioma del documento y preservacion de nombres y ciudades tal como estan escritos, sin transliteracion.
- Extraccion de diagnosticos con codigo ICD-10 cuando aparece escrito en el documento.
- Extraccion de line items con descripcion, categoria, cantidad e importe, ademas de totales, descuentos e importe neto a pagar.
- Devolucion de null cuando el documento no contiene un dato, sin inventar valores.
- Generacion de JSON valido en el 100% de los documentos de prueba.
- No realiza OCR ni decide reclamaciones; no soporta tool calling ni capacidades de agente segun la informacion disponible.

## Casos de uso

- Digitalizacion de facturas hospitalarias: el modelo recibe el texto OCR de una factura y devuelve un JSON con paciente, hospital, fechas, diagnosticos, line items e importes, listo para ingestar en un sistema de gestion de siniestros.
- Procesamiento de formularios de reclamacion IRDAI: gracias al entrenamiento con formularios generados por plantilla y al preprocesador OCR, maneja las mayusculas enmarcadas y las casillas de verificacion tipicas de estos formularios.
- Tramitacion de autorizaciones previas cashless: extrae poliza, numero de reclamacion, diagnostico y procedimientos para agilizar la validacion administrativa previa a la aprobacion.
- Normalizacion de informes de laboratorio y facturas de farmacia: convierte line items y categorias en una estructura comun para conciliacion contable y auditoria.
- Atencion al cliente en aseguradoras sanitarias: el JSON extraido puede alimentar respuestas automatizadas sobre el estado de una reclamacion o los importes cubiertos, con contexto documental trazable.
- Procesamiento de documentacion en hindi, marathi y hinglish: adecuado para hospitales y aseguradoras que operan en zonas no angloparlantes de India, donde el modelo base fallaba al etiquetar el idioma y transliterar nombres.
- Extraccion para estudios de siniestralidad: agregacion de diagnosticos, procedimientos e importes en grandes volumenes de documentos para analitica y deteccion de fraude.

## Benchmarks y rendimiento

Resultados sobre 90 documentos de prueba escritos a mano y nunca vistos en entrenamiento, con decodificacion greedy en una Kaggle T4 y el preprocesador OCR activado. Metrica: micro F1 a nivel de campo.

| Conjunto de prueba | Documentos | Qwen3.5-4B base | ClaimSense |
|---|---|---|---|
| Original: facturas, resumenes, formularios, laboratorio y farmacia | 60 | 0.887 | 0.988 |
| Dificil: formularios IRDAI enmarcados, facturas multipagina, resumenes con OCR corrupto | 16 | 0.859 | 0.983 |
| Holdout: disenos de reclamacion no vistos en entrenamiento | 6 | 0.922 | 0.974 |
| Marathi | 8 | 0.643 | 0.987 |
| Todos | 90 | 0.864 | 0.986 |

| Metrica sobre los 90 documentos | Base | ClaimSense |
|---|---|---|
| JSON valido | 100% | 100% |
| Valores inventados en campos vacios | 6,5% | 1,9% |
| Nombres o ciudades no escritos en el documento | 12,7% | 0% |
| Ingles (39) | 0.944 | 0.989 |
| Hindi (20) | 0.776 | 0.994 |
| Hinglish (21) | 0.871 | 0.971 |
| Marathi (8) | 0.643 | 0.987 |

Por campo (90 documentos, base a ClaimSense): line items 0,74 a 0,98; net payable 0,77 a 0,98; ciudad del hospital 0,74 a 0,99; nombre del hospital 0,76 a 0,98; idioma 0,66 a 0,99; nombre del paciente 0,87 a 1,00; numero de reclamacion 0,80 a 1,00; diagnosticos 0,93 a 0,98; total 1,00 a 1,00. La comparacion por pares da mejora en 74 documentos, empeoramiento en 2 y empate en 14, con un intervalo bootstrap del 95% para la ganancia de F1 de +9,5 a +15,1 puntos.

Ablaciones (misma base, misma busqueda AutoScientist, mismos documentos de prueba):

| Ejecucion | Datos de entrenamiento | Original 60 | Dificil 16 | Marathi 8 | Nombres inventados |
|---|---|---|---|---|---|
| Base | ninguno | 0.887 | 0.864 | 0.643 | 6,0% |
| 2 | 4.961 filas generadas, 3 idiomas | 0.960 | 0.926 | - | 0% |
| 4a | mismas filas, errores de etiqueta corregidos | 0.961 | - | - | 1,7% |
| 4b | + 1.216 filas dirigidas (hindi fuerte, casos dificiles) | 0.974 | - | - | 5,0% |
| 5 | 4b menos 468 filas con nombres transliterados | 0.988 | 0.952 | - | 0% |
| 6 | 5 + 700 formularios IRDAI por plantilla | 0.985 | 0.983 | 0.899 | 0% |
| 7 | 6 + 609 filas marathi de Adaption Localize | 0.988 | 0.983 | 0.987 | 0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador LoRA sobre una base de 4B, el requisito corresponde al modelo base completo, no al adaptador de 0,5 GB.
- GPU recomendadas: los resultados se obtuvieron en una Kaggle T4, lo que indica que el modelo cabe en GPU de gama media con memoria suficiente para la base de 4B.
- Cabe en GPU consumer: previsiblemente si, en tarjetas con memoria suficiente para la base de 4B, aunque no se detalla la VRAM exacta.
- Opciones de despliegue: carga mediante transformers (>=4.57), peft, accelerate y torch, con AutoModelForImageTextToText. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion es greedy y las puntuaciones varian aproximadamente +-0,01 entre ejecuciones en Kaggle por el batching de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en documentos de prueba | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClaimSense-Qwen3.5-4B | adaptador LoRA sobre 4B | no disponible | 0,986 (90 documentos) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | 0,864 (90 documentos) | no disponible | Hugging Face |

No se dispone de informacion sobre otros adaptadores o modelos comparables de extraccion de documentos sanitarios indios en la informacion proporcionada.

## Limitaciones y advertencias

- No realiza OCR: requiere texto de entrada, no imagenes. Es necesario aplicar antes el preprocesador normalize_ocr.py para obtener el mejor rendimiento.
- No decide reclamaciones: solo extrae lo que el documento dice y devuelve null cuando el dato no aparece.
- Riesgo de invencion residual: aunque baja al 1,9% en los documentos de prueba, sigue existiendo en campos vacios.
- El modelo base tiende a transliterar nombres y a etiquetar incorrectamente el idioma en marathi; el adaptador corrige esto en las pruebas, pero el comportamiento fuera de la distribucion de entrenamiento no esta garantizado.
- Los resultados se han medido sobre 90 documentos de prueba; el rendimiento en produccion con documentos reales y OCR de peor calidad puede diferir.
- Las puntuaciones varian aproximadamente +-0,01 entre ejecuciones por el batching de GPU.
- No se documentan sesgos conocidos mas alla de los derivados de los datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-4B, no disponible en la informacion proporcionada.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no deben asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devanxh/ClaimSense-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/devanxh/claimsense-health-claims
- Adaption Labs: https://adaptionlabs.ai
- Repositorio del modelo (archivos system_prompt.txt, normalize_ocr.py y example.py): https://huggingface.co/devanxh/ClaimSense-Qwen3.5-4B/tree/main
