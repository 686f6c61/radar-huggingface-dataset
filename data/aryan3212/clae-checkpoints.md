# aryan3212/clae-checkpoints

## Resumen

`aryan3212/clae-checkpoints` es un autoencoder latente continuo (CLAE, *continuous latent autoencoder*) para habla en bengalí, publicado por el usuario aryan3212 en Hugging Face. No es un modelo de lenguaje ni un sistema de reconocimiento automático del habla listo para usar: es un componente de representación y reconstrucción de audio, entrenado de forma auto-supervisada, que combina un encoder Conformer, un objetivo LeJEPA (variante de JEPA con regularización de varianza y visreg) y un decoder de tipo transformer con cabeza iSTFT. Su propósito es aprender representaciones latentes continuas del habla que permitan reconstruir la señal y servir como base para tareas posteriores (probes lineales de fonemas, género, emoción o ASR).

El modelo está entrenado sobre segmentos de 3 segundos a 16 kHz, con un frontend convolucional que reduce la señal a una tasa de aproximadamente 50 Hz (strides 5·4·4·2·2 = 320 muestras por frame). El encoder tiene 8 capas Conformer con `d_model` 384, 6 cabezas y feedforward de 1536; el decoder es un transformer de 4 capas con upsampling progresivo y síntesis iSTFT. El checkpoint publicado corresponde al paso 5000 de un entrenamiento configurado para 10 000 pasos, con precisión bf16 y batch de 64.

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigación con 109 descargas, sin pipeline declarado, sin benchmarks publicados y con licencia "other" no especificada. Resulta útil para quien quiera reproducir o reutilizar un encoder de habla bengalí auto-supervisado, pero no debe presentarse como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer (8 capas) + decoder transformer con cabeza iSTFT; objetivo auto-supervisado LeJEPA |
| Parametros totales | no disponible (no se declara el recuento; el repo ocupa 11,6 GB, probablemente por múltiples checkpoints) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; los segmentos de entrenamiento son de 3,0 s a 16 kHz |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | bengalí (bn) |
| Licencia | other (sin términos concretos especificados en la model card) |
| Formato de pesos | PyTorch (`last.pt`, con claves `model` y `cfg`) |

## Arquitectura y entrenamiento

El sistema se compone de cuatro bloques. El frontend es una pila convolucional de cinco etapas con canales 128-256-384-512-512, kernels 10-8-8-4-4 y strides 5-4-4-2-2, con padding exacto y 4 grupos; esto produce una representación de ~50 Hz. El encoder es un Conformer de 8 capas, `d_model` 384, 6 cabezas, feedforward de 1536, kernel de convolución 15, normalización LayerNorm y token de máscara habilitado. El decoder es de tipo `transformer_istft`: 4 capas transformer con `d_model` 384, seguidas de bloques residuales con dilataciones 1-3-9, capas ConvNeXt (2, kernel 7) y una cabeza iSTFT compleja con `n_fft` 640, hop 160 y ventana 640. Un proyector de 512→64 dimensiones produce el espacio latente.

El entrenamiento es auto-supervisado con varios términos de pérdida combinados: reconstrucción multi-resolución STFT (FFT de 256, 512, 1024 y 2048, con componentes de magnitud, log-magnitud, fase compleja y spectral convergence), pérdida L1 sobre waveform (peso 2,0), objetivo JEPA (peso 1,0, con 2 vistas globales y 2 locales), regularización SIGReg (peso 0,05, 1024 slices) y visreg (peso 1,0, 256 proyecciones, modo por paso temporal). La aumentación incluye ruido global (SNR 15-30 dB) y local (SNR 8-22 dB), lowpass local, ganancia local y enmascaramiento de frames del frontend (ratio 0,25). El optimizador es AdamW con lr 5e-4, weight decay 0,05, warmup de 1000 pasos y decaimiento coseno hasta 10 000 pasos; el decoder tiene optimizador separado. No se menciona RLHF ni DPO, algo esperable en un modelo de audio auto-supervisado.

## Capacidades

- Extracción de representaciones latentes continuas de habla bengalí a ~50 Hz.
- Reconstrucción de waveform mediante decoder iSTFT a partir del latente.
- Aprendizaje auto-supervisado sin etiquetas, apto como base para probes lineales.
- Evaluación integrada de ASR mediante probe (configurado pero sin resultados publicados).
- Soporte de probes de emoción y género en la configuración, aunque deshabilitados (`enabled: false`).
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo generativo de texto.
- No tiene capacidades multilingües: solo bengalí.
- No dispone de modo thinking, visión ni audio de salida más allá de la reconstrucción.

## Casos de uso

