# minpeter/koasr-nano-450m

## Resumen

KoASR-Nano-450M es un modelo de reconocimiento automatico del habla (ASR) especializado en coreano y en code-switching coreano-ingles, desarrollado por el usuario minpeter. Se trata de un fine-tuning y destilacion del modelo CohereLabs/cohere-transcribe-2.0-nano (450M parametros, licencia Apache-2.0), orientado a dictado por voz en produccion con garantias estrictas de seguridad comercial. El modelo forma parte de la suite KoASR Commercial-Safe Korean ASR Suite, que se presenta como libre de datos de AI Hub, de material CC-BY-NC y de fuga de benchmarks.

Con 455.985.527 parametros reales (segun safetensors) y un repositorio de 0,9 GB, el modelo se posiciona como una alternativa sub-1B de pesos abiertos para ASR coreano. Su propuesta diferencial no es solo la precision, sino la robustez en escenarios criticos de produccion: cero alucinaciones en silencio (0 de 290 clips), cero fugas de caracteres chinos (CJK) y preservacion de la cabeza de alineamiento a nivel de palabra con resolucion de 10 ms.

El modelo es relevante ahora porque cubre un nicho poco atendido: ASR coreano con licencia permisiva, seguro para uso comercial y con comportamiento controlado ante silencio y ruido, donde modelos como Whisper llegan a alucinar en el 63,8 % al 84,8 % de los clips silenciosos. Su ventana de contexto y arquitectura exacta no estan detalladas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR basado en CohereLabs/cohere-transcribe-2.0-nano) |
| Parametros totales | 455.985.527 (450M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko), ingles (en), con code-switching ko-en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su identificador cohere_asr_v2 y su naturaleza de modelo de reconocimiento automatico del habla. El modelo se construye mediante fine-tuning y destilacion a partir de CohereLabs/cohere-transcribe-2.0-nano, usando CohereLabs/cohere-transcribe-2.0 (2.0B, Apache-2.0) como profesor. El proceso combina tres tecnicas: destilacion online Top-64 de logits junto con un proyector de similitud coseno de 1024 dimensiones, GRPO-MWER on-policy con multiples temperaturas (optimizacion directa sobre la metrica de error de palabras) y un merging asimetrico de cuatro vias con conciencia de escritura (script-aware).

El entrenamiento esta disenado explicitamente para evitar regresiones: la model card reporta una verificacion 1 contra 1 frente al modelo base en 13 de 13 puertas de evaluacion, sin ninguna regresion. Ademas del ajuste de precision, se incorpora una cabeza de alineamiento (alignment_head) que preserva marcas temporales a nivel de palabra con resolucion de 10 ms. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas adicionales de RLHF o DPO mas alla del GRPO-MWER mencionado.

## Capacidades

- Reconocimiento automatico del habla en coreano con alta precision en audio limpio de 16 kHz y de banda estrecha de 8 kHz.
- Manejo de code-switching coreano-ingles en la misma emision, incluyendo habla con acento ingles coreano.
- Dictado por voz en condiciones reales: microfonos integrados de portatil, auriculares AirPods y ruido de entorno.
- Robustez ante silencio y ruido: cero alucinaciones en 290 clips de silencio, ruido de sala y silencio sesgado con 20 palabras clave.
- Cero fugas de caracteres chinos (CJK/Hanzi) en todas las evaluaciones.
- Alineamiento temporal a nivel de palabra con resolucion de 10 ms mediante alignment_head.
- Reconocimiento de nombres propios reales sin pistas previas (recall del 75,68 %).
- Soporte de sesgo por palabras clave (hotwords) sin degradar el comportamiento en silencio.
- Etiquetas de idioma ko y en declaradas; no se documentan capacidades de vision, audio generativo ni tool calling (no aplica a un modelo ASR).

## Casos de uso

