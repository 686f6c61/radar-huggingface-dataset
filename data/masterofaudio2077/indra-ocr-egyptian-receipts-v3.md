# masterofaudio2077/indra-ocr-egyptian-receipts-v3

## Resumen

indra-ocr-egyptian-receipts-v3 es un ajuste fino del modelo de reconocimiento óptico de caracteres (OCR) datalab-to/indra-ocr, especializado en la lectura de recibos y tickets de compra egipcios con texto mixto árabe-inglés. Lo desarrolla el usuario masterofaudio2077 y resuelve un problema concreto: los modelos OCR genéricos rinden mal sobre documentos comerciales egipcios, con tipografías degradadas, columnas numéricas y escritura árabe de derecha a izquierda mezclada con importes en caracteres latinos.

El modelo base indra-ocr se distribuye únicamente como grafos ONNX sin código de entrenamiento público. El autor reconstruyó en PyTorch los reconocedores de línea (`rec.onnx` para latín, `rec_rtl.onnx` para árabe/hebreo) y el enrutador de escritura (`script.onnx`), verificó la réplica capa por capa contra los grafos ONNX originales (desviación máxima de ~5e-05), los ajustó con CTC sobre un dataset sintético y volvió a escribir los pesos en los grafos ONNX originales. El resultado es un directorio de modelo intercambiable (drop-in) para el pipeline indra-ocr sin modificar.

El modelo es muy pequeño (1.250.566 parámetros, repo de 0,1 GB) y está pensado para inferencia en el borde (edge AI), lo que lo hace desplegable en dispositivos de bajos recursos. La relevancia actual radica en la mejora sustancial del CER en la rama árabe (de 0,3291 a 0,0716 en línea) manteniendo la compatibilidad total con el pipeline original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional recurrente (CNN + CTC) para reconocimiento de líneas de texto; pipeline OCR con detector, enrutador de escritura y reconocedores |
| Parámetros totales | 1.250.566 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa recortes de línea de altura fija y anchura variable, ejemplo de 256 px) |
| Tipos de cuantización | no disponible (se distribuyen pesos ONNX y safetensors en precisión original) |
| Idiomas soportados | árabe (ar), inglés (en) |
| Licencia | modified-openrail-m (la model card declara también apache-2.0 en el frontmatter; discrepancia a verificar) |
| Formato de pesos | ONNX (grafo completo drop-in en la raíz) y safetensors (pesos PyTorch en `pytorch/`) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de líneas de texto basado en CTC con una cola de decodificación CTC fusionada que se mantiene intacta respecto al modelo base. El pipeline completo consta de un detector de cajas de texto, un enrutador de escritura (`script.onnx`) que decide si una línea va al reconocedor latino (`rec.onnx`) o al árabe/hebreo (`rec_rtl.onnx`), y los reconocedores propiamente dichos. La entrada de cada reconocedor es un recorte de línea en escala de grises con forma `[B, 1, H, W]`.

El ajuste fino se realizó sobre el dataset sintético `masterofaudio2077/egyptian-receipts-ocr` (recibos egipcios sintéticos en árabe e inglés). Los reconocedores se entrenaron con pérdida CTC, optimizador Lion con learning rate pequeño, BatchNorm congelado, aumento de datos, guarda de divergencia y un schedule de warmup → constante → decaimiento lineal. El enrutador se entrenó con entropía cruzada sobre objetivos derivados del texto. La innovación técnica destacable es la reconstrucción verificada del grafo en PyTorch y la reinserción de los pesos ajustados en los grafos ONNX originales, lo que permite usar el modelo como reemplazo directo sin tocar el pipeline.

## Capacidades

- Reconocimiento OCR de líneas de texto en árabe e inglés sobre imágenes de recibos y tickets.
- Detección y ordenación de líneas de texto en página completa mediante el pipeline indra-ocr.
- Enrutamiento automático de escritura: distingue líneas árabes de latinas para enviarlas al reconocedor adecuado (mejora del 73,4 % al 98,6 % de acierto en líneas árabes).
- Lectura de importes numéricos y columnas de totales, descuentos, impuestos y servicio.
- Inferencia en el borde (edge AI) gracias a su tamaño reducido.
- Salida con cajas delimitadoras (`box`), confianza (`conf`) y texto por línea.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión general, audio o thinking mode: no disponible (es un OCR especializado, no un modelo multimodal general).

## Casos de uso

