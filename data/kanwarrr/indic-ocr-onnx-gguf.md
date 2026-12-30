# kanwarrr/indic-ocr-onnx-gguf

## Resumen

IndicOCR ONNX/GGUF es una conversión de terceros del modelo IndicOCR de Bodhan AI / AI4Bharat, empaquetada en dos formatos que permiten ejecutarla sin PyTorch: un modelo de layout de documento en ONNX (para ONNX Runtime) y un reconocedor de bloques de texto en GGUF cuantizado a 8 bits (para llama.cpp). El modelo original resuelve el análisis y la transcripción de documentos con escrituras índicas, una tarea tradicionalmente cubierta por pipelines de OCR fragmentados en varias herramientas.

La conversión separa el proceso en dos piezas: IndicDocLayout localiza los bloques de una página de 1024x1024 píxeles y determina su orden de lectura; IndicBlockOCR lee el texto de cada bloque recortado y se sirve como modelo multimodal (requiere el fichero `mmproj` con la parte de imagen). El reconocedor conserva los pesos del modelo base con 766.562.112 parámetros en formato Q8_0.

Su relevancia es práctica: permite desplegar OCR para idiomas índicos en equipos convencionales mediante ONNX Runtime y llama.cpp, sin dependencias de PyTorch ni GPU dedicada. Es una conversión no oficial y no está respaldada por Bodhan AI ni AI4Bharat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo multimodal imagen-a-texto para OCR; el layout es un modelo de deteccion de bloques y orden de lectura) |
| Parametros totales | 766.562.112 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (reconocedor GGUF); layout en float32 |
| Idiomas soportados | No disponibles en la ficha del Hub; el nombre y las etiquetas indican escrituras indicas (multilingual, indic) |
| Licencia | Indic Open Model License 1.0 (license_name: indic-open-model-license-v1.0, license: other); el GGUF incluye LICENSE-Apache-2.0.txt como licencia upstream |
| Formato de pesos | ONNX (opset 18, pesos embebidos) y GGUF (modelo principal + mmproj) |

## Arquitectura y entrenamiento

