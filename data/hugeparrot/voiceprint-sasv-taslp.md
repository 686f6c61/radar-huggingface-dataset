# hugeparrot/Voiceprint-SASV-TASLP

## Resumen

Voiceprint-SASV-TASLP es un paquete de investigacion de reconocimiento de hablante consciente de falsificaciones (speaker verification spoofing-aware, SASV) publicado por el usuario hugeparrot en Hugging Face. Combina dos sistemas: F665, un verificador que integra evidencia de identidad y de deteccion de spoofing tras una puerta de identidad (identity gate), y D36, un sistema de verificacion de dialecto. El problema que aborda es el de las pruebas de voz en las que un ataque de sintesis o conversion de voz pode pasar un verificador de hablante clasico; el modelo evalua conjuntamente si la voz es la del usuario esperado y si es genuina.

El paquete usa la libreria NeMo y pesa 8,6 GB en el repositorio. La arquitectura no es un unico transformer, sino un ensamblaje de encoders congelados y clasificadores: el encoder de hablante A13, los detectores de spoofing C23 a C28, frontends convolucionales compartidos de WavLM Base y wav2vec 2.0 Large LS-960, y ramas de hablante publicas como SpeechBrain ECAPA y NVIDIA TitaNet. El backend conserva evidencia continua de identidad y ajusta la puntuacion conjunta con una posterior de transmision. Es relevante ahora porque ofrece pesos de inferencia y puntos de operacion reproducibles para la pista Track 2 de ASVspoof 5, con 834.536 ensayos evaluados.

