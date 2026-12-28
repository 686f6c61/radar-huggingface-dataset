# myers092/origo-v0.1

## Resumen

Primordia Origo v0.1 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por myers092 y entrenado desde cero sobre 112.000 millones de tokens humanos no sinteticos (0,0 % de texto sintetico generado por otros LLM en el preentrenamiento), con un coste directo de computo declarado de unos 975 dolares. El modelo almacena 1.339.411.712 parametros (1.322.096.640 en el tronco) y activa 311.269.376 por token durante la inferencia (23,24 %). Su ventana de contexto es de 4096 tokens y esta disenado para ejecutarse en CPU en formato BF16 con un consumo de memoria de 2,50 GiB.

La relevancia del modelo reside en su propuesta de eficiencia: un MoE disperso con 47 expertos enrutados y k=7 activos por token, mas un experto compartido, que logra velocidades de entre 13 y 24 tokens por segundo en CPU y que publica de forma transparente sus resultados en 16 benchmarks de lm-eval 0.4.13, junto con sus limitaciones reconocidas. Es un checkpoint experimental de investigacion (v0.1, publicado el 25 de diciembre de 2026) mas que un modelo de produccion, pero resulta interesante como referencia reproducible de entrenamiento MoE desde cero con presupuesto reducido.

La licencia Apache-2.0 permite uso comercial, aunque el modelo solo soporta ingles y sus resultados en tareas de razonamiento, codigo y matematicas estan muy por debajo de modelos destilados de 0,5 a 1 B parametros entrenados con 80 a 160 veces mas tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (PrimeLM Gen 7 D0), 16 capas, atencion hibrida 3:1 Local Sliding-Window RoPE (W=1024) + Global NoPE, QK-RMSNorm, GQA (8Q/2KV), gating sigmoideo por cabeza (G1-head), capa 0 densa + 15 capas MoE con 47 expertos SwiGLU enrutados (expert_size=512, k=7 activos) + 1 experto compartido, MTP-1 con pesos atados |
| Parametros totales | 1.339.411.712 almacenados (1.322.096.640 en el tronco) |
| Parametros activos | 311.269.376 por token de inferencia (23,24 %) |
| Longitud de contexto | 4096 tokens (max_seq_len) |
| Tipos de cuantizacion | No disponible; la publicacion solo distribuye pesos en BF16 con routers y normas en FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt, origo_v0.1_bf16.pt, 2,50 GiB) y tokenizador JSON (primetok-d0-64k.json) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura PrimeLM Gen 7 D0: 16 capas con d_model=1024 y una atencion hibrida que alterna en proporcion 3:1 atencion local con ventana deslizante de 1024 tokens y RoPE con atencion global sin posicionamiento explicito (NoPE). Incorpora QK-RMSNorm, atencion con query agrupada (GQA) de 8 cabezas de query y 2 de clave/valor, y un gating sigmoideo de atencion por cabeza denominado G1-head. La primera capa es densa y las 15 restantes son MoE dispersos con 47 expertos SwiGLU enrutados de tamano 512, de los que se activan k=7 por token, ademas de un experto compartido. El entrenamiento incluye un modulo MTP-1 (multi-token prediction de un paso) con pesos atados.

El preentrenamiento se realizo sobre 112.000 millones de tokens humanos no sinteticos (0,0 % de texto sintetico procedente de otros LLM) durante 106.838 pasos. El tokenizador es un BPE byte-level propio de 65.536 entradas (primetok-d0-64k.json) con 1.280 identificadores especiales reservados e injection-safe, como etiquetas de pensamiento, de llamada a herramientas, de registro, de cita y de imagen o sensor. El postentrenamiento incluye SFT (Stage A) y RLVR (Stage C RFT), con un coste aproximado de 40 dolares frente a 935 dolares de preentrenamiento. El autor reporta salud de enrutamiento: 0 de 705 expertos inactivos en todos los pasos y una cuota maxima por capa del 3,93 %, ademas de un 0,0 % de EOS en el primer token en 1359 evaluaciones.

## Capacidades

