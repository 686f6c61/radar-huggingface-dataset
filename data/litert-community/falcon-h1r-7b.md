# litert-community/Falcon-H1R-7B

## Resumen

Falcon-H1R-7B (LiteRT-LM) es la conversion cuantizada del modelo de razonamiento Falcon-H1R-7B de TII al formato LiteRT-LM (`.litertlm`) para el runtime de Google LiteRT-LM, pensado para despliegue on-device y en el borde. Se distribuyen dos ficheros: uno en int8 (7,81 GB) y otro en int4 (4,69 GB), ambos con el tokenizer reempaquetado y la plantilla de chat reescrita respecto al original.

El modelo base es un decoder causal de arquitectura hibrida Transformer + Mamba2 en el que cada una de las 44 capas ejecuta en paralelo una rama de atencion grouped-query (12 cabezas, 2 KV) y una rama de selective-scan Mamba2 (24 cabezas, estado de 256). TII lo especializo para razonamiento mediante SFT con trazas largas y RL con GRPO sobre Falcon-H1-7B-Base.

Su relevancia actual radica en que permite ejecutar un modelo de 7,6B con capacidad de razonamiento en hardware de consumo y movil mediante cuantizacion agresiva y un runtime optimizado, con separacion explicita del canal de pensamiento y control del presupuesto de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal decoder hibrida Transformer (GQA) + Mamba2 en paralelo en cada capa |
| Parametros totales | 7.585.648.736 (44 capas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K en el modelo base; 4.096 tokens en estos ficheros LiteRT-LM |
| Tipos de cuantizacion | int8 (lineales y embedding en int8, conv y scan de Mamba en float) e int4 blockwise-32 en lineales con proyeccion de salida y embedding en int8 |
| Idiomas soportados | ingles y multilingue (segun TII); lista concreta no disponible |
| Licencia | falcon-llm-license (other) |
| Formato de pesos | `.litertlm` (LiteRT-LM); ficheros de 7,81 GB (int8) y 4,69 GB (int4) |
| Tamano oculto | 3072 |
| Vocabulario | 130.048 tokens, embeddings no atados |
| Cabezas | GQA 12 cabezas / 2 KV; Mamba2 24 cabezas, estado 256 |
| Runtime | litert-lm (probado en 0.18.0; el int8 tambien en 0.17.1) |
| Conversion | litert-torch commit 115a136 con parche Falcon-H1 |

## Arquitectura y entrenamiento

Cada capa del modelo procesa la misma entrada con dos ramas paralelas: una rama de atencion grouped-query con 12 cabezas de consulta y 2 de clave/valor, y una rama Mamba2 de selective-scan con 24 cabezas y tamano de estado 256. Esta hibridacion combina la recuperacion exacta de la atencion con la eficiencia de los modelos de espacio de estados, lo que reduce el coste de cache en contextos largos. El modelo tiene 44 capas, dimension oculta 3072 y un vocabulario de 130.048 tokens con embeddings no atados.

El entrenamiento partio de Falcon-H1-7B-Base: primero SFT cold-start sobre trazas de razonamiento largas y despues aprendizaje por refuerzo con GRPO. TII recomienda temperatura 0.6, top-p 0.95 y hasta 65.536 tokens nuevos. La conversion a LiteRT-LM incluye un parche de cache hibrida y el empaquetado del canal de pensamiento como canal `thought` con etiquetas think, de modo que el runtime separa el razonamiento de la respuesta final. El presupuesto de razonamiento (`--thinking-budget`) funciona: con 64 tokens el razonamiento se corta a mitad de frase y la respuesta resultante es incorrecta.

## Capacidades

- Generacion de texto con modo de razonamiento explicito: abre un bloque de pensamiento antes de responder.
- Razonamiento multi-paso y matematicas (en la prueba de 8 preguntas obtuvo 8/8 en int8 e int4, CPU y GPU).
- Separacion del canal de pensamiento por el runtime, con impresion `[thought] ... [/thought]` y presupuesto de razonamiento configurable.
- Conversaciones multi-turno con historial: las turnos anteriores se realimentan como respuesta sin el pensamiento, segun la plantilla de TII.
- Soporte multilingue segun TII (lista de idiomas no disponible).
- Generacion de codigo: no documentada especificamente en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.
- Ejecucion on-device en GPU (OpenCL en Android, GPU en macOS) y CPU.

## Casos de uso

- Asistente de razonamiento en movil Android: el fichero int4 (4,69 GB) esta pensado para ejecutarse en dispositivos de gama alta; en un Galaxy S26 el motor GPU no llego a compilarse y en un Pixel 8a se detuvo por la regla de memoria del autor, por lo que el despliegue real en telefono requiere validar el backend y el presupuesto de memoria antes de produccion.
- Inferencia local en estacion de trabajo Mac: en un Mac Studio M4 Max el int4 decodifica a 39,7 tok/s en GPU y el int8 a 35,9 tok/s, con 8,26 s y 8,95 s respectivamente para un prefill de 1024 tokens mas 256 tokens decodificados a contexto 2048. Adecuado para prototipos y asistentes locales sin conexion.
- Razonamiento matematico con control de coste: el presupuesto de razonamiento permite acotar el numero de tokens de pensamiento; util en aplicaciones donde la latencia importa y las preguntas son cortas.
- Chat multi-turno con contexto moderado: con 4.096 tokens de contexto en estos ficheros, sirve para conversaciones de varias rondas; el modelo base soporta hasta 256K, pero la conversion limita la ventana.
- Evaluacion de modelos de razonamiento en el borde: util para investigar el impacto de la cuantizacion int8 frente a int4 en tareas de razonamiento (en GSM8K con presupuesto de 2048 tokens, int8 obtuvo 96 e int4 98 sobre el conjunto evaluado).
- Integracion en pipelines LiteRT-LM: el formato `.litertlm` y el runtime permiten desplegar el modelo en aplicaciones que ya usan LiteRT-LM, con delegacion completa de las 7 firmas a GPU en Mac (6865 a 4109 operaciones por firma).

## Benchmarks y rendimiento

| Prueba | int8 | int4 | bf16 (referencia) |
|---|---|---|---|
| GSM8K, presupuesto 2048 tokens (Mac GPU) | 96 | 98 | 21/21 en las primeras 21 preguntas |
| GSM8K, primeras 21 preguntas | 20/21 | 21/21 | 21/21 |
| Chequeo de 8 preguntas (Mac, CPU y GPU) | 8/8 | 8/8 | 8/8 |
| Decodificacion (tok/s, Mac M4 Max GPU) | 35,9 | 39,7 | no disponible |
| Tiempo prefill 1024 + decode 256, ctx 2048 (Mac GPU) | 8,95 s | 8,26 s | no disponible |
| Tiempo prefill 1024 + decode 256, ctx 2048 (Mac CPU) | 29,65 s | 37,72 s | no disponible |

El int4 es un 40 % mas pequeno que el int8 y mas rapido en GPU en Mac, mientras que el int8 es mas rapido en CPU (el prefill blockwise del int4 rinde al 44 % del int8). En Galaxy S26 el motor GPU no se compilo y en Pixel 8a el fichero se detuvo por la regla de memoria del autor. No se midio en iOS: cada fichero es una unica seccion TFLite (7,27 GiB int8, 4,36 GiB int4) por encima del limite de ~2 GiB por seccion.

## Requisitos de hardware

- VRAM/RAM: int8 ocupa 7,81 GB y int4 4,69 GB en disco; en memoria de trabajo hay que anadir la cache KV y las activaciones (el int8 declara activaciones GPU en fp32).
- GPU recomendadas: Mac Studio M4 Max (probado, delegacion completa a GPU Metal); Galaxy S26 (el motor GPU no compilo en la prueba); Pixel 8a (detenido por regla de memoria).
- GPU de consumo: no hay datos de RTX 4090 ni similares en la informacion disponible; el fichero int4 de 4,69 GB es el candidato razonable para GPUs de 8-12 GB.
- Despliegue: runtime LiteRT-LM (litert-lm 0.18.0 probado; int8 tambien en 0.17.1). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta conversion.
- Latencia y throughput: ver tabla de benchmarks (39,7 tok/s int4 GPU y 35,9 tok/s int8 GPU en Mac M4 Max).
- iOS: no ejecutable en iPhone por el limite de seccion TFLite; el modelo de 0.6B de la familia es el que cabe en iPhone.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Falcon-H1R-7B (LiteRT-LM) | 7,59B | 4.096 en estos ficheros (256K base) | `.litertlm` int8/int4 | falcon-llm-license | Razonamiento hibrido Transformer+Mamba2, on-device |
| Falcon-H1-3B-Instruct (LiteRT-LM) | ~3B | no disponible | `.litertlm` | falcon-llm-license | Misma familia, conversion LiteRT-LM, menor tamano |
| Falcon-H1-Tiny-R-0.6B (LiteRT-LM) | ~0,6B | no disponible | `.litertlm` | falcon-llm-license | Miembro de la familia que si cabe en iPhone |
| Ministral-3-3B-Instruct-2512 (LiteRT-LM) | ~3B | no disponible | `.litertlm` | no disponible | Conversion LiteRT-LM citada por el autor por el limite de seccion TFLite |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto reducida a 4.096 tokens en estos ficheros frente a los 256K del modelo base.
- El razonamiento cortado por el presupuesto no se completa: con 64 tokens el modelo respondio 481 a 17 x 23; hay que dimensionar el presupuesto con cuidado.
- En Galaxy S26 el motor GPU no compilo y en Pixel 8a el fichero se detuvo por la regla de memoria; el despliegue en telefono no esta garantizado.
- No ejecutable en iOS por el limite de ~2 GiB por seccion TFLite.
- La cuantizacion int4 usa escalas de bloque con suelo en 2^-14; puede degradar tareas sensibles a precision.
- Licencia falcon-llm-license con terminos y condiciones propios: revisar restricciones de uso comercial antes de produccion.
- La conversion modifica los ficheros originales de TII (pesos convertidos y cuantizados, tokenizer reempaquetado, plantilla de chat reescrita).
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Tool calling no documentado; si se necesita, verificar en el modelo base antes de asumirlo en la conversion.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Falcon-H1R-7B
- Modelo base: https://huggingface.co/tiiuae/Falcon-H1R-7B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Script de verificacion de calidad: https://github.com/john-rocky/hf-to-litertlm/blob/main/scripts/verify_quality.py
- Terminos de licencia Falcon: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Conversion Falcon-H1-3B-Instruct: https://huggingface.co/litert-community/Falcon-H1-3B-Instruct
- Conversion Falcon-H1-Tiny-R-0.6B: https://huggingface.co/litert-community/Falcon-H1-Tiny-R-0.6B
- Conversion Ministral-3-3B-Instruct-2512: https://huggingface.co/litert-community/Ministral-3-3B-Instruct-2512
