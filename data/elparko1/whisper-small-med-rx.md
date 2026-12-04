# elparko1/whisper-small-med-rx

## Resumen

whisper-small-med-rx (v2) es un adaptador LoRA de 3,54 millones de parámetros entrenables (1,44 % del total, r=16, alpha=32, semilla 42) construido sobre openai/whisper-small, el modelo de reconocimiento automático de voz de OpenAI de aproximadamente 244 millones de parámetros. Lo desarrolla el usuario elparko1 y su objetivo es acotado y experimental: estudiar el reconocimiento de nombres de medicamentos en audio degradado y con variación de acento. No es un modelo de propósito general ni un producto clínico.

El adaptador se entrenó durante 3 épocas sobre 240 enunciados sintéticos de medicamentos degradados, que cubren 79 fármacos no incluidos en el conjunto de evaluación y tres acentos ingleses sintéticos (estadounidense, británico y australiano), en condiciones de audio limpio, telefonía a 8 kHz y sala con ruido. La relevancia actual es metodológica: demuestra que un ajuste fino ligero con LoRA puede mejorar de forma estadísticamente significativa la transcripción de términos farmacológicos críticos sin reentrenar el modelo base.

La arquitectura subyacente es el transformer encoder-decoder de Whisper, con atención estándar y ventana de contexto de 30 segundos de audio (1500 posiciones de entrada). El adaptador añade matrices de bajo rango en las capas de atención y no modifica la arquitectura ni el tokenizador. La licencia declarada es Apache 2.0, aunque la model card lo etiqueta explícitamente como research-only y advierte de que no debe usarse en atención clínica sin validación independiente con voz humana y revisión regulatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) con adaptador LoRA (r=16, alpha=32) |
| Parametros totales | 3,54 M entrenables (1,44 % del total); modelo base whisper-small de aproximadamente 244 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (Whisper estándar) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (con aviso research-only en la model card) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | openai/whisper-small |
| Libreria | peft |
| Fecha de creacion | 2026-12-04 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre whisper-small, un transformer encoder-decoder preentrenado por OpenAI para transcripción y traducción de voz. El adaptador congela los pesos del modelo base e inserta matrices de bajo rango (r=16, alpha=32) en las proyecciones de atención, lo que reduce el entrenamiento a 3,54 millones de parámetros, el 1,44 % del total. No hay cambios en el tokenizador, en la ventana de 30 segundos ni en el vocabulario de salida.

El entrenamiento consistió en 3 épocas sobre 240 enunciados sintéticos de nombres de medicamentos, generados con Google Text-to-Speech y sometidos a tres condiciones acústicas: audio limpio, filtrado telefónico a 8 kHz y ruido de sala. Los datos cubren 79 fármacos no incluidos en el conjunto de evaluación y acentos sintéticos de EE. UU., Reino Unido y Australia. Se aplicó un "firewall" de retención: los 29 fármacos de evaluación deduplicados, las tres clases de alto riesgo (anticoagulantes, cardiovasculares y opioides) y el acento indio quedaron excluidos del entrenamiento, con una auditoría (audit_train_firewall.py) que reporta 0 filtraciones sobre 155 términos prohibidos. No se documenta RLHF ni DPO; el ajuste es supervisado sobre pares audio-transcripción.

## Capacidades

- Reconocimiento automático de voz en inglés sobre audio de hasta 30 segundos por ventana.
- Transcripción de nombres de medicamentos en audio degradado, con mejora medida frente al modelo base.
- Robustez parcial ante filtrado telefónico a 8 kHz y ruido de sala simulado.
- Adaptación acústica sin priming de vocabulario: funciona sin lista previa de fármacos en el prompt.
- Compatibilidad con el ecosistema PEFT: el adaptador se puede cargar y descargar sobre whisper-small sin fusionar pesos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene visión, audio de entrada más allá de la transcripción ni modo de pensamiento.
- Multilingüismo limitado al inglés; el acento indio se evaluó como caso no visto.

## Casos de uso

- Investigación en ASR clínico: servir como artefacto reproducible para estudiar cómo un adaptador LoRA de bajo rango afecta a la transcripción de términos farmacológicos en condiciones acústicas degradadas, comparando con el modelo base en el mismo conjunto de evaluación.
- Evaluación de robustez acústica: emplear las tres condiciones (limpio, 8 kHz, ruido de sala) como banco de pruebas para medir la degradación de la precisión en nombres de medicamentos y decidir si hace falta un modelo mayor.
- Prototipado de verificación de medicación en entornos simulados: integrar el adaptador en un pipeline de dictado sintético para comprobar si la transcripción de fármacos mejora antes de invertir en datos reales anotados.
- Estudio de priming de vocabulario: comparar la adaptación acústica sin priming (la que ofrece este adaptador) con el priming por lista de fármacos en el prompt, que en whisper-small alcanza el 97,5-99,2 % en la model card, para cuantificar cuánto aporta cada técnica.
- Docencia y experimentación con PEFT: usar el adaptador como ejemplo mínimo de ajuste LoRA sobre un modelo de voz, con un script de auditoría de filtraciones de datos que ilustra buenas prácticas de separación entre entrenamiento y evaluación.
- Análisis de equidad entre acentos: replicar la comparación entre acento estadounidense (mejora significativa, p=0,006) y acento indio no visto (sin mejora significativa, p=0,481) para estudiar la generalización entre variedades del inglés.

