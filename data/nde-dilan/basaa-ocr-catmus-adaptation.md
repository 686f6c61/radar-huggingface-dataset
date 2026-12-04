# nde-dilan/basaa-ocr-catmus-adaptation

## Resumen

Bàsàá OCR — CATMuS-Print adaptation es un reconocedor de texto impreso experimental para el idioma bàsàà de Camerún (código `bas`, escritura latina), desarrollado por el usuario nde-dilan. Se trata de una adaptación del modelo base CATMuS-Print Large, obra de Simon Gabay, sobre imágenes sintéticas de texto bàsàà. El modelo se distribuye a través de la librería Kraken y resuelve una tarea de image-to-text: dado un recorte de línea de texto impreso, devuelve una hipótesis de transcripción.

El problema que aborda es la ausencia de herramientas OCR específicas para bàsàà, un idioma con marcas tonales y una ortografía que los motores OCR genéricos suelen degradar. La adaptación se realizó sobre un subconjunto de conveniencia de 1.000 pares de frases bàsàà/inglés procedentes del dataset `michsethowusu/english-basaa_sentence-pairs_mt560`, renderizados como imágenes sintéticas. El resultado es un modelo de investigación, no un producto listo para producción: el propio autor advierte de que las métricas proceden de datos sintéticos y no establecen un rendimiento real sobre escaneos o fotografías.

El paquete incluye código de inferencia que separa geométricamente las líneas horizontales y reconoce cada una con el modelo adaptado. No incorpora traducción ni generación de voz, y no se ha evaluado con imágenes reales de cámara. Su relevancia es acotada: sirve como punto de partida reproducible para quien quiera desarrollar flujos OCR en bàsàà, con la advertencia explícita de que la salida requiere revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CATMuS-Print Large (base Kraken), adaptada; reconocedor de lineas de texto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa recortes de linea, no secuencias largas) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en `model/basaa.pt`; artefacto CoreML `.mlmodel`) |
| Idiomas soportados | basaa (`bas`), escritura latina |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch state dictionary (`.pt`), CoreML (`.mlmodel`) |

## Arquitectura y entrenamiento

El modelo parte de CATMuS-Print Large, la arquitectura de reconocimiento de texto de Kraken, y se adapta mediante fine-tuning sobre imágenes sintéticas de líneas de texto bàsàà. El checkpoint distribuido (`model/basaa.pt`) es un state dictionary de PyTorch seleccionado en la época 3 según el CER de validación. El paquete incluye además el artefacto CoreML de la arquitectura base (`catmus-print-fondue-large.mlmodel`), que aporta la arquitectura y el códec de caracteres que Kraken necesita para decodificar.

El entrenamiento se realizó con imágenes renderizadas a partir de la columna `bas` del dataset de pares de frases bàsàà/inglés, usando solo un subconjunto de conveniencia de 1.000 registros (de los 27.771 pares reportados). No se documenta el número de tokens ni una fase de RLHF o DPO, algo esperable en un modelo OCR. El pipeline de inferencia incluye una segmentación geométrica de líneas horizontales (`segmentation.py`) que no constituye un modelo de layout documental general. El entorno de referencia fue Python 3.11.16, PyTorch 2.6.0+cu124, Kraken 6.0.3, Pillow 12.3.0 y NumPy 2.0.2, sobre una GPU NVIDIA RTX 3050 Laptop con 4 GB de VRAM.

## Capacidades

- Reconocimiento de texto impreso en bàsàà a partir de recortes de línea.
- Procesamiento de párrafos verticales de una sola columna mediante separación geométrica de líneas.
- Salida de transcripción con normalización Unicode NFC, conservando espacios, puntuación, mayúsculas y diacríticos (incluidas marcas tonales).
- Modo de salida JSON con cajas de línea, tiempos de ejecución y metadatos de layout (`--json`).
- Selección de dispositivo de ejecución (`--device cpu` o `--device cuda`).
- No soporta: texto manuscrito, layouts multiccolumna o tablas, páginas rotadas o muy inclinadas, texto solapado, traducción ni síntesis de voz.
- No realiza conversión entre ortografías históricas y modernas del bàsàà.

## Casos de uso

- Digitalización asistida de publicaciones impresas en bàsàà: el modelo transcribe recortes de línea de texto impreso vertical, útil para crear borradores de corpus que después se corrigen manualmente, dado que el autor lo plantea como herramienta de revisión y desarrollo.
- Investigación lingüística sobre corpus bàsàà: permite generar transcripciones preliminares de material impreso (predominantemente religioso en el subconjunto usado) para análisis posteriores, con revisión obligatoria de marcas tonales y nombres.
- Desarrollo de flujos OCR específicos: el paquete incluye `inference.py` y `segmentation.py` como referencia reproducible, de modo que un equipo puede extender el pipeline con su propia segmentación o preprocesado.
- Evaluación comparativa de motores OCR: sirve como línea base adaptada a bàsàà frente a motores genéricos, aunque sus métricas sintéticas no deben extrapolarse sin una evaluación propia.
- Prototipado en entornos con hardware modesto: el entrenamiento de referencia cupo en una RTX 3050 Laptop de 4 GB de VRAM, lo que sugiere que la inferencia es viable en equipos de consumo.
- Integración en herramientas de accesibilidad o archivo digital para textos bàsàà impresos: con la advertencia de que la salida es una hipótesis y no debe tratarse como autoritativa para nombres ni marcas tonales.
- Experimentación académica con adaptaciones de CATMuS-Print a lenguas de bajos recursos: el modelo documenta el proceso de adaptación y los checksums SHA-256 en `manifest.json`, lo que facilita reproducir o auditar el experimento.

