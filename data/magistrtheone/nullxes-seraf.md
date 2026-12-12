# MagistrTheOne/NULLXES-SERAF

## Resumen

NULLXES-SERAF es un modelo experimental de generación de música a partir de texto desarrollado por NULLXES GROUP (división de investigación musical), fundado por MAGA. Se trata de una arquitectura nativa construida íntegramente desde cero, sin modelos preentrenados externos, códecs neuronales de audio, tokenizadores de terceros ni APIs de generación musical. El modelo se encuentra en una fase muy temprana de desarrollo (milestone V0.3, "First Musical Signal") y su primer smoke test end-to-end se completó el 12 de diciembre de 2026.

La arquitectura combina tres componentes principales: un VAE estéreo de 40 millones de parámetros que opera sobre audio nativo a 48 kHz con representación latente continua de 64 canales a 50 frames por segundo, un transformer de texto de 6 capas con tokenizador nativo UTF-8 de bytes, y un Diffusion Transformer (DiT) de 16 capas que utiliza Rectified Flow Matching como generador. El total de la arquitectura asciende a 289.859.733 parámetros, de los cuales 288.686.706 se usan en inferencia.

Es relevante ahora únicamente como artefacto de investigación reproducible: el propio autor advierte que el checkpoint disponible demuestra funcionalidad técnica end-to-end, no calidad musical utilizable. La reconstrucción de señal musical está en progreso temprano y la calidad de audio de producción está marcada explícitamente como no lista. No dispone de licencia de uso comercial ni open source.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: VAE estéreo + transformer de texto + Diffusion Transformer con Rectified Flow Matching |
| Parametros totales | 289.859.733 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en FP32/FP16) |
| Idiomas soportados | no disponible (tokenizador nativo UTF-8 de bytes, sin lista de idiomas declarada) |
| Licencia | no disponible (la model card indica que la disponibilidad pública no constituye concesión de licencia open source ni comercial) |
| Formato de pesos | safetensors y JSON (checkpoints resumibles completos) |

## Arquitectura y entrenamiento

El modelo se compone de cuatro módulos: un VAE estéreo (40.040.050 parámetros) que codifica y decodifica audio nativo a 48 kHz en un latente continuo de 64 canales a 50 frames por segundo, con soporte de codificación y decodificación de pistas largas con contexto; un transformer de texto (11.242.752 parámetros) de 6 capas y 384 dimensiones con tokenizador nativo UTF-8 de bytes; un DiT de flow matching (237.403.904 parámetros) de 16 capas, 768 dimensiones ocultas y 12 cabezas de atención con atención local y global, condicionamiento de duración de pista completa e integración de flujo en FP32; y un discriminador espectral (1.173.027 parámetros).

El entrenamiento se realizó exclusivamente sobre composiciones originales J&K: 4 composiciones aprobadas, de las cuales 3 para entrenamiento y 1 para validación, aproximadamente 11,22 minutos de audio en total. No se usaron datasets externos. El Stage A (códec) alcanzó el paso global 1110 con 1102 actualizaciones exitosas, EMA decay 0,99, learning rate 0,0001, microbatch 1, batch lógico 8, precisión FP16 y una GPU NVIDIA Tesla T4 con 2,046 GiB de VRAM pico. El entrenamiento adversarial no se ha activado. El Stage B (generador) es solo un smoke test con 3 actualizaciones de optimizador, pérdida de flujo final de 2,03309584, 146,09 segundos de entrenamiento y 5,475 GiB de VRAM pico. El generador usa el códec congelado anterior y no debe sustituirse por pesos más recientes de Stage A sin reconstruir la representación latente y entrenar un generador compatible.

## Capacidades

