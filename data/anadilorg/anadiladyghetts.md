# Anadilorg/AnadilAdygheTTS

## Resumen

AnadilAdygheTTS es un adaptador LoRA de síntesis de voz (text-to-speech) para el adygueo o circasiano occidental (ISO 639-3: `ady`), una lengua clasificada como vulnerable por la UNESCO. Lo desarrolla Anadilorg sobre el modelo base openbmb/VoxCPM2, un sistema TTS de la familia VoxCPM, y se distribuye con licencia MIT. El adaptador añade al modelo base la capacidad de pronunciar adygueo con una única voz de referencia identificada como `spk_tmp_001`.

El modelo se ha entrenado sobre 54.004 segmentos de audio de un solo hablante, lo que lo convierte, según el autor, en el adaptador más grande y entrenado de la familia "Anadil" de TTS para lenguas en peligro, junto con variantes para laz y zazaki. La relevancia es doble: por un lado cubre una lengua con escasa presencia en herramientas digitales; por otro, demuestra una receta de bajo coste (LoRA sobre un TTS multilingüe) para lenguas de bajos recursos.

El adaptador ocupa unos 69 MB (384 tensores, aproximadamente 18,1 millones de parámetros en F32) y se aplica sobre las capas LM y DiT del modelo base. La entrada de texto se realiza en alfabeto cirílico adygueo y admite una etiqueta de hablante e idioma en el prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32, α=32) sobre VoxCPM2 (TTS con capas LM y DiT) |
| Parametros totales | No disponible para el modelo base; adaptador: ~18,1 M parámetros (384 tensores, F32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en F32; el modelo base admite bfloat16 en GPU) |
| Idiomas soportados | Adygueo (`ady`) y turco (`tr`) según metadatos; el uso previsto es adygueo |
| Licencia | MIT |
| Formato de pesos | safetensors (`lora_weights.safetensors`) más `lora_config.json`; modelo base descargado aparte |
| Frecuencia de muestreo | 16 kHz de entrada / 48 kHz de salida |
| Tamano del repositorio | ~0,1 GB (adaptador); ~4,7 GB con el modelo base |
| Libreria | voxcpm |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 32 aplicado sobre openbmb/VoxCPM2, un sistema TTS que combina capas de tipo LM (modelo de lenguaje) y DiT (Diffusion Transformer) para generar audio. El adaptador modifica ambas familias de capas, de modo que el modelo base conserva su conocimiento acústico general y el LoRA especializa la fonética y la prosodia hacia el adygueo.

El entrenamiento se realizó durante 5.000 pasos sobre 54.004 segmentos de un único hablante (`spk_tmp_001`). No se documentan en la información disponible el número de tokens, la composición exacta del corpus, ni si hubo etapas de RLHF o DPO; tampoco se detalla el proceso de alineación texto-audio ni el preprocesado del cirílico adygueo. La innovación principal es la receta de adaptación de bajo rango sobre un TTS preentrenado para una lengua de bajos recursos, con un adaptador de apenas 69 MB que se carga de forma independiente al modelo base.

## Capacidades

- Síntesis de voz en adygueo a partir de texto en cirílico, con salida a 48 kHz.
- Voz única de referencia (`spk_tmp_001`), controlada mediante la etiqueta `[speaker:spk_tmp_001 language:ady]` en el prompt.
- Generación condicionada por parámetros de inferencia: `inference_timesteps` (por defecto 10) y `cfg_value` (por defecto 2,0).
- Soporte de inferencia en CUDA, Apple Silicon (MPS) y CPU.
- Interfaz Gradio local mediante `demo.py` y script de línea de comandos `inference.py`.
- Prueba de humo (`test_smoke.py`) para verificar integridad de pesos y generación real.
- No se documentan capacidades de clonación de voz, multihablante, emoción explícita, tool calling ni razonamiento multi-paso; es un modelo exclusivamente TTS.

## Casos de uso

