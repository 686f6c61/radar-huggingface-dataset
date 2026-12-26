# EXAiStudio/EX-AI-STT-10M-Persian

## Resumen

EX-AI-STT-10M-Persian es un modelo de reconocimiento automático del habla (ASR) para persa (farsi) desarrollado por EXAiStudio. Convierte audio hablado en persa a texto escrito en persa y se entrenó desde cero, sin partir de pesos preentrenados de ningún otro modelo de voz. Su nombre comercial indica "10M", aunque el recuento real de pesos en el Hub es de 9.606.309 parámetros (unos 9 millones).

La arquitectura es Wav2Vec2 con decodificador CTC (clase Wav2Vec2ForCTC) y trabaja con audio mono a 16 kHz. El repositorio ocupa aproximadamente 0,1 GB, con un fichero model.safetensors de unos 36 MB, lo que lo hace muy ligero para experimentación en local.

Su relevancia es acotada: se trata de un modelo de investigación presentado por el autor como una versión final (V6) de una serie de seis etapas de entrenamiento. No está pensado para producción ni para decisiones críticas, sino para aprendizaje, pruebas y prototipado de transcripción de persa. Se publica bajo licencia MIT y solo admite el idioma persa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 con decodificador CTC (Wav2Vec2ForCTC) |
| Parametros totales | 9.606.309 (nombre comercial "10M") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de ASR basado en frames de audio; no se documenta ventana de entrada) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en safetensors y ONNX; no se documentan cuantizaciones concretas) |
| Idiomas soportados | Persa (fa) únicamente |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, ~36 MB); también exportación ONNX |
| Entrada de audio | Mono, 16 kHz (WAV) |
| Salida | Texto persa mediante decodificación CTC |
| Dataset de entrenamiento | pymmdrza/Common-Voice-Speech-26.0-Persian-Clean (primeros 8000 ejemplos del split train) |
| Hardware de entrenamiento | NVIDIA Tesla T4 (16 GB) |
| Tiempo total de entrenamiento | ~7 horas (etapas V1 a V6) |

## Arquitectura y entrenamiento

El modelo es un Wav2Vec2 con cabeza CTC y se entrenó desde cero, sin inicializar a partir de un modelo de voz preentrenado. La entrada es audio mono a 16 kHz y la salida se obtiene decodificando los logits CTC del vocabulario persa del modelo. No se documentan innovaciones adicionales como decodificación especulativa, atención lineal ni arquitecturas híbridas.

El entrenamiento se repartió en seis etapas encadenadas (V1 a V6): cada etapa continuó desde el modelo final de la anterior. V1 supuso 1 época y de V2 a V6 se hicieron 5 épocas por etapa, para un total de 26 épocas sobre los mismos 8000 ejemplos. La fuente es el dataset pymmdrza/Common-Voice-Speech-26.0-Persian-Clean, que en su versión original contiene 33.452 ejemplos; el autor usó solo los primeros 8000 del split de entrenamiento. Todo el proceso se ejecutó en una Tesla T4 de 16 GB durante unas 7 horas. La información disponible no indica si se aplicó RLHF, DPO u otros ajustes de preferencias.

## Capacidades

- Reconocimiento automático del habla (ASR) orientado a transcripción de persa hablado a texto persa.
- Decodificación CTC sobre audio mono a 16 kHz.
- Carga mediante la librería transformers, con pipeline de ASR o con processor y modelo直接 (Wav2Vec2ForCTC).
- Exportación ONNX disponible en el repositorio, además de safetensors.
- Uso en modo investigación: resultados correctos en frases cortas, claras y limpias de persa, como muestran los ejemplos de la model card.
- No dispone de soporte multilingüe, ni de tool calling, ni de visión, ni de capacidades de agente o razonamiento multi-paso: es exclusivamente un modelo de reconocimiento de voz.
- No es un modelo conversacional y no tiene modo de pensamiento ni etiquetas think.

## Casos de uso

