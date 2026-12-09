# Bretagne/whisper-large-v3-turbo-audio_br-texte_fr_v0

## Resumen

Whisper large-v3 turbo audio br a texto fr v0 es un ajuste fino del modelo Whisper large-v3-turbo de OpenAI, desarrollado por el usuario Bretagne. El modelo resuelve una tarea concreta: recibir audio en bretón y generar la traducción directa al francés, en lugar de transcribir en el mismo idioma. Se trata de un experimento de referencia (baseline) entrenado durante un fin de semana sobre una GPU A100, con unas quince horas de entrenamiento efectivo.

El modelo parte de la arquitectura Whisper large-v3-turbo, un transformer encoder-decoder de tipo seq2seq especializado en reconocimiento automático del habla. Con 808.878.080 parámetros totales, es sensiblemente más pequeño que la versión large-v3 completa, lo que reduce los requisitos de cómputo. El repositorio ocupa 9,7 GB y los pesos se distribuyen en formato safetensors.

La relevancia de este modelo es limitada y de carácter exploratorio: el propio autor advierte que el resultado es claramente inferior a su variante de transcripción bretón-bretón y que debe considerarse una primera versión para establecer una línea base. Aun así, resulta interesante como ejemplo de adaptación de Whisper a una tarea de traducción de voz a texto para un idioma de bajos recursos como el bretón.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder seq2seq) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, según la arquitectura Whisper) |
| Tipos de cuantizacion | no disponible (el autor menciona la cuantización como mejora futura, no implementada) |
| Idiomas soportados | bretón (entrada de audio), francés (salida de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Whisper large-v3-turbo de OpenAI (Radford et al., 2022), un transformer encoder-decoder entrenado originalmente para reconocimiento y traducción de voz. El ajuste fino se realizó sobre la tarea de traducción: audio en bretón como entrada y transcripción en francés como salida, aprovechando la capacidad multilingüe y de traducción que Whisper ya incorpora en su preentrenamiento.

Los datos de entrenamiento provienen de la colección de audio en bretón del mismo autor, con las transcripciones traducidas al francés mediante Google Translate. El modelo vio estos datos durante 5 épocas, frente a las 8 épocas de la variante de transcripción bretón-bretón. El entrenamiento se ejecutó en una A100 PCIe de 40/80 GB durante 15 horas y 58 minutos, con una emisión estimada de 80 g de CO2 equivalente según el calculador de impacto de Lacoste et al. (2019). No se documentan fases de RLHF ni DPO.

## Capacidades

- Traducción de voz a texto: recibe audio en bretón y genera texto en francés de forma directa.
- Reconocimiento automático del habla multilingüe heredado del preentrenamiento de Whisper.
- Procesamiento de segmentos de audio de hasta 30 segundos, conforme a la arquitectura Whisper.
- Uso mediante pipelines de Hugging Face Transformers con configuración explícita de idioma y tarea de traducción.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades adicionales.

## Casos de uso

- Traducción de archivos audiovisuales en bretón al francés: el modelo permite generar subtítulos en francés a partir de grabaciones en bretón sin pasar por una etapa separada de transcripción y traducción.
- Digitalización de patrimonio oral bretón: entrevistas, cuentos o grabaciones etnográficas pueden convertirse a texto francés para su catalogación y consulta.
- Investigación lingüística comparada: sirve como referencia para estudiar el comportamiento de Whisper en tareas de traducción de idiomas de bajos recursos.
- Evaluación de pipelines de voz: útil como baseline en experimentos que comparen estrategias de traducción directa frente a transcripción más traducción posterior.
- Prototipado de asistentes para contenidos en bretón: permite experimentar con interfaces que reciban voz en bretón y respondan en francés, siempre con validación humana.
- Generación de material subtitulado para medios locales: cadenas o productoras que trabajen con contenido en bretón pueden usar el modelo para obtener una primera versión en francés que luego se revise manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica cualitativamente que el modelo es notablemente peor que su variante de transcripción bretón-bretón, pero no aporta métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 808 millones de parámetros, en precisión completa rondaría los 3,2 GB de pesos, y en fp16 aproximadamente 1,6 GB, a lo que habría que sumar memoria para activaciones y procesamiento de audio.
- GPU recomendadas: el entrenamiento se realizó en una A100 PCIe de 40/80 GB; para inferencia bastaría con GPUs de gama media, aunque no hay cifras oficiales.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: pipeline de Hugging Face Transformers (`automatic-speech-recognition`) según el ejemplo de la model card. No se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bretagne/whisper-large-v3-turbo-audio_br-texte_fr_v0 | 808.878.080 | no disponible | br, fr | no disponible | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible en la informacion | no disponible | multilingüe | no disponible en la informacion | Hugging Face |
| Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v0 | no disponible en la informacion | no disponible | br | no disponible en la informacion | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. La variante bretón-bretón del mismo autor se cita como claramente superior en la propia model card.

## Limitaciones y advertencias

- El autor califica el modelo como un experimento y una versión 0 sin pretensiones, pensada para establecer una línea base.
- El rendimiento es notablemente inferior al de la variante de transcripción bretón-bretón según el propio autor.
- La calidad depende en gran medida de la calidad de las traducciones de Google Translate usadas como referencia durante el entrenamiento.
- Solo se entrenó durante 5 épocas, frente a las 8 de la variante de transcripción.
- Riesgo de alucinación y errores de traducción inherente a los modelos de voz a texto; requiere validación humana en producción.
- La licencia no está disponible, lo que impide confirmar si se permite el uso comercial.
- No se documentan sesgos específicos, pero al derivar de Whisper y de traducciones automáticas puede heredar sesgos de ambos.
- El ámbito de idiomas está restringido a audio en bretón y salida en francés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bretagne/whisper-large-v3-turbo-audio_br-texte_fr_v0
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Variante de transcripción bretón-bretón: https://huggingface.co/Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v0
- Colección de datos de ajuste fino ASR en bretón: https://huggingface.co/collections/Bretagne/br-audio-finetuning-asr-en-breton-67a27f1fcf9d856beb5c97b9
- Paper de Whisper (Radford et al.): https://arxiv.org/abs/1910.09700
- Calculador de impacto de Lacoste et al.: https://mlco2.github.io/impact#compute