- Dictado por voz en productividad personal: el modelo transcribe audio de microfonos integrados de portatiles (validado en ThinkPad X1C) con un CER del 6,38 % en coreano y code-switching, adecuado para herramientas de escritura por voz.
- Transcripcion de reuniones con code-switching: equipos coreanos que intercalan terminos tecnicos en ingles se benefician de un CER del 16,42 % en el benchmark HiKE, muy por debajo de alternativas como Whisper large-v3-turbo (33,78 %).
- Subtitulado y actas con marcas temporales: la alignment_head de 10 ms permite generar subtitulos sincronizados a nivel de palabra sin post-procesado adicional de alineamiento.
- Atencion al cliente y centros de llamada: la ausencia de alucinaciones en silencio (0 de 290) evita transcripciones fantasma durante pausas, lo que reduce el ruido en analitica de conversaciones y en sistemas de QA automatico.
- Aplicaciones moviles y de borde: con 450M parametros y pesos safetensors de 0,9 GB, es viable su despliegue en entornos con recursos limitados o en GPU de consumo, sirviendo para dictado offline en apps.
- Transcripcion de audio telefonico de banda estrecha: el CER del 3,192 % en Gold 8kHz lo hace apto para grabaciones de call center con muestreo reducido.
- Procesamiento de audio con ruido real: el CER del 3,571 % en el conjunto SVQ-1084 de ruido real lo respalda para entornos no controlados.
- Reconocimiento de nombres propios en CRM: el recall del 75,68 % sin pistas previas mejora la captura de nombres de clientes en formularios por voz.

## Benchmarks y rendimiento

Los resultados proceden del arnes de 6 puertas identico para todos los modelos (5.346 emisiones de voz mas 290 clips de silencio, ruido y hotwords).

| Modelo | Licencia | Parametros | Gold 16k (kocer) | Gold 8k (kocer) | SVQ-1084 ruido (CER) | AirPods-44 (CER) | X1C KO-CS (CER) | X1C EN (CER) | HiKE CS (CER) | Nombres reales (recall) | Silencio-290 (aluc.) | Fugas CJK |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| minpeter/koasr-nano-450m | Apache-2.0 | 450M | 2,788 % | 3,192 % | 3,571 % | 9,06 % | 6,38 % | 7,77 % | 16,42 % | 75,68 % | 0,0 % (0/290) | 0 |
| CohereLabs/cohere-transcribe-2.0-nano | Apache-2.0 | 450M | 2,912 % | 3,251 % | 5,769 % | 11,24 % | 6,94 % | 8,45 % | 18,65 % | 70,27 % | 0,0 % (0/290) | 1 |
| openai/whisper-large-v3-turbo | MIT | 809M | 3,057 % | 3,386 % | 6,928 % | 14,47 % | 10,40 % | 9,12 % | 33,78 % | 64,86 % | 77,9 % (226/290) | 0 |
| minpeter/koasr-0.6b (v4.2) | Apache-2.0 | 600M | 3,899 % | 4,540 % | 5,965 % | 18,00 % | 11,23 % | 8,45 % | 23,80 % | 56,76 % | 23,1 % (67/290) | 2 |
| Qwen/Qwen3-ASR-0.6B (Base) | Apache-2.0 | 600M | 4,528 % | 5,023 % | 9,686 % | 18,08 % | 12,21 % | 6,76 % | 27,78 % | 59,46 % | 30,7 % (89/290) | 4 |
| minpeter/koasr-stream-0.6b | OpenMDW-1.1 | 600M | 5,068 % | 5,726 % | 10,799 % | 26,10 % | 15,81 % | 31,08 % | 65,81 % | 59,46 % | 0,0 % (0/290) | 0 |
| minpeter/koasr-244m (v2.2) | Apache-2.0 | 244M | 5,077 % | 5,715 % | 3,507 % | 19,65 % | 16,30 % | 15,88 % | 41,69 % | 60,81 % | 84,8 % (246/290) | 2 |
| openai/whisper-small | Apache-2.0 | 244M | 7,559 % | 9,003 % | 14,849 % | 29,50 % | 19,28 % | 13,51 % | 59,43 % | 54,05 % | 63,8 % (185/290) | 9 |

