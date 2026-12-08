# davidguzmanr/EveryVoice-CSS10-French

## Resumen

EveryVoice-CSS10-French es un modelo de síntesis de voz (text-to-speech) de un solo hablante en francés, desarrollado por el usuario davidguzmanr y publicado bajo licencia CC0-1.0. Se compone de dos etapas entrenadas con el framework EveryVoice 0.3.1: un modelo acústico FastSpeech2 que convierte texto en espectrogramas mel y un vocoder HiFi-GAN que transforma esos espectrogramas en forma de onda de audio a 22.050 Hz en mono. El modelo acústico se entrenó desde cero durante 250.000 pasos sobre el corpus CSS10, que en su variante francesa corresponde a un único lector de audiolibros de LibriVox con 18,27 horas de habla leída.

La relevancia de esta ficha es doble. Por un lado, ilustra el flujo de trabajo reproducible de EveryVoice para lenguas con pocos recursos: el repositorio incluye los checkpoints, las configuraciones del proyecto, el script de preparación de datos y el job de Slurm que entrenó el modelo. Por otro, documenta una advertencia crítica de compatibilidad: los checkpoints se escribieron con EveryVoice 0.3.1 (FastSpeech2 versión 1.2) y la versión 0.5.0 los convierte de forma incorrecta, por lo que debe usarse la serie 0.3.1-0.4.1.

