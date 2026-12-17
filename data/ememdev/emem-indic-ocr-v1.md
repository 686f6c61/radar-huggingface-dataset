# ememdev/emem-indic-ocr-v1

## Resumen

emem Indic OCR v1 es un modelo de reconocimiento óptico de caracteres (OCR) de 0,9B parámetros desarrollado por ememdev, especializado en texto impreso en 22 lenguas de la India y en inglés. Se construye mediante ajuste fino con adaptadores LoRA sobre el modelo base `altslate/indic-ocr-0.9b`, y su principal singularidad es que está diseñado para ejecutarse en CPU de portátil, sin necesidad de GPU, lo que lo hace accesible para despliegues en entornos con recursos limitados.

El modelo cubre 23 lenguas en 13 sistemas de escritura, desde hindi y bengalí hasta escrituras menos representadas como Meetei Mayek (manipurí), Ol Chiki (santalí) y perso-árabe (urdu, cachemirí). El repositorio pesa 1,9 GB e incluye pesos en formato safetensors, con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que ofrece una alternativa abierta y ejecutable localmente frente a soluciones propietarias de OCR para lenguas índicas, con un rendimiento declarado de 72,30 de precisión de palabra macro en el conjunto de test del Sarvam Indic OCR Bench (5.735 bloques). Además, incorpora un mecanismo de parada integrado que evita que las lecturas entren en bucles infinitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo vision-lenguaje (image-text-to-text) basado en transformer; arquitectura interna detallada no disponible |
| Parametros totales | 0,9B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Presupuesto de generación de 384 + 3 tokens por token de imagen, máximo 2.048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 23 lenguas: asamés, bengalí, bodo, dogri, inglés, guyaratí, hindi, canarés, cachemirí, konkani, maithili, malayalam, manipurí, maratí, nepalí, odia, panyabí, sánscrito, santalí, sindhi, tamil, telugu y urdu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base `altslate/indic-ocr-0.9b` mediante adaptadores LoRA supervisados en dos rondas. Entre ambas rondas se aplicó una etapa de aprendizaje por refuerzo con recompensa verificable (RLVR, GRPO, 773 pasos), donde la recompensa se derivaba del error de carácter y palabra de cada lectura frente al texto verdadero de la página, sin juez de modelo. La regla de selección de checkpoint se registró antes de ejecutar el entrenamiento y consistió en evaluar cada 150 pasos sobre páginas retenidas, conservando el mejor estado, incluido el punto de partida supervisado.

El resultado de la etapa RLVR fue que la puntuación en retención fue máxima en el paso 0 (80,75), cayendo hasta 78,63 en el paso 750, por lo que la regla conservó los pesos supervisados. Además, pass@8 superó a pass@1 en solo 2,42 puntos (70,04 frente a 67,62), lo que se consideró margen insuficiente para el refuerzo en esta tarea. La segunda ronda supervisada se eligió mediante una métrica fijada de antemano: precisión de palabra frente al texto verdadero en bloques de desarrollo. Todas las decisiones del modelo se tomaron con recompensas o puntuaciones verificables definidas a priori.

Una innovación destacable es el mecanismo de parada integrado: el lector se detiene al alcanzar el token de fin, ante un bucle de repetición (recortando la cola repetida hasta su primera copia) o al agotar el presupuesto de 384 + 3 tokens por token de imagen, con un máximo de 2.048. Este presupuesto cubre el 99,2 % de las referencias de desarrollo. En 20 bloques de desarrollo servidos en CPU, la parada terminó las 2 lecturas que antes se desbordaban hasta el límite de tokens y elevó la precisión de palabra de 75,39 a 76,59.

## Capacidades