## Benchmarks y rendimiento

Evaluación pareada sin priming sobre 29 fármacos no vistos y 174 enunciados (n=174), con prueba de McNemar:

| Particion de evaluacion | n | whisper-small base | whisper-small-med-rx v2 | p (McNemar) |
|---|---:|---:|---:|---:|
| Todas las locuciones | 174 | 35,6 % (62/174) | 43,7 % (76/174) | 0,016 |
| Audio limpio | 58 | 39,7 % (23/58) | 46,6 % (27/58) | 0,388 |
| Telefono 8 kHz | 58 | 32,8 % (19/58) | 43,1 % (25/58) | 0,109 |
| Sala con ruido | 58 | 34,5 % (20/58) | 41,4 % (24/58) | 0,289 |
| Acento EE. UU. | 87 | 37,9 % (33/87) | 49,4 % (43/87) | 0,006 |
| Acento indio (no visto) | 87 | 33,3 % (29/87) | 37,9 % (33/87) | 0,481 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto en la informacion disponible; el modelo es de voz y la model card solo reporta precisión de transcripción de fármacos.

## Requisitos de hardware

- VRAM estimada: el adaptador apenas añade peso (3,54 M parámetros); el consumo lo determina whisper-small, que en fp16 ocupa aproximadamente 0,5 GB y en fp32 alrededor de 1 GB, más el coste del encoder de audio y los buffers de inferencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para whisper-small en fp16; RTX 3060, RTX 4090, A10, A100 y H100 son válidas. El adaptador no requiere GPU de gama alta.
- Cabe en GPU de consumo: sí, en la práctica totalidad de tarjetas recientes con 4 GB o más, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre openai/whisper-small), integración en pipelines de Hugging Face, y exportación a otros runtimes tras fusionar los pesos. Para whisper-small existen rutas en llama.cpp, Ollama y TGI, pero la model card no documenta ninguna conversión del adaptador a GGUF.
- Latencia y throughput: no disponible. La model card no reporta tiempos de inferencia ni RTF (factor de tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-med-rx v2 | 3,54 M entrenables sobre whisper-small (~244 M) | 30 s | LoRA para nombres de fármacos en inglés | apache-2.0 (research-only) | Hugging Face, 0 descargas |
| openai/whisper-small | ~244 M | 30 s | ASR multilingüe de propósito general | apache-2.0 | Hugging Face, ampliamente usado |
| openai/whisper-medium | ~769 M | 30 s | ASR multilingüe de mayor capacidad | apache-2.0 | Hugging Face |
| openai/whisper-large-v3 | ~1550 M | 30 s | ASR multilingüe de alta precisión | apache-2.0 | Hugging Face |

Frente a whisper-small, el adaptador mejora la precisión agregada de 35,6 % a 43,7 % (p=0,016) en el conjunto evaluado, pero sigue por debajo de lo que la model card atribuye al priming por lista de fármacos sobre whisper-small (97,5-99,2 %). Frente a whisper-medium y whisper-large-v3 no hay comparación directa en la información disponible; son alternativas de mayor tamaño y coste computacional que probablemente superen al adaptador en precisión bruta, aunque no se han publicado cifras que lo confirmen en este conjunto.

## Limitaciones y advertencias

- Entrenado y evaluado solo con audio sintético de Google Text-to-Speech, con filtrado telefónico y ruido simulados; no se ha validado con grabaciones clínicas reales de voz humana.
- La mejora es significativa en conjunto (p=0,016) y en acento estadounidense (p=0,006), pero no generaliza de forma significativa al acento indio no visto (p=0,481) ni a las particiones acústicas individuales de 58 enunciados.
- El conjunto de evaluación es pequeño (174 enunciados, 29 fármacos), lo que limita la potencia estadística y la extrapolación.
- Riesgo de alucinación en nombres de fármacos: una transcripción incorrecta de un término farmacológico puede tener consecuencias graves; el propio autor exige verificación posterior y revisión regulatoria antes de cualquier uso clínico.
- La model card advierte de que la adaptación acústica sin priming complementa, no sustituye, al priming por historial clínico ni a la verificación downstream.
- El modelo solo cubre inglés; no se ha evaluado en castellano ni en otras lenguas.
- La etiqueta research-only de la model card restringe de facto el uso clínico aunque la licencia declarada sea Apache 2.0; conviene revisar ambas condiciones antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación por terceros.
- La auditoría de filtraciones reconoce que dos genéricos no retenidos (citalopram para Celexa y tamsulosin para Flomax) permanecieron en el conjunto de entrenamiento, aunque no se puntuaron como objetivos de Whisper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elparko1/whisper-small-med-rx
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio de Whisper en OpenAI: https://github.com/openai/whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Librería PEFT: https://github.com/huggingface/peft
- Documentación de PEFT: https://huggingface.co/docs/peft
