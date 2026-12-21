# ks12G55/whisper-small-svarah-lora

## Resumen

`ks12G55/whisper-small-svarah-lora` es un adaptador LoRA sobre el modelo base `openai/whisper-small` de OpenAI, especializado en reconocimiento automático de voz (ASR) para inglés con acento indio. Lo desarrolla el usuario ks12G55 y se ha entrenado sobre el dataset Svarah de AI4Bharat, con una partición en la que los hablantes de test quedan fuera del conjunto de entrenamiento.

El adaptador añade unos 13 millones de parámetros entrenables (el 5,1 % del modelo base) con rango 32 y alpha 64, y se distribuye en formato PEFT/safetensors. Su relevancia es acotada pero útil: demuestra un flujo de ajuste fino ligero sobre Whisper para variantes acentuadas del inglés, con una mejora de 1,2 puntos de WER en el conjunto de test de Svarah (de 10,5 % a 9,3 %), aunque esa mejora no alcanza significación estadística y empeora el rendimiento en inglés general (LibriSpeech-500 pasa de 2,9 % a 4,0 %).

Es, por tanto, un adaptador experimental y de bajo coste computacional, más orientado a la investigación y a la validación de pipelines de ajuste fino que a un despliegue en producción sin evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) con adaptador LoRA (r=32, alpha=64) |
| Parametros totales | Base whisper-small (~244 M) + ~13 M entrenables en el adaptador (5,1 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento (límite nativo de Whisper); clips de más de 30 s descartados en la evaluación |
| Tipos de cuantizacion | No disponible en la model card; se mencionan copias ONNX de 8 bits en el Space de demostración |
| Idiomas soportados | Inglés (en), con foco en inglés con acento indio |
| Licencia | CC BY 4.0 para el adaptador; Apache 2.0 para el modelo base; MIT para el código |
| Formato de pesos | PEFT / safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo base es `openai/whisper-small`, un transformer encoder-decoder para ASR con aproximadamente 244 millones de parámetros. Sobre él se aplica un adaptador LoRA con rango 32 y alpha 64, que entrena unos 13 millones de parámetros (5,1 % del total). La librería declarada es `peft` y el pipeline es `automatic-speech-recognition`.

El entrenamiento se realizó sobre la partición de train de Svarah (AI4Bharat, CC BY 4.0), con unas 6,9 horas de audio y 79 grupos de hablantes, en 900 pasos con batch efectivo de 32, learning rate 5e-4 con decaimiento lineal, precisión fp16 y SpecAugment (mask_time_prob 0.05). El mejor checkpoint se seleccionó por WER de validación (paso 800) y el conjunto de test nunca se usó para ninguna decisión. La evaluación se hizo con decodificación greedy (num_beams=1), sin timestamps, máximo de 225 tokens nuevos, normalizador `EnglishTextNormalizer` de Whisper y fp16 sobre una Tesla T4; los intervalos de confianza se calcularon con bootstrap a nivel de hablante (1000 remuestreos).

## Capacidades

- Transcripción de voz a texto en inglés, con especial atención a hablantes con acento indio.
- Reconocimiento automático de voz (ASR) mediante el pipeline estándar de Whisper (`automatic-speech-recognition`).
- Integración con `transformers` y `peft` para cargar el adaptador sobre el modelo base.
- Decodificación greedy configurable (idioma `en`, tarea `transcribe`).
- No se documentan capacidades de traducción, identificación de idioma, timestamps, tool calling, agentes ni visión.
- Capacidad multilingüe limitada al inglés; no se ha evaluado en code-switching Hinglish ni en vocabulario de dominio.

## Casos de uso

- Transcripción de audio en inglés con acento indio: el adaptador está entrenado específicamente sobre Svarah, por lo que puede usarse para transcribir grabaciones de hablantes indios en inglés con una ligera mejora respecto al modelo base (9,3 % frente a 10,5 % de WER en test).
- Investigación sobre ajuste fino ligero de ASR: sirve como referencia reproducible de un pipeline LoRA sobre Whisper, con código, split y predicciones publicadas en el repositorio del autor.
- Evaluación comparativa de adaptadores: útil para estudiar el compromiso entre rendimiento en un dominio acentuado y degradación en inglés general (LibriSpeech empeora de 2,9 % a 4,0 %).
- Prototipado de pipelines de ASR con `transformers` + `peft`: el adaptador se carga en pocas líneas sobre el modelo base, lo que facilita experimentos rápidos en entornos con recursos limitados.
- Demostración interactiva en navegador: el autor publica un Space con copias ONNX de 8 bits para comparar modelo base y adaptador, útil para validación cualitativa.
- Base para ajustes posteriores en dominios específicos: al ser un adaptador LoRA de bajo coste, puede combinarse o sustituirse por otros adaptadores entrenados en vocabulario de dominio o en otros acentos.
- Análisis de errores y robustez de decodificación: el autor documenta bucles de repetición en decodificación greedy, lo que lo hace útil para estudiar y mitigar ese fallo en producción.

## Benchmarks y rendimiento

| Modelo | WER Svarah test (IC 95 %) | WER LibriSpeech-500 |
|---|---:|---:|
| whisper-small, zero-shot | 10,5 % (7,1 %–15,1 %) | 2,9 % |
| whisper-large-v3-turbo, zero-shot | 7,2 % | Ver RESULTS.md |
| whisper-small + este adaptador | 9,3 % (5,7 %–14,0 %) | 4,0 % |

Cambio en Svarah test: -1,2 puntos (IC 95 % de -6,7 a +2,7 puntos), no significativo. Cambio en LibriSpeech-500: +1,1 puntos, significativo y peor. Evaluación sobre 21 grupos de hablantes de test y 1227 clips.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base whisper-small ocupa aproximadamente 1 GB en fp16; con el adaptador LoRA el incremento es mínimo (unos 13 M de parámetros entrenables, ~26 MB en fp16). En cuantización de 8 bits cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor evaluó en una Tesla T4. Funciona también en CPU para uso puntual.
- Cabe en GPU de consumo: sí, en cualquier RTX moderna (por ejemplo, RTX 3060, 4060, 4090) e incluso en GPUs integradas con suficiente memoria.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado por el autor), exportación a ONNX (el autor publica copias ONNX de 8 bits en su Space), y potencialmente `llama.cpp`/`whisper.cpp` si se convierte el adaptador, aunque no está documentado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER Svarah test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small + este adaptador | ~244 M + 13 M LoRA | 30 s | 9,3 % | CC BY 4.0 (adaptador) / Apache 2.0 (base) | Hugging Face, PEFT |
| whisper-small zero-shot | ~244 M | 30 s | 10,5 % | Apache 2.0 | Hugging Face |
| whisper-large-v3-turbo zero-shot | ~809 M | 30 s | 7,2 % | Apache 2.0 | Hugging Face |

