# Aratako/Semantic-DACVAE-Japanese-32dim-Fast-Decoder

## Resumen

Semantic-DACVAE-Japanese-32dim-Fast-Decoder es un decodificador de audio neuronal publicado por el desarrollador Aratako como variante acelerada de Semantic-DACVAE-Japanese-32dim, un VAE (autoencoder variacional) para voz en japones derivado a su vez de facebook/dacvae-watermarked. El modelo no es un generador de texto ni un TTS completo: es la mitad decodificadora de un codec neuronal que transforma latentes de 32 dimensiones en audio de voz a 24 kHz. Su encoder es congelado e identico bit a bit al del modelo base, de modo que el espacio latente no cambia y el modelo actua como reemplazo directo del decodificador original.

La relevancia practica esta en el coste computacional: el decodificador nuevo tiene 9,2 M de parametros frente a los 65,3 M del original (una reduccion de aproximadamente 7x), lo que se traduce en una decodificacion varias veces mas rapida en GPU y mucho mas rapida en CPU, con una fraccion de la memoria. El precio es que la salida baja de 48 kHz a 24 kHz. El repo ocupa 0,1 GB y se distribuye bajo licencia MIT, lo que facilita su integracion en pipelines de sintesis de voz en japones sin reentrenar los modelos TTS ya entrenados sobre los latentes del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de audio (codec neuronal); decodificador no causal inspirado en la arquitectura del decodificador de Liquid Codec |
| Parametros totales | 9,2 M en el decodificador (el encoder no forma parte de este repo y es identico al del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo audio-to-audio, no basado en atencion de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | no disponible en la informacion proporcionada (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un decodificador de un VAE de audio para voz. Sustituye el decodificador original de 65,3 M de parametros por uno de 9,2 M que sigue la arquitectura del decodificador de Liquid Codec en forma no causal, y genera audio a 24 kHz en lugar de 48 kHz. El encoder se mantiene congelado y bit-identico al de Semantic-DACVAE-Japanese-32dim, por lo que el latente de 32 dimensiones es exactamente el mismo: cualquier latente producido por el encoder del base, o por un modelo TTS entrenado sobre esos latentes, se puede decodificar con este modelo sin reentrenamiento.

El entrenamiento se realizo explicitamente sobre conjuntos de datos de voz en japones. La model card no detalla el numero de tokens, horas de audio, composicion del dataset ni si se aplicaron tecnicas de ajuste fino por preferencias; esos datos no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable es la reduccion de tamano y coste del decodificador manteniendo el espacio latente compartido con el base, lo que permite intercambiarlo como pieza de un pipeline existente.

## Capacidades

- Decodificacion de latentes de 32 dimensiones a audio de voz a 24 kHz.
- Reconstruccion de voz en japones con calidad evaluada mediante PESQ-WB, PESQ-NB, STOI, ESTOI, UTMOS, UTMOSv2, DNSMOS P.808 y DNSMOS OVRL.
- Compatibilidad directa (drop-in) con el encoder y el espacio latente de Semantic-DACVAE-Japanese-32dim.
- Integracion en pipelines TTS entrenados sobre los latentes del modelo base, sin reentrenar.
- Inferencia mas rapida que el decodificador original tanto en GPU como en CPU, con menor uso de memoria.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de vision, audio de entrada directo ni etiquetas think.

## Casos de uso

- Servidores TTS en produccion para japones: sustituir el decodificador original por este en un pipeline de sintesis ya entrenado sobre los latentes de Semantic-DACVAE-Japanese-32dim, reduciendo el coste de decodificacion unas siete veces en parametros y varias veces en tiempo de GPU.
- Sintesis de voz en tiempo real en CPU: al ser mucho mas rapido en CPU y consumir menos memoria, es adecuado para aplicaciones de voz en dispositivos sin GPU dedicada, como asistentes locales o sistemas embebidos.
- Decodificacion por lotes de grandes volumenes de latentes: en tareas offline de generacion de audiolibros, avisos o locuciones, el menor coste por muestra reduce el tiempo total de proceso.
- Prototipado de modelos TTS de investigacion: permite iterar sobre el encoder o el modelo generador de latentes manteniendo un decodificador ligero y rapido de referencia.
- Evaluacion comparativa de codecs: al compartir encoder con el modelo base y con los decodificadores destilados de dena-ai, sirve como linea base rapida en estudios de calidad de reconstruccion de voz.
- Sistemas de voz con restricciones de memoria: en entornos donde el decodificador original de 65,3 M no cabe o compite por VRAM con otros componentes, este decodificador de 9,2 M libera recursos.
- Aplicaciones de accesibilidad y lectura en voz alta en japones: generacion de voz a 24 kHz, frecuencia suficiente para voz inteligible, con requisitos de computo reducidos.

## Benchmarks y rendimiento

Evaluacion en el subconjunto nonpara30 del corpus JVS (100 hablantes x 30 enunciados = 3.000 enunciados no incluidos en entrenamiento; audio mono, remuestreado a 48 kHz, normalizado a -16 LUFS y reconstruido). Todos los decodificadores comparten encoder y decodifican exactamente los mismos latentes.

| Metrica | Audio original | Decodificador original | Fast decoder (este modelo) | w768-48k | w768-24k | w384-48k | w384-24k |
|---|---|---|---|---|---|---|---|
| Parametros del decodificador | - | 65,3 M | 9,2 M | 19,1 M | 19,0 M | 6,2 M | 6,1 M |
| PESQ-WB (mayor es mejor) | - | 3,454 | 3,280 | 3,398 | 3,406 | 3,249 | 3,278 |
| PESQ-NB (mayor es mejor) | - | 3,774 | 3,679 | 3,719 | 3,726 | 3,580 | 3,603 |
| STOI (mayor es mejor) | - | 0,9665 | 0,9604 | 0,9641 | 0,9645 | 0,9580 | 0,9589 |
| ESTOI (mayor es mejor) | - | 0,9397 | 0,9308 | 0,9358 | 0,9365 | 0,9259 | 0,9273 |
| UTMOS (mayor es mejor) | 3,659 | 3,645 | 3,512 | 3,593 | 3,598 | 3,445 | 3,470 |
| UTMOSv2 (mayor es mejor) | 3,619 | 3,260 | 3,224 | 3,070 | 3,074 | 2,737 | 2,840 |
| DNSMOS P.808 (mayor es mejor) | 3,805 | 3,790 | 3,790 | 3,768 | 3,765 | 3,722 | 3,710 |
| DNSMOS OVRL (mayor es mejor) | 3,279 | 3,318 | 3,306 | 3,307 | 3,309 | 3,276 | 3,280 |
| dCER (menor es mejor) | - | 0,37 % | 0,37 % | 0,41 % | 0,38 % | 0,45 % | 0,41 % |

La model card menciona ademas una evaluacion sobre un conjunto de test privado de 5.599 muestras de voz (mayoritariamente japones, no incluidas en entrenamiento), pero la tabla correspondiente aparece truncada en la informacion proporcionada y no se pueden reproducir sus valores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9,2 M de parametros en el decodificador, el peso en precision de 32 bits ronda las decenas de megabytes y en 16 bits la mitad, muy por debajo de 1 GB, aunque la model card no publica cifras concretas.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que la decodificacion es varias veces mas rapida en GPU que el decodificador original.
- Cabe en GPU de consumo: si, por el reducido tamano del decodificador (9,2 M de parametros), aunque no se detallan modelos concretos.
- Opciones de despliegue: no disponible en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el pipeline declarado es audio-to-audio).
- Latencia y throughput estimados: no se publican cifras numericas; solo se afirma que es varias veces mas rapido en GPU y mucho mas rapido en CPU que el decodificador original, con una fraccion de la memoria.

## Comparativa con modelos similares

| Modelo | Parametros del decodificador | Frecuencia de salida | Licencia | Notas |
|---|---|---|---|---|
| Semantic-DACVAE-Japanese-32dim-Fast-Decoder (este modelo) | 9,2 M | 24 kHz | MIT | Decodificador no causal inspirado en Liquid Codec; encoder identico al base |
| Semantic-DACVAE-Japanese-32dim (decodificador original) | 65,3 M | 48 kHz | MIT (heredada del base) | Mayor calidad en UTMOS y PESQ, pero mas lento y pesado |
| dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder w768 | 19,1 M (48 kHz) / 19,0 M (24 kHz) | 48 kHz y 24 kHz | no disponible | Mejor PESQ, STOI y UTMOS que el fast decoder, con mas parametros |
| dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder w384 | 6,2 M (48 kHz) / 6,1 M (24 kHz) | 48 kHz y 24 kHz | no disponible | Menor tamano que el fast decoder, pero peor calidad en la mayoria de metricas |

## Limitaciones y advertencias

- La salida es de 24 kHz, frente a los 48 kHz del decodificador original; se pierde ancho de banda en la parte alta del espectro.
- La calidad objetiva es inferior a la del decodificador original en PESQ-WB (3,280 frente a 3,454), PESQ-NB (3,679 frente a 3,774), STOI (0,9604 frente a 0,9665), ESTOI (0,9308 frente a 0,9397) y UTMOS (3,512 frente a 3,645).
- Entrenado explicitamente sobre voz en japones; el comportamiento con otros idiomas o con audio no vocal no esta documentado.
- No es un modelo de lenguaje ni un TTS completo: requiere un encoder y, en su caso, un modelo generador de latentes para producir voz desde texto.
- La model card no detalla sesgos conocidos, riesgo de alucinacion (no aplica en el sentido habitual de modelos de lenguaje) ni restricciones adicionales de uso comercial; la licencia MIT permite uso comercial.
- La evaluacion en el conjunto de test privado de 5.599 muestras aparece truncada en la informacion disponible, por lo que no se pueden verificar esos resultados.
- No se publican requisitos de hardware, latencias ni formatos de pesos concretos, lo que obliga a medir el rendimiento en el entorno de despliegue real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim-Fast-Decoder
- Modelo base: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Modelo original de Facebook: https://huggingface.co/facebook/dacvae-watermarked
- Liquid Codec (referencia de arquitectura del decodificador): https://huggingface.co/LiquidAI/Liquid-Codec
- Decodificadores destilados de dena-ai: https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder
- Corpus JVS: https://sites.google.com/site/shinnosuketakamichi/research-topics/jvs_corpus
- Paper arXiv 2509.22167 (referencia en los tags): https://arxiv.org/abs/2509.22167
- Paper arXiv 2612.20156 (referencia en los tags): https://arxiv.org/abs/2612.20156
