# ememdev/emem-indic-ocr-v1

## Resumen

emem-indic-ocr-v1 es un modelo de OCR (reconocimiento óptico de caracteres) de 0,9B parámetros desarrollado por ememdev como fine-tuning de altslate/indic-ocr-0.9b. Su propósito es leer texto impreso en 22 lenguas de la India y en inglés, devolviendo la transcripción en el sistema de escritura original del idioma. Cubre 23 lenguas en 13 escrituras, desde el hindi y el bengalí hasta el meetei mayek (manipuri), el ol chiki (santali) y el persoárabe (urdu y cachemir).

Su relevancia estriba en que está diseñado para ejecutarse en CPU de clase portátil: con 1,9 GB de pesos, tres hilos de CPU leen un bloque típico en aproximadamente medio minuto, cifra que baja a unos pocos segundos con GPU. Incluye un mecanismo de parada integrado que detecta bucles de repetición y detiene la generación antes de alcanzar el límite de tokens. La model card documenta un proceso de entrenamiento con dos rondas de SFT con LoRA y una etapa intermedia de RLVR (GRPO) que finalmente fue descartada al no superar al punto de partida supervisado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | paddleocr_vl (image-text-to-text, familia PaddleOCR-VL) |
| Parámetros totales | 0,9B |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (presupuesto de generación: 384 + 3 tokens por token de imagen, máximo 2.048) |
| Tipos de cuantización | no disponible explícitamente; el repo ocupa 1,9 GB en safetensors |
| Idiomas soportados | 23: as, bn, brx, doi, en, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura paddleocr_vl orientada a image-text-to-text, con 0,9B parámetros totales y pesos de 1,9 GB. Parte del checkpoint altslate/indic-ocr-0.9b, sobre el que se aplicaron adaptadores LoRA en dos rondas de fine-tuning supervisado.

Entre ambas rondas se ejecutó una etapa de RLVR con GRPO de 773 pasos, cuya recompensa se basaba en la tasa de error de caracteres y palabras frente al texto verdadero de la página, sin juez de modelo. La regla de selección, registrada antes de la ejecución, evaluaba páginas retenidas cada 150 pasos y conservaba el mejor estado, incluido el punto de partida supervisado. El score retenido fue mejor en el paso 0 (80,75, cayendo a 78,63 en el paso 750), por lo que se conservaron los pesos supervisados; además, la diferencia entre pass@8 y pass@1 fue de solo 2,42 puntos (70,04 frente a 67,62), insuficiente para justificar el refuerzo. La segunda ronda supervisada se eligió con un criterio fijado de antemano: exactitud de palabra frente al texto verdadero en bloques de desarrollo.

El modelo incorpora una parada integrada sin referencia que termina la lectura cuando detecta un bucle de repetición (recortando la cola repetida a su primera copia), cuando emite el token de fin o al alcanzar el presupuesto de 384 + 3 tokens por token de imagen, con un máximo de 2.048. Este presupuesto cubre el 99,2 % de las referencias de desarrollo. En 20 bloques de desarrollo servidos en CPU, la parada eliminó las 2 lecturas que se disparaban hasta el tope de tokens y subió la exactitud de palabra de 75,39 a 76,59.

## Capacidades

