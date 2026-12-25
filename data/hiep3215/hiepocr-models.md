# Hiep3215/HiepOCR-models

## Resumen

HiepOCR es un motor de digitalizacion e inteligencia documental para vietnamita, desarrollado por el usuario Hiep3215 y publicado bajo licencia Apache-2.0. No es un modelo unico, sino un conjunto de pesos y componentes (OCR impreso, reconocimiento de escritura manuscrita o HTR, detector de sellos rojos y tinta azul, y un razonador multimodal de documentos) empaquetados como un repositorio de modelos para la libreria `hiepocr`, instalable via pip. El repositorio ocupa 3,5 GB y los metadatos del Hub declaran 3.396.030.464 parametros en los pesos completos.

El problema que resuelve es la digitalizacion de documentos administrativos, recibos, contratos y tarjetas de identidad vietnamitas con alta fidelidad en diacriticos, funcionando 100 % en local y sin entrenamiento por formulario. Incluye un enrutador inteligente de PDF que distingue paginas nacidas digitales (extraccion vectorial sin OCR) de escaneos, detecta capas OCR corruptas embebidas y marca revisiones humanas cuando hay solapamiento de sellos rojos o tinta azul manuscrita.

Es relevante ahora porque propone una alternativa offline a los VLM en la nube para extraccion estructurada de documentos, con verificacion anti-alucinacion mediante evidencia (`source_lines` y `grounded`) y un razonador de 3B que cabe en 6 GB de VRAM. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un proyecto muy reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM para documentos (razonador HiepOCR-3B-v74) mas pipeline OCR/HTR basado en ONNX Runtime; arquitectura interna del backbone no disponible |
| Parametros totales | 3.396.030.464 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (formato citado en tags); cuantizaciones concretas no disponibles |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, GGUF (tambien safetensors segun metadatos del Hub) |

## Arquitectura y entrenamiento

La model card describe una arquitectura por etapas. La etapa 0 es un enrutador de PDF que analiza la cobertura de imagen y puntua la calidad del texto vietnamita embebido (`score_vietnamese_text_quality`); clasifica cada pagina como en blanco, nacida digital o escaneo. La etapa 1 es un motor OCR hibrido por lotes con deteccion de cajas de linea de texto, recorte de margenes de tinta, division de lineas largas por espacios en blanco, batching de encoder en GPU por cubetas de anchura y enrutado automatico de tinta azul o baja confianza hacia un modelo HTR vietnamita afinado. Sobre ese pipeline se situa un razonador de documentos y verificador de recortes VLM (`HiepOCR-3B-v74`) capaz de extraer esquemas sin entrenamiento especifico y de comprobar la evidencia de cada campo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones como decodificacion especulativa o atencion lineal. La model card menciona deteccion de solapamiento de sellos rojos y tinta azul, asi como deteccion de OCR embebido corrupto, como componentes diferenciales, pero no detalla su implementacion ni su entrenamiento. Tampoco se especifica la etiqueta de razonamiento ni un modo de pensamiento explicito.

## Capacidades

- OCR de texto impreso en vietnamita con ajuste especifico para diacriticos.
- Reconocimiento de escritura manuscrita vietnamita (HTR) afinado, con enrutado automatico cuando se detecta tinta azul o baja confianza.
- Enrutado inteligente de PDF: extraccion vectorial de paginas nacidas digitales sin OCR y renderizado de escaneos a 150-180 DPI.
- Deteccion de OCR embebido corrupto en PDF y descarte automatico de esa capa.
- Deteccion de solapamiento de sellos rojos y de tinta azul manuscrita, con marca `needs_review`.
- Extraccion estructurada de esquemas (JSON) sin entrenamiento por formulario, mediante el razonador de documentos.
- Verificacion anti-alucinacion con `source_lines` y campo `grounded`.
- Recorte y division de lineas manuscritas largas.
- Procesamiento 100 % offline y on-premise, con ejecucion automatica en GPU o CPU.
- Capacidades multilingues limitadas a vietnamita e ingles.
- No se documentan capacidades de tool calling, agentes, vision general fuera de documentos, audio ni matematicas.

## Casos de uso

