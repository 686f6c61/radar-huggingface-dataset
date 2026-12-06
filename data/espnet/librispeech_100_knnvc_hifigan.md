# espnet/librispeech_100_knnvc_hifigan

## Resumen

`espnet/librispeech_100_knnvc_hifigan` es un modelo de conversion de voz (voice conversion) del tipo kNN-VC, empaquetado como bundle de ESPnet3 a partir de la receta `egs3/librispeech_100/knnvc`. Lo desarrolla el usuario Masao-Someki dentro del ecosistema ESPnet, y su funcion es transformar una locucion de un hablante origen en la misma locucion pronunciada con la voz de un hablante destino, a partir de una o varias grabaciones de referencia de ese hablante destino.

Tecnicamente no es un modelo de lenguaje ni un transformer generativo completo: solo se entrena el vocoder HiFi-GAN (87.258.097 parametros, todos entrenables) que reconstruye la onda a partir de caracteristicas congeladas de WavLM-Large en la capa 6. El encoder WavLM permanece congelado y el convertidor kNN no tiene parametros: la conversion se hace por busqueda de vecinos mas cercanos (top-4) sobre las caracteristicas prematch. El metodo y la receta provienen del articulo "Voice Conversion With Just Nearest Neighbors" (Baas, van Niekerk y Kamper, Interspeech 2023).

