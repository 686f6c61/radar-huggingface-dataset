# Anadilorg/Anadil_Bashkir_TTS

## Resumen

AnadilBashkirTTS es un adaptador LoRA de síntesis de voz (text-to-speech) para el idioma bashkir (ISO 639-3: `bak`), una lengua túrquica hablada por aproximadamente 1,2 millones de personas en la República de Bashkortostán (Rusia). Lo desarrolla Anadilorg como parte de su familia "Anadil" de adaptadores TTS para lenguas minoritarias, que ya incluye lazio, zazaki, adigué, kurmancí, armenio, ladino, kirguís, uigur, sakha/yakut, turcomano, uzbeko, tártaro y kazajo. El modelo se construye sobre la base openbmb/VoxCPM2 mediante un ajuste fino con LoRA de rango 32 sobre las capas del LM y del DiT.

El adaptador se entrenó con 82.910 segmentos de un único hablante procedentes de Mozilla Common Voice 26.0 en bashkir, durante 9.500 pasos. El resultado es un adaptador de aproximadamente 72 MB (384 tensores, unos 18,1 millones de parámetros en F32) que se combina con el modelo base para generar audio a 48 kHz. La relevancia actual reside en que cubre una lengua de bajos recursos que apenas tiene cobertura en sistemas TTS comerciales, y lo hace con licencia MIT y un pipeline de inferencia reproducible.

La síntesis funciona mediante clonación de voz zero-shot: se proporciona un clip de referencia (el del hablante de entrenamiento o cualquier otro) y el modelo genera el audio a partir del texto en bashkir. El repositorio incluye scripts de inferencia, una demo Gradio local y pruebas de humo para validar la integridad de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32, α=32) sobre openbmb/VoxCPM2 (capas LM + DiT) |
| Parametros totales | No disponible para el modelo base; adaptador: ~18,1 M parametros (384 tensores, F32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en F32; el modelo base se descarga aparte) |
| Idiomas soportados | Bashkir (`bak`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador LoRA); el modelo base VoxCPM2 se obtiene por separado |
| Frecuencia de muestreo de salida | 48 kHz |
| Tamano del repositorio | ~0,1 GB |
| Pasos de entrenamiento | 9.500 (checkpoint final) |
| Datos de entrenamiento | 82.910 segmentos, un solo hablante (`spk_tmp_001`), Mozilla Common Voice 26.0 `bak` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 32 aplicado sobre el modelo base openbmb/VoxCPM2, que combina capas de modelo de lenguaje (LM) y un módulo DiT (Diffusion Transformer) para la generación de audio. El ajuste fino se realizó sobre 82.910 segmentos de un único hablante extraídos de Mozilla Common Voice 26.0 en bashkir, durante 9.500 pasos, dando como resultado 384 tensores y aproximadamente 18,1 millones de parámetros en precisión F32. No se especifica en la información disponible el número total de tokens de audio ni la composición exacta del dataset más allá de su procedencia y del carácter monohablante.

No se documentan en la model card detalles sobre el uso de RLHF, DPO u otras técnicas de alineación, ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La inferencia se controla mediante parámetros como `cfg_value` (por defecto 2.0) y `inference_timesteps` (por defecto 10), lo que sugiere un proceso de generación iterativo propio del componente DiT. La clonación de voz se realiza en modo zero-shot a partir de un clip de referencia en formato WAV.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en bashkir, con salida a 48 kHz.
- Clonación de voz zero-shot: genera la voz a partir de un clip de referencia WAV proporcionado por el usuario.
- Soporte del hablante de entrenamiento (`spk_tmp_001`) usando `samples/1.wav` como referencia.
- Generación por lotes de las cinco frases de ejemplo del repositorio mediante `--list-samples`.
- Interfaz de línea de comandos (`inference.py`) y API de Python (`AnadilBashkirTTS`).
- Demo Gradio local para pruebas interactivas en `http://localhost:7860`.
- Pruebas de humo (`test_smoke.py`) para verificar integridad de pesos y síntesis completa.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Accesibilidad para hablantes de bashkir: convertir texto a voz para lectores de pantalla y aplicaciones de accesibilidad en una lengua con escasa cobertura TTS comercial, usando el clip de referencia del hablante de entrenamiento.
- Locución de contenidos educativos: generar narraciones en bashkir para materiales escolares o cursos en línea, con la ventaja de una licencia MIT que permite su integración en plataformas educativas sin coste de licencia.
- Preservación lingüística: producir audio de referencia en bashkir para archivos, diccionarios y proyectos de documentación de lenguas minoritarias, aprovechando el entrenamiento sobre Common Voice.
- Audiolibros y prensa local: sintetizar artículos o fragmentos literarios en bashkir para publicaciones regionales, dado el soporte de texto con caracteres cirílicos específicos del bashkir (ҙ, ҫ, ҡ, ң, ө, ә, ү).
- Prototipado de asistentes de voz: integrar el adaptador en un pipeline de voz para construir asistentes conversacionales en bashkir, usando la API de Python y el clip de referencia para fijar la identidad vocal.
- Investigación en TTS de bajos recursos: servir como punto de partida para experimentos de ajuste fino LoRA sobre VoxCPM2 en otras lenguas túrquicas o minoritarias, replicando la receta de 82.910 segmentos y 9.500 pasos.
- Generación de avisos y anuncios: producir mensajes de voz en bashkir para servicios públicos o transporte, con la advertencia de que debe indicarse que el audio es sintético.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las métricas automáticas de calidad (WER, UTMOS, etc.) aún no se han calculado y que los ejemplos publicados son frases vistas durante el entrenamiento, generadas usando su propia grabación original como referencia.

