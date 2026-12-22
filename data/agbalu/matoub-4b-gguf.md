# agbalu/Matoub-4B-GGUF

## Resumen

Matoub-4B-GGUF es la distribucion en formato GGUF de Matoub-4B, un modelo de sintesis de voz (text-to-speech) condicionado por referencia, desarrollado por el usuario agbalu. El modelo sintetiza audio mono a 24 kHz en lengua cabila (kab, taqbaylit), una lengua bereber de Argelia, y admite clonacion de voz a partir de una grabacion de referencia y su transcripcion exacta. La arquitectura subyacente deriva de Boson Higgs TTS 3, un modelo de generacion de audio con codec integrado, aqui adaptado y especializado para el cabileño.

El repositorio publica tres cuantizaciones independientes (Q4_K, Q8_0 y BF16) que conservan los 528 tensores del codec en FP32, con configuracion y tokenizadores embebidos, de modo que no se requiere descargar el codec por separado. Su relevancia radica en ser una de las pocas alternativas abiertas para TTS de clonacion de voz en una lengua de bajos recursos como el cabileño, con mediciones de memoria pico y RTF sobre una H100 NVL MIG 3g.47gb.

La licencia es restrictiva: AƔBALU Community Model License 1.0 para uso personal, educativo, de investigacion y comunitario no comercial, con acuerdo comercial de pago obligatorio para empresas y servicios monetizados, y con las restricciones de la licencia de Boson Higgs TTS 3 que siguen aplicando de forma acumulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Boson Higgs TTS 3 (generador de audio con codec integrado); no se detalla la topologia exacta en la informacion disponible |
| Parametros totales | 4B (segun el nombre del modelo; no se publica desglose) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible; el ejemplo de uso fija `--max-tokens 1500` y las mediciones usan un limite de 600 posiciones |
| Tipos de cuantizacion | Q4_K, Q8_0 y BF16 (GGUF); todos conservan los 528 tensores del codec en FP32 |
| Idiomas soportados | Cabileño (kab / taqbaylit) |
| Licencia | agbalu-community-model-1.0 (uso no comercial personal, educativo, investigacion y comunitario; acuerdo comercial de pago para empresas) mas restricciones de Boson Higgs TTS 3 Research and Non-Commercial License |
| Formato de pesos | GGUF (con configuracion y tokenizadores embebidos) |

## Arquitectura y entrenamiento

El modelo es una adaptacion de Boson Higgs TTS 3, un sistema de generacion de audio con codec integrado que produce audio mono a 24 kHz condicionado por una referencia de voz. La distribucion GGUF aplica cuantizacion a los tensores elegibles del generador, mientras que los 528 tensores del codec se mantienen en FP32 con valores verificados frente al modelo fuente. El runtime necesario es la familia `higgs_audio_tts` de audio.cpp (verificado en v0.9.4, commit `f7ac446fb75e594a6913c846bea6c85b637f6ac0`) con CUDA sobre SM90; un cargador GGUF generico de solo texto no es suficiente.

No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se detalla la arquitectura interna del generador (transformer, difusion o hibrida). El flujo de inferencia nativo no incluye los componentes del paquete Transformers para ASR, verificacion de hablante ni seleccion multi-candidato, por lo que la calidad depende de la referencia y de la decodificacion del propio runtime.

## Capacidades

- Sintesis de voz (text-to-speech) en cabileño con salida de audio mono a 24 kHz.
- Clonacion de voz condicionada por referencia: requiere un archivo de audio de un solo hablante y la transcripcion exacta de lo que se dice en el.
- Generacion condicionada por texto y referencia de voz, con parametros de decodificacion configurables (temperatura 0.8, top-p 0.8, top-k 30 en las mediciones publicadas).
- Ejecucion en GPU CUDA (SM90 verificado); CPU y otros aceleradores no estan cualificados en esta version.
- Conservacion del codec en FP32 en todas las cuantizaciones, sin descarga separada del codec.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio de entrada (ASR) ni modo de pensamiento.

## Casos de uso

- Accesibilidad y lectura en voz alta en cabileño: el modelo puede convertir texto en audio inteligible para personas con discapacidad visual o para contenidos educativos en una lengua con pocos recursos TTS, siempre que se disponga de una referencia de voz limpia y su transcripcion.
- Locucion de contenidos culturales y divulgativos: narracion de articulos, poemas o material didactico en taqbaylit con una voz consistente, usando la clonacion de voz con permiso del hablante.
- Doblaje y audiolibros comunitarios: generacion de voces para proyectos de preservacion linguistica, con la advertencia de que la identidad vocal y la pronunciacion varian segun la grabacion de referencia.
- Prototipado de asistentes de voz en cabileño: integracion en pipelines de investigacion para evaluar TTS en una lengua de bajos recursos, aprovechando las cuantizaciones Q4_K y Q8_0 para iterar con menor huella de memoria.
- Investigacion en clonacion de voz de bajos recursos: el modelo sirve como linea base reproducible en una H100 NVL MIG 3g.47gb con metricas publicadas (CER con Fadhma-300M, coseno de WeSpeaker, SQUIM).
- Generacion de materiales de aprendizaje de idioma: sintetizar frases de ejemplo en cabileño para ejercicios de pronunciacion, con supervision humana y etiquetado claro como voz sintetica.
- Evaluacion de runtimes de audio: el repositorio documenta el uso con audio.cpp y la familia `higgs_audio_tts`, por lo que es util para probar despliegues GGUF de TTS en CUDA SM90.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre una H100 NVL MIG 3g.47gb, con cuatro casos de texto/referencia y dos semillas por caso, un intento de decodificacion por peticion, limite de 600 posiciones, temperatura 0.8, top-p 0.8 y top-k 30:

