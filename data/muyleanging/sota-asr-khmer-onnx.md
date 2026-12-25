# muyleanging/Sota-ASR-Khmer-ONNX

## Resumen

Sota-ASR-Khmer-ONNX es un modelo de reconocimiento automático del habla (ASR) especializado en jemer (khmer), desarrollado por el usuario muyleanging y distribuido en formato ONNX con cuantización INT8 para inferencia en dispositivo. Emplea una arquitectura Conformer con cabeza CTC, orientada a transcripción precisa de voz en jemer con soporte secundario de inglés.

El modelo se publica bajo una licencia propia denominada "sota-free-use" y con acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos. Su relevancia radica en que el jemer es un idioma de bajos recursos con pocas alternativas abiertas de ASR; este modelo declara un CER del 3,33 % sobre un conjunto de test propio retenido de 12 horas, y proporciona una ruta de despliegue ligera (0,7 GB de repositorio, ONNX INT8) apta para ejecución local.

La versión incluye referencias a dos artículos (arXiv 2509.24650 y 2205.12446) y a un dataset asociado de vista previa (muyleanging/Sota-ASR-Khmer-Data-Preview). No se han hecho públicos detalles sobre el número de parámetros ni sobre la longitud de contexto de audio máxima más allá de lo que indique la implementación Conformer.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (encoder convolucional + self-attention) con cabeza CTC |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (versión principal ONNX); no se especifican otros formatos |
| Idiomas soportados | km (jemer), en (inglés) |
| Licencia | sota-free-use (acceso gated, requiere aceptar condiciones) |
| Formato de pesos | ONNX (INT8) |

## Arquitectura y entrenamiento

La arquitectura declarada es Conformer, un transformer híbrido que combina bloques convolucionales y de atención para modelar secuencias de audio, con una cabeza de decodificación CTC (Connectionist Temporal Classification). El modelo opera en modo reconocimiento de voz extremo a extremo, sin necesidad de un modelo de lenguaje externo obligatorio, aunque en los benchmarks reportados se evalúa con decodificación beam de ancho 5, lo que indica soporte para decodificación con haz.

El entrenamiento se apoya en el dataset propio muyleanging/Sota-ASR-Khmer-Data-Preview; no se detalla el volumen total de horas, la composición del corpus, ni si hubo etapas de ajuste fino con datos adicionales o técnicas de regularización específicas. Las referencias a arXiv 2509.24650 y 2205.12446 apuntan a trabajos metodológicos relacionados con ASR en idiomas de bajos recursos, pero la model card no documenta el protocolo exacto de entrenamiento. El modelo se distribuye con cuantización INT8 orientada a inferencia en dispositivo (on-device) y a reducir el tamaño del repositorio a 0,7 GB.

## Capacidades

- Transcripción automática de voz en jemer (khmer) con alta precisión declarada (CER del 3,33 % en el conjunto de test propio).
- Soporte secundario de inglés como idioma adicional.
- Decodificación CTC con búsqueda por haz (beam 5), según la configuración reportada en los benchmarks.
- Ejecución en dispositivo mediante ONNX Runtime, con pesos cuantizados a INT8.
- Procesamiento por fragmentos de audio individuales (reconocimiento offline); no se documenta streaming ni diarización.
- No se documentan capacidades de tool calling, agentes, visión, audio-encoding o modo thinking, al tratarse de un modelo específicamente de ASR.

## Casos de uso

- Transcripción de audio en jemer para medios de comunicación y archivos históricos: el sesgo del modelo hacia Cer del 3,33 % sobre test propio lo hace apto para transcribir entrevistas, boletines y grabaciones radiofónicas en jemer, tareas donde apenas existen alternativas abiertas.
- Aplicaciones móviles sin conexión para habitantes de Camboya: al distribuirse en ONNX INT8 con un repositorio de 0,7 GB, puede empaquetarse en apps Android/iOS con ONNX Runtime y funcionar sin red en dispositivos de gama media.
- Asistentes de voz locales y dictado por voz en jemer: integración en teclados o aplicaciones de accesibilidad que precisen transcripción en tiempo casi real en el propio dispositivo.
- Servicios de subtitulado para vídeo y streaming jemer: uso en backend con ONNX Runtime (por ejemplo, vía API HTTP) para generar subtítulos a partir de audio segmentado.
- Sistemas de atención al cliente en jemer: transcripción previa al análisis de intenciones o a la traducción a inglés gracias al soporte multilingüe declarado (km, en).
- Investigación en ASR para idiomas de bajos recursos: su condición de modelo abierto (con acceso restringido) y su referencia a datasets permiten-lineas base reutilizables para comparar métodos de ASR en jemer.
- Evaluación o transcripción en entornos con limitaciones de cómputo (aulas, bibliotecas, dispositivos personales) que requieren modelos ligeros y con licencia gratuita bajo las condiciones del autor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente; `verified: false` en la model card):

