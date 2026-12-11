# mojonk/emily-youcis-rvc

## Resumen

Emily Youcis es un modelo de conversion de voz (voice conversion) basado en RVC v2 (Retrieval-based Voice Conversion, version 2) con una frecuencia de muestreo interna de 40 kHz. Lo publica el usuario mojonk en Hugging Face bajo el identificador `mojonk/emily-youcis-rvc`. No es un modelo de lenguaje: es un modelo generativo de audio entrenado para transformar la voz de una grabacion de entrada en la timbrica de una voz concreta (la de Emily Youcis), manteniendo el contenido linguistico y la prosodia del audio original.

El modelo se entrena sobre un conjunto de 787 clips que suman aproximadamente 28 minutos de audio, que combinan canto y habla, durante 200 epochs en una GPU RTX 4090 alquilada en RunPod en octubre de 2026. El repositorio (0,3 GB) contiene un checkpoint en formato `.pth` y un indice de caracteristicas `.index`, que es el empaquetado habitual de RVC para permitir la recuperacion de caracteristicas acusticas durante la inferencia.

Su relevancia es limitada y muy especializada: se trata de un modelo comunitario de un unico hablante, sin pipeline declarado, sin benchmarks publicados y con cero descargas y likes en el momento de la consulta. Resulta util unicamente para experimentos de clonacion de voz o conversion de timbre dentro del ecosistema RVC, no como componente de un sistema de IA general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (Retrieval-based Voice Conversion, version 2), basada en HuBERT para extraccion de caracteristicas y un decoder VITS/NSF-HiFiGAN para sintesis; 40 kHz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (pesos `.pth` en precision de entrenamiento) |
| Idiomas soportados | no disponible (el idioma depende del audio de entrada) |
| Licencia | other (sin terminos concretos especificados en la model card) |
| Formato de pesos | `.pth` (checkpoint PyTorch) + `.index` (indice de caracteristicas FAISS) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar de RVC v2: un extractor de caracteristicas (tipicamente HuBERT) convierte el audio de entrada en representaciones latentes, un codificador de contenido y un decoder generativo reconstruyen la forma de onda con la timbrica objetivo, y un indice `.index` permite recuperar vecinos acusticos del hablante para mejorar la fidelidad del timbre. La frecuencia de 40 kHz indica que el modelo fue entrenado en la configuracion de alta calidad de RVC v2.

El entrenamiento se realizo en octubre de 2026 sobre una GPU RTX 4090 alquilada en RunPod, con 200 epochs y un dataset de 787 clips (aproximadamente 28 minutos) que mezcla canto y habla. La model card no documenta el numero de tokens de audio, la composicion exacta del dataset, ni si hubo etapas de ajuste fino adicionales. El autor indica ajustes de inferencia recomendados: pitch 0, protect 0.33 y seguimiento de tono con RMVPE.

## Capacidades

- Conversion de voz (voice-to-voice): transforma la timbrica de un audio de entrada en la voz de Emily Youcis conservando el contenido y la prosodia.
- Soporte de canto y habla: el dataset de entrenamiento incluye ambas modalidades, por lo que el modelo puede aplicarse a clips cantados y a locucion.
- Control de tono: permite ajustar el pitch de salida y usar seguimiento de tono RMVPE para preservar la melodia.
- Parametro protect: ajusta la proteccion de consonantes y detalles de articulacion durante la conversion.
- Recuperacion de caracteristicas mediante indice `.index`: mejora la similitud timbrica con el hablante objetivo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido de un LLM; su alcance es exclusivamente audio.

## Casos de uso

- Clonacion de voz para doblaje experimental: usar el modelo para sustituir la voz de un actor por la de Emily Youcis en un clip corto, aprovechando el soporte de habla y canto del dataset de entrenamiento.
- Conversion de pistas vocales musicales: aplicar RVC sobre una grabacion cantada para obtener una version con el timbre objetivo, con pitch 0 y RMVPE para mantener la melodia.
- Prototipado de personajes en produccion audiovisual: generar variantes de voz para un personaje ficticio en maquetas o animaticos antes de contratar una locucion definitiva.
- Investigacion en conversion de voz: servir como checkpoint de referencia para comparar tecnicas de RVC v2, medir similitud timbrica o evaluar el efecto del indice `.index`.
- Creacion de contenido en streaming o videojuegos: integrar el modelo en una cadena de audio en tiempo real para modificar la voz del creador, siempre que se respeten los derechos de imagen y voz.
- Pruebas de robustez y deteccion de deepfakes: emplear el modelo como muestra positiva en conjuntos de evaluacion de sistemas de deteccion de audio sintetico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; en RVC v2 el checkpoint `.pth` de un solo hablante suele ocupar entre 50 y 200 MB y la inferencia cabe holgadamente en GPUs de consumo, aunque el dato exacto no esta documentado.
- GPU recomendadas: el entrenamiento se realizo en una RTX 4090; para inferencia se puede usar cualquier GPU NVIDIA compatible con PyTorch, incluidas RTX 3060, 3080, 4070 o 4090.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPUs NVIDIA con al menos 4-6 GB de VRAM, aunque el requisito exacto no esta publicado.
- Opciones de despliegue: el ecosistema RVC (por ejemplo, la interfaz web de RVC, `rvc-python` o integraciones en Applio) permite cargar el `.pth` y el `.index`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Emily Youcis RVC v2 | RVC v2, un hablante | 40 kHz | 787 clips, ~28 min | other | Hugging Face (0 descargas) |
| Otros checkpoints RVC v2 comunitarios | RVC v2, un hablante | 32-48 kHz segun entrenamiento | Variable | Variable | Hugging Face, weights.gg |
| Modelos de conversion de voz tipo So-VITS-SVC | SVC | 44,1 kHz | Variable | Variable | Hugging Face, GitHub |
| Modelos TTS comerciales (p. ej. ElevenLabs) | TTS neuronal | 44,1-48 kHz | Propietario | Propietaria | API de pago |

No se dispone de datos de rendimiento comparativo para este checkpoint concreto.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre un unico hablante y un dataset pequeno (~28 min), el modelo puede generalizar mal a voces de entrada muy distintas en registro, idioma o acento.
- Riesgo de artefactos y alucinacion acustica: la conversion puede introducir ruido, vibrato artificial o distorsion en consonantes, especialmente fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: el idioma no esta declarado; el modelo reproduce el contenido del audio de entrada pero su calidad puede degradarse con idiomas no representados en el dataset.
- Restricciones de licencia: la licencia es `other` sin terminos explicitos; no se autoriza implicitamente el uso comercial y conviene contactar con el autor antes de cualquier despliegue productivo.
- Riesgo legal y etico: la clonacion de la voz de una persona real puede infringir derechos de imagen, voz o personalidad; es necesario contar con consentimiento explicito.
- Caveat para produccion: el repositorio tiene cero descargas, cero likes y no declara pipeline; no hay evidencia de validacion externa ni de mantenimiento.
- Fecha de creacion futura (2026-12-10): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/mojonk/emily-youcis-rvc
- Repositorio RVC original (RVC-Project/Retrieval-based-Voice-Conversion-WebUI): https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- Documentacion de RMVPE (seguimiento de tono): no disponible en la informacion proporcionada
- Paper de RVC / HuBERT: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible
