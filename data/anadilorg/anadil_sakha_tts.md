# Anadilorg/Anadil_Sakha_TTS

## Resumen

AnadilSakhaTTS es un adaptador LoRA de síntesis de voz (text-to-speech) para el idioma sakha (yakut, ISO 639-3 `sah`), una lengua túrquica hablada en la República de Sajá (Yakutia, Rusia) con escasísimos recursos digitales. Lo desarrolla Anadilorg como parte de la familia "Anadil" de adaptadores TTS para lenguas minoritarias, y se construye sobre el modelo base `openbmb/VoxCPM2`, al que se aplica un ajuste fino de bajo rango (LoRA) en las capas del modelo de lenguaje y del DiT.

El adaptador se entrena con 9.360 segmentos de un único hablante extraídos de Mozilla Common Voice 26.0 en sakha, durante 8.000 pasos, y ocupa unos 72 MB (384 tensores, aproximadamente 18,1 millones de parámetros en F32). El modelo base permanece congelado y el adaptador se carga por encima, lo que reduce drásticamente los requisitos de almacenamiento y permite reutilizar la arquitectura y el vocoder de VoxCPM2.

Su relevancia radica en que cubre una lengua con poquísima presencia en herramientas digitales y lo hace con licencia MIT, salida a 48 kHz y capacidad de clonación de voz zero-shot mediante un clip de referencia. Es, por tanto, un recurso útil para investigación en TTS de bajos recursos y para aplicaciones de preservación lingüística, más que un sistema listo para producción a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32, α=32) sobre VoxCPM2 (modelo base con LM + capas DiT) |
| Parametros totales | No disponible para el modelo base; adaptador ~18,1 M de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador distribuido en F32) |
| Idiomas soportados | Sakha/yakut (`sah`); metadatos declaran tambien `tr` |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador LoRA, 384 tensores, ~72 MB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 32 aplicado sobre `openbmb/VoxCPM2`, un sistema TTS que combina un modelo de lenguaje y capas DiT (diffusion transformer). El adaptador se inserta en las capas del LM y del DiT, mientras que los pesos del modelo base se mantienen congelados. La síntesis se realiza condicionada por un clip de audio de referencia (reference wav), lo que permite tanto reproducir la voz del hablante de entrenamiento como aproximar otras voces mediante clonación zero-shot. La salida se genera a 48 kHz.

El entrenamiento emplea 9.360 segmentos de un único hablante (`spk_tmp_001`) procedentes de la contribución en sakha de Mozilla Common Voice 26.0, durante 8.000 pasos hasta el último checkpoint guardado. No se documenta el número de tokens ni la composición exacta del dataset más allá de esa fuente, ni se indica si hubo etapas de RLHF o DPO (poco habituales en TTS). Tampoco se especifican innovaciones de decodificación como decodificación especulativa; la inferencia expone parámetros como `cfg_value` (por defecto 2.0) y `inference_timesteps` (por defecto 10).

## Capacidades

- Síntesis de voz en sakha (yakut) a partir de texto en escritura cirílica.
- Clonación de voz zero-shot mediante un clip de referencia (`reference_wav`), lo que permite aproximar hablantes distintos del de entrenamiento.
- Salida de audio a 48 kHz.
- Control de la generación mediante parámetros de inferencia (`cfg_value`, `inference_timesteps`).
- Interfaz de línea de comandos (`inference.py`) y API de Python (`AnadilSakhaTTS.synthesize`).
- Demo local con Gradio (`demo.py`, puerto 7860).
- Scripts de verificación (`test_smoke.py`) para comprobar integridad de pesos y generar una frase de prueba.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada más allá del clip de referencia.

## Casos de uso