| Formato | Memoria pico de dispositivo (GB) | RTF en salidas completadas | Completadas / intentadas |
|---|---:|---:|---:|
| BF16 | 9.904 | 0.290 | 5 / 8 |
| Q8_0 | 6.694 | 0.284 | 4 / 8 |
| Q4_K | 4.716 | 0.138 | 5 / 8 |

El RTF es el tiempo de sintesis dividido por la duracion del audio generado (menor es mas rapido); incluye el procesamiento de la referencia y la decodificacion de la forma de onda, excluye la carga del modelo y la evaluacion de calidad, y esta ponderado por la duracion del audio exitoso. Los subconjuntos de peticiones completadas difieren entre formatos, por lo que estos valores no deben interpretarse como una ratio de aceleracion controlada. La memoria es un pico muestreado sobre el uso en reposo del dispositivo, no un requisito minimo de hardware.

En las cuatro peticiones completadas tanto por Q4_K como por BF16 nativo (280 caracteres normalizados):

| Metrica | Q4_K | BF16 |
|---|---:|---:|
| CER con Fadhma-300M | 7,14 % | 8,21 % |
| Coseno de WeSpeaker | 0,542 | 0,546 |
| Calidad SQUIM predicha | 4,180 | 4,191 |

El autor senala que este panel pequeno respalda Q4_K como opcion compacta, pero no demuestra calidad equivalente para todos los hablantes o textos. Q8_0 se ofrece por preferencia de precision, no como ganador medido de calidad. Q4_0 queda excluido tras resultados mas debiles. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque el modelo es de sintesis de voz.

## Requisitos de hardware

- Memoria pico medida en dispositivo: 9,904 GB en BF16, 6,694 GB en Q8_0 y 4,716 GB en Q4_K sobre una H100 NVL MIG 3g.47gb (valores muestreados sobre el uso en reposo, no minimos de hardware).
- GPU recomendadas: H100 NVL (SM90) es el entorno verificado; no se han cualificado CPU ni otros aceleradores en esta version.
- Encaje en GPU de consumo: no disponible; el runtime solo se ha verificado con CUDA en SM90 y no se documenta soporte para RTX 4090 u otras GPU consumer.
- Opciones de despliegue: audio.cpp v0.9.4 (commit `f7ac446fb75e594a6913c846bea6c85b637f6ac0`) con la familia `higgs_audio_tts` y backend CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el modelo base Matoub-4B ofrece interfaz Python.
- Latencia y throughput: RTF medido de 0,290 (BF16), 0,284 (Q8_0) y 0,138 (Q4_K) en salidas completadas; las tasas de finalizacion fueron 5/8, 4/8 y 5/8 respectivamente.
- Tamanos de archivo: Q4_K 3,912 GB, Q8_0 5,934 GB y BF16 9,724 GB (GB decimales). Tamano total del repositorio: 19,6 GB.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de TTS en cabileño ni de cifras de otros sistemas de clonacion de voz para contrastar. La comparativa interna entre cuantizaciones del propio modelo se recoge en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Matoub-4B-GGUF (Q4_K / Q8_0 / BF16) | 4B | No disponible | RTF 0,138-0,290; CER 7,14-8,21 % en panel de 4 casos | No comercial sin acuerdo; restricciones Boson Higgs TTS 3 | GGUF en Hugging Face |
| Alternativas de TTS en cabileño | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia AƔBALU Community Model License 1.0 solo permite uso personal, educativo, de investigacion y comunitario no comercial; el uso empresarial, servicios de pago, trabajos para clientes y salidas monetizadas requieren un acuerdo comercial de pago. Los ejemplos de uso no conceden permiso comercial.
- Las restricciones de la Boson Higgs TTS 3 Research and Non-Commercial License siguen aplicando de forma acumulativa; AƔBALU no puede conceder ni renunciar a los derechos comerciales de Boson.
- La generacion puede repetir texto o alcanzar el limite de tokens; un limite mayor no garantiza completar la sintesis. En las mediciones solo se completaron entre 4 y 5 de 8 intentos.
- La identidad vocal y la pronunciacion varian segun la grabacion de referencia; se requiere una referencia limpia de un solo hablante y su transcripcion exacta.
- El runtime nativo no incluye ASR, verificacion de hablante ni seleccion multi-candidato del paquete Transformers, lo que limita el control de calidad en produccion.
- Solo se ha verificado el despliegue con audio.cpp v0.9.4 y CUDA en SM90; CPU y otros aceleradores no estan cualificados.
- El panel de evaluacion es muy pequeno (cuatro peticiones, 280 caracteres normalizados) y no permite extrapolar calidad a todos los hablantes o textos.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible; al ser un modelo de sintesis de voz, el riesgo principal es de pronunciacion incorrecta y de suplantacion de voz.
- Uso responsable: utilizar voces con permiso y etiquetar el audio sintetico de forma adecuada.
- El modelo solo cubre cabileño (kab); no se documenta soporte multilingue.

## Enlaces

- Repositorio GGUF: https://huggingface.co/agbalu/Matoub-4B-GGUF
- Modelo base: https://huggingface.co/agbalu/Matoub-4B
- Licencia del modelo: https://huggingface.co/agbalu/Matoub-4B-GGUF/resolve/main/LICENSE-MODEL
- Licencia en el repositorio: https://huggingface.co/agbalu/Matoub-4B-GGUF/blob/main/LICENSE-MODEL
- Contacto comercial: abderahmane.ainouche.ai@gmail.com
