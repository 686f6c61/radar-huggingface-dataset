# andyy2024/sintesis-guitarra

## Resumen

Síntesis de guitarra es un sistema de síntesis neuronal de audio especializado en guitarra clásica de cuerdas de nailon, desarrollado por el autor de Hugging Face andyy2024 como parte de su tesis de grado. No es un modelo de lenguaje, sino un pipeline de síntesis de audio formado por un modelo DDSP (Differentiable Digital Signal Processing) estructurado y un vocoder neuronal BigVGAN-v2 afinado para convertir la salida del DDSP en audio realista. El sistema opera a 24 kHz en mono.

La innovación principal reside en la estructura del DDSP, que descompone el instrumento en partes físicamente interpretables: cuerdas con inarmonicidad, cuerpo de la guitarra, ataque de púa, contacto, suelo de ruido y ruido residual. Esta descomposición se aleja de los sintetizadores neuronales caja negra y permite un control granular sobre el timbre. El modelo fue entrenado sobre el dataset GAPS, que contiene grabaciones de guitarra clásica con partituras alineadas.

El modelo realiza resíntesis: además de las notas MIDI, lee controles medidos de una grabación (espectro de ataque, curvas de sonoridad y tono de cada nota). Para tocar solo desde MIDI, se incluye una red de control que genera esos controles, lo que lo hace utilizable como instrumento virtual en un DAW (REAPER). Es relevante para investigadores en síntesis de audio, música generativa y modelado físico de instrumentos que busquen un sistema interpretable y de código abierto con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDSP estructurado (cuerdas, cuerpo, ataque, contacto, ruido) + vocoder neuronal BigVGAN-v2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio instrumental) |
| Licencia | MIT |
| Formato de pesos | PyTorch `torch.save` (`.pt`) |
| Frecuencia de muestreo | 24 kHz, mono |
| Modelo base del vocoder | nvidia/bigvgan_v2_24khz_100band_256x |
| Dataset de entrenamiento | GAPS (grabaciones de guitarra clásica de nailon con partituras alineadas) |
| Tamano del repositorio | 6,1 GB |

## Arquitectura y entrenamiento

El sistema se compone de dos etapas. La primera es un modelo DDSP estructurado que genera una forma de onda intermedia a partir de parámetros de control. Su diseño sigue la física del instrumento: modela las cuerdas con inarmonicidad, el cuerpo de la guitarra como filtro resonante, el ataque de la púa, el contacto y el suelo de ruido, además de un componente de ruido residual. La segunda etapa es un vocoder BigVGAN-v2 preentrenado por NVIDIA y afinado para transformar la salida del DDSP en audio realista a 24 kHz.

El entrenamiento se realizó sobre el dataset GAPS con grabaciones de guitarra clásica y partituras alineadas. La model card menciona una versión final del DDSP entrenada con 100 grabaciones y ajuste fino adversarial, así como una variante con 20 grabaciones. El vocoder final (denominado V2) recibe la forma de onda del DDSP inyectada y un embedding de la grabación del DDSP. Además, se incluyen redes de control MIDI-a-controles (MLP por nota y atención entre notas) para permitir la síntesis desde MIDI sin necesidad de una grabación de referencia.

## Capacidades

- Síntesis y resíntesis de audio de guitarra clásica de cuerdas de nailon a 24 kHz en mono.
- Resíntesis controlada: acepta notas MIDI junto con controles medidos de una grabación (espectro de ataque, sonoridad y curvas de tono por nota).
- Síntesis desde MIDI solo: mediante la red de control que genera los controles a partir de las notas.
- Modelado físico interpretable por partes (cuerdas, cuerpo, ataque, contacto, ruido).
- Integración como instrumento virtual en REAPER (repositorio `guitar-vst`).
- No soporta tool calling, agentes, visión, audio de entrada general ni capacidades multilingües de texto.

## Casos de uso

- Producción musical en DAW: el modelo se integra como instrumento virtual en REAPER mediante el repositorio `guitar-vst`, permitiendo generar pistas de guitarra clásica a partir de MIDI con control de dinámica y articulación.
- Investigación en síntesis de audio: la estructura DDSP por partes permite estudiar el efecto de cada componente (cuerpo, ataque, ruido) de forma aislada, algo imposible en sintetizadores neuronales caja negra.
- Modelado físico de instrumentos: sirve como base para extender la síntesis a otros instrumentos de cuerda pulsada reutilizando el esquema de cuerdas con inarmonicidad y cuerpo resonante.
- Resíntesis de grabaciones: dado un audio de guitarra con notas conocidas, el modelo puede reconstruir la interpretación con controles medidos, útil para edición y transformación de timbre.
- Generación de datasets aumentados: puede producir variaciones sintéticas de grabaciones de guitarra para entrenar otros modelos de transcripción o separación de fuentes.
- Docencia y divulgación: al ser un modelo interpretable y de licencia MIT, es adecuado para explicar síntesis DDSP y vocoders neuronales en cursos de procesamiento de audio.
- Prototipado de librerías de samples: permite generar muestras de guitarra clásica con parámetros controlados sin necesidad de grabar un instrumento real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 6,1 GB, pero incluye múltiples checkpoints y estados de optimizador, por lo que el peso de un solo modelo es menor.
- GPU recomendadas: no disponible; al ser un modelo de audio de tamano moderado, es probable que funcione en GPU consumer, pero no se confirma en la informacion.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: los pesos son salidas de `torch.save` y requieren `torch.load(..., weights_only=False)` para checkpoints con estado de optimizador o configuraciones; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia | Licencia | Enfoque |
|---|---|---|---|---|
| Síntesis de guitarra (andyy2024) | DDSP estructurado + BigVGAN-v2 | 24 kHz mono | MIT | Guitarra clásica de nailon, resíntesis con controles medidos |
| BigVGAN-v2 (NVIDIA) | Vocoder neuronal | 24 kHz | MIT | Vocoder general, no específico de instrumento |
| DDSP (Google) | DDSP genérico | variable | Apache 2.0 | Síntesis de instrumentos y voz, sin estructura específica de guitarra |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en guitarra clásica de cuerdas de nailon; no generaliza a otros instrumentos ni a guitarra eléctrica o acústica de acero.
- Opera a 24 kHz en mono; no ofrece audio de alta fidelidad ni estéreo.
- La síntesis desde MIDI depende de la red de control incluida, cuya calidad no se documenta con métricas en la informacion disponible.
- Los checkpoints requieren `torch.load(..., weights_only=False)`, lo que supone un riesgo de seguridad si se cargan pesos de fuentes no confiables; la model card advierte de cargarlos solo desde este repositorio.
- No se han publicado benchmarks objetivos (MOS, FAD, etc.) en la informacion disponible, por lo que la calidad perceptual no está cuantificada.
- El repositorio incluye múltiples ejecuciones y ablaciones, lo que puede dificultar la selección del checkpoint correcto para producción.
- Licencia MIT permite uso comercial, pero el dataset GAPS y el modelo base BigVGAN-v2 tienen sus propias licencias (MIT según la model card) que conviene verificar.
- Riesgo de alucinación no aplica en el sentido de texto, pero la síntesis puede generar artefactos en notas fuera del rango entrenado o en dinámicas extremas.

## Enlaces

- Hugging Face: https://huggingface.co/andyy2024/sintesis-guitarra
- Dataset GAPS: https://huggingface.co/datasets/xavriley/GAPS
- Modelo base BigVGAN-v2: https://huggingface.co/nvidia/bigvgan_v2_24khz_100band_256x
- Repositorio de código de la tesis (`tesis/`): no disponible como enlace directo en la informacion
- Repositorio del instrumento REAPER (`guitar-vst/`): no disponible como enlace directo en la informacion
