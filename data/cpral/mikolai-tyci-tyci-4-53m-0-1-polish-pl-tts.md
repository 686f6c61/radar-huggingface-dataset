# cpral/MikolAI-Tyci-Tyci-4.53M-0.1-Polish-PL-TTS

## Resumen

MikołAI Tyci Tyci 4.53M 0.1 es un sintetizador de voz (text-to-speech) en polaco desarrollado por el usuario cpral, publicado en Hugging Face bajo el identificador cpral/MikolAI-Tyci-Tyci-4.53M-0.1-Polish-PL-TTS. Se trata de un modelo extremadamente pequeno, con 4,533 millones de parametros, que genera audio mono a 24 kHz con una unica voz masculina. Su nombre ("Tyci Tyci" significa algo asi como "pequenito" en polaco coloquial) refleja su vocacion de modelo minimo.

El modelo emplea la arquitectura tiny-voca, un diseno ligero orientado a sintesis de voz, y su codigo de entrenamiento es un fork del proyecto slyszeglosy. Esta entrenado exclusivamente sobre habla sintetica polaca generada por VoxCPM2, lo que lo convierte en un caso interesante de destilacion o clonacion de un TTS mayor hacia un modelo de bolsillo.

Es relevante para quienes necesitan un TTS polaco de un solo hablante que quepa en cualquier equipo, incluso CPU, con un peso de repositorio de unos 0,3 GB. No es un modelo de lenguaje general: no razona, no genera texto ni codigo, solo convierte texto polaco en audio. Su licencia OpenMDW 1.1 condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca (sintesis de voz ligera, red de 4.533 M de parametros) |
| Parametros totales | 4,53 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no procesa contexto conversacional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | inference.pt (PyTorch) y config.json |
| Frecuencia de muestreo de salida | 24 kHz, mono |
| Voces | una voz masculina |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura tiny-voca, un diseno de red neuronal compacta para text-to-speech, con un total de 4,533 millones de parametros. La inferencia se realiza mediante el paquete tiny_voca, que carga un checkpoint inference.pt junto con su config.json y un frontend de normalizacion de texto (match_frontend) que prepara la entrada en polaco. La salida es audio mono a 24 kHz.

El entrenamiento se realizo sobre 206 horas de habla sintetica polaca generada por VoxCPM2, es decir, el modelo aprende a imitar la distribucion de un TTS mayor en lugar de grabaciones humanas directas. El autor detalla el proceso en hardware local con 8 GPU RTX 3090 Ti. A partir del paso 22.000 y hasta el 40.000, la mitad de las emisiones usaron prosodia registrada; desde el paso 60.000 el coeficiente de gradiente adversarial se fijo en 6; y a partir del paso 76.000 el presupuesto por GPU fue de 4.500 frames y un maximo de 16 emisiones con tasa de aprendizaje constante de 0,0003. No se menciona uso de RLHF ni DPO, algo esperable en un modelo TTS.

## Capacidades

- Sintesis de voz (text-to-speech) en polaco a partir de texto escrito.
- Generacion de audio mono a 24 kHz con una unica voz masculina.
- Normalizacion de texto de entrada mediante el frontend incluido en tiny_voca.
- Control de semilla (seed) para reproducibilidad de la sintesis.
- Capacidad de generar locuciones de frases sueltas y de textos largos (la model card incluye muestras de relatos completos).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es multilingue: solo polaco.
- No dispone de modo thinking, vision ni audio de entrada.

## Casos de uso

- Audiolibros y relatos en polaco: la model card demuestra la sintesis de textos largos (relatos de Wattpad), por lo que puede emplearse para convertir ficcion o articulos en audio narrado con una voz consistente.
- Sistemas de anuncios y avisos automatizados: mensajes cortos como recordatorios de cita o avisos de tienda, tal como aparece en la muestra "wizyta" de la model card.
- Accesibilidad para hablantes de polaco: lectura en voz alta de contenido web o documentos para personas con discapacidad visual, ejecutable en CPU por su tamano minimo.
- Prototipado de asistentes de voz en polaco: al pesar 0,3 GB y ejecutarse en CPU, sirve para validar flujos de conversion texto-a-voz antes de invertir en un TTS mayor.
- Generacion de contenido para video y podcast: locucion de guiones en polaco con una voz masculina estable y reproducible mediante semilla.
- Integracion en aplicaciones de aprendizaje de idiomas: pronunciacion de frases polacas de ejemplo para estudiantes, con generacion local sin dependencia de servicios en la nube.
- Pruebas de pipeline de audio y evaluacion de TTS: modelo de referencia ligero para comparar calidad o latencia frente a sistemas mayores en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas como MOS, WER ni comparaciones numericas con otros sistemas; solo ofrece muestras de audio de escucha.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; con 4,53 M de parametros el modelo ocupa del orden de decenas de MB en memoria, y el repositorio completo son 0,3 GB.
- GPU recomendadas: no requiere GPU; el ejemplo oficial usa device="cpu". Cualquier GPU consumer moderna (RTX 3060 o superior) es mas que suficiente.
- Cabe en cualquier GPU consumer e incluso en CPU sin problemas.
- Opciones de despliegue: paquete tiny_voca instalado desde el repositorio git del autor (pip install "git+https://github.com/adamo1139/mikolai-tts-tyci.git") junto con huggingface_hub y soundfile. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Frecuencia de salida | Licencia | Enfoque |
|---|---|---|---|---|---|
| MikołAI Tyci Tyci 4.53M 0.1 | 4,53 M | Polaco | 24 kHz mono | OpenMDW 1.1 | TTS ultraligero, una voz |
| VoxCPM2 (fuente de datos) | no disponible | no disponible | no disponible | no disponible | TTS usado para generar el corpus de entrenamiento |
| Otros TTS polacos open source | no disponible | Polaco | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre habla sintetica de VoxCPM2: puede heredar artefactos o sesgos acusticos del generador, no de voces humanas reales.
- Una sola voz masculina: no permite seleccion de hablante ni clonacion.
- Solo polaco: no soporta otros idiomas ni mezcla de lenguas.
- Riesgo de prosodia artificial o pronunciacion incorrecta en palabras extranas, siglas o nombres propios poco frecuentes.
- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones complejas.
- Licencia OpenMDW 1.1: conviene revisar sus terminos antes de un uso comercial, ya que impone condiciones especificas.
- Proyecto de autor individual con 54 descargas y 0 likes: ecosistema limitado, poca validacion externa y riesgo de falta de mantenimiento.
- No se documentan metricas objetivas de calidad (MOS, WER), por lo que la evaluacion subjetiva mediante las muestras es imprescindible antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/MikolAI-Tyci-Tyci-4.53M-0.1-Polish-PL-TTS
- Repositorio de la arquitectura tiny-voca: https://github.com/n4ze3m/tiny-voca
- Proyecto slyszeglosy (base del codigo de entrenamiento): https://github.com/damaon/slyszeglosy
- Paquete de inferencia del autor: https://github.com/adamo1139/mikolai-tts-tyci
- Muestras de audio: https://huggingface.co/cpral/MikolAI-Tyci-Tyci-4.53M-0.1-Polish-PL-TTS/tree/main/probki
- Licencia OpenMDW 1.1: https://huggingface.co/cpral/MikolAI-Tyci-Tyci-4.53M-0.1-Polish-PL-TTS/blob/main/LICENSE
