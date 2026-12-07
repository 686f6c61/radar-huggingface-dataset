# Anadilorg/Anadil_Tatar_TTS

## Resumen

Anadil_Tatar_TTS es un adaptador LoRA de síntesis de voz (text-to-speech) para el tártaro (ISO 639-3: `tt`), una lengua túrquica hablada por unos cinco millones de personas principalmente en la República de Tartaristán (Rusia). Lo desarrolla Anadilorg como parte de la familia "Anadil", una iniciativa centrada en dotar de voz a lenguas de bajos recursos. El modelo se construye sobre el checkpoint base openbmb/VoxCPM2 y se ajusta mediante LoRA de rango 32 sobre las capas LM y DiT del modelo original.

El adaptador se entrenó con 30.041 segmentos de un único hablante procedentes del corpus Common Voice en tártaro, durante 5.000 pasos de entrenamiento. El resultado es un adaptador de aproximadamente 70 MB (384 tensores, unos 18,1 millones de parámetros en F32) que se combina en tiempo de inferencia con los pesos de VoxCPM2. El modelo genera audio a 48 kHz y emplea clonación de voz zero-shot a partir de un clip de referencia, lo que permite aproximar timbres distintos al del hablante de entrenamiento.

Su relevancia radica en dos factores: la escasez de sistemas TTS abiertos para tártaro y la ligereza del adaptador, que permite reproducir el ajuste sin redistribuir el modelo base completo. La licencia MIT facilita su integración en productos comerciales, aunque la model card advierte de que no se han publicado métricas automáticas de calidad (WER, UTMOS) y de que los ejemplos disponibles son frases vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32, alpha=32) sobre openbmb/VoxCPM2, con adaptación en capas LM y DiT |
| Parametros totales | Aproximadamente 18,1 millones en el adaptador; el total depende de VoxCPM2 (no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en F32; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | Tártaro (`tt`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (384 tensores, F32); repositorio de 0,1 GB |
| Frecuencia de muestreo de salida | 48 kHz |
| Hablantes | Uno (`spk_tmp_001`), con clonación zero-shot mediante clip de referencia |
| Dataset de entrenamiento | 30.041 segmentos de Common Voice `tt`, un solo hablante |
| Pasos de entrenamiento | 5.000 (último checkpoint guardado) |
| Biblioteca | `voxcpm` |

## Arquitectura y entrenamiento

El modelo no es una red completa entrenada desde cero, sino un adaptador LoRA aplicado sobre VoxCPM2. Según la model card, la adaptación afecta a las capas LM (modelo de lenguaje) y DiT (Diffusion Transformer) del modelo base, con rango 32 y alpha 32. Esta configuración sugiere que VoxCPM2 combina un componente autorregresivo o de modelado lingüístico con un decoder generativo de difusión para producir la forma de onda, aunque la model card no detalla la arquitectura interna del checkpoint base.

El entrenamiento se realizó sobre 30.041 segmentos de audio de un único hablante extraídos de Common Voice en tártaro, durante 5.000 pasos. No se documenta el número total de tokens de audio ni la composición exacta del dataset más allá de su procedencia. Tampoco se menciona el uso de RLHF, DPO ni preferencias humanas; se trata de un ajuste supervisado de adaptación de dominio y lengua. La inferencia emplea un valor de CFG de 2,0 y 10 pasos de difusión por defecto según el ejemplo de la API, parámetros que afectan al equilibrio entre fidelidad y diversidad del audio generado.

## Capacidades

- Síntesis de voz en tártaro a partir de texto en escritura cirílica.
- Clonación de voz zero-shot: el timbre se condiciona mediante un clip WAV de referencia, de modo que puede aproximarse a voces distintas a la del hablante de entrenamiento.
- Salida de audio a 48 kHz.
- Interfaz de línea de comandos (`inference.py`) y API de Python (`AnadilTatarTTS.synthesize`).
- Demo local con Gradio (`demo.py`) accesible en el puerto 7860.
- Pruebas de integridad y de humo incluidas (`test_smoke.py`, con modo `--weights-only`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo texto-a-voz.

## Casos de uso

- Lectura de contenidos en tártaro: artículos, noticias o documentación pueden convertirse en audio con un clip de referencia del locutor deseado, útil para medios digitales en lengua tártara.
- Accesibilidad para hablantes de tártaro: conversión de texto a voz para personas con discapacidad visual o dificultades de lectura, aprovechando la licencia MIT para integrarlo en aplicaciones asistivas.
- Localización de interfaces y asistentes: un producto que ya opera en ruso o turco puede añadir una voz tártara sin entrenar un TTS desde cero, gracias al bajo tamaño del adaptador (unos 70 MB).
- Preservación lingüística y educación: generación de material audio para aprendizaje del tártaro, con pronunciación controlada mediante frases de referencia y ajuste de CFG y pasos de difusión.
- Audiolibros y pódcasts de nicho: dado que el modelo está entrenado con un solo hablante, es adecuado para narraciones monologadas; para voces adicionales se usaría clonación con clips propios y consentimiento explícito.
- Prototipado de doblaje y vídeo: generación rápida de pistas de voz en tártaro para demos o previsualizaciones, con la advertencia de que faltan métricas objetivas de calidad y de que conviene revisar el resultado antes de publicarlo.
- Investigación en TTS de bajos recursos: el adaptador sirve como referencia reproducible de ajuste LoRA sobre VoxCPM2 para otras lenguas túrquicas o de bajos recursos, reutilizando el mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han calculado métricas automáticas como WER o UTMOS, y que los cinco ejemplos de audio incluidos corresponden a frases vistas durante el entrenamiento, por lo que no constituyen una evaluación de generalización.

## Requisitos de hardware

- VRAM estimada: la model card recomienda unos 9 GB de memoria para inferencia en fp32.
- GPU recomendadas: no se especifican modelos concretos; se indica preferencia por CUDA frente a Apple Silicon, que resulta más lento.
- GPU de consumo: con 9 GB en fp32, encaja en tarjetas de 12 GB o más (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 4080, RTX 4090); en GPUs de 8 GB habría que recurrir a precisión reducida, opción no documentada por el autor.
- Despliegue: biblioteca `voxcpm` con PyTorch y torchaudio; scripts `inference.py` y `demo.py` (Gradio). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, lo cual es esperable en un modelo TTS con decoder de difusión.
- Latencia y throughput: no disponibles. La inferencia usa 10 pasos de difusión por defecto, lo que condiciona el coste por frase, pero no se publican cifras de RTF ni de tiempo por segundo de audio.

## Comparativa con modelos similares

| Modelo | Lengua | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Anadil_Tatar_TTS | Tártaro (`tt`) | LoRA sobre VoxCPM2 | ~18,1 M en adaptador | No disponible | MIT | Hugging Face, 51 descargas |
| openbmb/VoxCPM2 | Multilingüe (no detallado) | TTS base | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face |
| Otros TTS abiertos multilingües (p. ej. XTTS, Bark) | Multilingüe | TTS completos | No disponible en la informacion proporcionada | No disponible | Varía según modelo | Hugging Face / GitHub |

La comparación cuantitativa con alternativas no es posible con los datos disponibles: la model card no incluye métricas de calidad ni detalles del modelo base, y no se han proporcionado resultados de otros sistemas TTS para tártaro. La principal ventaja diferencial de este adaptador es su tamaño reducido y su licencia permisiva; su principal desventaja es la ausencia de evaluación objetiva y el entrenamiento con un único hablante.

## Limitaciones y advertencias

- Un solo hablante: el adaptador está entrenado sobre `spk_tmp_001`; las voces distintas solo pueden aproximarse mediante clonación zero-shot con un clip de referencia, sin garantía de fidelidad.
- Sin métricas de calidad: no se han publicado WER, UTMOS ni evaluaciones de inteligibilidad; los ejemplos de audio son frases de entrenamiento y no demuestran generalización.
- Riesgo de alucinación acústica: como todo TTS generativo, puede producir pronunciaciones incorrectas, omisiones o artefactos en textos fuera de dominio, especialmente con números, siglas o préstamos.
- Cobertura limitada al tártaro: no se documenta soporte para ruso, otras lenguas túrquicas ni code-switching, frecuente en el habla real de Tartaristán.
- Contexto y longitud de entrada: no se especifica la longitud máxima de texto por inferencia; conviene fragmentar entradas largas.
- Restricciones de uso: la licencia MIT permite uso comercial, pero la model card exige consentimiento explícito de la persona cuya voz se use como referencia y prohíbe su uso para suplantación, engaño o fraude; se recomienda declarar que el audio es sintético.
- Dependencia del modelo base: el adaptador requiere descargar openbmb/VoxCPM2, cuyos términos y disponibilidad pueden cambiar de forma independiente.
- Reproducibilidad: el repositorio tiene pocas descargas (51) y ningún "like", por lo que la validación por parte de la comunidad es todavía muy reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anadilorg/Anadil_Tatar_TTS
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Ejemplos de audio originales y sintetizados: https://huggingface.co/Anadilorg/Anadil_Tatar_TTS/tree/main/samples
- Repositorio del adaptador (scripts `inference.py`, `demo.py`, `test_smoke.py`): https://huggingface.co/Anadilorg/Anadil_Tatar_TTS/tree/main
- Corpus Common Voice (origen de los datos de entrenamiento): https://commonvoice.mozilla.org/tt