Los resultados locales publicados son: a-DCF minimo agregado de 0,07166063 y a-DCF de 0,08510522 en el umbral de desarrollo para F665 en ASVspoof 5 Track 2 Open, y un EER del 5,5000% para D36 sobre 180.000 ensayos de speaker3d_dialect. Se trata de un artefacto de investigacion, sin licencia declarada en la ficha y con restricciones de atribucion de los modelos preentrenados subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblaje de encoders de hablante y detectores de spoofing sobre frontends convolucionales de WavLM Base y wav2vec 2.0 Large LS-960; backend de puntuacion conjunto con posterior de transmision |
| Parametros totales | no disponible (el repositorio ocupa 8,6 GB, sin desglose de parametros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | no disponible en la ficha; el modelo subyacente MHFA (WeSpeaker MHFA W2VB) es CC BY-NC 4.0; los modelos preentrenados de terceros conservan sus propios terminos |
| Formato de pesos | safetensors, libreria NeMo |

## Arquitectura y entrenamiento

F665 es un sistema SASV que combina evidencia de identidad y de spoofing despues de una puerta de identidad. El encoder de hablante final A13 y los detectores de spoofing C23 a C28 se entrenaron cada uno con tres semillas y los ficheros contienen tensores de inferencia. Cada contramedida usa uno de los frontends convolucionales congelados compartidos de WavLM Base o de wav2vec 2.0 Large LS-960, con manifiestos que registran los digests de origen de esas fuentes.

El backend conserva la evidencia continua de identidad y ajusta la puntuacion conjunta mediante una posterior de transmision. Incluye estadisticas de cohorte, 19 clasificadores de canal, parametros de decision calibrados, modelos de control, umbrales y digests de prompt. La nomenclatura de variantes del backend (LL, RR, LR, RL y A3) permite intercambiar ramas de hablante o externas para comparaciones locales.

D36, el sistema de verificacion de dialecto, combina W2V-BERT MHFA (WeSpeaker MHFA W2VB-OVSB) y MECT-b2-finetuned con un mapeo residual ajustado. Ja ficha no detalla datos de entrenamiento como numero de tokens, composicion del dataset ni el uso de RLHF o DPO en el autor.

## Capacidades

- Verificacion de hablante (speaker verification) sobre audio de voz.
- Verificacion de hablante consciente de falsificaciones (SASV): evalua conjuntamente identidad y autenticidad del audio.
- Deteccion de ataques de spoofing mediante clasificadores de contramedida (C23 a C28).
- Puntuacion conjunta con posterior de transmision y gating por identidad.
- Verificacion de dialecto con el sistema D36 sobre conjuntos de prueba especificos como speaker3d_dialect.
- Clasificacion de canal (19 clasificadores) en el backend.
- Soporte de evaluacion por protocolo con paquetes de puntuacion emparejados.
- No ofrece generacion de texto, tool calling, agentes ni capacidades multimodales linguisticas; es un modelo de audio.

## Casos de uso

- Autenticacion de voz en banca o servicios financieros: el modelo puede combinar la verificacion de hablante con la deteccion de sintesis o conversion de voz para frenar suplantacion en llamadas entrantes; su backend ajusta la puntuacion conjunta con la posterior de transmision.
- Control de acceso en sistemas de atencion al cliente telefonica: usar F665 para decidir si la voz coincide con el titular y si el audio es genuino antes de desbloquear operaciones, aprovechando los umbrales calibrados incluidos.
- Evaluacion de datasets y plataformas ASV: comparar sistemas propios contra los puntos de operacion publicados de F665 en ASVspoof 5 Track 2 Open usando el paquete de puntuacion emparejado.
- Investigacion en deteccion de deepfakes de audio: reutilizar los detectores de spoofing C23 a C28 como linea base para nuevas contramedidas sobre frontends WavLM o wav2vec 2.0.
- Verificacion de dialecto en corpora de investigacion: aplicar D36 sobre datos etiquetados por dialecto, como los 180.000 ensayos de speaker3d_dialect, para estudiar variacion dialectal de hablante.
- Analisis de canal y condiciones de transmision: emplear los 19 clasificadores de canal del backend para auditar sesiones y atribuir diferencias de puntuacion a efectos de canal.
- Reproduccion de experimentos de articulo (TASLP): el repositorio permite recalcular a-DCF y EER bajo los protocolos publicados para validar resultados previos.

## Benchmarks y rendimiento

| Evaluacion | Conjunto | Metrica | Resultado |
|---|---|---|---|
| F665 SASV | ASVspoof 5 Track 2 Open, 834.536 ensayos | a-DCF minimo agregado | 0,07166063 |
| F665 SASV | ASVspoof 5 Track 2 Open | a-DCF en umbral de desarrollo | 0,08510522 |
| D36 dialecto | speaker3d_dialect, 180.000 ensayos | EER | 5,5000% |

No se han publicados resultados adicionales de comparacion (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; esta es una evaluacion local bajo los protocolos publicados por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 8,6 GB, por lo que en precision completa puede requerir alrededor de 10-12 GB de memoria, aunque la ficha no lo confirma.
- GPU recomendadas: no disponibles; los frontends wav2vec 2.0 Large y los modelos WavLM exigen equipos con GPU dedicada en produccion, pero no hay especificacion en el autor.
- Capacidad en GPU de consumo: no disponible; el tamano es compatible con GPUs de consumo de gama alta (16 GB o mas), pero sin confirmacion.
- Opciones de despliegue: libreria NeMo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este modelo de audio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Resultado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voiceprint-SASV-TASLP (F665/D36) | SASV y dialecto, ensamblaje NeMo | no disponible | a-DCF min. 0,0717 y EER 5,5% en sus conjuntos | no disponible (MHFA CC BY-NC 4.0) | Hugging Face |
| Unified SASV (areffarhadi) | SASV con prompts aprendidos | no disponible | usado como comparacion externa en el articulo | no disponible | Hugging Face |
| W2V-BERT 2.0 (facebook) | encoder de voz | no disponible | no aplica como sistema SASV | no disponible | Hugging Face |
| SpeechBrain ECAPA | encoder de hablante | no disponible | no disponible | no disponible | Hugging Face |
| NVIDIA TitaNet large | encoder de hablante | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de cifras comparativas de esos modelos en la informacion proporcionada; el articulo cita Unified SASV y w2v-BERT 2.0 como ramas de comparacion externa.

## Limitaciones y advertencias

- El paquete no declara licencia en la ficha: no esta claro si su uso comercial esta permitido y puede heredar restricciones no comerciales (por ejemplo, CC BY-NC 4.0 del modelo MHFA W2VB) de los modelos preentrenados.
- Disenado para investigacion; la model card pide usar los artefactos con ensayos de evaluacion anonimos.
- Solo soporta ingles y chino segun la ficha; el rendimiento en otros idiomas no esta documentado.
- Los resultados publicados son evaluaciones locales bajo protocolos de ASVspoof 5 y speaker3d_dialect; no hay garantia de generalizacion a otros dominios, microfonos o canales.
- Riesgo de alucinacion no aplica a un modelo de verificacion, pero si el riesgo de falsos positivos y negativos en decisiones de seguridad; debe calibrarse con umbrales propios.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de validacion independiente ni mantenimiento.
- Requiere gestionar los terminos y atribucion de los modelos upstream (SpeechBrain, NVIDIA, Microsoft, Meta, CZUR, JYP2024).
- El backend y los manifiestos dependen de digests de prompt y estadisticas de cohorte; perder consistencia en esas entradas impide reproducir los puntos de operacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hugeparrot/Voiceprint-SASV-TASLP
- Paquete de evaluacion: https://huggingface.co/datasets/hugeparrot/Voiceprint-SASV-TASLP-test
- Conjunto speaker3d_dialect: https://opensvbench.xyz/trial-sets/speaker3d_dialect
- WavLM Base: https://huggingface.co/microsoft/wavlm-base
- wav2vec 2.0 Large LS-960: https://pytorch.org/audio/2.8.0/generated/torchaudio.pipelines.WAV2VEC2_LARGE.html
- SpeechBrain ECAPA: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
- NVIDIA TitaNet large: https://huggingface.co/nvidia/speakerverification_en_titanet_large
- Unified SASV: https://huggingface.co/areffarhadi/unified-SASV
- W2V-BERT 2.0: https://huggingface.co/facebook/w2v-bert-2.0
- W2V-BERT MHFA (WeSpeaker): https://huggingface.co/JYP2024/wespeaker-mhfa-W2VB-OVSB
- MECT-b2-finetuned: https://huggingface.co/CZUR-Research/MECT-b2-finetuned
