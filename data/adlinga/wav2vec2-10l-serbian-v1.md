# adlinga/wav2vec2-10L-serbian-v1

## Resumen

wav2vec2-10L-serbian-v1 es un modelo de reconocimiento automatico del habla (ASR) para serbio, desarrollado por el usuario adlinga y publicado en Hugging Face. Emplea la arquitectura wav2vec 2.0 de Meta AI, concretamente una variante reducida de 10 capas de encoder con 139,1 millones de parametros, y esta entrenado para transcribir audio mono a 16 kHz a texto en serbio en alfabeto latino, en minusculas y con diacriticos.

El modelo resuelve el problema de la transcripcion automatica de voz en serbio, un idioma con recursos limitados en comparacion con lenguas mayoritarias. Su interes principal radica en la relacion entre precision y eficiencia: con menos de la mitad de parametros que alternativas como CLASSLA XLS-R 300M o Whisper Large v3, obtiene un WER de 15,46 % en Common Voice 27.0 SR, mejor que el de CLASSLA (24,21 %) y que el de Whisper Large v3 (17,37 %), aunque por detras de modelos Whisper especializados en serbio como Istomin Whisper Small SR (6,54 %).

La relevancia actual del modelo esta en su perfil de latencia: segun los datos de la model card, procesa 30 segundos de audio en 38,9 ms con un TTFT medio de 5,70 ms sobre una RTX 5090, lo que lo hace adecuado para despliegues de transcripcion en tiempo real o de alto throughput donde el coste computacional es un factor critico. Los pesos se distribuyen en FP16 (265,4 MiB), lo que facilita su integracion en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 (transformer convolucional + encoder, cabeza CTC) |
| Parametros totales | 139.122.334 (139,1M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; ventana dependiente del clip) |
| Tipos de cuantizacion | FP16 (pesos publicados); FP32 en CPU segun el codigo de ejemplo |
| Idiomas soportados | serbio (sr) |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP16, 265,4 MiB) |
| Frecuencia de muestreo | 16 kHz, mono |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec 2.0 descrita por Baevski et al. (Meta AI, paper arXiv:2006.11477). Se compone de un extractor de caracteristicas convolucional que procesa la forma de onda cruda, seguido de un encoder transformer de 10 capas y una cabeza de clasificacion CTC para la decodificacion de tokens. La salida es texto en serbio latino, en minusculas y con diacriticos.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de horas de audio utilizadas, la composicion del corpus ni si se aplicaron tecnicas de aumento de datos o fine-tuning supervisado sobre un modelo preentrenado multilingue. La model card unicamente indica que el checkpoint promedio se selecciono utilizando los mismos conjuntos de test empleados en la evaluacion (Common Voice 27.0 SR y FLEURS SR) bajo una normalizacion previa, lo que constituye un caveat metodologico relevante. No se menciona RLHF, DPO ni innovaciones tecnicas adicionales mas alla de la propia arquitectura wav2vec 2.0.

## Capacidades

- Reconocimiento automatico del habla en serbio a partir de audio mono a 16 kHz.
- Transcripcion a texto en alfabeto latino serbio, en minusculas y con diacriticos.
- Decodificacion greedy CTC con salida directa de tokens.
- Inferencia en FP16 sobre GPU y FP32 sobre CPU (segun el codigo de ejemplo de la model card).
- Compatibilidad con la libreria transformers (`AutoModelForCTC`, `AutoProcessor`).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades de vision, audio generativo ni modo thinking.
- Capacidad multilingue limitada exclusivamente al serbio.

## Casos de uso

- Transcripcion de reuniones y entrevistas en serbio: el modelo convierte grabaciones de audio a texto con un WER de 15,46 % en Common Voice, adecuado para actas y documentacion interna con revision humana posterior.
- Subtitulado automatico de contenido audiovisual: su bajo coste por 30 segundos de audio (38,9 ms en RTX 5090) permite generar subtitulos en lote para catalogos de video en serbio.
- Atencion al cliente por voz: integrado en un pipeline de ASR previo a un LLM, transcribe las intervenciones del usuario en serbio para su procesamiento posterior, con latencia de primera palabra de 5,70 ms.
- Analisis de llamadas y compliance: transcripcion masiva de grabaciones para busqueda de palabras clave, auditoria y extraccion de metricas, aprovechando el throughput del modelo.
- Accesibilidad: generacion de transcripciones en tiempo real para personas con discapacidad auditiva en eventos o clases en serbio.
- Investigacion linguistica y creacion de corpus: transcripcion de grabaciones de campo o entrevistas para construir datasets anotados en serbio, con la ventaja de un modelo ligero (265,4 MiB en FP16) desplegable en entornos modestos.
- Prototipado rapido de aplicaciones de voz: al ser compatible con transformers y tener un tamano reducido, se puede integrar en notebooks y demos sin infraestructura pesada.

## Benchmarks y rendimiento

Resultados publicados en la model card (WER con decodificacion greedy y pesos FP16; normalizacion a serbio latino):

