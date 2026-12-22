# canberkkkkkk/ema-lightning

## Resumen

EMA Lightning es un sistema de síntesis de voz (text-to-speech) para turco desarrollado por el usuario canberkkkkkk. Combina un modelo acústico DiT (Diffusion Transformer) de 5,6 millones de parámetros con un vocoder de 3 millones de parámetros, sumando 8,6 millones en total y ocupando aproximadamente 34 MB en disco. Emplea flow matching para generar latentes acústicos en cuatro pasos y decodifica a audio de 48 kHz.

El modelo destaca por su reducido tamaño frente a la calidad declarada: el autor reporta un 0,92 % de WER en el conjunto Freya-TR-Eval, el más bajo de todos los sistemas medidos según la model card, incluyendo ElevenLabs v4, Gemini 3.8 y Trendyol-TTS (2,38 mil millones de parámetros). Además, genera el primer audio en 3,86 ms y alcanza 440× tiempo real en una RTX 4090, con capacidad de streaming y despliegue totalmente offline en GPU o CPU.

Su relevancia actual radica en demostrar que un modelo de menos de 10 millones de parámetros puede competir en precisión con sistemas comerciales de gran escala para un idioma concreto, con licencia Apache 2.0 y coste estimado de 0,0085 dólares por millón de caracteres en una RTX 4090 alquilada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) acústico con flow matching + vocoder; frontend de texto por letras con predictor de duración y alineador en ventana |
| Parametros totales | 8,6 millones (5,6 M modelo acústico + 3 M vocoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa texto por frases; streaming por fragmentos de 1 s y 4 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt: ema.pt y decoder.pt) |
| Frecuencia de muestreo | 48 kHz, mono, float32 |
| Pasos de generacion | 4 pasos de flow matching |
| Tamano en disco | ~34 MB |

## Arquitectura y entrenamiento

El pipeline descrito en la model card codifica el texto por letras, coloca cada letra en una línea temporal palabra–letra mediante un predictor de duración y genera una condición por fotograma con un alineador en ventana. Un DiT (Diffusion Transformer) produce los latentes acústicos en cuatro pasos de flow matching, que un vocoder de 3 millones de parámetros decodifica a audio de 48 kHz. El frontend de texto se apoya en la librería normalizer-tr de Erdem Tuna para la normalización lingüística del turco.

El sistema incluye un planificador llamado Playhead que agrupa el trabajo de múltiples hilos en la GPU, permitiendo que un único modelo atienda a muchos llamadores concurrentes. En GPUs NVIDIA existe una ruta rápida (`.lightning()`) que mide el mejor tamaño de lote, compila el modelo y graba CUDA graphs, verificándolos contra la ruta estándar. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz en turco a 48 kHz con calidad declarada de 0,92 % WER en Freya-TR-Eval.
- Generación completa (`say()`) y en streaming (`stream()`) con primer fragmento de 1 s en ~4 ms en GPU y fragmentos posteriores de 4 s.
- Procesamiento por lotes de listas de textos en lotes compartidos.
- Concurrencia multihilo: múltiples llamadas simultáneas comparten el modelo mediante el planificador Playhead.
- Ejecución offline en GPU o CPU, sin claves de API ni envío de datos fuera de la máquina.
- Ruta acelerada en NVIDIA mediante compilación y CUDA graphs (`.lightning()`).
- Ajuste de velocidad mediante la opción `speed` (valores detallados parcialmente en la model card).
- No se declaran capacidades de clonación de voz, control de emoción, vision, audio de entrada ni tool calling.

## Casos de uso

- Atención al cliente telefónica o por voz: el streaming con primer audio en ~4 ms y fragmentos de 4 s permite respuestas habladas naturales en conversaciones en tiempo real, con el modelo ejecutándose en local sin latencia de red.
- Lectura de notificaciones y avisos en aplicaciones móviles o de escritorio: con 34 MB de pesos y soporte de CPU, puede empaquetarse dentro de la propia aplicación para leer alertas, recordatorios y mensajes en turco sin conexión.
- Locución de audiolibros y contenido largo: `say()` procesa listas de textos en lotes compartidos, adecuado para generar capítulos completos por lotes y exportarlos como WAV a 48 kHz.
- Sistemas de megafonía y anuncios en transporte público: anuncios como fechas, importes y horarios (la model card muestra ejemplos con cifras y fechas en turco) se sintetizan al vuelo con coste estimado de 0,0085 USD por millón de caracteres.
- Integración en centralitas y sistemas IVR: el soporte multihilo con Playhead permite que un único proceso atienda a decenas de llamadas concurrentes en una sola GPU.
- Accesibilidad para personas con discapacidad visual: lectura de pantalla en turco totalmente offline, con latencia de milisegundos y sin depender de servicios externos.
- Generación de voz para vídeos y contenido formativo: la ruta `.lightning()` en RTX 4090 con 440× tiempo real (1.316× con batching) permite regenerar guiones completos en segundos durante la edición.