- Reconocimiento de texto impreso en 23 lenguas y 13 sistemas de escritura, devolviendo el texto en su escritura original.
- Procesamiento de bloques de texto a partir de imágenes (pipeline image-text-to-text).
- Ejecución en CPU de portátil: 0,9B parámetros y 1,9 GB de pesos; tres hilos de CPU leen un bloque típico en aproximadamente medio minuto, y una GPU reduce ese tiempo a unos pocos segundos.
- Parada automática integrada contra bucles de repetición y desbordamiento hasta el límite de tokens.
- Cobertura de escrituras de baja representación: Meetei Mayek (manipurí), Ol Chiki (santalí) y perso-árabe (urdu, cachemirí).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento en la información disponible.
- No se documentan capacidades de visión general más allá del OCR, ni de audio.

## Casos de uso

- Digitalización de documentos administrativos en lenguas índicas: el modelo puede procesar imágenes de bloques de texto impreso en 23 lenguas y devolver la transcripción en su escritura original, lo que resulta adecuado para archivos y registros públicos en regiones con diversidad lingüística.
- OCR en entornos sin GPU: al ejecutarse en CPU de portátil con 1,9 GB de pesos, es adecuado para despliegues en oficinas, aulas o dispositivos de campo donde no hay aceleración gráfica disponible.
- Procesamiento de documentos en escrituras minoritarias: su cobertura de Meetei Mayek, Ol Chiki y perso-árabe lo hace útil para digitalizar materiales en manipurí, santalí, urdu y cachemirí, donde las herramientas comerciales suelen tener menor soporte.
- Integración en pipelines de extracción de texto para aplicaciones de búsqueda y análisis: el modelo puede alimentar sistemas de indexación documental en los que se necesite convertir imágenes de páginas en texto estructurado para su posterior consulta.
- Digitalización de prensa y publicaciones históricas en lenguas índicas: con un presupuesto de generación de hasta 2.048 tokens y un mecanismo de parada que evita bucles, puede procesar bloques largos de texto impreso, como columnas de periódico o páginas de libros.
- Servicio de OCR autoalojado con requisitos de privacidad: al ejecutarse localmente con licencia Apache 2.0, permite procesar documentos sensibles sin enviarlos a servicios externos, lo que es relevante para instituciones que manejan datos confidenciales.
- Evaluación y benchmarking de OCR multilingüe: el modelo sirve como referencia abierta de 0,9B parámetros para comparar el rendimiento de sistemas de OCR en el Sarvam Indic OCR Bench y en otros conjuntos de lenguas índicas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en el Sarvam Indic OCR Bench (revisión 84ce7ce4), con la normalización y el scorer propios del benchmark (`metrics.py`), precisión de palabra, lecturas vacías puntuadas como 0 y media macro sobre las 23 lenguas:

| Conjunto | Bloques | Precisión de palabra |
|---|---|---|
| Base, indic-ocr-0.9b (desarrollo) | 276 (12 por lengua) | 61,55 |
| emem OCR v1 (desarrollo) | mismos 276 | 70,17 (+8,62) |
| emem OCR v1 (desarrollo) | 805 bloques no usados para elegir checkpoint o brazo | 71,41 |
| emem OCR v1 (desarrollo) | todos los 1.173 bloques de desarrollo | 71,07 |
| emem OCR v1 (test) | 5.735 bloques | 72,30 |

Los 805 bloques no se usaron para elegir el checkpoint ni el brazo de entrenamiento, pero un análisis de errores sobre los 1.173 bloques de desarrollo sí informó la mezcla de datos de la ronda 2.

Resultados por lengua (todos los 1.173 bloques de desarrollo, 51 por lengua; ganancia sobre el base en los 276 bloques compartidos):

| Lengua | Escritura | Precisión de palabra | Ganancia sobre base |
|---|---|---|---|
| Inglés | Latina | 98,8 | +2,4 |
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
| Asamés | Bengalí-asamés | 73,4 | +3,6 |
| Bengalí | Bengalí | 73,1 | +9,6 |
| Malayalam | Malayalam | 69,2 | +15,4 |
| Bodo | Devanagari | 69,1 | +9,7 |
| Manipurí | Meetei Mayek | 68,9 | +25,4 |
| Dogri | Devanagari | 68,2 | +14,4 |
| Guyaratí | Guyaratí | 66,8 | +12,1 |
| Urdu | Perso-árabe | 58,7 | +8,5 |
| Sánscrito | Devanagari | 54,0 | +10,1 |
| Santalí | Ol Chiki | 47,7 | +27,9 |
| Odia | Odia | 46,6 | +8,6 |
| Cachemirí | Perso-árabe | 34,8 | +10,9 |

