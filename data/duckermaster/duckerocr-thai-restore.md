# DuckerMaster/DuckerOCR-Thai-Restore

## Resumen

DuckerOCR-Thai-Restore es un modelo de correccion de errores residuales de OCR en tailandes, desarrollado por DuckerMaster y publicado en Hugging Face el 19 de diciembre de 2026. Se trata de un ajuste fino de ByT5-small orientado a reparar fallos tipicos que dejan los motores de OCR sobre texto tailandes: diacriticos y vocales flotantes desplazados entre los cuatro niveles verticales de la escritura tailandesa, confusiones de glifos en fuentes sin bucle (donde letras como u, w o s se confunden con caracteres tailandeses como น, ม o ร), vocales compuestas fragmentadas y espacios fantasma.

La propuesta diferencial es su caracter conservador: opera sobre bytes UTF-8 sin tokenizacion de subpalabras y aplica una garantia de "cero alteracion de digitos", pensada para documentos financieros y contables donde un cambio de cifra es inaceptable. El modelo no es un motor de OCR, sino una capa de posprocesado de texto a texto que se situa aguas abajo de cualquier OCR tailandes.

El repositorio ocupa 1,5 GB y declara variantes en safetensors para Transformers y en CTranslate2 INT8 (286 MB) para despliegue optimizado en CPU. La licencia es Apache 2.0 y el modelo no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5-small (seq2seq, encoder-decoder basado en bytes, sin tokenizacion de subpalabras) |
| Parametros totales | no disponible en la ficha (ByT5-small estandar ronda los 300 M, dato no confirmado por el autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; los ejemplos usan max_length=128 para generacion |
| Tipos de cuantizacion | CTranslate2 INT8 (286 MB); safetensors en el repo (1,5 GB) |
| Idiomas soportados | Tailandes (th) y ingles (en) segun las etiquetas de la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; CTranslate2 INT8 (variante `stage4_byt5_ct2_int8`) |

## Arquitectura y entrenamiento

El modelo parte de ByT5-small, una arquitectura encoder-decoder de Google que procesa texto como secuencia de bytes UTF-8. Esta eleccion es especialmente relevante para tailandes porque evita la fragmentacion en subpalabras que sufren los tokenizadores tipo BPE sobre una escritura con marcas diacriticas apiladas, y permite que el modelo vea directamente las secuencias de bytes que componen vocales flotantes y tons. El autor aplica un ajuste fino especifico sobre esta base para la tarea de restauracion de errores residuales de OCR.

El entrenamiento se realizo sobre el dataset derivado DuckerMaster/Thai-OCR-Error, no disponible en cuanto a numero de ejemplos o composicion en la informacion proporcionada. Segun la model card, el entrenamiento incluye una instruccion de "Zone 4 Fallback": cuando el texto presenta mas de un 45 % de corrupcion, el modelo debe rechazar la correccion y devolver la entrada intacta en lugar de inventar texto. En la pipeline recomendada se aplica ademas una mascara determinista de regex sobre tokens numericos (`<NUM_0>`), que garantiza la preservacion 1 a 1 de cifras. No consta informacion sobre uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Restauracion de vocales flotantes y marcas de ton desplazadas entre los niveles verticales de la escritura tailandesa (por ejemplo, `เเกลากล่อม บวิษัท จำกัต` pasa a `แกลากล่อม บริษัท จำกัด`).
- Resolucion de confusiones de glifos en fuentes sin bucle: `u` por `น`, `w` por `ม`, `s` por `ร`, `k` por `ก`, y pares como `ข/ช/ซ`, `ด/ต/ค`, `บ/ป`, `ถ/ภ`.
- Desfragmentacion de vocales compuestas: `เ` + `เ` a `แ` y `ํ` + `า` a `ำ`, con normalizacion a representacion NFC.
- Reconstruccion de espacios fantasma que fracturan palabras (`การ ชำ ระ เงิน` pasa a `การชำระเงิน`).
- Preservacion estricta de cifras: no reescribe, adivina ni completa valores numericos.
- Modo fallback ante texto muy corrupto (mas de 45 % de ruido): devuelve la entrada sin modificar.
- No realiza traduccion, parafraseo estilistico ni modernizacion de registro.
- No acepta imagenes; es un modelo texto a texto, no un OCR.
- No soporta tailandes antiguo, pali, sanscrito ni escritura Khom.
- La pipeline unificada (`DuckerOCRPipeline`) expone un objeto `trace` con la salida final, aunque la model card no detalla la API completa.

## Casos de uso

- Postprocesado de facturas y documentos contables: colocando el modelo aguas abajo de Tesseract 5, EasyOCR o Typhoon Vision, se corrigen nombres de empresa, direcciones y descripciones en lineas de factura manteniendo intactos importes, NIF y fechas gracias a la mascara de numeros y la garantia DPR del 100 %.
- Digitalizacion de contratos legales tailandeses: los documentos con fuentes estilizadas o sin bucle generan muchos pares `u/น` y `s/ร`; el modelo restaura terminos juridicos como `บริษัท จำกัด` sin alterar clausulas numericas ni importes de penalizacion.
- Pipeline de extraccion para sistemas ERP: integrado tras el OCR en un proceso ETL, normaliza lineas de texto antes de pasarlas al parser de entidades, reduciendo la tasa de errores de conciliacion de cuentas por palabras mal segmentadas (`การชำระเงิน`).
- Procesamiento en CPU sin GPU: la variante CTranslate2 INT8 de 286 MB permite ejecutar el restaurador en servidores modestos o en entornos edge donde el OCR ya corre en CPU, anadiendo milisegundos por linea segun declara el autor (no se publican cifras de latencia).
- Digitalizacion de archivos historicos empresariales modernos: recuperacion de actas y memorias con escaneos de calidad media, donde el fallback del 45 % evita reescribir pasajes ilegibles y permite marcar manualmente las lineas rechazadas.
- Limpieza previa de corpus para entrenamiento de modelos tailandeses: aplicando el restaurador sobre texto obtenido por OCR se reduce el ruido de caracteres antes de alimentar un LLM o un modelo de traduccion, sin riesgo de alterar cifras presentes en el corpus.

## Benchmarks y rendimiento

Los datos publicados por el autor se evaluan sobre 20 documentos escaneados autenticos (569 lineas) y 10 documentos blind holdout adicionales:

| Metrica | Baseline (EasyOCR crudo) | DuckerOCR (v2.0) | Mejora observada |
|---|---|---|---|
| Seguridad numerica (DPR efectivo) | 86,27 % | 100,00 % | Cero mutacion de digitos |
| Tasa de sobrecorreccion (in-domain) | no disponible | 0,80 % (2/249) | Por debajo del techo de 1,50 % |
| Tasa de sobrecorreccion (fresh holdout) | no disponible | 0,00 % (0/78) | Cero falsos positivos |
| Reduccion relativa de CER | 0,00 % | +5,56 % | IC bootstrap del 10k cluster: [+2,93 %, +9,89 %] |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales, ya que el modelo esta especializado en correccion de OCR. Tampoco se ofrecen comparativas contra otros restauradores de errores OCR.

## Requisitos de hardware

- La variante CTranslate2 INT8 ocupa 286 MB en disco y esta disenada para inferencia en CPU, por lo que cabe en practicamente cualquier maquina con memoria suficiente para el modelo mas los buffers.
- La variante safetensors del repositorio (1,5 GB) puede cargarse con Transformers en GPU de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090 o superiores sin problema, al ser un modelo ByT5-small.
- Para procesamiento por lotes en produccion son adecuadas GPU como A100 o H100 si se busca alto throughput, aunque el autor recomienda la ruta CTranslate2 INT8 para CPU.
- Opciones de despliegue: Transformers con `AutoModelForSeq2SeqLM` (ejemplo oficial para inferencia standalone), CTranslate2 con la pipeline `DuckerOCRPipeline`, y cualquier servidor compatible con modelos seq2seq (por ejemplo, TGI, aunque no consta soporte explicito). No se menciona soporte de llama.cpp ni Ollama, ya que no es un modelo GGUF.
- Latencia y throughput estimados: no disponibles; la model card no publica cifras de tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuckerOCR-Thai-Restore | ByT5-small (tamano exacto no disponible) | no disponible | Restauracion de errores OCR tailandes | Apache 2.0 | Hugging Face |
| Typhoon Vision | no disponible | no disponible | OCR y vision tailandesa | no disponible en esta ficha | citado por el autor como fuente de errores |
| Tesseract 5 (OCR tailandes) | no aplica (motor clasico) | no aplica | OCR de imagenes a texto | Apache 2.0 | software libre |
| EasyOCR | no aplica (motor de vision) | no aplica | OCR multilingue de imagenes | Apache 2.0 | software libre |

Los modelos comparados son motores de OCR, no restauradores de texto, por lo que la comparacion directa no es posible. No se han identificado en la informacion proporcionada otros modelos de restauracion de errores OCR especificos para tailandes. El autor disena el modelo para usarse en combinacion con Tesseract 5, EasyOCR, OpenThaiOCR o Typhoon Vision, no como alternativa a ellos.

## Limitaciones y advertencias

- No adivina digitos: si el OCR previo leyo mal una cifra, el modelo la conserva tal cual. Los errores numericos deben corregirse con otra estrategia.
- No es un OCR: no acepta imagenes ni PDF. Requiere texto ya extraido.
- No reconstruye texto con mas del 45 % de corrupcion; en esos casos devuelve la entrada intacta por diseno.
- No traduce, no parafrasea ni moderniza el registro del original.
- Fuera de alcance el tailandes antiguo, el pali, el sanscrito y la escritura Khom.
- La evaluation del DPR del 100 % y la reduccion de CER dependen de la combinacion con la pipeline unificada y la mascara determinista de numeros; el uso standalone con Transformers no garantiza por si solo esos numeros.
- La evaluacion se basa en 569 lineas y 78 lineas holdout, un tamano pequeno que limita la generalizacion a dominios muy distintos de los documentos financieros y legales evaluados.
- El modelo esta especificamente calibrado para tailandes central moderno de ambito legal, financiero y empresarial; otros dominios pueden tener tasas de sobrecorreccion diferentes a la publicada.
- No se publican detalles de sesgos conocidos ni de riesgos de alucinacion fuera del mecanismo de fallback.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales; se recomienda conservar el aviso de licencia y la atribucion al autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DuckerMaster/DuckerOCR-Thai-Restore
- Dataset derivado: https://huggingface.co/datasets/DuckerMaster/Thai-OCR-Error
- Repositorio y pipeline: no disponible en la informacion proporcionada (la model card menciona `src/pipeline.py`, pero no publica URL)
- Paper o blog tecnico: no disponible
- Demo: no disponible