- Digitalización de tickets de restaurante egipcios: el modelo lee nombres de platos en árabe y totales en inglés, adecuado por su ajuste específico sobre recibos egipcios y su manejo de texto mixto.
- Automatización contable de gastos: extracción de importes, impuestos y descuentos de recibos para sistemas de contabilidad, aprovechando la lectura exacta de columnas numéricas observada en las muestras.
- Procesamiento en dispositivos de borde: al tener 1,25 M de parámetros y 0,1 GB, puede ejecutarse en terminales punto de venta o móviles sin GPU dedicada.
- Integración en pipelines OCR existentes: al ser un directorio drop-in para indra-ocr, se sustituye el modelo sin cambiar el código de integración.
- Extracción de datos de facturas de comercio minorista en Egipto: lectura de líneas de artículos y precios para sistemas de gestión de inventario.
- Preprocesado para motores de búsqueda o archivo documental: conversión de fotografías de recibos a texto indexable, incluyendo fotos reales de teléfono (el autor reporta resultados sobre una foto real).
- Validación de calidad de OCR en producción: uso del CER por línea y por página para monitorizar la degradación del reconocimiento sobre dominios concretos.

## Benchmarks y rendimiento

CER (tasa de error de caracteres), menor es mejor. CER de línea sobre recortes de validación; CER de página sobre recibos completos a través del pipeline.

| Reconocedor | CER de línea base | CER de línea ajustado |
|---|---|---|
| `rec_rtl.onnx` | 0,3291 | 0,0716 |

| CER de página (validación) | Valor |
|---|---|
| Modelo base | 0,4249 |
| Ajustado | 0,3568 |

| CER de página (test) | Valor |
|---|---|
| Modelo base | 0,3855 (mediana 0,3651) |
| Ajustado | 0,3282 (mediana 0,2950) |
| Mejora | 0,0573 |

Sobre 150 recibos de test: mejoró 134, empeoró 12, sin cambios 4; tasa de coincidencia exacta 0,00 % → 0,00 %.

| CER de página del lado del reconocedor (cajas GT, validación) | CER de página | CER de línea |
|---|---|---|
| Stock (sin superposición) | 0,4570 | 0,4764 |
| Solo enrutador (superpuesto: script) | 0,4229 | 0,4208 |
| Ajustado (superpuesto: script, rec_rtl) | 0,2704 | 0,2161 |

Enrutador de escritura: líneas con letras árabes enviadas a `rtl` 73,4 % (stock) → 98,6 % (ajustado), sobre líneas de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; con 1,25 M de parámetros el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, iGPU y GPUs de gama baja (GTX 1050, RTX 3050) y en dispositivos de borde.
- Cabe en cualquier GPU consumer; también en Raspberry Pi y móviles mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (formato principal), pipeline `indra-ocr` en Python, PyTorch para los pesos safetensors.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indra-ocr-egyptian-receipts-v3 | 1,25 M | no disponible | ar, en | modified-openrail-m | Hugging Face |
| datalab-to/indra-ocr (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Tesseract OCR | no disponible | no disponible | multilingüe | Apache 2.0 | open source |
| PaddleOCR | no disponible | no disponible | multilingüe | Apache 2.0 | open source |

No se dispone de datos de benchmarks comparativos con Tesseract o PaddleOCR en la información proporcionada; la comparación se limita a la del modelo base indra-ocr, donde el ajuste mejora el CER de página de 0,3855 a 0,3282 en test.

## Limitaciones y advertencias

- El ajuste se realizó sobre datos sintéticos de recibos egipcios; el rendimiento sobre documentos reales de otros dominios o países puede degradarse.
- La tasa de coincidencia exacta se mantiene en 0,00 %, por lo que ninguna página de test se transcribe perfectamente; el modelo comete errores residuales.
- En la muestra de foto real el modelo añade marcas espurias (por ejemplo, `٠` tras nombres de artículos y una línea falsa `ل ١`), lo que indica ruido en la salida.
- El CER de página en la foto real es alto (0,779 base vs 0,743 ajustado) porque las columnas del recibo se dividen en muchas líneas; el modelo no resuelve bien la estructura tabular.
- Sesgos conocidos: no disponibles explícitamente; al entrenarse con datos sintéticos egipcios puede tener sesgo hacia ese formato y tipografía.
- Riesgo de alucinación en OCR: puede generar caracteres o líneas que no existen en la imagen, como muestran las marcas espurias.
- Limitación de idioma: solo árabe e inglés; no cubre otras escrituras.
- Discrepancia de licencia: el frontmatter declara apache-2.0 y la licencia indicada es modified-openrail-m; debe verificarse antes de uso comercial.
- El modelo base no publica código de entrenamiento; la réplica en PyTorch es una reconstrucción verificada, no el código original, lo que puede introducir diferencias sutiles.
- Es un OCR especializado, no un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterofaudio2077/indra-ocr-egyptian-receipts-v3
- Modelo base: https://huggingface.co/datalab-to/indra-ocr
- Dataset: https://huggingface.co/datasets/masterofaudio2077/egyptian-receipts-ocr
- Notebook de tutorial (Kaggle): https://www.kaggle.com/code/yassienwasfy/receipts-arabic-egy-ocr-running-on-edge-ai