- Preservación y revitalización lingüística: generar audiolibros y materiales didácticos en adygueo para comunidades circasianas, aprovechando que el modelo cubre una lengua con pocos recursos digitales.
- Señalización y avisos públicos en turco y adygueo: producir locuciones para transporte, museos o eventos culturales donde se requiere una voz consistente en adygueo.
- Contenido educativo para escuelas de la diáspora: narrar cuentos y lecciones en adygueo con una voz uniforme, facilitando la comprensión oral a estudiantes que no tienen hablantes nativos cerca.
- Accesibilidad: convertir texto adygueo en audio para personas con discapacidad visual o dificultades lectoras, dado que el cirílico adygueo tiene poca cobertura en lectores de pantalla comerciales.
- Investigación en TTS de bajos recursos: servir como referencia reproducible de fine-tuning LoRA sobre VoxCPM2 para comparar recetas en otras lenguas en peligro.
- Producción de audio para medios comunitarios: doblar o locutar breves piezas informativas en adygueo con una latencia y requisitos de hardware moderados (aproximadamente 9 GB en float32).
- Integración en aplicaciones de aprendizaje de idiomas: generar ejercicios de escucha con pronunciación controlada y repetible a partir de listas de vocabulario en cirílico adygueo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparaciones cualitativas de audio original frente a audio sintetizado para cinco frases, pero no métricas objetivas como MOS, WER ni similitud de hablante.

## Requisitos de hardware

- Disco: aproximadamente 4,7 GB (modelo base VoxCPM2 más adaptador LoRA); el repositorio del adaptador ocupa unos 0,1 GB.
- VRAM/RAM: aproximadamente 9 GB para inferencia en float32; menos en GPU CUDA con bfloat16.
- GPU recomendadas: no se especifican modelos concretos; se indica que se recomienda una GPU CUDA y que Apple Silicon con al menos 24 GB de memoria unificada es compatible, aunque más lento.
- GPU de consumo: no se confirma compatibilidad con tarjetas de 8 GB; con bfloat16 y el modelo base descargado, una RTX 3060 de 12 GB o superior es el escenario más plausible, pero no está verificado en la documentación.
- Despliegue: librería `voxcpm` con `VoxCPM.from_pretrained`, script `inference.py`, interfaz Gradio local (`demo.py`) y prueba de humo `test_smoke.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; los parámetros `inference_timesteps=10` y `cfg_value=2.0` permiten ajustar calidad frente a velocidad, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AnadilAdygheTTS | LoRA sobre VoxCPM2 | ~18,1 M (adaptador) | No disponible | ady, tr | MIT | Hugging Face |
| openbmb/VoxCPM2 | TTS base | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Adaptadores hermanos "Anadil" (laz, zazaki) | LoRA sobre VoxCPM2 | No disponible | No disponible | laz, zza | No disponible en la informacion | Mencionados por el autor, sin enlace |
| TTS multilingües comerciales (p. ej. motores en la nube) | Propietario | No disponible | No disponible | Amplio, sin garantía para ady | Propietaria | API comercial |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los adaptadores hermanos que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Una sola voz: no hay control de hablante más allá de `spk_tmp_001`; no se documenta clonación ni variación de estilo.
- Corpus de un único hablante y 54.004 segmentos: puede reproducir sesgos prosódicos y fonéticos del locutor original.
- Riesgo de pronunciación incorrecta en palabras fuera del dominio de entrenamiento, préstamos y nombres propios; no se han publicado métricas de error.
- Cobertura limitada a adygueo y, según metadatos, turco; no es un TTS multilingüe general.
- Requiere el modelo base VoxCPM2 además del adaptador; la licencia del modelo base debe verificarse por separado antes de un uso comercial, aunque el adaptador es MIT.
- La model card está redactada en turco y las muestras de audio se sirven desde el repositorio; la reproducibilidad depende de la versión de la librería `voxcpm`.
- No se documentan evaluaciones de robustez ante texto con números, abreviaturas o mezcla de cirílico y latino.
- El proyecto no ofrece un Space alojado; el despliegue corre a cargo del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anadilorg/AnadilAdygheTTS
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Muestras de audio originales y sintetizadas: https://huggingface.co/Anadilorg/AnadilAdygheTTS/tree/main/sample
- Pesos del adaptador: https://huggingface.co/Anadilorg/AnadilAdygheTTS/resolve/main/lora_weights.safetensors
- Configuración LoRA: https://huggingface.co/Anadilorg/AnadilAdygheTTS/resolve/main/lora_config.json
- Paper de LoRA (referenciado en los tags, arXiv:2106.09685): https://arxiv.org/abs/2106.09685