| Evaluación | Métrica | Valor | Configuración |
|---|---|---|---|
| Sota held-out test (12,0 h, 6.513 clips, 16 hablantes no vistos) | CER | 3,33 % | beam 5, v4b |
| FLEURS Khmer test | CER | 7,81 % | beam 5, v4b |

La brecha entre ambos valores (3,33 % en el test propio frente a 7,81 % en FLEURS) es habitual: el conjunto propio suele ser más cercano a la distribución de entrenamiento y FLEURS es un benchmark independiente con dominio y hablantes distintos. No se publican resultados comparativos con otros modelos de ASR en jemer en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. El repositorio ocupa 0,7 GB, lo que sugiere un modelo de tamaño moderado (< 2 GB en FP32); en INT8 ONNX el consumo de memoria es claramente inferior a 1 GB, aunque no se detalla el modelo de parámetros.
- GPU recomendadas: no se especifican; para un Conformer INT8 de este tamaño es razonable cualquier GPU con al menos 2–4 GB dedicados, pero el autor no lo documenta.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060 o superiores; también puede ejecutarse solo en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java, JavaScript/WebAssembly), integración en apps móviles mediante ONNX Runtime Mobile.
- Latencia y throughput: no disponibles; no se documentan mediciones de velocidad de inferencia ni de factor de tiempo real (RTF).

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto/audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sota-ASR-Khmer-ONNX | Conformer + CTC, INT8 ONNX | no disponible | CER 3,33 % (test propio); CER 7,81 % FLEURS km | sota-free-use (gated) | Hugging Face (requiere solicitud) |
| Alternativas abiertas de ASR en jemer | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye comparativas con otros modelos de ASR en jemer ni con modelos multilingües comparables (por ejemplo, Whisper o MMS/Seamless de Meta), por lo que no se puede construir una tabla comparativa con datos verificables. Es razonable que existan alternativas multilingües con soporte nominal de jemer, pero sus métricas específicas en jemer no están documentadas en esta ficha.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated; hay que aceptar las condiciones en Hugging Face antes de descargar. No es un modelo libre sin fricción.
- Licencia "sota-free-use": no es una licencia estándar tipo Apache 2.0 o MIT; antes de uso comercial es imprescindible revisar los términos exactos del autor, que no se detallan en la información disponible.
- Riesgo de alucinación: como en todo ASR con CTC, el modelo puede insertar o omitir caracteres en fragmentos con ruido, solapamientos de hablantes o dominios distintos a los del entrenamiento, con errores previsibles (CER hasta 7,81 % en FLEURS frente al 3,33 % en el test propio).
- Sesgos: no se documentan análisis de sesgo por acento, género, edad ni variantes dialectales del jemer; el test propio emplea solo 16 hablantes no vistos, lo que es una muestra pequeña.
- Cobertura multilingüe limitada: solo jemer e inglés; no se garantiza un rendimiento consistente en inglés, que probablemente sea un idioma secundario.
- Longitud de contexto y streaming: no documentados; el uso de chunks largos o en tiempo real puede requerir segmentación manual y experimentar degradación en fronteras.
- Benchmarks no verificados: los CER declarados (3,33 % y 7,81 %) llevan `verified: false`; conviene reproducirlos antes de tomarlos como referencia en producción.
- Repositorio pequeño (0,7 GB): sugiere un modelo compacto; si se precisa discriminación en entornos ruidosos puede ser necesario complementarlo con un modelo de lenguaje externo o ajuste fino.

## Enlaces

- Hugging Face: https://huggingface.co/muyleanging/Sota-ASR-Khmer-ONNX
- Dataset asociado: https://huggingface.co/datasets/muyleanging/Sota-ASR-Khmer-Data-Preview
- Artículo arXiv 2509.24650: https://arxiv.org/abs/2509.24650
- Artículo arXiv 2205.12446: https://arxiv.org/abs/2205.12446