- Preservación lingüística del sakha: generar locuciones de material educativo, cuentos tradicionales y textos en yakut para archivos sonoros comunitarios, aprovechando que el modelo produce voz a 48 kHz y acepta texto cirílico directamente.
- Accesibilidad para hablantes de sakha: convertir documentos y avisos escritos en audio para personas con discapacidad visual o dificultades lectoras, usando un clip de referencia de un hablante local para que la voz resulte familiar.
- Audiolibros y pódcast de nicho: narrar contenido en sakha con la voz del hablante de entrenamiento o con una voz clonada a partir de una grabación autorizada, dado el bajo peso del adaptador (~72 MB) que facilita su despliegue junto al modelo base.
- Investigación en TTS de bajos recursos: servir como línea base reproducible para experimentos de adaptación LoRA en lenguas túrquicas minoritarias, comparando el efecto del número de segmentos y de pasos de entrenamiento.
- Prototipado de asistentes de voz locales: integrar la API de Python en un servicio que responda en sakha a consultas sencillas, con la salvedad de que la calidad aún no está medida con métricas automáticas.
- Doctrina y señalética sonora en instituciones de Yakutia: generar avisos pregrabados en sakha para transporte, museos o administración pública, previa validación humana de la pronunciación.
- Evaluación de técnicas de clonación zero-shot: usar el clip de referencia para estudiar la fidelidad de la clonación en una lengua con fonética y prosodia alejadas del ruso, comparando con el hablante original incluido en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han calculado métricas automáticas (WER, UTMOS u otras) y que los cinco ejemplos de audio incluidos son frases vistas durante el entrenamiento, por lo que no sirven como evaluación de generalización.

## Requisitos de hardware

- VRAM estimada: la model card recomienda unos 9 GB de memoria para la síntesis en fp32; el adaptador en sí ocupa ~72 MB, pero hay que cargar el modelo base VoxCPM2 completo.
- GPU recomendadas: no se especifican modelos concretos; se indica preferencia por CUDA frente a Apple Silicon, que resulta más lento.
- GPU de consumo: con ~9 GB en fp32, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) deberían ser suficientes; tarjetas de 8 GB quedan al límite y no hay datos publicados de cuantización que permitan reducirlo.
- Opciones de despliegue: inferencia mediante la librería `voxcpm` con los scripts `inference.py` y `demo.py` (Gradio); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La inferencia usa por defecto 10 pasos de difusión y `cfg_value` 2.0, parámetros que afectan directamente al coste computacional.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada, por lo que la comparación se limita a lo documentado.

| Modelo | Tipo | Idioma | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AnadilSakhaTTS | LoRA sobre VoxCPM2 | Sakha (`sah`) | Adaptador ~18,1 M; base no disponible | No disponible | MIT | Hugging Face |
| openbmb/VoxCPM2 | TTS base | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Otros adaptadores de la familia Anadil (laz, zazaki, adigué, kurmanji, armenio, ladino, kirguís, uigur) | LoRA sobre VoxCPM2 | Lenguas minoritarias respectivas | No disponible | No disponible | No disponible | Hugging Face (Anadilorg) |

## Limitaciones y advertencias

- Dataset pequeño: 9.360 segmentos, muy inferior al de otros adaptadores de la familia, lo que limita la cobertura fonética y la naturalidad fuera de los dominios vistos.
- Un solo hablante: el modelo se entrena sobre `spk_tmp_001`; otras voces solo pueden aproximarse mediante clonación zero-shot con un clip de referencia, con fidelidad no garantizada.
- Sin métricas de calidad: no hay WER, UTMOS ni evaluaciones de inteligibilidad publicadas, y los ejemplos de audio son frases de entrenamiento, por lo que el rendimiento real en texto nuevo es desconocido.
- Riesgo de alucinación acústica y errores de pronunciación: al ser un modelo generativo condicionado por audio de referencia, puede producir artefactos, prosodia incorrecta o pronunciaciones erróneas en palabras poco frecuentes.
- Sesgos derivados de la fuente: Common Voice 26.0 condiciona el acento, el registro y el vocabulario; el modelo hereda los sesgos demográficos y de estilo de esa contribución.
- Uso responsable: el modelo permite clonar voces; debe usarse solo con consentimiento explícito de la persona cuya voz se emplea en el clip de referencia. La model card incluye una sección de uso responsable a este respecto.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base VoxCPM2 tiene su propia licencia que debe verificarse por separado antes de desplegar en producción.
- Idioma: los metadatos declaran `sah` y `tr`, pero el entrenamiento documentado es solo en sakha; el comportamiento en turco no está validado.
- Despliegue: requiere cargar el modelo base completo (~9 GB en fp32) y no hay soporte documentado para servidores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anadilorg/Anadil_Sakha_TTS
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Ejemplos de audio originales y sintetizados: https://huggingface.co/Anadilorg/Anadil_Sakha_TTS/tree/main/samples
- Mozilla Common Voice: https://commonvoice.mozilla.org/
- Organización Anadilorg: https://huggingface.co/Anadilorg