El paquete combina dos componentes exportados del modelo base `bodhan-ai/indic-ocr` (revision `4dc2b074`): IndicDocLayout, exportado con PyTorch a ONNX opset 18 con los pesos incluidos y conservando solo las salidas necesarias para localizar bloques y calcular su orden de lectura (`logits`, `boxes`, `order_logits`), e IndicBlockOCR, un reconocedor multimodal que procesa un bloque de imagen y devuelve su texto. Los dos ficheros GGUF del reconocedor (`IndicBlockOCR-Q8_0.gguf` y `mmproj-IndicBlockOCR-Q8_0.gguf`) son copias sin modificar de `Hansda/indic-ocr-GGUF` (revision `086a07a5`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO. La conversión no aporta entrenamiento adicional: solo cambia el formato de exportación y cuantiza el reconocedor a 8 bits. El layout recibe una página RGB redimensionada a 1024x1024 normalizada a float32 en rango [0, 1]; el reconocedor se invoca bloque a bloque mediante `llama-server` con el fichero `mmproj` como proyector de imagen.

## Capacidades

- Detección de layout de página: localiza los bloques de contenido de una imagen de documento de 1024x1024 píxeles y estima su orden de lectura.
- Reconocimiento de texto (OCR) sobre bloques recortados de la página, con entrada de imagen y salida de texto.
- Procesamiento de documentos con escrituras índicas, según las etiquetas del modelo y del modelo base.
- Ejecución sin PyTorch: ONNX Runtime para el layout y llama.cpp para el reconocedor.
- Integración servida mediante `llama-server` con soporte de proyector multimodal (`--mmproj`).
- No se documentan tool calling, function calling, modo agente, razonamiento multi-paso ni otras capacidades adicionales en la información disponible.

## Casos de uso

- Digitalización de documentos administrativos en idiomas índicos: se ejecuta el modelo de layout sobre la página escaneada, se recortan los bloques detectados y se transcribe cada uno con `llama-server`, obteniendo texto estructurado por bloques en el orden de lectura estimado.
- Extracción de texto en entornos sin GPU ni PyTorch: al distribuirse en ONNX y GGUF, el pipeline completo se despliega en CPU con ONNX Runtime y llama.cpp, sin instalar el stack de PyTorch.
- Procesamiento por lotes de archivos PDF rasterizados: la separación layout/reconocedor permite paralelizar la detección de bloques y la transcripción de recortes de forma independiente.
- Integración en un servicio HTTP local: `llama-server` expone el reconocedor como API, y el modelo ONNX se llama desde Python, lo que facilita montar un microservicio de OCR interno.
- Preprocesado para motores de búsqueda o RAG sobre corpus documentales: la salida por bloques y con orden de lectura sirve como entrada a indexación y chunking.
- Verificación de integridad de artefactos en producción: el repositorio incluye `SHA256SUMS` con el checksum de cada fichero, utilizable en pipelines de despliegue para validar las descargas.
- Evaluación de OCR en un equipo de investigación: el formato Q8_0 reduce el espacio en disco (repositorio de 1,1 GB) y permite probar el reconocedor en un portátil antes de decidir un despliegue mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia aritmética, 766.562.112 parámetros en Q8_0 (aproximadamente 1 byte por parámetro) equivalen a unos 0,8 GB de pesos, más la sobrecarga del proyector de imagen (`mmproj`) y de las activaciones; el repositorio completo ocupa 1,1 GB.
- GPU recomendadas: no disponibles. El diseño (ONNX Runtime y llama.cpp) apunta a ejecución en CPU, por lo que no exige GPU dedicada.
- GPU de consumo: el reconocedor en Q8_0 es compatible con GPUs de consumo por tamaño de pesos, aunque no hay datos publicados de rendimiento ni de compatibilidad verificada.
- Opciones de despliegue: ONNX Runtime para `bodhan-indic-doc-layout.onnx`; `llama-server -m IndicBlockOCR-Q8_0.gguf --mmproj mmproj-IndicBlockOCR-Q8_0.gguf` para el reconocedor. No se documentan otros servidores (vLLM, TGI, Ollama).
- Latencia y throughput: no disponibles. El layout procesa páginas de 1024x1024 y el reconocedor trabaja bloque a bloque, lo que implica una llamada por bloque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanwarrr/indic-ocr-onnx-gguf (esta ficha) | 766.562.112 | No disponible | OCR índico en ONNX + GGUF (sin PyTorch) | Indic Open Model License 1.0 | Hugging Face, repo de 1,1 GB, 0 descargas |
| bodhan-ai/indic-ocr (modelo base) | No disponible | No disponible | IndicOCR original (Bodhan AI / AI4Bharat) | Indic Open Model License 1.0 | Hugging Face |
| Hansda/indic-ocr-GGUF | No disponible | No disponible | Conversión GGUF del reconocedor | No disponible (incluye LICENSE-Apache-2.0.txt) | Hugging Face, revision `086a07a5` |

## Limitaciones y advertencias

- Conversión de terceros: no está hecha ni respaldada por Bodhan AI ni AI4Bharat; los resultados pueden diferir de los del modelo original.
- Licencia: Indic Open Model License 1.0 con restricciones de uso; la model card pide leer expresamente la sección 10, que prohíbe determinados usos, entre ellos la vigilancia masiva. Revisar `LICENSE.md` antes de cualquier uso comercial o en producción.
- El layout solo conserva las salidas de detección de bloques y orden de lectura; el resto de salidas del modelo original no están disponibles en el ONNX exportado.
- La lista de etiquetas y la lógica para convertir `boxes` y `order_logits` en bloques ordenados está en el código del modelo original, no en este repositorio.
- El reconocedor se ejecuta bloque a bloque: la calidad final depende de la precisión del modelo de layout previo.
- Idiomas soportados no documentados de forma explícita en el repositorio; las etiquetas apuntan a escrituras índicas.
- Sesgos y riesgo de alucinación: no hay información publicada específica; al ser un OCR generativo, existe riesgo de transcripciones incorrectas en imágenes de baja calidad.
- Longitud de contexto no disponible, lo que impide fijar límites documentados para bloques de texto largos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kanwarrr/indic-ocr-onnx-gguf
- Modelo base IndicOCR: https://huggingface.co/bodhan-ai/indic-ocr
- Conversión GGUF de origen: https://huggingface.co/Hansda/indic-ocr-GGUF