Es relevante como referencia reproducible y ligera (repo de 0,1 GB, pesos en float32) para experimentar con conversion de voz zero-shot sin entrenar un modelo generativo completo, y porque incluye una evaluacion objetiva con UTMOS frente al checkpoint oficial de los autores. El corpus de entrenamiento es LibriSpeech train-clean-100 y la entrada/salida es audio mono a 16 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vocoder HiFi-GAN sobre caracteristicas congeladas de WavLM-Large (capa 6) con convertidor kNN sin parametros (kNN-VC) |
| Parametros totales | 87.258.097 (100 % entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio a 16 kHz; segmentos de 22 frames en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (entrenado con LibriSpeech, corpus en ingles) |
| Licencia | no disponible en la model card; el metodo original es MIT |
| Formato de pesos | bundle de ESPnet3 (`model_pack`); WavLM-Large se descarga aparte en `.pt` |

## Arquitectura y entrenamiento

El sistema sigue el esquema kNN-VC: un encoder WavLM-Large congelado extrae caracteristicas de la locucion origen y de las locuciones de referencia del hablante destino; un convertidor kNN (sin parametros, top-4) sustituye cada vector de caracteristica del origen por la media de sus vecinos mas cercanos en el conjunto de referencia; finalmente el vocoder HiFi-GAN entrenado sintetiza la onda a 16 kHz. Solo se entrena el generador del vocoder, con perdidas adversarial, de feature matching (lambda 2.0) y de mel (lambda 45.0), discriminador correspondiente, AdamW con lr 2e-4 y betas (0.8, 0.99), y scheduler exponencial gamma 0.999 por epoch.

El entrenamiento se hizo durante 1800 epochs sobre train-clean-100 de LibriSpeech con las caracteristicas WavLM-Large capa 6 prematch (top-4), batch size 128 en una GPU (los autores originales usan 16). Los pesos publicados son la media de los generadores de los snapshots de las epochs 1400, 1500 y 1700, seleccionados por mayor UTMOS en dev-clean entre las epochs 214, 567 y 600-1800 en pasos de 100. El checkpoint de WavLM-Large se descarga desde la release de kNN-VC en el primer uso, salvo que se configure una copia local via `wavlm_checkpoint`.

## Capacidades

- Conversion de voz many-to-many: transforma una locucion origen en la voz de un hablante destino usando una o varias referencias de ese hablante.
- Conversion zero-shot respecto al hablante destino: no requiere entrenamiento por hablante, solo ejemplos de referencia en inferencia.
- Entrada y salida de audio mono a 16 kHz.
- Acepta referencias en multiples formatos: array numpy, objeto `Audio`, par `(rate, samples)` o ruta a fichero.
- Cache por clave de hablante (`target_speaker`) para reutilizar referencias entre llamadas.
- No soporta tool calling, function calling, agentes, vision ni audio de entrada distinto de voz.
- Capacidades multilingues: no documentadas; el corpus de entrenamiento es LibriSpeech (ingles).
- No dispone de modo thinking ni de generacion de texto.

## Casos de uso

- Anonimizacion de voz en datasets de investigacion: se convierte cada locucion a una voz de referencia sintetica o de un donante consentido antes de publicar el corpus, reduciendo la identificabilidad del hablante original.
- Prototipado de doblaje y localizacion: se genera una version de una locucion con la voz de un actor de referencia para pruebas de tono y sincronia antes de la grabacion final.
- Creacion de voces personalizadas para asistentes de voz: se registran unas pocas locuciones del usuario y se usa el modelo para que el asistente responda con esa voz en aplicaciones de accesibilidad.
- Restauracion de audios historicos o grabaciones danadas: se convierte la locucion degradada a una voz de referencia limpia para mejorar la inteligibilidad percibida en archivos personales.
- Investigacion en privacidad del habla: sirve como baseline reproducible para medir cuanto protege la conversion de voz frente a sistemas de reconocimiento de hablante.
- Generacion de datos aumentados para entrenar sistemas de reconocimiento de voz: se multiplican las locuciones de un corpus con distintas voces de referencia para aumentar la variabilidad de hablante.
- Demostraciones y docencia sobre kNN-VC: al ser un bundle ligero (0,1 GB) con inferencia en una sola GPU, permite explicar el metodo completo en un cuaderno sin infraestructura pesada.

## Benchmarks y rendimiento

Los unicos datos publicados son UTMOS (VERSA, UTMOS22 strong; mayor es mejor) del vocoder resintetizando las caracteristicas prematch de WavLM-Large capa 6 de cada split de LibriSpeech, comparado con el checkpoint oficial `prematch_g_02500000.pt` de los autores. No son salidas de conversion de voz y no se midieron WER, CER ni metricas de hablante.

| Split | Este modelo | `prematch_g_02500000` oficial |
|---|---|---|
| dev-clean | 3,971 | 3,944 |
| dev-other | 3,624 | 3,569 |
| test-clean | 4,003 | 3,946 |
| test-other | 3,449 | 3,422 |

La fila dev-clean es optimista porque participo en la seleccion de snapshots; el resto de splits no tomo parte en ella.

## Requisitos de hardware

- VRAM estimada para inferencia: el vocoder ocupa unos 349 MB en float32; sumando el encoder WavLM-Large congelado y los buffers de inferencia, el consumo cabe holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: inferencia via `espnet3.publication.InferenceModel` con `trust_user_code=True` (necesario porque el contrato registra un recipe kind de `egs3.TEMPLATE.knnvc.src.contracts`). No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a un vocoder.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `espnet/librispeech_100_knnvc_hifigan` | 87,3 M (solo vocoder) | 16 kHz mono | kNN-VC con WavLM-Large congelado | no disponible | Hugging Face (ESPnet3) |
| kNN-VC oficial (`bshall/knn-vc`, `prematch_g_02500000.pt`) | mismo orden (vocoder HiFi-GAN) | 16 kHz mono | kNN-VC original de los autores | MIT (codigo y metodo) | GitHub release |
| Otros sistemas de conversion de voz en ESPnet (p. ej. recetas VITS o StarGAN-VC) | variable | 16 kHz mono | modelos generativos entrenados por hablante o many-to-many | variable segun receta | repositorio ESPnet |

La comparativa se limita al ecosistema ESPnet y al metodo original porque no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se ha evaluado con UTMOS de resintesis; no hay metricas de calidad de conversion (WER, CER, similitud de hablante) en la informacion disponible.
- El encoder WavLM-Large se descarga desde una release externa de GitHub en el primer uso; sin conexion hay que fijar `wavlm_checkpoint` a una copia local.
- El bundle requiere `trust_user_code=True` porque registra codigo de receta (`egs3.TEMPLATE.knnvc.src.contracts`); conviene auditar ese codigo antes de ejecutarlo en produccion.
- Entrenado solo con LibriSpeech train-clean-100 (ingles, dominio de lectura); el comportamiento en otros idiomas, acentos o audio ruidoso no esta documentado.
- Riesgo de artefactos y perdida de prosodia en locuciones largas o con caracteristicas alejadas del manifold de LibriSpeech.
- La licencia no aparece en la model card; el metodo original es MIT, pero la licencia de estos pesos concretos debe confirmarse antes de uso comercial.
- La seleccion de snapshots incluyo dev-clean, por lo que las cifras de ese split estan sesgadas al alza.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling; no debe plantearse como sustituto de un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espnet/librispeech_100_knnvc_hifigan
- Paper del metodo (Voice Conversion With Just Nearest Neighbors, Interspeech 2023): https://arxiv.org/abs/2305.18975
- Codigo de referencia kNN-VC: https://github.com/bshall/knn-vc
- Checkpoint WavLM-Large usado: https://github.com/bshall/knn-vc/releases/download/v0.1/WavLM-Large.pt
- Repositorio ESPnet: https://github.com/espnet/espnet
- Rama de origen del bundle: https://github.com/Masao-Someki/espnet (rama `pr-6688`)
