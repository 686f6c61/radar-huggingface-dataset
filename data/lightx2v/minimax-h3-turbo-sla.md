# lightx2v/Minimax-h3-Turbo-SLA

## Resumen

MiniMax-H3 Turbo-SLA es un adaptador LoRA de destilación para el modelo de generación de vídeo MiniMax-H3, desarrollado por el equipo de lightx2v. Su función es reducir drásticamente el coste de inferencia del modelo base: pasa de un muestreo de 30 pasos de denoising a solo 4, incorporando además atención dispersa-lineal (SLA, Sparse-Linear Attention) con una tasa de dispersión del 85%. El resultado, según el autor, es una aceleración de aproximadamente 2,5 veces en una NVIDIA RTX 5090 dentro del stack LightX2V, manteniendo una calidad visual competitiva.

El adaptador está pensado para la tarea FL2V (first-last frame to video, generación de vídeo a partir del primer y último fotograma) a resolución 768p, y se distribuye en dos checkpoints BF16: uno nativo para LightX2V y otro convertido para flujos de ComfyUI. No es un modelo autónomo: requiere los pesos originales de MiniMaxAI/MiniMax-H3 para funcionar.

Es relevante ahora porque ataca el principal cuello de botella de los modelos de difusión para vídeo, que es el coste computacional por clip generado. La combinación de destilación en pasos y atención dispersa permite plantear inferencia interactiva en hardware de consumo, algo que el modelo base de 30 pasos no permite de forma práctica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un Diffusion Transformer (DiT) de vídeo y audio; atención dispersa-lineal (SLA) con ratio de dispersión 0,85 |
| Parametros totales | no disponible (el repo ocupa 3,3 GB en BF16, correspondiente a los pesos LoRA, no al modelo completo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la longitud se define por resolución y número de fotogramas del clip) |
| Tipos de cuantizacion | BF16 nativo; la configuración de referencia de LightX2V contempla FP8 para DiT y VAE |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 para el adaptador; el modelo base MiniMax-H3 se rige por su propia licencia |
| Formato de pesos | safetensors (LoRA BF16 en variante LightX2V y variante ComfyUI) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MiniMax-H3, un modelo de generación de vídeo con audio basado en un Diffusion Transformer. La innovación principal es doble. Por un lado, una destilación que reduce el muestreo de 30 pasos a 4 pasos de denoising, con configuración de desplazamiento de flujo específica (`video_flow_shift` 6,0 y `audio_flow_shift` 3,0) y actualización de pasos tipo `training_euler`. Por otro, la integración de SLA (Sparse-Linear Attention), descrita en el paper arXiv:2509.24006, que combina atención lineal con atención dispersa ajustable y fine-tuneable, aplicada aquí con un ratio de dispersión del 0,85 y operador `sage2` en la configuración de referencia.

No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset de destilación ni si hubo etapas de RLHF o DPO (en modelos de difusión estos términos no aplican del mismo modo). El adaptador se distribuye únicamente como pesos LoRA; el autor no publica detalles sobre el procedimiento exacto de destilación más allá de la referencia al paper de SLA.

## Capacidades

- Generación de vídeo a partir de primer y último fotograma (FL2V) a 768p.
- Generación conjunta de vídeo y audio, según la etiqueta `audio-video-generation` y los parámetros de flujo de audio de la configuración.
- Inferencia acelerada: 4 pasos de denoising frente a los 30 del modelo base.
- Atención dispersa configurable mediante SLA, con ratio de dispersión ajustable (0,85 en la configuración probada).
- Compatibilidad con LightX2V y con ComfyUI mediante checkpoints específicos.
- Soporte de cuantización FP8 para DiT y VAE en el pipeline de inferencia de referencia.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo generativo de difusión, no un LLM.

## Casos de uso

- Previsualización rápida de clips en producción audiovisual: con 4 pasos en lugar de 30, un estudio puede iterar sobre el primer y último fotograma de una escena y ver el resultado en una fracción del tiempo, antes de lanzar la renderización final con el modelo base.
- Generación de vídeo en estaciones de trabajo con GPU de consumo: la aceleración de 2,5 veces medida en RTX 5090 hace viable generar clips de 768p en hardware que no soportaría el modelo de 30 pasos con latencias aceptables.
- Interpolación de transiciones entre dos fotogramas clave: el modo FL2V encaja en pipelines de montaje donde se fijan el inicio y el final de un plano y se necesita el movimiento intermedio.
- Prototipado de anuncios y contenido para redes: ciclos de prueba cortos con audio sincronizado, aprovechando la generación conjunta de vídeo y audio del modelo base.
- Integración en ComfyUI para artistas técnicos: el checkpoint convertido permite montar grafos de nodos con el resto de herramientas del ecosistema sin escribir código.
- Evaluación e investigación sobre atención dispersa: al exponer el ratio de dispersión como parámetro, sirve para estudiar el compromiso entre velocidad y calidad visual en DiT de vídeo.
- Generación de material de storyboard animado: a partir de pares de fotogramas dibujados, obtener un clip de referencia para presentar a clientes antes de la producción definitiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (métricas tipo FVD, CLIP score o similares) en la información disponible. El único dato de rendimiento aportado por el autor es la aceleración de inferencia:

