# karuniaperjuangan/ielts-speaking-acoustic-onnx

## Resumen

El modelo `karuniaperjuangan/ielts-speaking-acoustic-onnx` es un regresor acustico multi-cabeza para la evaluacion de speaking de IELTS. Toma audio mono a 16 kHz y predice cuatro dimensiones calibradas en la escala de bandas 1.0–9.0: pronunciacion, fluidez, prosodia y completitud. Lo desarrolla el usuario `karuniaperjuangan` y se publica el 24 de diciembre de 2026 bajo licencia Apache 2.0.

El modelo parte de `microsoft/wavlm-base-plus` (un transformer de audio preentrenado de aproximadamente 95 millones de parametros) y le anade un pooled de estadisticas atentivas sobre los fotogramas de audio fusionado con 14 caracteristicas DSP de prosodia calculables en el navegador. La salida es un vector de cuatro puntuaciones que se calibran mediante una transformacion afin definida en `calibration.json`.

Su relevancia radica en el formato: esta exportado a ONNX con cuantizacion de 8 bits mediante `MatMulNBits` y un tamano de fichero de 155,02 MB, pensado para ejecutarse en el navegador con `onnxruntime-web` sobre WASM/WebGPU. Esto permite integrar una evaluacion de pronunciacion y fluidez en aplicaciones web sin servidor de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM-base-plus (transformer de audio) con attentive statistics pooling fusionado con 14 caracteristicas DSP de prosodia |
| Parametros totales | Aproximadamente 95 millones (backbone WavLM-base-plus) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio en ventanas de hasta 16 s) |
| Tipos de cuantizacion | ONNX weight-only 8-bit `MatMulNBits` (`block_size=32`), extractor Conv1d en FP32 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17); tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

El backbone es `microsoft/wavlm-base-plus`, un transformer de audio preentrenado con 95 millones de parametros. Sobre las representaciones de fotogramas se aplica un agrupamiento de estadisticas atentivas (media y desviacion tipica), que se fusiona con 14 caracteristicas DSP deterministas de prosodia: ratio de habla, conteo de pausas y titubeos, media y desviacion tipica de F0 por autocorrelacion, tasa de silabas y dinamica de RMS y ZCR. La cabeza de salida produce cuatro valores continuos que se calibran a la escala IELTS de bandas.

El modelo se ha entrenado y evaluado con dos conjuntos de datos: `mispeech/speechocean762` (grabaciones de hablantes L2) y `Amanafif554/IELTS-Dataset-WAV-and-Trasnscription`. La model card no detalla el numero de tokens, la composicion completa del dataset ni si se aplico RLHF o DPO; la tarea es de regresion, no de generacion. La innovacion tecnica principal es la fusion de caracteristicas acusticas aprendidas con caracteristicas DSP deterministas para mejorar la estabilidad y la reproducibilidad en navegador.

## Capacidades

- Evaluacion de pronunciacion (claridad fonemica y precision de hablantes L2) en escala de bandas IELTS 1.0–9.0.
- Evaluacion de fluidez (suavidad de emision, tempo de articulacion y control de titubeos).
- Evaluacion de prosodia (ritmo, acento e entonacion).
- Evaluacion de completitud del enunciado.
- Regresion multi-cabeza con salida continua de cuatro dimensiones.
- Inferencia en navegador mediante ONNX Runtime Web sobre WASM y WebGPU.
- Entrada de audio mono a 16 kHz, en fragmentos de hasta 16 s.
- No soporta generacion de texto, tool calling, agentes, vision ni audio sintesis.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Evaluacion automatizada de practica de speaking de IELTS: el modelo puntua grabaciones de candidatos en las cuatro dimensiones directamente en el navegador, sin enviar el audio a un servidor, lo que reduce la latencia y facilita el cumplimiento de privacidad.
- Plataformas de aprendizaje de idiomas en linea: integracion en ejercicios de pronunciacion donde el estudiante recibe una puntuacion en bandas 1.0–9.0 tras cada intento, gracias a la ejecucion en ONNX Runtime Web.
- Aplicaciones moviles o web offline: al ser un fichero ONNX de 155 MB, puede empaquetarse en una PWA y ejecutarse en el dispositivo sin backend.
- Control de calidad de datasets de voz: filtrado automatico de grabaciones con baja fluidez o completitud antes de entrenar otros modelos de ASR o TTS.
- Investigacion en evaluacion automatica de pronunciacion (CAPT): reproduccion de metricas de `speechocean762` (MAE, QWK, correlacion de Pearson) para comparar con otros modelos.
- Herramientas de preparacion para examenes oficiales: generacion de informes de progreso por dimension (pronunciacion, fluidez, prosodia, completitud) a partir de grabaciones de practica.
- Sistemas de triaje en entrevistas o pruebas orales: puntuacion preliminar de la calidad de la emision para priorizar revision humana.