- Reconocimiento óptico de texto impreso en 23 lenguas y 13 escrituras, incluidas escrituras de baja representación como ol chiki (santali), meetei mayek (manipuri) y persoárabe (urdu, cachemir).
- Salida en la escritura nativa del idioma, sin transliteración.
- Funcionamiento sin GPU en CPU de clase portátil.
- Parada automática ante bucles de repetición para evitar generaciones desbocadas hasta el límite de tokens.
- Procesamiento imagen-texto a texto (pipeline image-text-to-text) compatible con la librería transformers y con endpoints.
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.
- Capacidades de visión más allá de OCR, audio o matemáticas: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de archivos administrativos en lenguas regionales: el modelo transcribe bloques de texto impreso en escrituras como devanagari, bengalí o tamil sobre CPU, lo que permite procesar lotes de documentos escaneados en equipos sin GPU.
- Extracción de texto en dispositivos de borde: con 1,9 GB de pesos y unos 30 segundos por bloque con tres hilos de CPU, es viable en portátiles o mini-PC para aplicaciones de lectura asistida sin conexión.
- Procesamiento de documentos multilingües del subcontinente indio: cubre 23 lenguas en un único modelo, lo que evita mantener un pipeline distinto por escritura en organismos con fondos documentales mixtos.
- Lectura de texto en escrituras de baja digitalización: las mayores ganancias sobre el modelo base se dieron en santali (+27,9 puntos) y manipuri (+25,4 puntos), lo que lo hace adecuado para proyectos de preservación lingüística con corpus escasos.
- Integración en pipelines de captura de formularios y sellos impresos: la parada integrada frente a bucles evita lecturas runaway en producción y acota el coste de generación mediante el presupuesto de tokens.
- Prototipado rápido con transformers: su tamaño de 0,9B permite cargarlo en entornos con memoria limitada y servir endpoints sin infraestructura GPU dedicada.
- Validación de calidad OCR en conjuntos de evaluación: puede usarse como referencia abierta sobre el benchmark Sarvam Indic OCR Bench para comparar lectores propios en las mismas condiciones.

## Benchmarks y rendimiento

Sarvam Indic OCR Bench (sarvamai/indic-ocr-bench, revisión 84ce7ce4), exactitud de palabra con la normalización y el scorer propios del benchmark, lecturas vacías puntuadas como 0, media macro sobre las 23 lenguas. Datos declarados por el autor del modelo (no verificados):

| Conjunto | Bloques | Exactitud de palabra |
|---|---|---|
| Development, tabla de la model card | 276 (12 por lengua) | 70,17 |
| Development, bloques no usados para elegir checkpoint | 805 | 71,41 |
| Development, completo | 1.173 | 71,07 |
| Test, completo | 5.735 | 72,30 |
| Base indic-ocr-0.9b | 276 (12 por lengua) | 61,55 |

Resultados por lengua en desarrollo (1.173 bloques, 51 por lengua; ganancia sobre el base medida en los 276 bloques compartidos):

| Lengua | Escritura | Exactitud de palabra | Ganancia sobre base |
|---|---|---|---|
| Inglés | latina | 98,8 | +2,4 |
| Maithili | devanagari | 86,3 | +5,9 |
| Hindi | devanagari | 84,4 | -0,3 |
| Marathi | devanagari | 82,2 | +2,7 |
| Punjabi | gurmukhi | 82,0 | +11,1 |
| Nepalí | devanagari | 81,2 | +10,4 |
| Sindhi | devanagari | 79,1 | +9,5 |
| Konkani | devanagari | 78,7 | -0,3 |
| Tamil | tamil | 78,6 | -0,8 |
| Telugu | telugu | 77,7 | -3,2 |
| Kannada | kannada | 74,9 | +4,6 |
| Assamese | bengalí-assamés | 73,4 | +3,6 |
| Bengalí | bengalí | 73,1 | +9,6 |
| Malayalam | malayalam | 69,2 | +15,4 |
| Bodo | devanagari | 69,1 | +9,7 |
| Manipuri | meetei mayek | 68,9 | +25,4 |
| Dogri | devanagari | 68,2 | +14,4 |
| Gujarati | gujarati | 66,8 | +12,1 |
| Urdu | persoárabe | 58,7 | +8,5 |
| Sánscrito | devanagari | 54,0 | +10,1 |
| Santali | ol chiki | 47,7 | +27,9 |
| Odia | odia | 46,6 | +8,6 |
| Cachemir | persoárabe | 34,8 | +10,9 |

Las ganancias por lengua se apoyan en 12 bloques cada una; la ganancia macro sobre el base (+8,62) se apoya en los 276 bloques compartidos. El autor advierte de que las cifras de desarrollo guiaron decisiones de entrenamiento y que las cifras de test no son directamente comparables con la tabla publicada por Sarvam (conjunto completo de test, lecturas vacías excluidas): Sarvam Vision 2.1 87,4; Gemini 3.6 Flash 79,4; Surya OCR 2.5 67,1.

