# ememdev/emem-indic-ocr-v1

## Resumen

emem-indic-ocr-v1 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto impreso de lenguas de la India, desarrollado por ememdev como un ajuste fino (LoRA) sobre el modelo base altslate/indic-ocr-0.9b. Con 0,9 mil millones de parámetros y unos 1,9 GB de pesos, su propuesta principal es ejecutarse en CPU de portátil sin necesidad de GPU, lo que lo hace accesible para despliegues en local o en entornos sin aceleración hardware.

El modelo cubre 23 lenguas en 13 escrituras distintas, incluyendo lenguas con sistemas de escritura poco representados en modelos generalistas como el santali (Ol Chiki), el manipuri (Meetei Mayek) o el urdu y el cachemir (perso-árabe). Está pensado para leer bloques de texto impreso y devolver la transcripción en su propia escritura, con un mecanismo interno de parada que evita bucles degenerados.

Es relevante por su enfoque verificado y reproducible: el autor documenta el proceso de entrenamiento con una etapa de RLVR (GRPO) que finalmente descartó, y todas las decisiones de selección de checkpoint se basaron en métricas fijadas de antemano. La licencia Apache 2.0 y su compatibilidad con transformers lo convierten en una opción práctica para pipelines de digitalización documental en lenguas indias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), ajuste fino LoRA sobre altslate/indic-ocr-0.9b |
| Parámetros totales | 0,9 mil millones (0.9B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Presupuesto de generación de 384 + 3 tokens por token de imagen, máximo 2048 tokens |
| Tipos de cuantización | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | 23 lenguas: asamés, bengalí, bodo, dogri, inglés, guyaratí, hindi, canarés, cachemir, konkani, maithili, malayalam, manipuri, maratí, nepalí, oriya, panyabí, sánscrito, santali, sindhi, tamil, telugu, urdu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 1,9 GB |
| Librería | transformers (>= 5.8) |

## Arquitectura y entrenamiento

El modelo parte de altslate/indic-ocr-0.9b, un lector multimodal de 0,9B parámetros que procesa imágenes de bloques de texto y genera la transcripción correspondiente. Sobre esta base se aplicó un ajuste fino supervisado con adaptadores LoRA en dos rondas. Entre ambas rondas se ejecutó una etapa de RLVR (Reinforcement Learning with Verifiable Rewards) mediante GRPO durante 773 pasos, donde la recompensa se calculaba a partir del error de caracteres y palabras de cada lectura frente al texto verdadero de la página, sin juez modelo.

La regla de selección se registró antes de ejecutar el entrenamiento: evaluar páginas retenidas cada 150 pasos y conservar el mejor estado, incluido el punto de partida supervisado. El resultado fue que la puntuación retenida fue mejor en el paso 0 (80,75, cayendo a 78,63 en el paso 750), por lo que se conservaron los pesos supervisados y se descartó la etapa de refuerzo. La diferencia entre pass@8 y pass@1 fue de solo 2,42 puntos (70,04 frente a 67,62), insuficiente para justificar el refuerzo en esta tarea. La segunda ronda supervisada se seleccionó con un criterio fijado de antemano: precisión de palabra frente al texto verdadero en bloques de desarrollo.

Una innovación destacable es el mecanismo de parada integrado y libre de referencias, que detiene la generación al alcanzar el token de fin, al detectar un bucle de repetición (recortando la cola repetida a su primera copia) o al agotar el presupuesto de tokens. Este presupuesto cubre el 99,2 % de las referencias de desarrollo y evita que bloques largos se descontrolen hasta el límite de tokens.

## Capacidades

- Reconocimiento óptico de caracteres sobre texto impreso en 23 lenguas indias y en inglés, devolviendo la transcripción en la escritura original.
- Procesamiento de imágenes de bloques de texto (rutas, bytes o imágenes PIL) mediante una interfaz de lectura que devuelve texto, tipo de parada, tokens generados y tiempo.
- Soporte de 13 escrituras distintas, incluyendo Devanagari, Bengali-Assamese, Gurmukhi, Tamil, Telugu, Kannada, Malayalam, Gujarati, Odia, Ol Chiki, Meetei Mayek, Perso-Arabic y Latín.
- Mecanismo de parada automática ante bucles de repetición, con recorte de la cola repetida.
- Ejecución en CPU sin GPU, con un rendimiento de aproximadamente medio minuto por bloque típico usando tres hilos de CPU.
- Aceleración automática en GPU cuando está disponible, reduciendo el tiempo de lectura a unos pocos segundos.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de documentos administrativos en lenguas indias: el modelo puede transcribir bloques de texto impreso en hindi, bengalí o tamil en entornos de oficina sin GPU, procesando lotes de imágenes en CPU con tres hilos y unos 30 segundos por bloque.
- Archivado de prensa y publicaciones regionales: permite extraer texto de recortes escaneados en lenguas con escrituras poco cubiertas como santali (Ol Chiki) o manipuri (Meetei Mayek), donde el modelo mejora 27,9 y 25,4 puntos respectivamente sobre su base.
- Accesibilidad y lectura asistida: integrado en aplicaciones de escritorio o móviles que convierten imágenes de texto en audio o texto seleccionable, aprovechando que funciona en CPU de portátil y no requiere infraestructura de servidor.
- Procesamiento de formularios y facturas en inglés y lenguas indias: el modelo alcanza 98,8 de precisión de palabra en inglés y 84,4 en hindi, adecuado para pipelines de extracción de campos en documentos impresos.
- Investigación lingüística y creación de corpus: permite transcribir materiales impresos en lenguas de bajos recursos como sánscrito (54,0), cachemir (34,8) u oriya (46,6), sirviendo como herramienta de anotación asistida con revisión humana posterior.
- Despliegue en entornos con restricciones de hardware: al necesitar solo 1,9 GB de pesos y ejecutarse en CPU, es viable en dispositivos edge, aulas o instalaciones sin acceso a GPU, con la librería transformers y sin código remoto.
- Digitalización de material educativo multilingüe: lectura de libros de texto impresos en varias lenguas indias para su conversión a formato digital, con la ventaja de que el mecanismo de parada evita lecturas descontroladas en bloques largos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre Sarvam Indic OCR Bench (sarvamai/indic-ocr-bench), split de desarrollo, con la normalización y el scorer propios del benchmark, precisión de palabra, lecturas vacías puntuadas como 0, media macro sobre 23 lenguas.

| Lector | Bloques | Precisión de palabra |
|---|---|---|
| Base, indic-ocr-0.9b | 276 (12 por lengua) | 61,55 |
| emem-indic-ocr-v1 | mismos 276 | 70,17 (+8,62) |
| emem-indic-ocr-v1 | 805 bloques no usados para elegir checkpoint | 71,41 |
| emem-indic-ocr-v1 | todos los 1.173 bloques de desarrollo | 71,07 |

Resultados por lengua (todos los 1.173 bloques de desarrollo, 51 por lengua; ganancia sobre la base en los 276 bloques compartidos):

| Lengua | Escritura | Precisión de palabra | Ganancia sobre base |
|---|---|---|---|
| Inglés | Latín | 98,8 | +2,4 |
| Maithili | Devanagari | 86,3 | +5,9 |
| Hindi | Devanagari | 84,4 | -0,3 |
| Maratí | Devanagari | 82,2 | +2,7 |
| Panyabí | Gurmukhi | 82,0 | +11,1 |
| Nepalí | Devanagari | 81,2 | +10,4 |
| Sindhi | Devanagari | 79,1 | +9,5 |
| Konkani | Devanagari | 78,7 | -0,3 |
| Tamil | Tamil | 78,6 | -0,8 |
| Telugu | Telugu | 77,7 | -3,2 |
| Canarés | Kannada | 74,9 | +4,6 |
| Asamés | Bengali-Assamese | 73,4 | +3,6 |
| Bengalí | Bengali | 73,1 | +9,6 |
| Malayalam | Malayalam | 69,2 | +15,4 |
| Bodo | Devanagari | 69,1 | +9,7 |
| Manipuri | Meetei Mayek | 68,9 | +25,4 |
| Dogri | Devanagari | 68,2 | +14,4 |
| Guyaratí | Gujarati | 66,8 | +12,1 |
| Urdu | Perso-Arabic | 58,7 | +8,5 |
| Sánscrito | Devanagari | 54,0 | +10,1 |
| Santali | Ol Chiki | 47,7 | +27,9 |
| Oriya | Odia | 46,6 | +8,6 |
| Cachemir | Perso-Arabic | 34,8 | +10,9 |

El autor advierte que las ganancias por lengua se basan en 12 bloques cada una, mientras que la ganancia macro (+8,62) se apoya en los 276 bloques. La puntuación de test está pendiente de publicación. El autor cita además puntuaciones publicadas por Sarvam en el mismo benchmark (conjunto de test completo, lecturas vacías excluidas, no directamente comparables): Sarvam Vision 2.1 87,4, Gemini 3.6 Flash 79,4, Surya OCR 2.5 67,1.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica cifra exacta; con 0,9B parámetros y 1,9 GB de pesos, en FP16 requeriría aproximadamente 2 GB de VRAM, aunque el modelo está diseñado para CPU.
- GPU recomendadas: cualquier GPU con al menos unos 2-4 GB de VRAM; el autor indica que usa la GPU cuando está presente y reduce el tiempo de lectura a unos pocos segundos.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060 o superiores, aunque su caso de uso principal es CPU.
- CPU: funciona en CPU de portátil; tres hilos procesan un bloque típico en aproximadamente medio minuto.
- Opciones de despliegue: transformers (>= 5.8) con torch, pillow y huggingface_hub; el modelo carga de forma nativa sin código remoto. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 30 segundos por bloque en CPU con tres hilos; unos pocos segundos en GPU. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / alcance | Precisión (Sarvam Indic OCR Bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emem-indic-ocr-v1 | 0,9B | 23 lenguas, 13 escrituras, CPU | 71,07 (desarrollo, 1.173 bloques) | Apache 2.0 | Hugging Face |
| altslate/indic-ocr-0.9b (base) | 0,9B | Lenguas indias | 61,55 (desarrollo, 276 bloques) | No disponible | Hugging Face |
| Sarvam Vision 2.1 | No disponible | Lenguas indias | 87,4 (test, criterio distinto) | No disponible | Comercial |
| Surya OCR 2.5 | No disponible | Multilingüe | 67,1 (test, criterio distinto) | No disponible | No disponible |

Las cifras de Sarvam Vision 2.1 y Surya OCR 2.5 provienen de la tabla publicada por Sarvam sobre el conjunto de test completo con lecturas vacías excluidas, por lo que no son directamente comparables con la puntuación de desarrollo más estricta de emem-indic-ocr-v1. El modelo base sí es comparable directamente y muestra una mejora de 8,62 puntos macro.

## Limitaciones y advertencias

- Solo reconoce texto impreso; no se documenta soporte para texto manuscrito.
- Diferencias notables por lengua: cachemir (34,8), oriya (46,6) y santali (47,7) presentan precisiones bajas, lo que limita su uso en producción para esas lenguas sin revisión humana.
- Las puntuaciones son de desarrollo y los bloques de desarrollo también guiaron decisiones de entrenamiento (el análisis de errores sobre los 1.173 bloques informó las ponderaciones de la ronda 2), por lo que pueden estar optimistas respecto a datos completamente nuevos. La puntuación de test está pendiente.
- Las ganancias por lengua se basan en solo 12 bloques cada una, con alta varianza estadística.
- Riesgo de alucinación y bucles de repetición: aunque el mecanismo de parada mitiga los bucles, el modelo puede producir lecturas incorrectas en bloques difíciles o degradados.
- El presupuesto de generación está limitado a 2048 tokens y cubre el 99,2 % de las referencias de desarrollo; bloques excepcionalmente largos podrían truncarse.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base altslate/indic-ocr-0.9b, cuya licencia no se detalla en la información disponible.
- Requiere transformers >= 5.8, una versión reciente que puede no estar disponible en todos los entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ememdev/emem-indic-ocr-v1
- Modelo base: https://huggingface.co/altslate/indic-ocr-0.9b
- Benchmark Sarvam Indic OCR Bench: https://huggingface.co/datasets/sarvamai/indic-ocr-bench
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la búsqueda web disponible.