Las ganancias por lengua individual se basan en 12 bloques cada una; la ganancia macro sobre el base (+8,62) se basa en los 276 bloques compartidos.

Puntuaciones publicadas en el mismo benchmark por Sarvam (conjunto de test completo, lecturas vacías excluidas, por lo que no son directamente comparables con la puntuación de desarrollo más estricta): Sarvam Vision 2.1 87,4; Gemini 3.6 Flash 79,4; Surya OCR 2.5 67,1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo está pensado para ejecutarse en CPU con 1,9 GB de pesos. En GPU, el consumo dependerá de la cuantización y del framework, pero el tamaño de pesos sugiere un requisito bajo.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona que una GPU reduce el tiempo de lectura a unos pocos segundos. En la información disponible se cita una T4 como hardware usado para la evaluación de test (job ocr-vlm-06c-test).
- Cabe en GPU de consumo: sí, por el tamaño de 0,9B parámetros y 1,9 GB de pesos, aunque no se detallan modelos concretos.
- Opciones de despliegue: el modelo usa la librería `transformers` y está marcado como `endpoints_compatible`. No se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: en CPU con tres hilos, un bloque típico se lee en aproximadamente medio minuto; en GPU, unos pocos segundos. No se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / presupuesto | Precisión de palabra (Sarvam Indic OCR Bench, test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emem Indic OCR v1 | 0,9B | Hasta 2.048 tokens de generación | 72,30 (media macro, lecturas vacías = 0) | Apache 2.0 | Abierto en Hugging Face |
| Sarvam Vision 2.1 | No disponible | No disponible | 87,4 (test completo, lecturas vacías excluidas) | No disponible | No disponible |
| Gemini 3.6 Flash | No disponible | No disponible | 79,4 (test completo, lecturas vacías excluidas) | No disponible | No disponible |
| Surya OCR 2.5 | No disponible | No disponible | 67,1 (test completo, lecturas vacías excluidas) | No disponible | No disponible |

Nota: las puntuaciones de Sarvam Vision 2.1, Gemini 3.6 Flash y Surya OCR 2.5 provienen de la tabla publicada por Sarvam y no son directamente comparables con la de emem Indic OCR v1, ya que estas excluyen lecturas vacías y usan el conjunto de test completo, mientras que la de emem emplea una puntuación más estricta con lecturas vacías puntuadas como 0.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el modelo puede entrar en bucles de repetición durante la generación; el mecanismo de parada integrado mitiga este problema, pero no lo elimina por completo.
- Limitaciones de contexto o idioma: el rendimiento es muy desigual entre lenguas; cachemirí (34,8), odia (46,6), santalí (47,7) y sánscrito (54,0) presentan precisiones bajas en desarrollo. Las ganancias por lengua individual se basan en solo 12 bloques, por lo que su fiabilidad estadística es limitada.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales, siempre que se cumplan las condiciones de atribución y aviso de la licencia.
- Caveats para producción: las puntuaciones de desarrollo (71,07) guiaron decisiones de entrenamiento, por lo que no son una medida completamente independiente; la puntuación de test (72,30) se obtuvo una sola vez tras congelar el modelo. El modelo está orientado a texto impreso, no a manuscrito ni a escenas naturales. El presupuesto de generación máximo es de 2.048 tokens, lo que limita la longitud de los bloques procesables. La latencia en CPU (aproximadamente medio minuto por bloque típico con tres hilos) puede ser insuficiente para aplicaciones de alto volumen sin GPU.

## Enlaces

- Hugging Face: https://huggingface.co/ememdev/emem-indic-ocr-v1
- Modelo base: https://huggingface.co/altslate/indic-ocr-0.9b
- Benchmark Sarvam Indic OCR Bench: https://huggingface.co/datasets/sarvamai/indic-ocr-bench