- Generacion de texto en ingles con decodificacion autoregresiva sobre contexto de 4096 tokens.
- Modo de razonamiento mediante etiquetas think incluidas en el vocabulario especial.
- Llamada a herramientas (tool calling) mediante identificadores especiales dedicados (tool_call_start).
- Uso de estructuras de registro y citas mediante identificadores record_start y cite, con abstencion cuando falta informacion en prompts con registro.
- Capacidades de vision y sensores solo a nivel de vocabulario reservado (image_start, sensor_start); no se documentan pesos o modulos multimodales.
- Ejecucion en CPU con 8 hilos: 23,61 tok/s en decodificacion, 24,48 tok/s en chat en vivo y 116,1 tok/s en prefill sobre AMD EPYC 7B13; 12,85 tok/s en un escritorio Windows.
- Razonamiento matematico basico (RLVR) y generacion de codigo a nivel introductorio, con resultados limitados (ver benchmarks).
- Capacidades multilingues: solo ingles.

## Casos de uso

- Experimentacion academica con MoE dispersos: el modelo sirve como referencia reproducible de entrenamiento desde cero con 112.000 millones de tokens y presupuesto de menos de 1000 dolares para estudiar enrutamiento, salud de expertos y tecnicas de RLVR.
- Inferencia en CPU sin GPU: con 2,50 GiB de RAM y entre 13 y 24 tok/s, es adecuado para entornos de desarrollo, portatiles o servidores sin acelerador donde se quiera un modelo de chat ligero en ingles.
- Prototipado de pipelines con tool calling: los identificadores especiales de llamada a herramientas permiten experimentar con integracion de funciones y salidas estructuradas, aunque el autor advierte de problemas de bloqueo de modo herramienta y de mezcla de esquemas.
- Generacion de texto asistida con citas y registros: los identificadores record_start y cite habilitan flujos de resumen o extraccion con trazabilidad y abstencion cuando el dato no esta en el registro aportado.
- Evaluacion comparativa de tecnicas de postentrenamiento: el checkpoint Stage C RFT permite reproducir y comparar SFT frente a RLVR con los scripts y figuras publicados en el repositorio.
- Docencia y divulgacion sobre arquitecturas MoE: la combinacion de atencion hibrida, gating sigmoideo y MTP-1 con pesos publicados facilita el analisis didactico de estas componentes a escala manejable.
- Pruebas de generacion de codigo de bajo riesgo: con 8,54 % de pass@1 en HumanEval, puede usarse en tareas de autocompletado simple o generacion de fragmentos, siempre con revision humana y sin integracion en CI/CD critico.

## Benchmarks y rendimiento

Resultados de lm-eval 0.4.13 publicados por el autor (comparacion entre el modelo base D0 y Origo v0.1):

| Benchmark | Base D0 | Origo v0.1 | Delta |
|---|---|---|---|
| SciQ (0-shot) | 89,00 % | 89,70 % | +0,70 |
| PIQA (0-shot) | 69,75 % | 70,24 % | +0,49 |
| ARC-Easy (0-shot) | 66,84 % | 66,41 % | -0,43 |
| BoolQ (0-shot) | 58,96 % | 60,34 % | +1,38 |
| WinoGrande (0-shot) | 54,62 % | 55,25 % | +0,63 |
| HellaSwag (0-shot acc_norm) | 49,21 % | 49,44 % | +0,23 |
| LAMBADA OpenAI (0-shot acc / PPL) | 46,15 % / 13,38 | 46,54 % / 12,65 | +0,39 / -0,73 |
| TruthfulQA MC2 (0-shot) | 39,82 % | 40,94 % | +1,12 |
| OpenBookQA (0-shot acc_norm) | 36,00 % | 36,60 % | +0,60 |
| ARC-Challenge (0-shot acc_norm) | 35,84 % | 33,62 % | -2,22 |
| BBH (3-shot, n=5.761) | 31,61 % | 31,68 % | +0,07 |
| MMLU (5-shot, n=14.042) | 23,73 % | 27,52 % | +3,79 (7,3 sigma) |
| MMLU-Pro (5-shot, n=1.000) | 11,50 % | 10,90 % | -0,60 |
| GSM8K Raw 5-shot (n=150, flex / strict) | 4,67 % / 4,00 % | 13,33 % / 12,00 % | +8,66 (3x strict) |
| GSM8K Full 0-shot chat (n=1.319) | no disponible | 15,85 % +/- 1,01 % | 3,39x base raw |
| HumanEval (pass@1, n=164) | 0,00 % | 8,54 % (14/164) | +8,54 |