- Prototipado de transcripción de persa: cargar el modelo con transformers y transcribir ficheros WAV mono de 16 kHz para evaluar la viabilidad de un pipeline ASR en persa antes de optar por un modelo mayor.
- Ejercicio académico de entrenamiento desde cero: replicar el esquema de seis etapas (V1 a V6) sobre los mismos 8000 ejemplos de Common Voice en una GPU de 16 GB como la Tesla T4, con un coste aproximado de 7 horas de entrenamiento.
- Validación de infraestructura de ASR: exportar los pesos a ONNX e integrarlos en un servicio de transcripción local para medir latencia, precisión y consumo en entornos sin acceso a modelos de voz más pesados.
- Investigación sobre reconocimiento de habla de bajo recurso: usar el modelo como línea base ligera (menos de 10 millones de parámetros) al comparar técnicas de augmente de datos o currículos de entrenamiento en persa.
- Etiquetado asistido preliminar: transcribir automáticamente fragmentos cortos y limpios de audio persa para una primera revisión manual, dado que el propio autor recomienda comprobar siempre la salida en casos importantes.
- Demostraciones y pruebas de concepto educativas: servir el modelo en un script sencillo con el pipeline de transformers para mostrar a estudiantes cómo funciona un sistema CTC de extremo a extremo en un idioma distinto del inglés.
- Filtrado de corpus de audio persa: ejecutar transcripciones rápidas para detectar audios vacíos, ruidosos o fuera de dominio antes de pasarlos a un sistema ASR de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye una tabla de ejemplos de transcripción, pero no es un conjunto de evaluación: algunos de los cinco pares mostrados contienen diferencias entre referencia y salida (por ejemplo, "ظاهر" transcrito como "زاهر" y "تحقیقات" como "تفقیقات"), y el autor no reporta métricas agregadas como WER o CER.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma oficial; con 9,6 millones de parámetros y un fichero de unos 36 MB, el modelo cabe holgadamente en cualquier GPU de consumo actual y en memoria de CPU.
- GPU recomendadas: no hay requisitos documentados para inferencia. Para entrenamiento, la model card indica una NVIDIA Tesla T4 de 16 GB.
- Cabe en GPU de consumo: sí, por el tamaño de pesos (aproximadamente decenas de MB en precisión completa y menos con cuantización a 8 bits o 16 bits), aunque no se enumeran modelos concretos probados.
- Opciones de despliegue: transformers (pipeline de ASR y Wav2Vec2ForCTC); también hay pesos en ONNX disponibles en el repositorio. No se documenta soporte específico en llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni resultados de evaluación que permitan contrastar este modelo con alternativas de la misma categoría o tamaño.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EX-AI-STT-10M-Persian | 9.606.309 | No disponible | Sin benchmarks publicados | MIT | Hugging Face (EXAiStudio) |
| Alternativa comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de investigación: el autor indica explícitamente que no es un modelo de producción y que no debe usarse para decisiones médicas, legales, de seguridad ni de alto riesgo.
- Rendimiento condicionado al audio: funciona mejor con habla persa clara, corta y limpia; puede fallar con ruido, habla rápida, acentos marcados, audios largos, solapamiento de hablantes, música, números, nombres propios y palabras poco frecuentes.
- Artefactos de salida: puede omitir o repetir caracteres, y la calidad depende directamente de la calidad del audio de entrada.
- Idioma único: solo persa. El audio en inglés u otros idiomas produce salidas no fiables.
- Entrenamiento reducido: 8000 ejemplos y 26 épocas, un volumen pequeño que limita la generalización del vocabulario y de la cobertura de dominios.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, más allá de los derivados del dataset Common Voice y de su composición de hablantes.
- Riesgo de alucinación: es un modelo CTC de ASR, no generativo en sentido amplio, pero sí puede producir transcripciones incorrectas plausibles; se recomienda revisión manual en usos relevantes.
- Licencia MIT: permite uso comercial sin restricciones específicas documentadas, si bien el autor desaconseja usarlo fuera de investigación y prototipado.
- Sin métricas de evaluación agregadas (WER, CER), lo que dificulta estimar su calidad real en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EXAiStudio/EX-AI-STT-10M-Persian
- Dataset de entrenamiento: https://huggingface.co/datasets/pymmdrza/Common-Voice-Speech-26.0-Persian-Clean
- Organización desarrolladora: https://huggingface.co/EXAiStudio
