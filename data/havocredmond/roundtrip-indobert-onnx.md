# havocredmond/roundtrip-indobert-onnx

## Resumen
Roundtrip IndoBERT v3 (experimental) es un clasificador de texto en indonesio exportado a ONNX, derivado de indolem/indobert-base-uncased a traves de PlatinaSB/indobert-ai-text-classification. Lo publica el usuario havocredmond como un modelo de la libreria transformers con pipeline de text-classification, pensado para experimentar con la deteccion de texto generado por IA en indonesio. El repo ocupa 0,3 GB y se distribuye bajo licencia MIT.

El modelo incorpora un mecanismo de agregacion por secciones a nivel de documento: la puntuacion final no se obtiene solo del clasificador lineal sobre el texto, sino que requiere aplicar ese clasificador a las probabilidades a nivel de documento y a estadisticos (media, minimo, maximo y desviacion tipica poblacional) de las probabilidades de los bloques de frases, en orden de etiqueta, y aplicar un unico softmax a los tres logits resultantes. Ademas, debe aplicarse una temperatura configurada antes del softmax.

Es relevante ahora porque los clasificadores de deteccion de texto IA en lenguas no inglesas siguen siendo escasos y experimentales; este modelo es un ejemplo temprano en indonesio, con advertencias explicitas del autor de que las puntuaciones no pueden establecer autoria. Su uso practico esta limitado a investigacion y pruebas de concepto, no a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (IndoBERT base, no disponible el detalle exacto de capas) |
| Parametros totales | no disponible (derivado de IndoBERT base no uncased; peso del repo: 0,3 GB en ONNX) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX; no se indica cuantizacion) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | ONNX (exportado a partir de transformers) |

## Arquitectura y entrenamiento
El modelo se basa en un encoder BERT (IndoBERT base no uncased) y se exporta a formato ONNX para inferencia. El clasificador combina dos niveles: un clasificador lineal a nivel de documento y una agregacion de probabilidades por bloques de frases (media, minimo, maximo y desviacion tipica poblacional), cuyos tres logits se combinan y pasan por un unico softmax. El autor indica que debe aplicarse roundtrip_temperature antes del softmax y que roundtrip_sections es necesario en config.json para calcular la puntuacion final del documento.

Los datos de entrenamiento se derivan de PlatinaSB/indobert-ai-text-classification, con la porcion indonesia de d0rj/SemEval2024-task8 (Wang et al., 2024) y shouwiku/detectai-indonesian (Kusuma, 2026). Los ejemplos mixtos son combinaciones sinteticas de frases humanas y generadas. No se especifica el numero de tokens totales, la composicion exacta del dataset, ni si hubo RLHF, DPO o fine-tuning adicional; tampoco se documenta el procedimiento de calibracion del roundtrip.

## Capacidades
- Clasificacion de texto en indonesio en modo binario o multiclass segun las etiquetas del entrenamiento (no se listan las clases explicitas).
- Deteccion de texto generado por IA frente a texto humano en indonesio, con las salvedades de calibracion indicadas.
- Agregacion de puntuaciones por bloques de frases para producir una puntuacion de documento.
- Inferencia mediante ONNX Runtime y la libreria transformers.
- No se indican capacidades de generacion, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de pensamiento.

## Casos de uso
- Deteccion de textos generados por IA en indonesio en entornos de investigacion: el modelo puede clasificar fragmentos y agregar las probabilidades por bloques para ofrecer una probabilidad a nivel de documento, siempre bajo la advertencia de que la puntuacion no establece autoria.
- Monitorizacion de contenido en foros y redes sociales indonesias: se puede ejecutar en ONNX Runtime en el servidor para clasificar publicaciones como candidatas a revision humana.
- Filtrado de corpus para proyectos de NLP: el clasificador puede marcar documentos sospechosos de haber sido generados automaticamente antes de construir datasets de entrenamiento o para analisis de procedencia.
- Investigacion en deteccion multilingue: como ejemplo de mecanismo de agregacion roundtrip con estadisticos de probabilidades por bloques, util para comparar metodos de calibracion.
- Evaluacion del sesgo y la calibracion de clasificadores en indonesio: el modelo permite medir tasas de falsos positivos y falsos negativos frente a textos humanos reales.
- Prototipado en aplicaciones educativas o editoriales: clasificar ensayos o articulos en indonesio como preseñal para revision, no como veredicto.
- Integracion en pipelines de moderacion: el formato ONNX permite desplegar el clasificador junto con otras herramientas en un flujo de moderacion con umbrales configurados por temperatura.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el repo pesa 0,3 GB, por lo que la inferencia en FP32/ONNX puede ejecutarse en CPU con memoria RAM inferior a 1 GB; en GPU la huella sera minima.
- GPU recomendadas: no disponible (cualquier GPU consumer puede ejecutarlo en ONNX Runtime; no se especifica).
- Cabe en GPU consumer: si, practicamente cualquier GPU moderna.
- Opciones de despliegue: ONNX Runtime y transformers; no se documentan vLLM, llama.cpp, Ollama ni TGI (al ser un clasificador BERT ONNX, no son aplicables directamente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roundtrip IndoBERT v3 (este modelo) | no disponible (repo 0,3 GB ONNX) | no disponible | no disponible | MIT | Hugging Face |
| PlatinaSB/indobert-ai-text-classification | no disponible | no disponible | no disponible | no disponible | Hugging Face (base citado) |
| shouwiku/detectai-indonesian | no disponible | no disponible | no disponible | no disponible | Hugging Face (base citado) |
| indolem/indobert-base-uncased | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

Comparativa limitada: no se dispone de datos de parametros, contexto ni benchmark de los modelos citados en la informacion proporcionada.

## Limitaciones y advertencias
- El autor advierte explicitamente de que "las puntuaciones no pueden establecer autoria"; el modelo no debe usarse como prueba de autoria ni en contextos academicos o disciplinarios.
- La puntuacion del documento requiere aplicar correctamente el clasificador lineal a las probabilidades y estadisticos en el orden de etiqueta, aplicar softmax una sola vez y usar roundtrip_temperature; una implementacion incorrecta invalida el resultado.
- Es un modelo "experimental" (v3) segun la model card; no hay validacion publicada ni benchmarks reportados.
- Solo cubre indonesio; no se declara cobertura de otros idiomas.
- Los ejemplos mixtos son sinteticos, lo que puede introducir artefactos no representativos de texto real.
- Riesgo de sesgo y de alucinacion de etiquetas: no se documenta analisis de sesgo ni de calibracion fuera del procedimiento indicado.
- Licencia MIT: permite uso comercial, pero las condiciones y procedencia de los datos de entrenamiento (SemEval2024-task8 y detectai-indonesian) conviene revisarlas en SOURCE.md, LICENSE.txt y DETECTAI.md antes de produccion.
- No se documentan los parametros, la longitud maxima de secuencia ni las clases de salida, lo que dificulta la integracion sin inspeccionar config.json.

## Enlaces
- Hugging Face: https://huggingface.co/havocredmond/roundtrip-indobert-onnx
- Modelo base: https://huggingface.co/indolem/indobert-base-uncased
- Modelo intermedio citado: PlatinaSB/indobert-ai-text-classification (no disponible URL exacta en la informacion)
- Dataset citado: d0rj/SemEval2024-task8 y shouwiku/detectai-indonesian (no disponible URL exacta en la informacion)
- Referencias en la model card: Wang et al., 2024; Kusuma, 2026 (sin enlaces directos)
