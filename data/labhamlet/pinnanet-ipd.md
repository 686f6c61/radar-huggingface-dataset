# labhamlet/PinnaNet-IPD

## Resumen

PinnaNet-IPD es un modelo de representaciones de audio auto-supervisado disenado especificamente para audio binaural (dos canales, oido izquierdo y oido derecho). Lo desarrolla el autor de Hugging Face `labhamlet` y pertenece a la familia PinnaNet, derivada de la arquitectura GRAM-T-Binaural (PinnaNet-ILD). Su innovacion principal es incorporar la diferencia de fase interaural (IPD) como dos canales adicionales de entrada, codificada como cos(IPD) y sin(IPD), que se enmascaran y reconstruyen junto con los espectrogramas log-mel de ambos oidos durante el preentrenamiento.

El modelo resuelve un problema concreto: la mayoria de los modelos de audio existentes trabajan con audio mono y descartan la informacion espacial. PinnaNet-IPD preserva las pistas de localizacion espacial (fase y nivel interaural) para tareas como localizacion de fuentes sonoras, clasificacion de escenas acusticas y tareas de habla en entornos binaurales.

Con aproximadamente 111,7 millones de parametros totales (encoder ViT-Base de 12 capas y 768 dimensiones, mas un decoder de 8 bloques usado solo en preentrenamiento), el modelo se publica como extractor de caracteristicas con pesos en safetensors y codigo personalizado (`trust_remote_code`). Es relevante ahora porque los modelos de audio con conciencia espacial estan ganando peso en investigacion de audicion binaural, realidad aumentada y procesado de audio inmersivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-Base (12 capas, 768 dimensiones, 12 cabezas) con decoder de 8 bloques de atencion multi-ventana (512 dimensiones) solo para preentrenamiento; encoder tipo masked autoencoder sobre parches de 16 bandas mel x 8 frames |
| Parametros totales | 111.693.568 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa segmentos de 2 segundos, 200 frames, por fragmento; estrategia "raw" concatena fragmentos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de audio, no de texto; entrenado con AudioSet) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repo 0,4 GB) |

## Arquitectura y entrenamiento

PinnaNet-IPD es un autoencoder enmascarado (masked autoencoder) multimodal sobre audio binaural. La entrada consta de cuatro canales: log-mel del oido izquierdo, log-mel del oido derecho, cos(IPD) y sin(IPD). Los espectrogramas usan 128 filtros mel entre 50 y 16.000 Hz, ventana de 1.024 muestras y hop de 320 muestras (10 ms) a 32 kHz. La IPD se calcula como la fase del oido izquierdo menos la fase del oido derecho en cada bin STFT; cos(IPD) y sin(IPD) se proyectan mediante el banco de filtros mel y se dividen por la suma de cada filtro, obteniendo la media ponderada entre -1 y 1. Los canales log-mel se normalizan con layer normalization dentro del modelo; los canales IPD no se normalizan adicionalmente.

Los cuatro canales se dividen en parches de 16 bandas mel por 8 frames. El encoder es un Transformer ViT-Base de 12 capas (768 dimensiones, 12 cabezas). El decoder, empleado solo en preentrenamiento, consta de 8 bloques de atencion multi-ventana (512 dimensiones) segun el esquema MW-MAE. El entrenamiento sigue el pipeline naturalista de GRAM-T-Binaural: clips del conjunto de entrenamiento desbalanceado de AudioSet se convolucionan con respuestas al impulso de sala binaurales y se mezclan con ruido de fondo tambien convolucionado con sus propias respuestas de sala; no se usaron clips limpios. De cada escena se muestrean aleatoriamente 16 segmentos parcialmente solapados de 2 segundos (200 frames), de modo que un lote de 96 escenas equivale a 1.536 muestras efectivas.

## Capacidades

- Extraccion de caracteristicas de audio binaural a 32 kHz con cuatro canales (log-mel izquierdo, log-mel derecho, cos(IPD), sin(IPD)).
- Acepta audio mono, tratandolo como la misma senal en ambos oidos.
- Tres estrategias de salida: "raw" (embeddings por frame, forma batch x time steps x 6144, 25 pasos por cada 2 segundos), "mean" (media sobre parches, batch x chunks x 768) y "cls" (token CLS, batch x chunks x 768).
- Normalizacion opcional de sonoridad a -14 dBFS RMS mediante `loudness_normalise=True`.
- Pensado para aprendizaje por transferencia: clasificador o regresor pequeno sobre caracteristicas congeladas.
- Capacidades espaciales derivadas de la IPD: informacion de localizacion de fuentes en el plano horizontal.
- No es un modelo generativo de texto ni un modelo de lenguaje; no dispone de tool calling, agentes ni capacidades multilingues de texto.