| Modelo | Parametros | Pesos FP16 (MiB) | WER Common Voice 27.0 SR | WER FLEURS SR | TTFT mediano (ms) | Tiempo por 30 s (ms) |
|---|---:|---:|---:|---:|---:|---:|
| **wav2vec2-10L-serbian-v1** | 139,1M | 265,4 | 15,46 % | 24,02 % | 5,70 | 38,9 |
| CLASSLA XLS-R 300M Južne Vesti | 315,5M | 601,7 | 24,21 % | 29,15 % | 9,43 | 54,4 |
| Meta OmniASR CTC 300M v2 | 326,0M | 621,8 | 38,12 % | 22,76 % | 15,85 | 89,5 |
| Whisper Large v3 Turbo | 808,9M | 1.542,8 | 36,52 % | 14,22 % | 28,96 | 612,9 |
| Istomin Whisper Small SR | 241,7M | 461,1 | 6,54 % | 1,47 % | 24,84 | 969,5 |
| Whisper Large v3 | 1.543,5M | 2.944,0 | 17,37 % | 11,82 % | 49,79 | 2.134,1 |
| Sagicc Whisper Large v3 SR CMB | 1.543,5M | 2.944,0 | 6,35 % | 7,65 % | 47,84 | 2.524,9 |

Las mediciones de velocidad se realizaron con batch size 1 sobre una RTX 5090 precalentada. El TTFT se mide desde la entrada de la forma de onda hasta el primer token de texto (Whisper) o el primer token no vacio tras un forward CTC completo. El tiempo por 30 s es 30 veces la relacion entre tiempo total de inferencia y duracion total de audio en ambos conjuntos de test. Los WER se calcularon con batch sizes de 12 para Whisper, 8 para CLASSLA y este modelo, y 1 para OmniASR.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en FP16 (pesos de 265,4 MiB mas activaciones y overhead de runtime); en FP32, alrededor de 0,6-0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y similares. Las mediciones de la model card se hicieron en una RTX 5090.
- Cabe holgadamente en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (`AutoModelForCTC` + `AutoProcessor`), con posibilidad de exportacion a ONNX; no se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI (son frameworks orientados a LLM, no a CTC ASR).
- Latencia y throughput estimados: TTFT mediano de 5,70 ms y 38,9 ms por cada 30 segundos de audio en RTX 5090 con batch size 1.
- CPU: el codigo de ejemplo contempla ejecucion en CPU con FP32, aunque no se publican metricas de latencia en ese modo.

## Comparativa con modelos similares

| Modelo | Parametros | WER CV 27.0 SR | WER FLEURS SR | Tiempo por 30 s (ms) | Licencia |
|---|---:|---:|---:|---:|---|
| wav2vec2-10L-serbian-v1 | 139,1M | 15,46 % | 24,02 % | 38,9 | no disponible |
| CLASSLA XLS-R 300M Južne Vesti | 315,5M | 24,21 % | 29,15 % | 54,4 | no disponible |
| Meta OmniASR CTC 300M v2 | 326,0M | 38,12 % | 22,76 % | 89,5 | no disponible |
| Istomin Whisper Small SR | 241,7M | 6,54 % | 1,47 % | 969,5 | no disponible |
| Whisper Large v3 | 1.543,5M | 17,37 % | 11,82 % | 2.134,1 | MIT (Whisper original) |

Frente a CLASSLA XLS-R 300M, el modelo de adlinga es un 56 % mas pequeno, mejora el WER en Common Voice en casi 9 puntos y procesa audio un 28 % mas rapido. Frente a Istomin Whisper Small SR, el modelo de adlinga es mas rapido (38,9 ms frente a 969,5 ms por 30 s) pero claramente menos preciso (15,46 % frente a 6,54 % en Common Voice y 24,02 % frente a 1,47 % en FLEURS). La eleccion depende del equilibrio entre precision y coste computacional que requiera el caso de uso.

## Limitaciones y advertencias

- Solo soporta serbio; no es multilingue y no debe usarse con otros idiomas sin evaluacion previa.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor antes de desplegarlo en produccion.
- El checkpoint se selecciono utilizando los mismos conjuntos de test empleados para reportar los WER, lo que puede introducir un sesgo optimista en las metricas publicadas.
- El WER en FLEURS (24,02 %) es notablemente peor que en Common Voice (15,46 %), lo que sugiere menor robustez ante dominios o condiciones acusticas distintas de las del corpus de validacion.
- La normalizacion de referencias e hipotesis aplica reglas fijas para numeros, fechas y decimales; lecturas alternativas pueden alterar el WER medido.
- Riesgo de alucinacion inherente a los modelos CTC: en audio ruidoso o silencioso puede generar texto espurio o repeticiones.
- No se documentan sesgos demograficos, acentos regionales ni rendimiento sobre habla espontanea frente a habla leida.
- El modelo no incluye puntuacion ni mayusculas en la salida; requiere postprocesado si se necesita texto formateado.
- No se dispone de informacion sobre el dataset de entrenamiento, lo que dificulta evaluar cobertura dialectal y posibles sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adlinga/wav2vec2-10L-serbian-v1
- Paper de wav2vec 2.0 (Baevski et al., Meta AI): https://arxiv.org/abs/2006.11477
- Documentacion de transformers para `AutoModelForCTC`: https://huggingface.co/docs/transformers/model_doc/wav2vec2
- Dataset Common Voice (Mozilla): https://commonvoice.mozilla.org/
- Dataset FLEURS (Google): https://huggingface.co/datasets/google/fleurs
