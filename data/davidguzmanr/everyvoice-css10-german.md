# davidguzmanr/EveryVoice-CSS10-German

## Resumen

EveryVoice-CSS10-German es un modelo de síntesis de voz (text-to-speech) para alemán, de un solo hablante, desarrollado por el usuario davidguzmanr y entrenado con el framework EveryVoice 0.3.1. El sistema se compone de dos etapas clásicas: un modelo acústico FastSpeech2 que transforma texto en espectrogramas mel y un vocoder HiFi-GAN que convierte esos espectrogramas en forma de onda de audio a 22.050 Hz en mono. El modelo acústico se entrenó desde cero durante 250.000 pasos sobre el corpus CSS10, en concreto sobre las 16,10 horas de habla leída de un único locutor de audiolibro de LibriVox, y el vocoder se ajustó finamente sobre la salida de ese modelo durante 100.000 pasos.

El modelo resuelve un problema acotado pero útil: disponer de una voz alemana sintética de calidad razonable, reproducible y con licencia CC0-1.0, sin depender de servicios propietarios. Su relevancia es principalmente práctica y de investigación: sirve como referencia de entrenamiento reproducible con EveryVoice, como base para experimentos de TTS en alemán y como componente para pipelines de lectura de texto en aplicaciones de accesibilidad, doblaje o generación de audiolibros. No es un modelo conversacional ni un sistema multimodal: es un TTS de un solo hablante, sin control de estilo por referencia y con un vocabulario de entrada restringido a los símbolos vistos en entrenamiento.

La arquitectura es la combinación canónica FastSpeech2 + HiFi-GAN, no un transformer autorregresivo ni un modelo de difusión. El contexto no es un concepto aplicable en el sentido de ventana de tokens de un LLM; la longitud de entrada está limitada por la duración de los enunciados de entrenamiento y por la memoria disponible en inferencia. El repositorio ocupa 1,2 GB e incluye checkpoints con estado del optimizador, configuraciones y scripts de preparación de datos y de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (texto a mel) + HiFi-GAN (mel a forma de onda) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por la duración de los enunciados de entrenamiento y la memoria en inferencia) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch; no se documentan variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | alemán (de) |
| Licencia | CC0-1.0 |
| Formato de pesos | checkpoints PyTorch de EveryVoice (`.ckpt`): `feature_prediction.ckpt` y `vocoder.ckpt` |
| Frecuencia de muestreo | 22.050 Hz, mono |
| Framework de inferencia | everyvoice >= 0.3.1, < 0.5 (probado con 0.3.1 y 0.4.1) |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo sigue el esquema de dos etapas propio de EveryVoice. La primera etapa es un FastSpeech2 que predice espectrogramas mel a partir de una secuencia de caracteres; se entrenó desde cero durante 250.000 pasos. La segunda etapa es un HiFi-GAN que sintetiza la forma de onda a partir de esos mel-espectrogramas y que se ajustó finamente sobre la salida del modelo acústico durante 100.000 pasos, lo que reduce el desajuste entre las distribuciones de entrenamiento y de inferencia del vocoder. La salida final es audio mono a 22.050 Hz.

Los datos de entrenamiento proceden de CSS10, en concreto de un único lector de audiolibro de LibriVox con 16,10 horas de habla leída. El preprocesado aplica normalización NFC, convierte la comilla tipográfica en apóstrofo recto, elimina las comillas y colapsa espacios en blanco. Un detalle crítico de la composición del corpus: los enunciados que contenían dígitos, números romanos o abreviaturas se excluyeron del entrenamiento, de modo que el modelo nunca ha visto esos símbolos. El vocabulario de entrada se limita a los caracteres de las transcripciones más la puntuación `, . ? ! - ; : '`. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación; tampoco se detallan innovaciones como decodificación especulativa o atención lineal, que no aplican a esta familia de modelos.

## Capacidades

- Síntesis de voz a partir de texto en alemán, con salida mono a 22.050 Hz.
- Control de velocidad mediante el parámetro `duration_control`: valores mayores que 1 ralentizan el habla y valores menores la aceleran.
- Voz única de un locutor de audiolibro, sin selección de hablante ni clonación.
- Lectura literal del texto tal como está escrito, manteniendo mayúsculas; el front end elimina las comillas.
- Manejo de puntuación básica: coma, punto, interrogación, exclamación, guion, punto y coma, dos puntos y apóstrofo.
- No soporta tool calling, function calling, razonamiento multi-paso ni comportamiento de agente: no es un modelo de lenguaje.
- No dispone de modo de razonamiento, visión, audio de entrada ni capacidades multimodales.
- Capacidad multilingüe limitada exclusivamente al alemán.
- Inferencia en GPU y CPU con resultados equivalentes (salvo diferencias de coma flotante en CPU).

## Casos de uso