## Requisitos de hardware

- Peso de los pesos: 1,9 GB en safetensors; el repo completo ocupa 1,9 GB, por lo que la VRAM o RAM necesaria para cargarlo en precisión nativa es del orden de 2-3 GB.
- CPU: ejecutable en CPU de clase portátil con tres hilos, con unos 30 segundos por bloque típico según el autor.
- GPU: una GPU reduce el tiempo por bloque a unos pocos segundos; el autor menciona una T4 para la evaluación sobre el conjunto de test. No se especifican modelos concretos recomendados (A100, H100, RTX 4090) ni VRAM mínima.
- GPU de consumo: no disponible explícitamente; por el tamaño del modelo (0,9B, 1,9 GB) es compatible con GPUs de consumo de gama media, pero la información proporcionada no lo confirma.
- Despliegue: librería transformers y pipeline image-text-to-text; el tag endpoints_compatible indica compatibilidad con endpoints alojados. No se menciona soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: unos 30 segundos por bloque típico en CPU con 3 hilos; unos pocos segundos en GPU. No se dan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Sarvam Indic OCR Bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emem-indic-ocr-v1 | 0,9B | no disponible | 72,30 en test completo; 71,07 en development completo (scorer propio del benchmark) | apache-2.0 | Abierto en Hugging Face |
| altslate/indic-ocr-0.9b (modelo base) | 0,9B | no disponible | 61,55 en development (276 bloques compartidos) | no disponible | Abierto en Hugging Face |
| Sarvam Vision 2.1 | no disponible | no disponible | 87,4 en test (tabla de Sarvam, lecturas vacías excluidas) | no disponible | No disponible |
| Gemini 3.6 Flash | no disponible | no disponible | 79,4 en test (tabla de Sarvam, lecturas vacías excluidas) | propietaria | API cerrada |
| Surya OCR 2.5 | no disponible | no disponible | 67,1 en test (tabla de Sarvam, lecturas vacías excluidas) | no disponible | No disponible |

Advertencia de comparabilidad: las cifras de emem-indic-ocr-v1 siguen una puntuación estricta (lecturas vacías puntuadas como 0), mientras que la tabla de Sarvam excluye las lecturas vacías, por lo que los números no son directamente equiparables.

## Limitaciones y advertencias

- Solo reconoce texto impreso; no se documenta soporte de texto manuscrito.
- Los resultados por lengua son muy desiguales: desde 98,8 en inglés hasta 34,8 en cachemir, 46,6 en odia y 47,7 en santali, con especial debilidad en escrituras persoárabes y ol chiki.
- Las ganancias por lengua individual se apoyan en 12 bloques cada una, por lo que su varianza es alta; el propio autor lo señala.
- Las cifras de desarrollo guiaron decisiones de entrenamiento (incluida la mezcla de datos de la ronda 2 mediante análisis de errores sobre los 1.173 bloques), por lo que la cifra de 71,07 no es una estimación limpia de generalización; el test se abrió una única vez tras congelar el modelo.
- El presupuesto de generación (384 + 3 tokens por token de imagen, máximo 2.048) cubre el 99,2 % de las referencias de desarrollo; el 0,8 % restante puede truncarse.
- Riesgo de alucinación y bucles de repetición: documentado en la model card (dos lecturas de 20 bloques se disparaban al tope de tokens antes de la parada integrada); la parada mitiga el problema pero no lo elimina.
- Sesgos conocidos no documentados en la información proporcionada.
- Licencia apache-2.0: permite uso comercial con atribución y aviso de cambios; no se han documentado restricciones adicionales. La licencia del modelo base no está disponible en la información proporcionada.
- La información sobre cuantizaciones disponibles y contexto máximo es escasa, lo que limita la planificación de despliegues conmemoria muy restringida.

## Enlaces

- Hugging Face: https://huggingface.co/ememdev/emem-indic-ocr-v1
- Modelo base: https://huggingface.co/altslate/indic-ocr-0.9b
- Benchmark: https://huggingface.co/datasets/sarvamai/indic-ocr-bench (revisión 84ce7ce4)
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