| Metrica | Valor |
|---|---|
| Pasos de denoising | 4 (frente a 30 del modelo base) |
| Aceleracion de inferencia | ~2,5x en NVIDIA RTX 5090 con LightX2V |
| Ratio de dispersion de atencion | 0,85 |
| Resolucion | 768p |

El autor advierte que el rendimiento real puede variar según resolución, duración del vídeo, entorno de software y hardware.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador LoRA en BF16 ocupa 3,3 GB, pero la inferencia requiere cargar el modelo base completo MiniMax-H3, cuyo tamaño no se especifica en la información disponible.
- GPU de referencia probada: NVIDIA RTX 5090, con aceleración de ~2,5x.
- Cabe en GPU de consumo: sí, según la prueba del autor en RTX 5090; no hay datos para gamas inferiores.
- Opciones de despliegue: LightX2V (configuración `minimax_h3_fp8_4step_5090_vae_fp8_sla.json`) y ComfyUI (checkpoint `*_comfyui_bf16.safetensors`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: solo se publica la aceleración relativa de 2,5x; no hay valores absolutos de segundos por clip ni de clips por minuto.

## Comparativa con modelos similares

| Modelo | Pasos de denoising | Atencion dispersa | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3 Turbo-SLA (este) | 4 | Si, SLA al 85% | 768p FL2V | Apache 2.0 (adaptador) | Hugging Face, requiere modelo base |
| MiniMax-H3 Turbo | no disponible | no disponible | no disponible | no disponible | Hugging Face (lightx2v/Minimax-h3-Turbo) |
| MiniMax-H3 (base) | 30 | No | no disponible | Licencia propia de MiniMax | Hugging Face (MiniMaxAI/MiniMax-H3) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a los aspectos recogidos en la tabla.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar y cargar MiniMax-H3, y su licencia y términos de uso se aplican además de la Apache 2.0 del adaptador.
- Solo soporta inglés según la etiqueta de idioma; no hay evidencia de capacidades multilingües.
- La aceleración de 2,5x está medida en una RTX 5090 con LightX2V; en otro hardware o stack puede diferir sustancialmente.
- La destilación a 4 pasos y la dispersión al 85% implican un compromiso de calidad frente al modelo base de 30 pasos; el autor lo describe como "calidad visual competitiva", sin métricas que lo cuantifiquen.
- Riesgo de artefactos y de degradación en clips largos o resoluciones distintas de 768p, no evaluado en la información disponible.
- No se documentan sesgos del adaptador; al heredar el modelo base, puede reproducir los sesgos de sus datos de entrenamiento.
- Uso comercial permitido por la Apache 2.0 del adaptador, sujeto en todo caso a la licencia del modelo base, que debe verificarse por separado.
- El repositorio registra 0 descargas en el momento de la consulta, lo que limita la evidencia de la comunidad sobre su comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lightx2v/Minimax-h3-Turbo-SLA
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- MiniMax-H3 Turbo: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- Repositorio LightX2V: https://github.com/ModelTC/LightX2V
- Ejemplos de inferencia MiniMax-H3 en LightX2V: https://github.com/ModelTC/LightX2V/blob/main/scripts/minimax_h3/README.md
- Configuracion SLA para RTX 5090: https://github.com/ModelTC/LightX2V/blob/main/configs/minimax_h3/dmd/minimax_h3_fp8_4step_5090_vae_fp8_sla.json
- Repositorio SLA (Sparse-Linear Attention): https://github.com/thu-ml/SLA
- Paper SLA: https://arxiv.org/abs/2509.24006
- Checkpoint LightX2V: https://huggingface.co/lightx2v/Minimax-h3-Turbo-SLA/blob/main/minimax_h3_fl2v_turbo_4step_v0.1_768p_sla_bf16.safetensors
- Checkpoint ComfyUI: https://huggingface.co/lightx2v/Minimax-h3-Turbo-SLA/blob/main/minimax_h3_fl2v_turbo_4step_v0.1_768p_sla_comfyui_bf16.safetensors
