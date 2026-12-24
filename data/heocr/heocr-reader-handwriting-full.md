# HeOCR/heocr-reader-handwriting-full

## Resumen

HeOCR Reader Handwriting Full v1.6 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita hebrea, desarrollado por HeOCR. Se trata de un lector de líneas individuales que transcribe una línea recortada de texto manuscrito en hebreo a texto digital, por lo que requiere una segmentación previa de las páginas por parte del usuario. El modelo se distribuye en formato ONNX con pesos cuantizados a int8, lo que facilita su despliegue en dispositivos y entornos con recursos limitados.

La version "full" se entrenó sobre todos los conjuntos abiertos sobre los que HeOCR puede entrenar un modelo comercial, incluyendo conjuntos de benchmark y desarrollo públicos, lo que implica que su evaluación en dichos conjuntos es invalidada. El autor indica explícitamente que este modelo nunca ha sido evaluado y recomienda utilizar las cifras publicadas de la versión medida que extiende, heocr-reader-handwriting v1.2, para estimar su precisión. El repositorio ocupa 0,1 GB y no ha registrado descargas ni interacciones en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo OCR con cabeza CTC; arquitectura de red no detallada en la información) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica (entrada de imagen de línea, altura fija 64 px, anchura máxima 2.048 px) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | Hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un lector de líneas basado en salida CTC (Connectionist Temporal Classification). La entrada ONNX `pixels` tiene forma `[1, 1, 64, width]` en escala de grises, y la salida `logprobs` tiene forma `[1, width/4, 103]`, con índice 0 como blank y 103 clases en total. El preprocesado requiere redimensionar la línea a altura 64 y a una anchura múltiplo de 4 (máximo 2.048), calculada a partir de la anchura original mediante la fórmula descrita en la model card, y normalizar con `1 - gray / 255` en float32. El modelo emite salida en orden visual y requiere el decodificador CTC beam, los priors de caracteres y palabras incluidos, y la conversión a orden lógico hebreo para evitar corromper dígitos mezclados con letras hebreas.

El entrenamiento parte de su propio lector Apache v1.2 (reentrenamiento CHURRO-clean desde inicialización aleatoria) y ejecuta 12.000 actualizaciones de 32 líneas con la misma receta que su continuación medida, sin nuevo ajuste. La capa de salida creció de 54 a 102 símbolos para cubrir puntuación, letras latinas y niqqud de las etiquetas. Las 384.000 muestras provienen de cuatro grupos: líneas generadas y renderizadas con fuentes (265.846), líneas de manuscritos Pinkas (39.385), líneas de manuscritos Vienna/Gaster (49.231) y escritura moderna de rosters de desarrollo e ivrit.ai (29.538). Todos los conjuntos empleados están detallados en la model card, incluyendo el ivrit.ai Hebrew Handwriting OCR Benchmark (rev. 2ce2e15d, 225 líneas) y las cinco páginas de desarrollo de Pinkas. No se incluyeron conjuntos no comerciales (BiblIA, HHD), el benchmark Rivok, ni ningún conjunto de test activo. Los hashes de checkpoint, ONNX y datos están en ARTIFACT.json.

## Capacidades

- Transcripción OCR de una línea recortada de escritura manuscrita en hebreo.
- Salida CTC con 103 clases que cubren letras hebreas, puntuación, letras latinas y niqqud.
- Decodificación con beam search y priors de caracteres y palabras incluidos en el paquete.
- Conversión integrada de orden visual a orden lógico hebreo, con manejo de dígitos mixtos.
- Ejecución en ONNX Runtime en dispositivos y entornos de bajos recursos gracias a la cuantización int8.
- No soporta tool calling, agentes, visión general, audio ni razonamiento multi-paso fuera de la tarea OCR.

## Casos de uso