El adaptador mejora ligeramente a whisper-small en Svarah, pero queda por detrás de whisper-large-v3-turbo en ese mismo conjunto. Frente a whisper-small, el coste es una degradación en inglés general (LibriSpeech). No se dispone de comparativas con otros adaptadores LoRA para acentos indios en la información proporcionada.

## Limitaciones y advertencias

- Svarah no incluye identificadores de hablante; los hablantes se reconstruyeron a partir de metadatos demográficos ("pseudo-hablantes"), lo que introduce incertidumbre en la partición.
- Solo 21 grupos de hablantes en test: los intervalos de confianza son amplios y la mejora no es estadísticamente significativa.
- Un único seed de entrenamiento; una ejecución anterior perdida con la misma configuración obtuvo 7,8 % en test, lo que indica una variabilidad alta entre ejecuciones.
- La decodificación greedy puede entrar en bucles de repetición (repite una frase hasta el límite de tokens) tanto en el modelo base como en el adaptado; se recomienda un guardia de repetición en producción.
- El WER en inglés general (LibriSpeech) empeora de forma significativa.
- No se ha evaluado en code-switching Hinglish ni en vocabulario de dominio (nombres de producto).
- La licencia CC BY 4.0 del adaptador exige atribución a AI4Bharat por el uso de Svarah; el modelo base es Apache 2.0 y el código MIT.
- El adaptador no debe usarse como sustituto de un modelo ASR general sin validación previa en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ks12G55/whisper-small-svarah-lora
- Repositorio de código, split y predicciones: https://github.com/kumarswamyg2005/svara-tune
- Informe de resultados: https://github.com/kumarswamyg2005/svara-tune/blob/main/reports/RESULTS.md
- Demostración interactiva (ONNX 8 bits): https://huggingface.co/spaces/ks12G55/svara-tune
- Dataset Svarah: https://huggingface.co/datasets/ai4bharat/Svarah
- Modelo base: https://huggingface.co/openai/whisper-small
