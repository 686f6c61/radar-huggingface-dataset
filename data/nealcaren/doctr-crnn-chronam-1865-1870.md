# NealCaren/doctr-crnn-chronam-1865-1870

## Resumen

El modelo `doctr-crnn-chronam-1865-1870`, publicado por el usuario NealCaren en Hugging Face, es un reconocedor de palabras (word recognizer) basado en docTR y especializado en prensa estadounidense del siglo XIX. Se trata de un `crnn_vgg16_bn` de docTR afinado sobre 194.000 imágenes de palabras procedentes de páginas de Chronicling America impresas entre 1865 y 1870, con etiquetas generadas por GLM-OCR en lugar del OCR de la Library of Congress.

El modelo resuelve un problema concreto de los proyectos de digitalización histórica: la geometría de palabras en páginas de periódico antiguo, donde los OCR comerciales o genéricos fallan con frecuencia debido al tipo de letra, la tinta y el papel de la época. Al mejorar la lectura exacta de palabras, permite anclar con mayor fiabilidad las cajas de palabra detectadas por docTR y colocar correctamente el texto reconocido por un lector de regiones como GLM-OCR.

Es relevante ahora porque los pipelines de OCR histórico (como `newspaper-ocr`) combinan detectores, lectores de región y geometría de palabras, y necesitan reconocedores especializados que funcionen bien con material de archivo. El modelo se distribuye con licencia Apache 2.0, en formato docTR Hub (`config.json` y `pytorch_model.bin`), con un tamaño de repositorio de 0,1 GB, y declara soporte para inglés, alemán y español.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con backbone VGG16 + BatchNorm (`crnn_vgg16_bn` de docTR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de imagen a texto, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, es |
| Licencia | apache-2.0 |
| Formato de pesos | `pytorch_model.bin` y `config.json` en formato docTR Hub |

## Arquitectura y entrenamiento

El modelo parte del `crnn_vgg16_bn` preentrenado de docTR (python-doctr 1.2.0) y se afina durante 15 épocas con batch 256, AdamW con schedule one-cycle que alcanza un pico de 3e-4, weight decay 1e-4 y precisión bf16, sobre una única GPU L40S (aproximadamente 45 segundos por época). El vocabulario amplía el vocabulario francés de docTR con caracteres adicionales: fracciones (`½ ¼ ¾ ⅓ ⅔ ⅛`), signos (`§ ¶ † ‡ — –`), letras históricas (`ſ æ œ Æ Œ`), diacríticos alemanes y españoles (`ä ö Ä Ö ß á í ó ú ñ Á Í Ó Ú Ñ ¿ ¡`) y comillas tipográficas. Las filas de salida de los caracteres compartidos con el vocabulario preentrenado, junto con el blank de CTC, conservan sus pesos originales.

Los datos de entrenamiento provienen de 518 páginas de Chronicling America impresas entre 1865 y 1870, de unas 58 cabeceras en unos 25 estados y territorios (incluidos DC, Puerto Rico y las Islas Vírgenes). Las etiquetas son las transcripciones de GLM-OCR (`zai-org/GLM-OCR`) colocadas sobre las cajas de palabra ALTO de la Library of Congress. Una palabra se considera etiqueta cuando su caja es fiable: o bien LoC la leyó igual que GLM-OCR (ancla), o bien se sitúa entre anclas en una caja cuyas dimensiones encajan con la palabra. Cada caja se ajusta a la tinta mediante umbralización de Otsu y se recorta como crop de contexto, con padding de 3 px en validación y de 0 a 6 px aleatorios en entrenamiento.

El conjunto total de crops es de 226.156: 96.690 mal leídos por el OCR de LoC, 77.700 leídos correctamente por LoC y 51.766 palabras cortas, con un máximo de 500 por página. La partición se hizo por cabecera: 193.905 crops de entrenamiento, 14.837 de validación y 17.414 de test. El preprocesado de reconocimiento es el propio de docTR (relación de aspecto conservada, padding a 32 × 128), con aumentación de datos orientada a prensa antigua: contraste, gamma, sangrado de tinta, tinte de papel, grano, desenfoque y artefactos JPEG.

## Capacidades

- Reconocimiento de palabras individuales en imágenes de prensa histórica (1865–1870) mediante docTR.
- Lectura de texto impreso con tipografías y condiciones de impresión del siglo XIX.
- Soporte de caracteres especiales históricos y de Europa occidental (fracciones, ligaduras, diacríticos).
- Integración en pipelines de geometría de palabras (`newspaper-ocr`) para anclar cajas de palabra detectadas.
- Uso directo con docTR 1.2.0 mediante `from_hub` y `ocr_predictor`.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de agente; es un modelo de visión para OCR, no un modelo de lenguaje.
- Capacidades multilingües limitadas a los idiomas declarados (en, de, es) y al vocabulario extendido del reconocedor.

## Casos de uso

- Digitalización de archivos de prensa histórica: el modelo reconoce palabras en páginas de Chronicling America de 1865–1870 con un CER del 5,2 % en test, frente al 9,9 % del `crnn_vgg16_bn` preentrenado, lo que reduce la necesidad de corrección manual en proyectos de humanidades digitales.
- Mejora de la geometría de palabras en pipelines de OCR: al aumentar la tasa de anclas (66,5 % frente al 62,1 % del lector preentrenado en el conjunto de desarrollo E15), permite colocar más palabras ocultas en su caja verdadera (95,2 %) y reducir cajas demasiado cortas o anchas.
- Extracción de texto en periódicos con tinta y papel degradados: la aumentación de entrenamiento con sangrado, tinte de papel y grano hace al modelo más robusto frente a artefactos de escaneo que un reconocedor genérico.
- Procesamiento de palabras cortas y mal leídas por OCR previo: en palabras cortas del conjunto de test, el CER baja del 9,5 % al 2,3 % y la exactitud sube del 85,8 % al 96,6 %, lo que resulta útil para titulares, cifras y nombres breves.
- Integración en `newspaper-ocr` como reconocedor de palabras en ámbito de región: se configura con `DoctrWords(det_arch="fast_base", reco_arch="hf:NealCaren/doctr-crnn-chronam-1865-1870", scope="regions")` y se combina con un detector como `as_yolo` y un lector de regiones como `glm-ocr`.
- Uso como componente de OCR en docTR: mediante `from_hub("NealCaren/doctr-crnn-chronam-1865-1870")` y `ocr_predictor(det_arch="fast_base", reco_arch=reco, pretrained=True)` se puede desplegar en aplicaciones existentes de docTR sin cambiar el resto del pipeline.
- Evaluación comparativa de lectores OCR históricos: sirve como referencia afinada para medir la mejora de un pipeline frente al OCR de la Library of Congress o frente al reconocedor preentrenado de docTR en material de la misma época.

## Benchmarks y rendimiento

Resultados en imágenes de palabras retenidas (test: 17.414 imágenes; validación: 14.837), con partición por cabecera para que ningún título comparta datos entre conjuntos:

| Modelo | Test CER | Test palabras exactas | Validación CER | Validación palabras exactas |
|---|---:|---:|---:|---:|
| docTR `crnn_vgg16_bn` preentrenado | 9,9 % | 69,0 % | 10,9 % | 68,7 % |
| Este modelo | 5,2 % | 85,8 % | 5,8 % | 86,5 % |

Desglose por tipo de palabra en test:

| Tipo de palabra | n | CER preentrenado | CER este modelo | Exactas preentrenado | Exactas este modelo |
|---|---:|---:|---:|---:|---:|
| LoC la leyó como GLM-OCR | 6.000 | 4,4 % | 1,2 % | 79,3 % | 94,5 % |
| OCR de LoC mal leída | 7.414 | 13,9 % | 8,6 % | 51,5 % | 72,8 % |
| Palabras cortas | 4.000 | 9,5 % | 2,3 % | 85,8 % | 96,6 % |

Colocación de palabras (conjunto E15, 38 páginas de Chronicling America de 1865–1890, 5 cabeceras ajenas al entrenamiento; conjunto de desarrollo, no test limpio):

| Lector | Palabras leídas por GLM-OCR | Anclas | Palabras ocultas colocadas en su caja verdadera | Cajas demasiado cortas | Demasiado anchas |
|---|---:|---:|---:|---:|---:|
| Cajas ALTO de LoC | 56,2 % | 90,6 % | 4,9 % | 1,9 % | no disponible |
| docTR con lector preentrenado | 62,1 % | 95,3 % | 2,1 % | 1,4 % | no disponible |
| docTR con este lector | 66,5 % | 95,2 % | 1,9 % | 1,5 % | no disponible |

Nota: las métricas se miden contra las transcripciones de GLM-OCR, que son mejores que las de LoC pero contienen errores propios, por lo que la referencia no es perfecta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,1 GB y la arquitectura es un CRNN con backbone VGG16, por lo que el peso en memoria es reducido.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una L40S. Para inferencia, cualquier GPU con soporte PyTorch es suficiente según el tamaño del modelo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con suficiente memoria para el backbone VGG16 y el batch de inferencia; no se indican modelos concretos.
- Opciones de despliegue: docTR 1.2.0 (`from_hub`, `ocr_predictor`) y el paquete `newspaper-ocr` con el extra `words`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento (test CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`doctr-crnn-chronam-1865-1870`) | CRNN VGG16-BN afinado | no aplica | 5,2 % | Apache 2.0 | Hugging Face, docTR Hub |
| docTR `crnn_vgg16_bn` preentrenado | CRNN VGG16-BN | no aplica | 9,9 % | no disponible en la información | docTR |
| GLM-OCR (`zai-org/GLM-OCR`) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros reconocedores de palabras históricos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con páginas impresas entre 1865 y 1870; tipografías, maquetaciones y papel posteriores pueden dar resultados peores.
- Las etiquetas son transcripciones de GLM-OCR, con sus convenciones y sus errores; las métricas se miden contra una referencia imperfecta.
- Tiende a omitir puntuación final (coma o punto tras una palabra); el emparejamiento de palabras en `newspaper-ocr` ignora la puntuación, pero afecta si se usa el texto reconocido directamente.
- El conjunto E15 de 38 páginas se usó para elegir ajustes durante el trabajo, por lo que debe tratarse como conjunto de desarrollo y no como test limpio; la medida limpia es la del split de test.
- El modelo está pensado para reconocimiento de palabras, no para texto completo ni para razonamiento; no ofrece tool calling ni capacidades de agente.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes.
- Riesgo de alucinación en OCR: no aplica en el sentido de generación de lenguaje, pero sí existe riesgo de lecturas erróneas en palabras con caracteres fuera del vocabulario o con tinta deficiente.

## Enlaces

- Hugging Face: https://huggingface.co/NealCaren/doctr-crnn-chronam-1865-1870
- Repositorio `newspaper-ocr`: https://github.com/nealcaren/newspaper-ocr
- Receta de entrenamiento `training/doctr_words`: https://github.com/nealcaren/newspaper-ocr/tree/main/training/doctr_words
- GLM-OCR: https://huggingface.co/zai-org/GLM-OCR