- Digitalización de archivos manuscritos históricos en hebreo: el modelo procesa líneas de manuscritos (como los fondos Pinkas o Gaster) tras segmentar las páginas, permitiendo convertir colecciones archivísticas en texto indexable.
- Revisión de cuadernos escolares manuscritos en hebreo: al estar entrenado con hojas infantiles con consentimiento de tutores, resulta adecuado para transcribir ejercicios de alumnos en entornos educativos.
- Procesamiento de formularios y hojas de solicitud rellenadas a mano: se recomienda verificar manualmente nombres y números, como advierte el autor, dado que la precisión varía con la calidad de captura.
- Integración en aplicaciones móviles de escaneo de documentos hebreos: el formato ONNX int8 y el tamaño reducido del repositorio (0,1 GB) permiten ejecución local sin GPU.
- Pipeline de HTR (Handwritten Text Recognition) con segmentación previa: el modelo actúa como componente de lectura de línea dentro de una cadena que detecta y recorta líneas antes de inferir.
- Archivos de manuscritos de la Biblioteca Británica (Or. 10037 / Gaster 173): el entrenamiento incluye transcripciones de este fondo, por lo que es una opción directa para proyectos sobre esas colecciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor advierte explícitamente que el modelo fue entrenado sobre conjuntos de benchmark y desarrollo públicos (incluido el ivrit.ai Hebrew Handwriting OCR Benchmark) y recomienda usar las cifras publicadas de heocr-reader-handwriting v1.2 como referencia de precisión.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras concretas; por el tamaño del repositorio (0,1 GB) y la cuantización int8, se espera un consumo de memoria muy reducido (decenas de MB), apto para CPU.
- GPU recomendadas: no se especifican; la inferencia en ONNX Runtime puede ejecutarse en CPU o en GPU consumer.
- Cabe en cualquier GPU consumer, y también en CPU, dada la naturaleza compacta del modelo.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo). No se documentan vLLM, llama.cpp ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Idiomas | Licencia | Formato | Contexto | Evaluacion |
|---|---|---|---|---|---|---|
| HeOCR heocr-reader-handwriting-full v1.6 | OCR manuscrito línea | he | Apache 2.0 | ONNX (int8) | Línea, altura 64 px, ancho máx. 2.048 px | No medido (no evaluar) |
| HeOCR heocr-reader-handwriting v1.2 | OCR manuscrito línea | he | Apache 2.0 | No disponible | No disponible | Medido (cifras publicadas por el autor) |
| Otros modelos OCR manuscrito hebreo | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El autor señala que el modelo no debe ser puntuado ni evaluado: fue entrenado sobre conjuntos de benchmark y desarrollo públicos (Pinkas, rosters de HeOCR e ivrit.ai), por lo que las cifras de evaluación serían contaminadas.
- La precisión varía según el escritor, la separación de líneas, la calidad de captura y la naturaleza del texto; se recomienda verificar manualmente nombres, números y formas de letra inusuales.
- Solo transcribe una línea recortada; la segmentación de páginas debe hacerse de forma externa.
- El modelo emite salida en orden visual; una reversión simple puede corromper dígitos mezclados con hebreo, por lo que es obligatorio usar la conversión propia de HeOCR.
- Soporte multilingüe limitado: idioma principal hebreo, aunque la capa de salida incluye puntuación, letras latinas y niqqud.
- No se distribuyen imágenes, transcripciones ni fuentes de entrenamiento; las licencias de terceros se detallan en NOTICE.md.
- La licencia Apache 2.0 permite uso comercial, pero el modelo carece de cifras de rendimiento propias medibles.
- No se documentan sesgos ni tasas de alucinación específicas; en OCR, los errores de transcripción se manifiestan como sustituciones de caracteres.

## Enlaces

- Hugging Face: https://huggingface.co/HeOCR/heocr-reader-handwriting-full
- Model card y artefactos referenciados en el repositorio: ARTIFACT.json, PREPROCESS.json, NOTICE.md, LICENSE (accesibles en la misma página de Hugging Face)
- No se han encontrado otros enlaces en la información proporcionada.
