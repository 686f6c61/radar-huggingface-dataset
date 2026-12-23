# billingsmoore/easter2-tibetan-ocr-drutsa-betsug

## Resumen

Easter2.0 Tibetan OCR (Drutsa + Betsug) es un modelo de reconocimiento óptico de caracteres (OCR) a nivel de línea para escritura tibetana manuscrita cursiva y semicursiva, desarrollado por billingsmoore (Jacob Moore) en el marco de un estudio sobre evaluación de OCR tibetano a nivel de sílaba y palabra (arXiv:2611.21303). El modelo sigue la arquitectura Easter2.0 de Chaudhary y Bali (2022), basada en convoluciones unidimensionales con bloques squeeze-and-excitation y decodificación CTC, y se ha entrenado desde inicialización aleatoria con 6,2 millones de parámetros.

El problema que resuelve es la transcripción automática de líneas manuscritas en tibetano, un idioma de bajos recursos con escasez de datos anotados. El modelo se entrena de forma conjunta sobre dos corpus curados por el Buddhist Digital Resource Center (BDRC) y publicados por OpenPecha: OCR-Drutsa (manuscrito cursivo) y OCR-Betsug (manuscrito semicursivo), con 54.601 líneas de entrenamiento y 6.077 de test. Su relevancia radica en que ofrece una línea base reproducible y ligera (6,2 M de parámetros) para digitalización de manuscritos tibetanos, con métricas publicadas a nivel de carácter, sílaba y palabra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D con squeeze-and-excitation y decodificacion CTC (Easter2.0) |
| Parametros totales | 6.194.174 (6,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen de linea de 64x2048 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tibetano (bo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Easter2.0, compuesta por convoluciones unidimensionales con bloques squeeze-and-excitation y una cabeza CTC para transcripción secuencia-a-secuencia sin alineamiento explícito. Las imágenes de línea se redimensionan a 64x2048 píxeles. A diferencia de la implementación original de Chaudhary y Bali, esta reimplementación omite el aumento de datos TACo y la pérdida CTC ponderada, de modo que todos los modelos CTC del estudio comparten un mismo procedimiento de entrenamiento.

El entrenamiento parte de inicialización aleatoria (sin modelo base) y se realiza de forma conjunta sobre OCR-Drutsa y OCR-Betsug, con un split 90/10 agrupado por página de origen para evitar fuga entre entrenamiento y test. Se usaron 8.000 pasos con un 12,5 % de warmup (1.000 pasos), tasa de aprendizaje 1e-3, tamaño de lote efectivo de 128 (16 x 8 de acumulación de gradiente) y semilla 42. El presupuesto de pasos se escala con el número de datasets para mantener constante el número de pasadas por ejemplo.

## Capacidades

- Reconocimiento óptico de caracteres a nivel de línea sobre manuscrito tibetano cursivo (Drutsa) y semicursivo (Betsug).
- Transcripción de imágenes de línea redimensionadas a 64x2048 px mediante decodificación CTC voraz (greedy).
- Salida de texto en tibetano (bo) con vocabulario de caracteres definido en `ctc_vocab.json` (blank = 0).
- Evaluación a nivel de carácter (CER), sílaba (SER) y palabra tras segmentación con botok, BERT tibetano o Gemini.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de visión general, audio ni generación de texto libre: es exclusivamente un modelo OCR.

## Casos de uso

- Digitalización de manuscritos budistas tibetanos: el modelo transcribe líneas de manuscritos cursivos y semicursivos de las colecciones del BDRC, lo que permite convertir imágenes de archivo en texto editable para catálogos y estudios filológicos.
- Creación de corpus de entrenamiento para modelos de lenguaje tibetanos: al transcribir grandes volúmenes de páginas escaneadas, se generan datos de texto que alimentan modelos posteriores de NLP en tibetano.
- Evaluación comparativa de OCR tibetano: sirve como línea base reproducible (6,2 M de parámetros, entrenamiento documentado) frente a otros modelos CTC u otros enfoques en estudios académicos.
- Integración en pipelines de preservación digital: al ser un modelo ligero con pesos safetensors, puede ejecutarse en servidores modestos para procesar lotes de imágenes de línea en proyectos de digitalización masiva.
- Investigación en reconocimiento de escritura de bajos recursos: su procedimiento de entrenamiento conjunto sobre dos estilos de escritura y su split agrupado por página sirven de referencia metodológica para otros idiomas con pocos datos.
- Herramientas de anotación asistida: el modelo puede pretranscribir líneas para que revisores humanos corrijan, reduciendo el coste de crear nuevos datasets anotados de manuscritos tibetanos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (6.077 líneas), macro-promediados por línea tras eliminar espacios al inicio y al final; intervalos bootstrap del 95 % (10.000 remuestreos) entre corchetes. SER se calcula sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentación con botok y `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentación con Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas.

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| Easter2.0 | 0.0468 [0.0455, 0.0483] | 0.0796 [0.0768, 0.0826] | 0.1129 [0.1091, 0.1168] | 0.1724 [0.1670, 0.1779] | 0.5544 [0.4846, 0.6282] |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB en fp32 dado el tamaño de 6,2 M de parámetros (unos 25 MB de pesos); el consumo real vendrá dominado por el procesamiento de imágenes de 64x2048 px.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también puede ejecutarse en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM (por ejemplo, GTX 1050, RTX 2060, RTX 4090).
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` en la clase de `easter2.py`; el repositorio incluye `inference.py` con el preprocesamiento y la decodificación voraz del artículo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo CNN+CTC).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables (otros OCR tibetanos, CRNN, TrOCR u otros Easter2.0) con parámetros, contexto, rendimiento y licencia que permitan una comparativa cuantitativa. La model card menciona que el estudio compara varios modelos CTC bajo un mismo procedimiento de entrenamiento, pero no se incluyen sus cifras en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Easter2.0 Tibetan OCR (este modelo) | 6,2 M | no aplica (imagen 64x2048 px) | CER 0.0468, SER 0.0796 en Drutsa+Betsug | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena solo con manuscrito cursivo (Drutsa) y semicursivo (Betsug) del BDRC; su rendimiento en otros estilos caligráficos, imprenta o manuscritos de otras tradiciones no está evaluado.
- Riesgo de alucinación: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas en líneas degradadas, borrosas o con ruido; los errores a nivel de palabra (BoTok-SWER 0.1129) son mayores que a nivel de carácter.
- Limitaciones de contexto o idioma: solo tibetano (bo); no soporta otros idiomas ni entrada de texto. La entrada está fijada a imágenes de línea de 64x2048 px, por lo que páginas completas deben segmentarse previamente en líneas.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datasets de entrenamiento (OCR-Drutsa y OCR-Betsug) están bajo ODC-By v1.0, que exige atribución al BDRC y a OpenPecha en usos derivados.
- Caveats para producción: los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index; el repositorio aparece con 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los archivos pueden no estar completamente subidos o que las métricas del Hub no están actualizadas. Verificar la integridad de `model.safetensors` antes de desplegar.
- La dependencia de `easter2.py` respecto a `src.config` del código del estudio para la altura de entrada por defecto (64) implica que la carga no es autocontenida sin el paquete de código asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/easter2-tibetan-ocr-drutsa-betsug
- Paper del estudio: https://arxiv.org/abs/2611.21303
- Paper original de Easter2.0: https://arxiv.org/abs/2205.14879
- Dataset OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Salidas de evaluación: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Colección de checkpoints OCR tibetanos: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Paquete de métricas tibetanas: https://pypi.org/project/tibetan-wer/