- Investigación en representaciones auto-supervisadas de habla: usar el encoder como extractor de features para comparar LeJEPA frente a otros objetivos (wav2vec 2.0, HuBERT) en bengalí, congelando el encoder y entrenando probes ligeros.
- Reconocimiento fonético o de fonemas en bengalí: el probe de ASR de la configuración (1000 pasos, batch 16, segmentos de 15 s) sugiere que el latente conserva información lingüística suficiente para tareas de clasificación de unidades.
- Reconstrucción y mejora de audio: el decoder iSTFT permite resintetizar la señal desde el latente, útil en experimentos de denoising o compresión neuronal de habla a baja tasa de frames.
- Preentrenamiento para ASR de bajo recurso: iniciar un sistema ASR bengalí con este encoder y afinar con pocas horas etiquetadas, aprovechando el preentrenamiento no supervisado.
- Análisis de paralingüística: aunque los probes de emoción y género están desactivados en la configuración publicada, el latente puede servir para clasificación de atributos del hablante tras un fine-tuning específico.
- Extracción de embeddings para búsqueda o agrupamiento de audio: los vectores de 64 dimensiones del proyector permiten indexar segmentos de 3 s y hacer clustering de hablantes o condiciones acústicas.
- Docencia y reproducción: el checkpoint incluye la configuración completa (`cfg`), lo que facilita reproducir el pipeline de entrenamiento y estudiar el efecto de cada término de pérdida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de reconstrucción (PESQ, STOI, SI-SDR), ni resultados del probe de ASR, ni comparaciones con otros modelos de habla bengalí. El checkpoint corresponde al paso 5000 de 10 000, por lo que ni siquiera está claro que sea el estado final del entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con `d_model` 384, 8 capas y decoder de 4 capas, el modelo es pequeño (del orden de decenas de millones de parámetros), por lo que la inferencia en fp32 debería caber holgadamente en 4-8 GB de VRAM, pero es una estimación, no un dato publicado.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente para inferencia; para reentrenar, una A100 o H100 acelera los 10 000 pasos configurados.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con 8 GB o más, aunque el repositorio completo ocupa 11,6 GB en disco.
- Opciones de despliegue: al ser un checkpoint PyTorch puro (`last.pt`), requiere cargarlo con `torch.load` y reconstruir el modelo a partir de `cfg`; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto / segmento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aryan3212/clae-checkpoints | Autoencoder latente (Conformer + LeJEPA) | bn | 3,0 s por segmento | other | Hugging Face, 109 descargas |
| wav2vec 2.0 (Facebook/Meta) | Auto-supervisado de habla | multilingüe (incluye bn en variantes multilingües) | segmentos de audio, sin contexto de texto | MIT / Apache-2.0 según variante | Amplia, con benchmarks publicados |
| HuBERT (Meta) | Auto-supervisado de habla | principalmente inglés, variantes multilingües | segmentos de audio | MIT | Amplia |
| XLS-R (Meta) | Auto-supervisado multilingüe | 128 idiomas, incluido bn | segmentos de audio | MIT | Amplia |

La comparación es cualitativa: no hay datos de rendimiento de este checkpoint que permitan situarlo frente a wav2vec 2.0 o XLS-R. La diferencia principal es que CLAE añade un decoder generativo iSTFT y un objetivo JEPA, mientras que los modelos de Meta están orientados a extracción de features para ASR y cuentan con evaluaciones públicas extensas.

## Limitaciones y advertencias

- Licencia "other" sin texto: no se especifican condiciones de uso comercial, atribución ni redistribución; hay que contactar con el autor antes de cualquier uso en producción.
- Sin benchmarks: no hay evidencia publicada de calidad de reconstrucción ni de utilidad de las representaciones.
- Checkpoint intermedio: el paso 5000 sobre 10 000 configurados sugiere que el modelo no está completamente entrenado.
- Monolingüe: solo bengalí; no se ha validado en otras lenguas ni en código mezclado.
- Segmentos cortos: el entrenamiento usa 3,0 s, lo que limita el uso en audio largo sin estrategias de ventana.
- Riesgo de alucinación en el sentido de artefactos de reconstrucción: el decoder puede generar contenido espectral plausible pero incorrecto en zonas enmascaradas o ruidosas.
- Sesgos desconocidos: no se documenta la composición del corpus de entrenamiento (`train.jsonl` no está publicado), por lo que no se pueden evaluar sesgos de hablante, dialecto o género.
- Repositorio pesado (11,6 GB) con múltiples checkpoints; hay que seleccionar `last.pt` y verificar la integridad.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/aryan3212/clae-checkpoints
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