Fluidez en held-out: 0,74101 micro BPB frente a 0,74065 del Stage A SFT, es decir, paridad practica. Salud de enrutamiento: 0 de 705 expertos inactivos, cuota maxima por capa del 3,93 %. Tasa de EOS en el primer token: 0,0 % en 1359 evaluaciones.

## Requisitos de hardware

- Memoria: 2,50 GiB de RAM o VRAM con pesos BF16 y routers/normas FP32; el autor indica ejecucion pura en CPU con 2,50 GiB.
- Rendimiento en CPU: 23,61 tok/s en decodificacion, 24,48 tok/s en chat en vivo y 116,1 tok/s en prefill sobre AMD EPYC 7B13 con 8 hilos; 12,85 tok/s en un escritorio Windows con 8 hilos.
- GPU: no se publican requisitos de VRAM en GPU ni modelos recomendados; por su tamano (2,50 GiB) el modelo cabe teoricamente en cualquier GPU con 4 GB o mas, incluida RTX 4090, pero no hay datos de rendimiento en GPU en la informacion disponible.
- Despliegue: el autor proporciona un ejecutor CPU independiente en el repositorio (origo-chat) con instalacion via pip. Opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas; el formato .pt no es GGUF, por lo que llama.cpp no es utilizable directamente sin conversion.
- Latencia y throughput: solo se conocen las cifras de CPU anteriores; no hay datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Primordia Origo v0.1 | 1,34 B almacenados / 311 M activos (MoE) | 4096 | MMLU 27,52 %; GSM8K chat 15,85 %; HumanEval 8,54 % | Apache-2.0 | Hugging Face y GitHub |
| Qwen2.5-0.5B-Instruct | 0,5 B denso | no disponible en la informacion | El autor indica que supera a Origo en MMLU, GSM8K y HumanEval, sin cifras concretas | no disponible en la informacion | no disponible en la informacion |
| Llama-3.2-1B-Instruct | 1 B denso | no disponible en la informacion | El autor indica que supera a Origo en MMLU, GSM8K y HumanEval, sin cifras concretas | no disponible en la informacion | no disponible en la informacion |

El autor reconoce explicitamente queOrigo no es un reemplazo directo de los SLM destilados de 9T a 18T de tokens, entrenados con 80 a 160 veces mas tokens que este modelo. La comparativa directa con alternativas MoE de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy inferior a modelos industriales destilados de 0,5 a 1 B parametros en MMLU, GSM8K y HumanEval; no es adecuado como sustituto directo en tareas generales.
- Uso agentico multiturno con herramientas practicamente inexistente: 1 de 18 en origo-gate-v1, con bloqueo de modo herramienta en prompts de prosa, mezcla de esquemas entre herramientas con additionalProperties: false y ausencia de trayectorias de reparacion multiturno.
- Errores de aritmetica y fisica de varios pasos, e invencion de parametros en prompts subespecificados con 311 M de parametros activos; la abstencion solo funciona con prompts basados en registro.
- Solo soporta ingles; cualquier uso en castellano requerira evaluacion adicional y probablemente fallara.
- Riesgo de alucinacion en tareas abiertas sin contexto anclado, coherente con los valores de TruthfulQA MC2 (40,94 %).
- Sesgos conocidos: no se documentan analisis especificos de sesgo en la informacion disponible.
- Riesgo de reproducibilidad: 13 de 15 tareas emparejadas se ejecutaron sobre splits oficiales completos (n=150 en GSM8K raw y n=1.000 en MMLU-Pro); para evaluaciones externas hay que anteponer el token de inicio de documento (BOS ID 2, doc_start).
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el estado experimental (v0.1, 0 descargas y 0 likes en el momento de la ficha) desaconseja su uso en produccion sin evaluacion propia.
- No hay pesos cuantizados publicados; el despliegue en entornos con muy poca memoria exige cuantizar manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myers092/origo-v0.1
- Repositorio GitHub: https://github.com/mikelmyers/origo
- Informe tecnico, figuras y JSON de recibos: https://github.com/mikelmyers/origo (seccion de informe tecnico del repositorio)