- Generación de audio estéreo nativo a 48 kHz a partir de texto, con salida de 2 canales.
- Modelado de secuencia musical de pista completa mediante condicionamiento de duración.
- Codificación y decodificación de latentes de audio con contexto para pistas largas (VAE).
- Generación con classifier-free guidance y guía de escala configurable (CFG 3.0 en el smoke test).
- Integración de flujo en FP32 con número de pasos configurable (32 pasos en el smoke test).
- Tokenización nativa UTF-8 de bytes, sin dependencia de tokenizadores externos.
- Soporte de reanudación de entrenamiento con checkpoints completos (pesos, EMA, optimizador, scheduler, GradScaler, RNG, posición de entrenamiento y contratos de arquitectura).
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Investigación en arquitecturas de generación musical desde cero: el modelo sirve como base reproducible para estudiar el acoplamiento entre un VAE latente estéreo y un DiT de flow matching, dado que todos los componentes están implementados sin dependencias externas.
- Experimentación con flow matching aplicado a audio: el DiT con integración de flujo en FP32 y condicionamiento de duración permite analizar la dinámica de muestreo con distintos pasos de integración y escalas de CFG.
- Estudio de tokenizadores de bytes para condicionamiento de texto en audio: el transformer de texto UTF-8 de 6 capas y 384 dimensiones es un componente aislable para evaluar representaciones de texto sin vocabulario preentrenado.
- Reproducción de pipelines de entrenamiento resumibles: los checkpoints completos con estado de optimizador, scheduler y RNG permiten validar estrategias de reanudación y contratos de arquitectura en entornos de investigación con recursos limitados (GPU T4).
- Evaluación de métricas de reconstrucción de códec: los valores de MAE, SNR y correlación por checkpoint permiten estudiar la evolución de la fidelidad de reconstrucción en audio musical estéreo.
- Docencia y divulgación sobre generación de audio: el modelo ilustra de forma completa las etapas de un sistema text-to-music (códec, condicionamiento de texto y generador) con métricas y estados documentados.
- No es adecuado para producción musical, generación de contenido comercial ni aplicaciones de usuario final en su estado actual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card incluye únicamente métricas internas de reconstrucción del códec sobre un extracto de ocho segundos de "J&K BACK & BLACK" comenzando en el segundo 30:

| Checkpoint | MAE | SNR (dB) | Correlación |
|---|---:|---:|---:|
| 110 LIVE | 0,14284202 | -0,02766 | 0,00027 |
| 610 LIVE | 0,14267975 | -0,04708 | 0,01217 |
| 1110 LIVE | 0,10486031 | 2,60686 | 0,69313 |
| 1110 FAST EMA | 0,12858514 | 0,83219 | 0,41760 |

El smoke test de generación produjo 30 segundos de audio a 48 kHz estéreo (1.440.000 muestras por canal) con 32 pasos de integración de flujo, CFG 3.0, 5,06 segundos de generación y 0,966 GiB de VRAM pico. El autor indica que estos resultados demuestran funcionalidad técnica, no calidad musical utilizable.

## Requisitos de hardware

- VRAM para inferencia: el smoke test reporta 0,966 GiB de VRAM pico para generar 30 segundos de audio a 48 kHz estéreo con 32 pasos de flujo y CFG 3.0.
- VRAM para entrenamiento: Stage A reporta 2,046 GiB pico con microbatch 1, batch lógico 8 y FP16 en una NVIDIA Tesla T4; Stage B reporta 5,475 GiB pico.
- GPU recomendadas: el entrenamiento documentado se realizó en NVIDIA Tesla T4. Por el tamaño del modelo (unos 290 millones de parámetros), cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y superiores, aunque no se han publicado mediciones en esas tarjetas.
- Cabe en GPU de consumo: sí, según las cifras de VRAM reportadas, aunque no hay validación publicada fuera de la T4.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El repositorio usa PyTorch y safetensors, con código fuente en GitHub.
- Latencia y throughput: 5,06 segundos para generar 30 segundos de audio con 32 pasos de flujo en la configuración del smoke test; no se especifica la GPU usada para esa medición.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de generación musical ni datos de rendimiento que permitan establecer una comparativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- Estado experimental: el autor declara explícitamente que la calidad de audio de producción no está lista y que la reconstrucción de señal musical está en progreso temprano.
- Datos de entrenamiento mínimos: aproximadamente 11,22 minutos de audio de 3 composiciones originales, sin datasets externos, lo que limita severamente la generalización y la diversidad estilística.
- Fidelidad de reconstrucción baja: el mejor checkpoint reporta SNR de 2,60686 dB y correlación de 0,69313; la reconstrucción de banda completa, la fidelidad vocal y la preservación estéreo requieren mucho más entrenamiento.
- Entrenamiento adversarial no activado en el códec, lo que afecta a la calidad perceptual.
- El generador usa un códec congelado anterior; sustituirlo por pesos más recientes de Stage A sin reconstruir el latente y reentrenar un generador compatible rompe la compatibilidad.
- Licencia: la model card indica que la disponibilidad pública no constituye una concesión de licencia open source ni de uso comercial. No se especifican términos de uso comercial.
- Idiomas: no se declara lista de idiomas soportados; el tokenizador UTF-8 de bytes no implica cobertura multilingüe validada.
- Sin benchmarks estándar publicados que permitan evaluar el rendimiento frente a alternativas.
- Riesgo de alucinación y sesgos: no documentados por el autor; al entrenarse solo con composiciones originales J&K, el modelo probablemente reproduce sesgos estilísticos de ese corpus.
- Sin métricas de latencia ni throughput fuera de la configuración del smoke test.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MagistrTheOne/NULLXES-SERAF
- Código fuente: https://github.com/MagistrTheOne/NULLXES-SERAF