## Benchmarks y rendimiento

Conjunto de test retenido de `mispeech/speechocean762` (2500 grabaciones L2):

| Indicador | MAE (bandas) | RMSE | Pearson r | QWK (0.5 bandas) | Dentro de ±0.5 | Dentro de ±1.0 |
|---|---:|---:|---:|---:|---:|---:|
| `pronunciation` | 0.606 | 0.826 | 0.698 | 0.647 | 73.9% | 89.6% |
| `fluency` | 0.472 | 0.669 | 0.780 | 0.763 | 83.0% | 96.3% |
| `prosody` | 0.485 | 0.686 | 0.773 | 0.774 | 82.3% | 95.0% |
| `completeness` | 0.050 | 0.384 | 0.040 | 0.000 | 99.4% | 99.4% |
| **Media** | **0.403** | — | **0.573** | **0.546** | — | — |

Validacion con WAV reales de IELTS Speaking (150 clips): MAE medio de banda 0.929, MAE de pronunciacion 0.8764 y MAE de fluidez 0.8585.

Paridad entre ONNX FP32 y cuantizacion de 8 bits (64 clips de audio): diferencia absoluta media de 0.0035 bandas (maxima de 0.0248); MAE FP32 de 0.4267 frente a MAE 8-bit de 0.4266.

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5–1 GB para inferencia en FP32 y menos de 0,5 GB en la version ONNX cuantizada a 8 bits; el fichero de pesos ocupa 155 MB.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (WebGPU en navegador); en servidor, A100, H100, RTX 4090 o RTX 3090 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, sin problema, en tarjetas como RTX 3060 (12 GB), RTX 4070 o RTX 4090; tambien en CPU de portatil y en navegador via WASM.
- Opciones de despliegue: ONNX Runtime Web (WASM y WebGPU), ONNX Runtime en Python/C++, y transformacion a otros runtimes compatibles con ONNX; no se indica soporte nativo de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; el modelo esta disenado para procesar fragmentos de audio de hasta 16 s por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `karuniaperjuangan/ielts-speaking-acoustic-onnx` | WavLM + DSP, regresion | ~95M | Audio en ventanas de 16 s | MAE media 0.403 en `speechocean762` | Apache 2.0 | Hugging Face, ONNX |
| `microsoft/wavlm-base-plus` | WavLM base | ~95M | Audio largo | no evaluado en tareas de regresion IELTS | MIT | Hugging Face |
| `mispeech/speechocean762` (dataset) | Conjunto de datos | no aplica | no aplica | no aplica | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables especificos de evaluacion IELTS en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado para ingles; no debe esperarse comportamiento fiable en otros idiomas.
- La calibracion de bandas es dependiente del dominio (IELTS speaking); extrapolar a otros examenes o contextos puede introducir sesgo.
- La puntuacion de completitud tiene una correlacion de Pearson muy baja (0.040) y QWK de 0.000 en `speechocean762`; su utilidad como indicador discriminativo es limitada.
- En WAV reales de IELTS la MAE media sube a 0.929 bandas, notablemente peor que en `speechocean762` (0.403), lo que indica una brecha de dominio.
- Riesgo de deriva por calidad de audio: ruido de fondo, codecs o microfonos distintos a los de entrenamiento pueden afectar a la puntuacion.
- No se detalla la composicion de sesgo de los datasets de entrenamiento; el modelo puede puntuar de forma desigual a determinados acentos o grupos de hablantes.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias de exactitud para decisiones de alto impacto (admisiones, contratacion) sin revision humana.
- No se ha publicado informacion sobre latencia, throughput ni sobre el soporte de ONNX Runtime Web en versiones concretas de navegadores.

## Enlaces

- Hugging Face: https://huggingface.co/karuniaperjuangan/ielts-speaking-acoustic-onnx
- Modelo base: https://huggingface.co/microsoft/wavlm-base-plus
- Dataset `mispeech/speechocean762`: https://huggingface.co/datasets/mispeech/speechocean762
- Dataset `Amanafif554/IELTS-Dataset-WAV-and-Trasnscription`: https://huggingface.co/datasets/Amanafif554/IELTS-Dataset-WAV-and-Trasnscription