## Casos de uso

- Localizacion de fuentes sonoras: las caracteristicas extraidas con la estrategia "raw" codifican la diferencia de fase interaural por banda y frame, lo que permite entrenar un regresor de angulo de llegada sobre embeddings congelados.
- Clasificacion de escenas acusticas binaurales: un clasificador ligero sobre la salida "mean" (768 dimensiones por fragmento de 2 segundos) puede distinguir entornos como calle, oficina o interior domestico.
- Tareas de habla en condiciones espaciales: el modelo procesa audio de 32 kHz con ventana de 10 ms, adecuado para deteccion de actividad de voz o separacion de hablantes con informacion de fase.
- Realidad aumentada y audio inmersivo: extraccion de descriptores espaciales para pipelines de renderizado binaural o ajuste de escenas sonoras.
- Investigacion en audicion binaural: banco de pruebas para estudiar cuanto de la informacion espacial capturan las representaciones auto-supervisadas.
- Preprocesado para sistemas de asistencia auditiva: caracteristicas robustas a ruido y reverberacion gracias al entrenamiento con respuestas de sala y ruido convolucionado.
- Deteccion de eventos sonoros con direccion: combinar la salida "raw" (25 pasos temporales por cada 2 segundos) con cabeceras de deteccion para localizar y clasificar eventos simultaneamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la metrica `accuracy` en los metadatos, pero no incluye cifras ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,4 GB y el modelo tiene 111,7 millones de parametros; en fp32 serian aproximadamente 0,45 GB de pesos, por lo que la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; RTX 3060, RTX 4090, A100 o H100 son validas, aunque el modelo es pequeno y no requiere GPUs de datacenter.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (incluso integradas con suficiente memoria).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere `torch`, `torchaudio`, `torchvision`, `timm`, `einops` y `matplotlib`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un extractor de caracteristicas de audio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Entrada | Parametros | Contexto / segmento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PinnaNet-IPD (este modelo) | log-mel L/R + cos/sin IPD | 111,7 M | segmentos de 2 s (200 frames) | no disponible | Hugging Face, `trust_remote_code` |
| PinnaNet-ILD (GRAM-T-Binaural) | log-mel L/R (ILD implicita) | no disponible | segmentos de 2 s | no disponible | Hugging Face |
| PinnaNet-ITD | log-mel L/R + ITD | no disponible | segmentos de 2 s | no disponible | Hugging Face |

Los tres modelos comparten familia y pipeline de entrenamiento; la diferencia es la pista espacial anadida (ILD implicita, ITD o IPD). No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- Modelo de investigacion con 39 descargas y 0 likes: no hay evidencia de validacion en produccion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; auditar el codigo antes de desplegar.
- Entrenado exclusivamente con AudioSet desbalanceado convolucionado con respuestas de sala y ruido: puede presentar sesgos hacia las clases y condiciones acusticas de ese corpus.
- No es un modelo generativo ni un modelo de lenguaje: no soporta tool calling, agentes ni tareas de texto.
- La longitud de contexto no esta documentada; el procesamiento se realiza por fragmentos de 2 segundos, lo que puede limitar tareas que requieran dependencias temporales largas.
- La IPD solo es informativa en el plano horizontal y en frecuencias donde la fase es fiable; a altas frecuencias la ambiguedad de fase puede degradar la utilidad de esa pista.
- No se han publicado benchmarks ni cifras de latencia; el rendimiento real en tareas downstream es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/labhamlet/PinnaNet-IPD
- Modelo PinnaNet-ILD (GRAM-T-Binaural): https://huggingface.co/labhamlet/PinnaNet-ILD
- Modelo PinnaNet-ITD: https://huggingface.co/labhamlet/PinnaNet-ITD
- Paper GRAM: https://arxiv.org/abs/2506.00934
- Dataset AudioSet: https://huggingface.co/datasets/agkphysics/AudioSet