## Benchmarks y rendimiento

| Metrica | EMA Lightning | Sistemas comparados (segun model card) |
|---|---|---|
| WER en Freya-TR-Eval | 0,92 % | ElevenLabs v4, Gemini 3.8, Trendyol-TTS (2,38 B) — todos por encima |
| Tiempo hasta el primer audio | 3,86 ms | no disponible |
| Velocidad en RTX 4090 | 440× tiempo real (1.316× con batching) | no disponible |
| Coste por millón de caracteres | ~0,0085 USD (RTX 4090 alquilada) | no disponible |

No se han publicado en la información disponible resultados detallados por sistema de los modelos comparados, ni métricas adicionales como MOS o similitud de hablante.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 8,6 M de parámetros (~34 MB en pesos) la huella es mínima y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 4090 para la ruta `.lightning()` con los valores de rendimiento declarados (440× tiempo real); cualquier GPU NVIDIA con CUDA y PyTorch 2.6 o superior funciona en la ruta estándar.
- CPU: soporte completo en CPU (más lento, sin CUDA graphs).
- Despliegue: paquete Python `pip install ema-lightning` (CPython 3.11–3.14, PyTorch ≥ 2.6, normalizer-tr ≥ 0.8); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer fragmento de 1 s en ~4 ms en GPU; 3,86 ms hasta el primer audio; 440× tiempo real en RTX 4090 y 1.316× con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | WER Freya-TR-Eval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EMA Lightning | 8,6 M | Turco | 0,92 % | Apache 2.0 | Hugging Face + PyPI |
| Trendyol-TTS | 2,38 B | Turco | superior a 0,92 % (segun model card) | no disponible | no disponible |
| ElevenLabs v4 | no disponible | Multilingue | superior a 0,92 % (segun model card) | propietaria (API) | servicio comercial |
| Gemini 3.8 | no disponible | Multilingue | superior a 0,92 % (segun model card) | propietaria (API) | servicio comercial |

Los datos de los competidores provienen únicamente de la model card del autor; no se dispone de cifras independientes ni de detalles de arquitectura de los sistemas comparados.

## Limitaciones y advertencias

- Solo soporta turco; no hay evidencia de calidad en otros idiomas.
- No se documentan sesgos específicos, pero al ser un modelo entrenado para un único idioma y sin datos de composición del dataset, el sesgo de hablante, género o acento es desconocido.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí posibles errores de pronunciación o prosodia en palabras poco frecuentes, siglas o extranjerismos no cubiertos por normalizer-tr.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.
- Los benchmarks reportados (0,92 % WER, 440× tiempo real) son cifras del propio autor y no se han verificado de forma independiente en la información disponible.
- La ruta `.lightning()` solo está disponible en GPUs NVIDIA; en CPU el rendimiento será sustancialmente menor.
- El repo de Hugging Face indica un tamaño de 0,0 GB, lo que sugiere que los pesos se distribuyen principalmente vía PyPI/GitHub y no como archivos en el repositorio.
- La model card aparece truncada en la sección de opciones (`speed`), por lo que los rangos completos de configuración no están disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/canberkkkkkk/ema-lightning
- GitHub: https://github.com/canberk7/ema-lightning
- Paquete PyPI: https://pypi.org/project/ema-lightning/
- Documentación de API: https://github.com/canberk7/ema-lightning/blob/main/docs/api.md
- Compatibilidad con normalizer-tr: https://github.com/canberk7/ema-lightning/blob/main/docs/compatibility.md
- Política de seguridad: https://github.com/canberk7/ema-lightning/blob/main/SECURITY.md
- Frontend de texto normalizer-tr: https://github.com/erdemtuna/normalizer-tr
- Paper referenciado (arXiv:2405.14867): https://arxiv.org/abs/2405.14867