## Benchmarks y rendimiento

| Split | Imagenes | CER | WER | Exact-line accuracy | Dominio |
|---|---:|---:|---:|---:|---|
| Validación | 368 | 0,00575 % | 0,0223 % | 99,73 % | Sintético |
| Test | 342 | 0,0364 % | 0,1641 % | 98,25 % | Sintético |

Las imágenes de test comprenden 171 cadenas de texto distintas renderizadas dos veces. Tanto validación como test proceden de un dataset sintético generado a partir de 1.000 pares de frases bàsàà/inglés obtenidos mediante el visor de datasets de Hugging Face; se trata de un subconjunto de conveniencia, predominantemente religioso, y no de una muestra aleatoria de los 27.771 pares reportados. Los registros no identifican grupos de publicación, por lo que se desconoce la independencia entre publicaciones. Las métricas usan puntos de código Unicode normalizados en NFC y conservan espacios, puntuación, mayúsculas y diacríticos. Los errores incluyen confusión `I/l/1`, puntuación y espaciado en un año. El autor subraya que estas métricas sintéticas no deben interpretarse como precisión esperada sobre páginas escaneadas, fotos de móvil o gafas, y que no se ha completado ninguna evaluación con cámara real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento de referencia se ejecutó en una RTX 3050 Laptop con 4 GB de VRAM, lo que indica que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU compatible con PyTorch 2.6.0+cu124; el autor cita una RTX 3050 Laptop de 4 GB como entorno de referencia. No se documentan requisitos para A100 o H100.
- Cabe en GPU de consumo: sí, según el entorno de referencia citado.
- Opciones de despliegue: inferencia vía Kraken 6.0.3 con el script `inference.py` incluido; soporte de CPU (`--device cpu`) y CUDA (`--device cuda`); artefacto CoreML para ecosistema Apple. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el modo `--json` reporta tiempos de ejecución por línea, pero no se publican cifras agregadas.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bàsàá OCR — CATMuS-Print adaptation | OCR de línea (Kraken) | bàsàà | CC BY 4.0 | Hugging Face | Adaptación sintética, métricas solo sintéticas |
| CATMuS-Print Large (base) | OCR de línea (Kraken) | múltiples (histórico) | CC BY 4.0 | Zenodo | Modelo base del que deriva esta adaptación |
| Motores OCR genéricos (p. ej. Tesseract) | OCR de página | amplio, sin bàsàà específico | variable | amplia | No adaptados a marcas tonales del bàsàà; comparación no documentada en la información disponible |

No se han publicado en la información disponible comparativas cuantitativas con otros modelos sobre bàsàà, por lo que la comparación con alternativas queda limitada a la relación de derivación con CATMuS-Print Large.

## Limitaciones y advertencias

- Modelo de investigación y desarrollo, no listo para producción; el autor lo declara explícitamente.
- Métricas obtenidas únicamente sobre datos sintéticos; no hay evaluación con cámara real, escaneos ni imágenes de móvil o gafas.
- El subconjunto de entrenamiento es de conveniencia (1.000 de 27.771 pares), predominantemente religioso, y no una muestra aleatoria del idioma.
- No soporta texto manuscrito, layouts multiccolumna o tablas, páginas rotadas o muy inclinadas, texto solapado ni captura con movimiento, desenfoque, brillos o poca luz.
- El separador de líneas es geométrico, no un modelo de layout documental; requiere texto vertical, horizontal y de una sola columna, recortando columnas vecinas, imágenes, bordes y marginalia.
- Riesgo de error en marcas tonales, nombres, puntuación, dígitos, encabezados y caracteres poco frecuentes; la salida es una hipótesis y requiere revisión humana.
- No realiza conversión entre ortografías históricas y modernas del bàsàà; la cobertura de la ortografía moderna amplia no está establecida.
- No se publican métricas de confianza calibradas.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar CATMuS-Print, el dataset de pares de frases y esta adaptación según `ATTRIBUTION.md`.
- El repositorio no incluye el corpus fuente ni las imágenes sintéticas de entrenamiento, validación o test, lo que limita la reproducción completa sin acudir al proyecto de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nde-dilan/basaa-ocr-catmus-adaptation
- Dataset de pares de frases bàsàà/inglés: https://huggingface.co/datasets/michsethowusu/english-basaa_sentence-pairs_mt560
- CATMuS-Print Large (modelo base): https://doi.org/10.5281/zenodo.10592716
- Documentación de Kraken: no disponible en la información proporcionada
- Repositorio del proyecto con pipeline de entrenamiento (`Basaa_OCR/README.md`): no disponible como URL en la información proporcionada