- Digitalizacion de documentos administrativos vietnamitas: el enrutador de PDF separa paginas nacidas digitales de escaneos y el motor OCR reconstruye la rejilla de texto conservando espacios y cifras monetarias; la deteccion de sellos rojos marca `needs_review` para revision humana.
- Extraccion de campos de tarjetas de identidad (CCCD): la model card muestra un caso con 7 de 7 campos aceptados, lo que permite alimentar sistemas de KYC o registro de clientes sin entrenar un modelo por formulario.
- Procesamiento de recibos termicos de movil: el ejemplo con el dataset `mcocr` de Hugging Face demuestra extraccion de lineas y cajas sobre imagenes de baja calidad, util para contabilidad o gastos.
- Reconocimiento de manuscritos en notificaciones y decisiones: el caso `TB 332/TB-BDLCI` muestra extraccion de un numero manuscrito en tinta azul con marca de revision, adecuado para flujos de archivo con validacion posterior.
- Extraccion de clausulas legales y bases normativas: en la decision `QD 407/QD-BDLCI` se extraen `can_cu`, clausulas `Dieu 1-4`, `noi_nhan` y `nguoi_ky`, util para sistemas de gestion documental legal.
- Despliegue en equipos con GPU de consumo: el razonador de 3B y el pipeline ONNX caben en 6 GB de VRAM (RTX 3050), lo que permite digitalizacion en oficina o en el borde sin enviar documentos a la nube.
- Verificacion de calidad de digitalizaciones masivas: `score_vietnamese_text_quality` y las marcas `needs_review` permiten priorizar que paginas requieren revision manual en un archivo escaneado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos ilustrativos de ejecucion: en una NVIDIA RTX 3050 de 6 GB, el caso `TB 332/TB-BDLCI` completo se proceso en 6,05 s; las paginas en blanco se omiten en menos de 1 ms y las paginas nacidas digitales se extraen con 0 ms de OCR. No hay cifras de precision, recall ni comparativas cuantitativas con Tesseract, EasyOCR o PaddleOCR mas alla de la tabla cualitativa de la propia model card.

## Requisitos de hardware

- VRAM estimada: el razonador `HiepOCR-3B-v74` esta disenado para 6 GB de VRAM; el pipeline OCR/HTR en ONNX Runtime puede ejecutarse en CPU o GPU segun disponibilidad.
- GPU recomendadas: la model card cita una NVIDIA RTX 3050 de 6 GB como referencia funcional; no se indican requisitos para A100, H100 ni otras GPU de datacenter.
- GPU de consumo: si cabe en GPUs de 6 GB o mas; no se especifica el comportamiento en GPUs de menor VRAM.
- Opciones de despliegue: libreria `hiepocr` via `pip install "hiepocr[all]"`, ONNX Runtime con seleccion automatica de GPU o CPU; los pesos GGUF permiten despliegue con runtimes compatibles, aunque no se detallan instrucciones para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: 6,05 s por documento en RTX 3050 para el caso de ejemplo; no se publican cifras de throughput por pagina ni de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiepOCR | 3.396.030.464 (pesos completos) | no disponible | OCR/HTR vietnamita + razonador VLM de documentos | Apache-2.0 | Hub de Hugging Face y PyPI |
| Tesseract | no aplica | no aplica | OCR clasico | Apache-2.0 | Amplia |
| EasyOCR | no disponible | no aplica | OCR multilingue | Apache-2.0 | Amplia |
| PaddleOCR | no disponible | no aplica | OCR multilingue | Apache-2.0 | Amplia |

La model card incluye una comparativa cualitativa frente a Tesseract, EasyOCR, PaddleOCR, pipelines YOLO + OCR por formulario y VLM en la nube. Las diferencias que reclama son el ajuste a diacriticos vietnamitas, el enrutado de PDF nacido digital, la deteccion de OCR corrupto, el aviso de solapamiento de sellos rojos, el enrutado de tinta azul y la verificacion de evidencia. No hay numeros de rendimiento que respalden esa comparativa en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta evaluacion de sesgos ni de robustez fuera de los ejemplos mostrados.
- Riesgo de alucinacion: el proyecto incluye verificacion con `source_lines` y `grounded`, pero no se publican tasas de error ni evaluaciones independientes; el razonador de 3B puede producir extracciones erroneas en documentos degradados.
- Limitaciones de contexto e idioma: solo vietnamita e ingles; la longitud de contexto no esta documentada, lo que impide estimar el manejo de documentos muy largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantia; no se indican restricciones adicionales.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia, por lo que no hay validacion de la comunidad; la arquitectura interna del modelo y los datos de entrenamiento no estan documentados; las cifras de rendimiento proceden de ejemplos de la propia model card; la dependencia de la libreria `hiepocr` y de ONNX Runtime debe verificarse en el entorno de despliegue.
- Los ejemplos visuales de la model card son ilustrativos y no constituyen una evaluacion reproducible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hiep3215/HiepOCR-models
- Paquete en PyPI: https://pypi.org/project/hiepocr/
- Imagen de ejemplo `tb332_recognized_preview.png`: https://huggingface.co/Hiep3215/HiepOCR-models/resolve/main/assets/tb332_recognized_preview.png
- Imagen de ejemplo `qd407_bbox_preview.png`: https://huggingface.co/Hiep3215/HiepOCR-models/resolve/main/assets/qd407_bbox_preview.png
- Imagen de ejemplo `cccd_recognized.png`: https://huggingface.co/Hiep3215/HiepOCR-models/resolve/main/assets/cccd_recognized.png
- Imagen de ejemplo `receipt_hf_recognized.png`: https://huggingface.co/Hiep3215/HiepOCR-models/resolve/main/assets/receipt_hf_recognized.png