- Lectura de textos largos en alemán para accesibilidad: el modelo puede convertir artículos, documentación o libros en audio para personas con discapacidad visual, siempre que el texto se normalice previamente escribiendo números y abreviaturas con letras.
- Generación de audiolibros de dominio público: al estar entrenado sobre habla leída de LibriVox y tener licencia CC0-1.0, encaja en proyectos de audio libre; conviene dividir el texto en fragmentos por puntuación y sintetizar por lotes.
- Doblaje y locución de bajo coste: para vídeos, cursos o material divulgativo en alemán donde se requiere una voz única y consistente y no se necesita emoción variable, el control de duración permite ajustar la locución a una pista de tiempo.
- Pruebas de integración de pipelines TTS: sirve como referencia reproducible para validar instalaciones de EveryVoice, comparar versiones del framework o comprobar el comportamiento del front end antes de entrenar modelos propios.
- Investigación en TTS de un solo hablante: al incluir configuraciones, script de preparación de datos y job de Slurm, es una base documentada para reproducir el entrenamiento y estudiar el efecto del ajuste fino del vocoder sobre la calidad.
- Sistemas de anuncios y avisos en alemán: lectura de mensajes cortos normalizados (por ejemplo, avisos de transporte o recordatorios) donde la latencia de un modelo ligero en CPU es suficiente y no se requiere conexión a servicios externos.
- Generación de datos sintéticos de audio para experimentos de reconocimiento de voz en alemán, usando el modelo como fuente de habla etiquetada con su transcripción de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio ocupa 1,2 GB e incluye estado del optimizador, por lo que los pesos efectivos de inferencia son menores, pero no se documenta una cifra concreta.
- GPU recomendadas: no se especifican modelos concretos; el autor solo indica que la inferencia se probó en GPU y en CPU con resultados equivalentes.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por el tamaño del repositorio y la familia de modelos (FastSpeech2 + HiFi-GAN) es plausible que quepa en GPU de consumo, pero no hay dato publicado que lo respalde.
- Opciones de despliegue: la única vía documentada es la librería `everyvoice` (versión >= 0.3.1 y < 0.5) junto con `huggingface_hub` para descargar los checkpoints. No se documentan exportaciones a vLLM, llama.cpp, Ollama, TGI ni ONNX.
- Entorno validado: Linux, Python 3.11 con everyvoice 0.4.1 y torch 2.7.1, y Python 3.10 con everyvoice 0.3.1 y torch 2.3.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Locutores | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EveryVoice-CSS10-German | FastSpeech2 + HiFi-GAN | Alemán | 1 | CC0-1.0 | Hugging Face, framework everyvoice |
| Modelos TTS multilingües de gran escala | no disponible | Múltiples | Múltiples | variable | no disponible |
| TTS comerciales en la nube | no disponible | Múltiples | Múltiples | propietaria | API de pago |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones detalladas de modelos alternativos comparables, por lo que no es posible establecer una comparación cuantitativa de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo nunca ha visto dígitos, números romanos ni abreviaturas: hay que escribirlos con letras (`8 Uhr` como `acht Uhr`, `Ludwig XIV.` como `Ludwig der Vierzehnte`, `Dr.` como `Doktor`) o el texto se leerá de forma incorrecta o se descartarán símbolos.
- Los caracteres fuera del vocabulario de entrenamiento se eliminan en la inferencia, lo que puede alterar la pronunciación de palabras con símbolos no vistos.
- Es un modelo de un solo hablante: no permite cambiar de voz ni clonar hablantes, y no admite referencias de estilo.
- No se documentan sesgos concretos, pero al entrenarse sobre un único locutor de audiolibro, la voz y la prosodia reflejan ese registro de habla leída y pueden sonar poco naturales en registros coloquiales o conversacionales.
- Riesgo de alucinación en el sentido de prosodia o pronunciación incorrecta en palabras raras, nombres propios o extranjerismos no presentes en el corpus.
- La licencia CC0-1.0 permite uso comercial sin restricciones conocidas, pero conviene verificar las condiciones del corpus CSS10 y de LibriVox para la procedencia del audio original.
- Advertencia crítica de compatibilidad: no usar everyvoice 0.5.0. Esa versión convierte incorrectamente los checkpoints de la versión 1.2 de FastSpeech2 y provoca habla ininteligible o fallos de carga; hay que usar everyvoice 0.3.1 a 0.4.1.
- Las rutas de datos de las configuraciones incluidas apuntan al clúster de entrenamiento, por lo que no son directamente reutilizables sin ajustarlas.
- El modelo está marcado con `inference: false` en su model card, aunque el autor documenta un procedimiento de síntesis funcional; conviene validar el comportamiento en el entorno propio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidguzmanr/EveryVoice-CSS10-German
- Repositorio de EveryVoice: https://github.com/EveryVoiceTTS/EveryVoice
- Paper de FastSpeech2: https://arxiv.org/abs/2006.04558
- Paper de HiFi-GAN: https://arxiv.org/abs/2010.05646
- Corpus CSS10: no disponible en la información proporcionada
- LibriVox: https://librivox.org