El modelo no es un LLM ni un sistema multimodal: es un TTS acústico clásico de dos etapas, sin capacidades de razonamiento, tool calling ni agentes. Su interés práctico reside en la generación de voz en francés con control de duración y en servir como referencia de entrenamiento reproducible con EveryVoice.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (texto a mel) + HiFi-GAN (mel a forma de onda) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de texto, sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible (checkpoints en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | francés (fr) |
| Licencia | CC0-1.0 |
| Formato de pesos | checkpoints PyTorch de EveryVoice (`.ckpt`): `feature_prediction.ckpt` y `vocoder.ckpt` |
| Frecuencia de muestreo de salida | 22.050 Hz, mono |
| Pasos de entrenamiento | 250.000 (FastSpeech2) y 100.000 (HiFi-GAN) |
| Tamano del repositorio | 1,2 GB |
| Libreria | everyvoice (>=0.3.1,<0.5) |

## Arquitectura y entrenamiento

El sistema sigue un esquema en cascada de dos modelos. El modelo acústico es un FastSpeech2 entrenado desde cero durante 250.000 pasos, que recibe texto a nivel de carácter y produce espectrogramas mel. El vocoder es un HiFi-GAN ajustado durante 100.000 pasos sobre la salida del modelo acústico, lo que constituye la etapa de "vocoder matching" habitual en EveryVoice. La salida final es audio mono a 22.050 Hz.

Los datos de entrenamiento proceden de CSS10 en su variante francesa: un único lector de audiolibros de LibriVox con 18,27 horas de habla leída. El front end normaliza el texto en NFC, convierte el apóstrofo tipográfico en apóstrofo recto, elimina las comillas y colapsa espacios, además de suprimir el espacio previo a coma y punto cuando queda tras retirar una comilla de cierre. El conjunto de símbolos visto en entrenamiento son los caracteres de las transcripciones más la puntuación `,` `.` `?` `!` `-` `;` `:` `'`. No se documenta uso de RLHF, DPO ni decodificación especulativa; el único control explícito de generación es el parámetro de control de duración, que permite acelerar o ralentizar el habla.

## Capacidades

- Síntesis de voz en francés a partir de texto, con salida mono a 22.050 Hz.
- Control de duración del habla mediante el parámetro `duration_control` (valores mayores que 1 ralentizan, menores aceleran).
- Modelo de un solo hablante: no soporta selección de hablante ni clonación de voz.
- Entrada a nivel de carácter con un conjunto de símbolos restringido a los caracteres de las transcripciones y la puntuación `,` `.` `?` `!` `-` `;` `:` `'`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento, visión, audio de entrada ni otras capacidades multimodales.
- Capacidad multilingüe limitada al francés; no se declaran otros idiomas.
- Inferencia disponible tanto en GPU como en CPU, con resultados equivalentes salvo diferencias de coma flotante.

## Casos de uso

- Audiolibros y narración de textos largos: el modelo está entrenado sobre habla leída de LibriVox, por lo que su dominio natural es la lectura de prosa en francés con entonación estable; conviene trocear el texto en frases y concatenar los audios resultantes.
- Generación de avisos y mensajes de voz para aplicaciones: frases cortas en francés sintetizadas a 22.050 Hz mono son suficientes para notificaciones, alarmas o mensajes de estado en apps móviles y sistemas embebidos.
- Prototipado de interfaces de voz en francés: permite validar flujos de conversación y diseño sonoro antes de contratar una voz comercial, con la ventaja de la licencia CC0-1.0.
- Accesibilidad y lectura de contenido: lectura en voz alta de artículos o documentos en francés para usuarios con discapacidad visual, con control de velocidad mediante `duration_control` para adaptarse a distintas preferencias.
- Investigación en TTS de bajos recursos: el repositorio incluye configuraciones, script de preparación de datos y job de entrenamiento, lo que lo convierte en una base reproducible para experimentar con FastSpeech2 e HiFi-GAN sobre corpus pequeños.
- Generación de material educativo y de aprendizaje de idiomas: creación de pistas de audio en francés para ejercicios de comprensión, ajustando la velocidad de locución según el nivel del estudiante.
- Doblaje y postproducción de bajo coste: generación de borradores de locución en francés para maquetas de vídeo antes de la grabación definitiva con un actor de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,2 GB e incluye pesos y estados de optimizador, por lo que el modelo en inferencia es considerablemente menor que el tamaño del repositorio.
- GPU recomendadas: no se especifican modelos concretos; el autor confirma funcionamiento en GPU y en CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado que se trata de un FastSpeech2 más un HiFi-GAN y no de un LLM; no se documenta una cifra mínima de VRAM.
- Opciones de despliegue: la vía documentada es la librería `everyvoice` (versión >=0.3.1,<0.5) con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Entorno probado: instalación limpia en Linux con Python 3.11, everyvoice 0.4.1 y torch 2.7.1; también en el entorno de entrenamiento con Python 3.10, everyvoice 0.3.1 y torch 2.3.1, tanto en GPU como en CPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la informacion proporcionada para enfrentar este modelo con alternativas de la misma categoría (otros TTS de un solo hablante en francés entrenados con FastSpeech2 e HiFi-GAN). La comparación cuantitativa de parámetros, contexto y rendimiento queda como no disponible.

## Limitaciones y advertencias

- Los números, numerales romanos y abreviaturas deben escribirse con letras: el modelo nunca los vio durante el entrenamiento, ya que las locuciones de CSS10 que los contenían se excluyeron. Hay que escribir `1802` como `mille huit cent deux`, `Louis XIV` como `Louis quatorze` y `M.` como `monsieur`.
- El texto se lee tal como está escrito, manteniendo mayúsculas; el front end elimina las comillas.
- Los caracteres fuera del conjunto de símbolos entrenado se descartan, lo que puede producir lecturas incompletas si no se normaliza la entrada.
- No usar everyvoice 0.5.0: convierte incorrectamente los checkpoints de la versión 1.2 de FastSpeech2 y el modelo produce galimatías o falla al cargar. Debe usarse la serie 0.3.1-0.4.1.
- Es un modelo de un solo hablante: no permite cambio de voz ni clonación.
- Entrenado sobre 18,27 horas de un único lector de LibriVox, por lo que la voz y el estilo quedan limitados al dominio de habla leída de ese locutor.
- Riesgo de alucinación y artefactos acústicos en texto fuera de dominio, así como degradación de la prosodia en frases muy largas o con puntuación atípica.
- No se documentan sesgos específicos más allá de los derivados del corpus de origen (un único lector de audiolibros).
- La licencia CC0-1.0 permite uso comercial sin restricciones declaradas, pero el autor no ofrece garantías sobre el modelo.
- Las rutas de datos de las configuraciones incluidas corresponden al clúster de entrenamiento y no son directamente reutilizables sin adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidguzmanr/EveryVoice-CSS10-French
- Repositorio de EveryVoice: https://github.com/EveryVoiceTTS/EveryVoice
- Paper de FastSpeech2: https://arxiv.org/abs/2006.04558
- Paper de HiFi-GAN: https://arxiv.org/abs/2010.05646
