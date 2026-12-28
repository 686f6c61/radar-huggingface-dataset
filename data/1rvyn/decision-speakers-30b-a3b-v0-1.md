# 1rvyn/Decision-Speakers-30B-A3B-v0.1

## Resumen

Decision Speakers 30B-A3B v0.1 es un adaptador LoRA de atencion publicado por el usuario 1rvyn sobre el modelo base PolyAI/Dialog-DCN-1-30B-A3B, un modelo de audio y dialogo de tipo MoE de 30B de parametros. El adaptador resuelve una tarea concreta: puntuar candidatos a hablante para un turno de voz (16 kHz mono) frente a un conjunto de voces de referencia, incluyendo de forma explicita una opcion de «sin coincidencia».

El repositorio pesa aproximadamente 0,1 GB, lo que confirma que unicamente contiene los pesos del adaptador y los ficheros de calibracion; el backbone de 30B (y su codificador de audio) se distribuye por separado. El autor define tres niveles de uso: adaptador autonomo, pila calibrada con dos codificadores externos de embeddings de voz (ReDimNet2 B6 y WeSpeaker ResNet293 LM) y sesion de escucha local con enrolamiento causal.

Es relevante porque demuestra una aproximacion practica a la atribucion de hablantes con modelos de lenguaje de audio grandes: el LM razona sobre el turno de voz y su transcripcion para desambiguar, mientras el adaptador puntua las opciones. La licencia Apache 2.0 permite uso comercial, pero la inferencia real en GPU de 30B exige un entorno CUDA adecuado y validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de atencion (r=16, alpha=32, proyecciones q_proj/k_proj/v_proj/o_proj) sobre un backbone MoE de audio y dialogo (PolyAI/Dialog-DCN-1-30B-A3B) |
| Parametros totales | 30B en el modelo base (el repositorio del adaptador pesa ~0,1 GB) |
| Parametros activos | 3B (indicado por el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Entrenamiento con QLoRA (backbone MoE congelado en NF4, computo en BF16); cuantizaciones de inferencia adicionales no disponibles |
| Idiomas soportados | no disponibles (los datos de entrenamiento del adaptador son audio ingles: tribunales, parlamentos y reuniones publicas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) con configuracion PEFT |

## Arquitectura y entrenamiento

El adaptador es un LoRA solo de atencion aplicado a las proyecciones q_proj, k_proj, v_proj y o_proj del modelo base, con rango 16 y alpha 32. El backbone MoE se mantiene congelado en NF4 y el computo se realiza en BF16; el codificador de audio tambien permanece congelado. El checkpoint del adaptador se selecciona en el paso 800 de entrenamiento. El modelo base es PolyAI/Dialog-DCN-1-30B-A3B en la revision 8aedfdd55304aa4915ed6fdc6633183274bf004e, y la inferencia requiere el preprocesado de log-mel estilo Whisper de Dialog-DCN-1 (suelo absoluto -7,0).

Los datos de entrenamiento son audio alineado en ingles procedente de sesiones de tribunales, parlamentos y reuniones publicas, con transcripciones, cubriendo emparejamiento de voz, turnos de hablante retenido o sin coincidencia e identificacion temprana de roles. No se usaron ejemplos de EARS. La calibracion (temperatura escalar 1,1067 y calibrador logistico QMF de 6 caracteristicas con pesos 0,2/0,8 entre ambos codificadores) se ajusta sobre particiones de desarrollo retenidas, no sobre los datos de entrenamiento. El manifiesto de calibracion fija por SHA-256 la revision base, el digest del adaptador y los ficheros compatibles.

## Capacidades

- Puntuacion de candidatos a hablante para un turno de voz mono de 16 kHz a partir de voces de referencia.
- Opcion explicita de «sin coincidencia» para turnos de hablante no presente en el conjunto de referencia.
- Uso de la transcripcion del turno como senal adicional de desambiguacion junto al audio.
- Operacion autonoma (nivel 1) con puntuaciones relativas sin calibracion externa.
- Pila calibrada (nivel 2) con embeddings ReDimNet2 B6 (192 dim) y WeSpeaker ResNet293 LM (256 dim), centrado por media de sesion en RAM, puerta QMF, prefijo de prompt [SpeakerStateV2], cabeza de salto de opcion coincidente y escalado de temperatura.
- Sesion de escucha local (nivel 3) con enrolamiento causal, aplazamiento por incertidumbre, correccion y deshacer humanos, reinicio de flujo y reset completo de la escucha.
- Integracion con PyTorch/CUDA y con MLX mediante el paquete mlx-speakers.

## Casos de uso

- Identificacion de hablante en transcripciones de actas parlamentarias: se enrolan los diputados conocidos y el modelo puntua cada turno, usando el texto para resolver turnos cortos o ambiguos.
- Actas de reuniones publicas con participacion abierta: la opcion de sin coincidencia evita asignar intervenciones de asistentes no registrados a un nombre conocido.
- Transcripcion de vistas judiciales con roles tempranos: el nivel 3 permite asignar el rol de cada voz conforme avanza la sesion y corregir manualmente errores con deshacer.
- Diarizacion asistida con re-identificacion entre grabaciones: comparar embeddings de session contra un catalogo de voces fijas y derivar identidades con umbral configurable.
- Analisis forense o de archivo de audio de baja calidad: el apilado de dos encoders complementarios (ReDimNet2 y WeSpeaker) y la puerta QMF estabilizan las decisiones en condiciones ruidosas.
- Integracion en pipelines de subtitulado o indexacion: el adaptador opera sobre el backbone ya desplegado, anadiendo una cabeza de decision barata en vez de otro modelo de diarizacion.
- Evaluacion academica de atribucion de hablante con modelos de lenguaje de audio: el repositorio incluye manifiestos de calibracion versionados que facilitan la reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el backbone de 30B MoE (3B activos) exige memoria de pesos completa, estimable en decenas de GB en BF16 o reducida con cuantizacion de los expertos.
- GPU recomendadas: la model card menciona un entorno CUDA adecuado, como multi-GPU en BF16 o carga de expertos MoE en 4 bits equivalente al entrenamiento.
- GPU de consumo: no se confirma que quepa en tarjetas de consumo; no disponible.
- Opciones de despliegue: PyTorch/CUDA con PEFT (PeftModel.from_pretrained) o el paquete mlx-speakers (backends torch y MLX); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- El backend PyTorch/NVIDIA de mlx-speakers esta verificado con pruebas sinteticas y con mocks; la inferencia real en GPU de 30B debe validarse en el entorno objetivo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision-Speakers-30B-A3B v0.1 | Adaptador LoRA sobre MoE de audio | 30B (3B activos) + LoRA r=16 | no disponible | Apache 2.0 | Hugging Face (35 descargas) |
| PolyAI/Dialog-DCN-1-30B-A3B | Modelo base MoE de audio y dialogo | 30B (3B activos) | no disponible | Apache 2.0 | Hugging Face |
| ReDimNet2 B6 Vox2 LM | Codificador de hablante | no disponible | no disponible | MIT | GitHub PalabraAI |
| WeSpeaker ResNet293 LM | Codificador de hablante | no disponible | no disponible | CC BY 4.0 | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinacion y de asignacion erronea: las puntuaciones del nivel 1 son relativas y sin calibrar; el autor recomienda validar umbrales y exactitud sobre audio propio.
- Dominio limitado: el adaptador se entrena con audio ingles de tribunales, parlamentos y reuniones publicas; su comportamiento en otros idiomas o acusticas es desconocido.
- La calibracion depende de versiones concretas de los codificadores externos, fijadas por SHA-256; sustituirlas invalida las puntuaciones calibradas.
- Dependencia de un backbone de 30B MoE: el coste de despliegue es alto y la model card no garantiza que el backend PyTorch haya sido probado en GPU de 30B reales.
- Restricciones de licencias externas: ReDimNet2 es MIT, WeSpeaker ResNet293 LM es CC BY 4.0 y requieren su propia atribucion; el adaptador y el modelo base son Apache 2.0 y permiten uso comercial.
- Privacidad de voz: los datos de entrenamiento, transcripciones y embeddings de voz se excluyen del repositorio (persisted_bio_count = 0), pero los embeddings de referencia que suministre el usuario deben gestionarse conforme a la normativa aplicable.
- Repositorio de escasa traccion (35 descargas, 0 me gusta en el momento de la consulta): sin validacion externa publica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1rvyn/Decision-Speakers-30B-A3B-v0.1
- Modelo base: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B/tree/8aedfdd55304aa4915ed6fdc6633183274bf004e
- Paquete de inferencia mlx-speakers: https://github.com/1rvyn/mlx-speakers
- ReDimNet2 B6 Vox2 LM: https://github.com/PalabraAI/redimnet2/releases/tag/v1.0.0
- ReDimNet2 B6 Vox2 LM (MLX): https://huggingface.co/1rvyn/ReDimNet2-B6-Vox2-LM-MLX
- WeSpeaker ResNet293 LM: https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet293-LM
- WeSpeaker ResNet293 LM (MLX): https://huggingface.co/1rvyn/WeSpeaker-ResNet293-LM-MLX