Verificacion de cero regresiones frente al modelo base (13 de 13 puertas): Gold 16k kocer baja de 2,912 % a 2,788 % (Raw CER de 3,923 % a 3,554 %); Gold 8k kocer de 3,251 % a 3,192 % (Raw CER de 4,214 % a 3,925 %); AirPods-44 de 11,242 % a 9,063 %; X1C KO-CS de 6,935 % a 6,380 %; X1C EN de 8,446 % a 7,770 %. Las puertas de silencio (0/290) y fugas CJK (de 1 a 0) tambien se mantienen o mejoran.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450M parametros en precision completa (fp32) se requieren aproximadamente 1,8 GB solo para pesos; en fp16/bf16 unos 0,9 GB; en cuantizacion de 8 bits unos 0,45 GB y en 4 bits aproximadamente 0,25 GB (estimaciones teoricas a partir del recuento de parametros, no confirmadas en la informacion disponible).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente para fp16; A100, H100 o RTX 4090 ofrecen margen de sobra y permiten alto throughput en lote.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun los tags; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Enfoque | Ventaja principal | Limitacion |
|---|---|---|---|---|---|
| minpeter/koasr-nano-450m | 450M | Apache-2.0 | ASR coreano y code-switching ko-en | Mejor precision sub-1B en dictado real y cero alucinaciones en silencio | Solo ko/en; ecosistema pequeno (0 descargas, 0 likes) |
| CohereLabs/cohere-transcribe-2.0-nano | 450M | Apache-2.0 | ASR multilingue base | Base solida, sin regresiones frente a la que se mejora | Peor en dictado real, ruido y code-switching |
| openai/whisper-large-v3-turbo | 809M | MIT | ASR multilingue generalista | Amplio soporte de idiomas y ecosistema maduro | Alucinaciones en silencio (77,9 %) y peor CER en coreano |
| Qwen/Qwen3-ASR-0.6B | 600M | Apache-2.0 | ASR multilingue | Mejor CER en ingles acentuado (6,76 %) | Peor en coreano limpio y code-switching |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado principalmente para coreano y code-switching ko-en, su rendimiento en otros idiomas distintos del ingles es incierto.
- Riesgo de alucinacion: bajo en silencio segun las pruebas (0 de 290 clips), pero persiste el riesgo general de errores en audio con ruido extremo, solapamiento de hablantes o dominios acusticos no vistos.
- Limitaciones de contexto o idioma: solo declara ko y en; no se especifica la longitud de contexto ni el manejo de audio largo mas alla de lo que permita el modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene conservar el aviso de licencia y verificar las obligaciones del modelo base CohereLabs/cohere-transcribe-2.0-nano.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion externa de la comunidad; los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente. La nota de la model card senala que minpeter/koasr-244m supera ligeramente al modelo en utterances cortas SVQ (3,507 % frente a 3,571 %), aunque con graves problemas de alucinacion en silencio, por lo que la eleccion depende del escenario.
- No se documentan cuantizaciones oficiales publicadas ni formatos GGUF; habria que generarlas a partir de los pesos safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minpeter/koasr-nano-450m
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo profesor: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Coleccion KoASR Commercial-Safe Korean ASR Suite: https://huggingface.co/collections/minpeter/koasr-commercial-safe-korean-asr-suite
- Modelo relacionado minpeter/koasr-244m: https://huggingface.co/minpeter/koasr-244m
- Modelo relacionado minpeter/koasr-0.6b: https://huggingface.co/minpeter/koasr-0.6b
- Modelo relacionado minpeter/koasr-stream-0.6b: https://huggingface.co/minpeter/koasr-stream-0.6b
- Modelo comparado Qwen/Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Modelo comparado openai/whisper-large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Modelo comparado openai/whisper-small: https://huggingface.co/openai/whisper-small
