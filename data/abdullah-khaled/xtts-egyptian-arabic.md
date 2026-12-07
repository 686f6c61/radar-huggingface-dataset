# abdullah-khaled/xtts-egyptian-arabic

## Resumen

XTTS-v2 Egyptian Arabic es un ajuste fino del modelo de síntesis de voz Coqui XTTS-v2, adaptado específicamente al dialecto árabe egipcio. Lo desarrolla el usuario independiente abdullah-khaled y se distribuye como checkpoint de investigación en Hugging Face. El modelo parte de la arquitectura XTTS-v2 de Coqui, un sistema TTS autorregresivo con capacidad de clonación de voz mediante audio de referencia, y ha sido reentrenado sobre un corpus de un único hablante en árabe egipcio para mejorar la naturalidad en ese dialecto frente al modelo base.

El modelo resuelve un problema concreto: la mayoría de sistemas TTS multilingües tratan el árabe como una única lengua y producen una pronunciación sesgada hacia el árabe estándar moderno (MSA), lo que suena artificial en contextos egipcios. Este checkpoint permite generar voz con acento y prosodia egipcios a partir de texto, condicionando el timbre mediante un clip de referencia de 6 a 30 segundos. El repositorio ocupa 2,1 GB y se distribuye en formato PyTorch (`model.pth`) junto con configuración y vocabulario.