## Requisitos de hardware

- Memoria recomendada: aproximadamente 9 GB para la síntesis en fp32, según la model card.
- GPU: se prefiere CUDA; no se especifican modelos concretos de GPU (A100, H100, RTX 4090, etc.) en la información disponible.
- Apple Silicon: funciona pero es más lento que CUDA, según el autor.
- GPU de consumo: no se confirma en la documentación si cabe en GPU de consumo; los ~9 GB de memoria sugeridos quedan por debajo de los 12-16 GB típicos de tarjetas como RTX 3060 12 GB o RTX 4060 Ti 16 GB, pero no hay confirmación oficial.
- Despliegue: scripts propios del repositorio (`inference.py`, `demo.py` con Gradio), librería `voxcpm`, PyTorch, torchaudio, soundfile y safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AnadilBashkirTTS | Bashkir (`bak`) | LoRA sobre VoxCPM2 | Adaptador ~18,1 M | No disponible | MIT | Hugging Face |
| VoxCPM2 (base) | Multilingue (no especificado) | LM + DiT | No disponible | No disponible | No disponible | Hugging Face |
| Otros adaptadores Anadil (p. ej. tártaro, kazajo) | Lenguas túrquicas y minoritarias | LoRA sobre VoxCPM2 | Similar (no confirmado) | No disponible | MIT (según familia) | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros del modelo base que permitan una comparación cuantitativa con alternativas como XTTS, Bark o modelos TTS comerciales. La comparación se limita a la familia Anadil y al modelo base.

## Limitaciones y advertencias

- Modelo monohablante: entrenado sobre un único hablante (`spk_tmp_001`); otras voces solo pueden aproximarse mediante clonación zero-shot con un clip de referencia.
- Sin métricas de calidad: no se han calculado WER, UTMOS ni otras métricas automáticas; los ejemplos publicados son frases vistas en entrenamiento y generadas con su propia grabación como referencia, por lo que no reflejan el rendimiento en frases nuevas.
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir pronunciaciones incorrectas o artefactos en textos fuera de distribución.
- Cobertura limitada al bashkir: no se documenta soporte para otros idiomas ni para mezcla de lenguas.
- Restricciones de uso: la licencia MIT permite uso comercial, pero la model card exige consentimiento explícito de la persona cuya voz se use como referencia y prohíbe la suplantación, el engaño y el fraude; se recomienda indicar que el audio es sintético.
- Requisitos de memoria: ~9 GB en fp32; en Apple Silicon la inferencia es más lenta.
- Dependencia del modelo base: requiere descargar openbmb/VoxCPM2, cuyos términos y disponibilidad no se detallan en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anadilorg/Anadil_Bashkir_TTS
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Muestras de audio originales y sintetizadas: https://huggingface.co/Anadilorg/Anadil_Bashkir_TTS/resolve/main/samples/1.wav (y sucesivos `1a.wav` a `5a.wav`)
- Mozilla Common Voice 26.0 (origen de los datos): no se proporciona enlace directo en la información disponible.