Es relevante ahora porque el ecosistema Coqui TTS sigue vivo a través del fork comunitario `coqui-tts`, y los ajustes finos dialectales de XTTS son una vía accesible para investigadores que trabajan en lenguas de bajos recursos o variedades dialectales. No obstante, el autor marca explícitamente el modelo como solo para investigación, sin evaluación de robustez ni seguridad, y prohíbe su uso en producción o con fines comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XTTS-v2 (TTS autorregresivo basado en transformer con condicionamiento por latentes de referencia y speaker embedding) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (soporta división automática de texto largo con `enable_text_splitting`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar (árabe), arz (árabe egipcio); en la práctica se usa el código `ar` en inferencia |
| Licencia | Coqui Public Model License (coqui-public-model-license), uso solo de investigación |
| Formato de pesos | PyTorch (`model.pth`), más `config.json` y `vocab.json` |
| Frecuencia de muestreo de salida | 24.000 Hz |
| Frecuencia de muestreo de entrenamiento | 22.050 Hz mono |
| Framework | Coqui TTS (`XttsConfig` / `Xtts`) |
| Modelo base | coqui/XTTS-v2 |
| Dataset de ajuste | abdullah-khaled/xtts-egyptian-dataset-v2 (un solo hablante) |
| Tamano del repositorio | 2,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura XTTS-v2, un sistema de síntesis de voz que combina un modelo autorregresivo tipo GPT para generar tokens de audio discretos con un decodificador vocacional que reconstruye la forma de onda a 24 kHz. La clonación de voz se consigue mediante dos mecanismos de condicionamiento: un latente GPT extraído de un clip de referencia (`gpt_cond_latent`) y un embedding de hablante (`speaker_embedding`). En inferencia, el modelo acepta texto, un código de idioma y ambos condicionantes para producir audio con el timbre y la prosodia del hablante de referencia.

El ajuste fino se realizó sobre el dataset `xtts-egyptian-dataset-v2`, compuesto por clips a nivel de frase de hasta 12 segundos, mono a 22.050 Hz, de un único hablante egipcio. Las transcripciones fueron generadas por un LLM y no están verificadas por completo por humanos, lo que introduce ruido potencial en la supervisión. El autor no documenta hiperparámetros, número de épocas, tasa de aprendizaje, tamaño de lote ni hardware de entrenamiento; esa sección queda como plantilla sin rellenar en la model card. No se menciona RLHF, DPO ni ninguna técnica de alineación adicional.

## Capacidades

- Síntesis de voz (text-to-speech) en árabe egipcio a partir de texto de entrada.
- Clonación de voz mediante audio de referencia de 6 a 30 segundos, con condicionamiento por latentes y speaker embedding.
- Generación de audio a 24 kHz con control de expresividad mediante parámetros de muestreo (`temperature`, `top_k`, `repetition_penalty`).
- División automática de texto largo (`enable_text_splitting`) para entradas que exceden la longitud manejable en una pasada.
- Soporte de dos códigos de idioma declarados (`ar` y `arz`), aunque en la práctica la inferencia usa `ar` porque XTTS no tiene un código dedicado para egipcio.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio de entrada como comprensión ni modo de pensamiento. Es exclusivamente un modelo TTS.

## Casos de uso

- Investigación en síntesis de voz dialectal: el modelo sirve como punto de partida para estudiar prosodia y fonética del árabe egipcio, comparando la salida con el XTTS-v2 base y midiendo mejoras en naturalidad percibida.
- Reproducibilidad de ajustes finos de XTTS: investigadores que quieran replicar el pipeline de fine-tuning sobre un corpus de un solo hablante pueden usar este checkpoint y su dataset como referencia metodológica.
- Demos educativas de clonación de voz: en un entorno controlado de aula o laboratorio, se puede demostrar cómo funciona el condicionamiento por audio de referencia y discutir sus implicaciones éticas.
- Generación de datasets sintéticos para ASR: en investigación no comercial, el audio generado puede servir para aumentar datos de entrenamiento de reconocedores de voz en egipcio, siempre que se documente su origen sintético.
- Evaluación de robustez de TTS: el checkpoint permite estudiar cómo se degrada la calidad con referencias ruidosas, textos largos o parámetros de muestreo extremos, alimentando literatura sobre limitaciones de XTTS.
- Prototipado de accesibilidad en árabe egipcio: para pruebas de concepto internas de lectura de texto en voz alta para personas con discapacidad visual, sin desplegar en producción y asumiendo la restricción de licencia.
- Benchmarking de dialectos: comparar la calidad de este ajuste frente a otros TTS multilingües en árabe para cuantificar la brecha entre MSA y egipcio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas como MOS, WER del transcriptor, similitud de hablante (SECS) ni comparaciones cuantitativas con otros sistemas. Solo se ofrece un audio de muestra (`output.wav`) generado con los parámetros recomendados, sin evaluación formal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del checkpoint (2,1 GB en `model.pth`) y la naturaleza del modelo, se espera que quepa en GPUs consumer con al menos 6-8 GB de VRAM, aunque el dato no está confirmado por el autor.
- GPU recomendadas: no especificadas. Por el tamaño del modelo, una RTX 3060/4060 o superior debería ser suficiente; A100 o H100 no son necesarias para inferencia.
- Compatibilidad con GPU consumer: probable en tarjetas con 8 GB o más, aunque no verificado.
- CPU: el propio autor advierte de que XTTS en CPU es lento y recomienda ajustar `torch.set_num_threads(os.cpu_count())`.
- Opciones de despliegue: Coqui TTS (`coqui-tts`, fork mantenido) es la vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XTTS-v2 Egyptian Arabic (este) | no disponible (2,1 GB de pesos) | Texto + referencia de 6-30 s | ar, arz | Coqui Public Model License (solo investigación) | Hugging Face, 57 descargas |
| coqui/XTTS-v2 (base) | no disponible | Texto + referencia de audio | Multilingüe (incluye ar) | Coqui Public Model License | Hugging Face, ampliamente usado |
| Otros TTS multilingües open source | no disponible | Texto (+ referencia según modelo) | Variable | Variable | Variable |

La comparación cuantitativa con alternativas no está disponible porque no se han publicado métricas. Frente al XTTS-v2 base, la diferencia principal es el ajuste al dialecto egipcio y el corpus de un solo hablante; frente a otros TTS open source, la ventaja es la clonación de voz integrada y la desventaja es la licencia restrictiva y el estado experimental.

## Limitaciones y advertencias

- El autor declara explícitamente que es un checkpoint experimental solo para investigación, no evaluado en robustez, seguridad ni fiabilidad, y prohíbe su uso en producción.
- Uso comercial no permitido: la Coqui Public Model License restringe el uso comercial, incluidos productos de pago, APIs y contenido monetizado.
- Prohibición de clonar o imitar voces sin consentimiento; la model card trunca esta sección, pero la restricción es coherente con la licencia y con el uso de clonación.
- Transcripciones del dataset generadas por LLM y no verificadas por humanos, lo que puede introducir errores de pronunciación o alucinaciones fonéticas.
- Entrenado sobre un único hablante, por lo que la diversidad de timbres y acentos egipcios es limitada; la clonación con referencias fuera de dominio puede degradarse.
- Riesgo de artefactos, repeticiones y bucles en la salida; el autor recomienda `repetition_penalty=5.0` para mitigarlo, lo que sugiere que el problema es conocido.
- Sin código de idioma dedicado para egipcio en XTTS: se usa `ar`, lo que puede mezclar rasgos de MSA con egipcio.
- No hay datos de sesgos, pero al ser un modelo de voz de un solo hablante y con datos no verificados, existe riesgo de sesgo de hablante y de calidad desigual entre frases.
- No apto para aplicaciones de accesibilidad en producción ni para atención al cliente real sin una evaluación adicional exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullah-khaled/xtts-egyptian-arabic
- Dataset de ajuste: https://huggingface.co/datasets/abdullah-khaled/xtts-egyptian-dataset-v2
- Modelo base Coqui XTTS-v2: https://huggingface.co/coqui/XTTS-v2
- Licencia Coqui Public Model License: https://coqui.ai/cpml
- Fork mantenido de Coqui TTS: paquete `coqui-tts` en PyPI (instalable con `pip install coqui-tts`)
- Audio de muestra: `output.wav` dentro del repositorio del modelo
