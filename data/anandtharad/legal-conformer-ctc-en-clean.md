# AnandTharad/legal-conformer-ctc-en-clean

## Resumen

legal-conformer-ctc-en-clean es un modelo de reconocimiento automatico del habla (ASR) desarrollado por AnandTharad, un investigador individual, que adapta el modelo base `nvidia/stt_en_conformer_ctc_large` al dominio del ingles indio juridico, concretamente a audiencias judiciales. El modelo parte de una arquitectura Conformer con cabecera CTC y se ha afinado sobre 11 598 segmentos (12,17 horas) de audio de sala de vistas, seleccionando unicamente los tramos cuyo texto de entrenamiento coincide casi exactamente con la transcripcion oficial del tribunal.

La contribucion principal del repositorio no es un unico modelo, sino una comparacion controlada entre dos estrategias de ajuste sobre datos identicos: un adaptador NeMo `LinearAdapter` (dim 64, insertado en las 18 capas del encoder, que entrena solo el 0,98 % de los pesos con el modelo base congelado) y un ajuste fino completo de los 122,7 M de parametros. El adaptador obtiene mejor WER en habla judicial (9,91 % frente a 10,73 %) y degrada mucho menos el ingles general, por lo que el autor lo senala como la base de su version vigente.

Se trata de una version temprana conservada por motivos de comparacion: el propio autor recomienda usar la version posterior `legal-conformer-ctc-en-wide`, entrenada con SpecAugment y con mejor comportamiento en habla de tribunal. El modelo es relevante como caso practico de adaptacion de bajo coste (menos del 1 % de los pesos) de un ASR generalista a un dominio especializado con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) con cabecera CTC; adaptador NeMo LinearAdapter (dim 64) en las 18 capas del encoder |
| Parametros totales | 122,7 M (modelo completo); adaptador: 1,2 M (0,98 % de los pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; entrenado con clips de 1 a 20 s |
| Tipos de cuantizacion | no disponible (pesos en formato `.nemo`, sin versiones GGUF ni ONNX publicadas) |
| Idiomas soportados | en (ingles, con foco en ingles indio de sala de vistas) |
| Licencia | cc-by-4.0 |
| Formato de pesos | `.nemo` (NeMo); dos ficheros: `adapter/legal_conformer_ctc_en_clean_adapter.nemo` y `full_finetune/legal_conformer_ctc_en_clean_full.nemo` |

## Arquitectura y entrenamiento

El modelo base es `nvidia/stt_en_conformer_ctc_large`, un Conformer CTC de NVIDIA con 122,7 M de parametros. Sobre el se aplican dos estrategias de ajuste con hiperparametros documentados: AdamW con weight decay 1e-3 y decaimiento coseno, batch size 2 y 4 epocas. El adaptador usa `LinearAdapter` de NeMo con dimension 64 en las 18 capas del encoder, learning rate 1e-3 y 40 pasos de warm-up, sin SpecAugment. El ajuste fino completo entrena todos los pesos con learning rate 3e-4, 1000 pasos de warm-up y SpecAugment con 2 mascaras de frecuencia (anchura 27) y 10 mascaras de tiempo (anchura 5 %).

Los datos de entrenamiento son 11 598 segmentos (12,17 h) de habla de sala de vistas en ingles indio, mas 525 segmentos de desarrollo. El subconjunto "clean" se define por la coincidencia casi exacta entre el texto de entrenamiento y la transcripcion oficial del tribunal. El texto de referencia es generado por maquina y corregido hacia la transcripcion del tribunal, no es transcripcion humana. El autor documenta que el adaptador fue mejor tras una sola epoca y que el ajuste completo olvido ingles general de forma amplia (344 de 1000 enunciados de LibriSpeech empeoraron, frente a 121 del adaptador); una variante PEFT LoRA de rango 32 (7,03 % de los pesos) se descarto por degradacion severa, con 24 enunciados vacios.

## Capacidades

- Transcripcion de voz a texto en ingles, con especializacion en vocabulario y estilo de sala de vistas (terminologia juridica, formulas procesales, turnos de palabra).
- Salida en minusculas, sin puntuacion y con numeros escritos como palabras.
- Procesamiento por lotes de varios clips (`batch_size` configurable en `model.transcribe`).
- Ejecucion en CPU o GPU con NeMo 3.0.0 (`pip install "nemo_toolkit[asr]"`).
- No soporta tool calling, function calling, razonamiento multi-paso, vision ni audio multimodal: es un modelo puramente ASR.
- Capacidad multilingue limitada al ingles; el dominio especifico es el ingles indio juridico.

## Casos de uso

- Transcripcion de audiencias judiciales: segmentando previamente la grabacion con un detector de actividad de voz (el `segment.py` del pipeline del autor), el modelo transcribe clips de 1 a 20 s con un WER del 9,91 % en el conjunto de test, adecuado para generar borradores de actas que un humano revisa.
- Indexacion y busqueda de archivos judiciales: al convertir horas de audio en texto, permite busqueda por palabras clave sobre el contenido de las vistas, algo inviable manualmente a escala.
- Investigacion en ASR de dominio: sirve como referencia reproducible para comparar adaptadores frente a ajuste completo con un presupuesto de GPU limitado (sesiones gratuitas de 12 horas).
- Prototipado de asistentes para profesionales juridicos: transcripcion de notas de voz o comparecencias para resumen posterior con un LLM.
- Evaluacion de estrategias de adaptacion eficiente: el par adaptador/ajuste completo permite medir olvido catastrofico en un dominio concreto con datos y scripts publicos.
- Generacion de subtitulos para formacion interna de despachos y escuelas judiciales, donde el vocabulario tecnico penaliza a los ASR generalistas.
- No es adecuado para dictado juridico en tiempo real ni para audio fuera de dominio sin evaluacion previa, dado el olvido de ingles general medido.

## Benchmarks y rendimiento

WER sobre el conjunto de test (2176 segmentos de 3 casos no vistos en entrenamiento) y sobre los segmentos "clean" (1209). La columna LibriSpeech expresa el WER como multiplo del WER del modelo base (test-clean, 1000 de 2620 enunciados). Cada modelo es el checkpoint con menor WER de desarrollo.

| Modelo | Test, todos | Test, clean | LibriSpeech vs base |
|---|---|---|---|
| Base (`nvidia/stt_en_conformer_ctc_large`) | 14,17 % | 9,57 % | 1,00x |
| Adaptador (epoca 1) | 9,91 % | 4,93 % | 1,36x |
| Ajuste fino completo (epoca 4) | 10,73 % | 5,62 % | 2,48x |
| PEFT LoRA, rango 32 (no publicado) | 11,58 % | 5,84 % | 6,60x |

La normalizacion del texto es identica en referencia e hipotesis: minusculas, sin puntuacion, numeros convertidos a digitos y contracciones expandidas.

## Requisitos de hardware

- VRAM estimada: inferior a 2 GB en fp32 para el modelo completo (122,7 M de parametros); el adaptador anade 1,2 M de pesos. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); tambien funciona en CPU, aunque con mayor latencia.
- Cabe en GPU consumer: si, sin restricciones practicas.
- Opciones de despliegue: NeMo (`nemo_toolkit[asr]` 3.0.0) con `ASRModel.restore_from`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo procesa clips de 1 a 20 s; una audiencia completa en una sola llamada agota la memoria, por lo que es obligatorio segmentar antes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| legal-conformer-ctc-en-clean (adaptador) | 122,7 M (1,2 M entrenados) | clips de 1-20 s, 16 kHz mono | 9,91 % (test judicial) | cc-by-4.0 | Hugging Face |
| legal-conformer-ctc-en-wide (version vigente del mismo autor) | no disponible | no disponible | mejor que esta version segun el autor; cifras no disponibles | cc-by-4.0 (presumible, no confirmado) | Hugging Face |
| `nvidia/stt_en_conformer_ctc_large` (base) | 122,7 M | clips cortos, 16 kHz mono | 14,17 % (test judicial) | no disponible en la informacion | NGC / Hugging Face |

No se dispone de datos de otros ASR comparables (Whisper, wav2vec 2.0) en la informacion proporcionada.

## Limitaciones y advertencias

- El texto de referencia es generado por maquina y corregido hacia la transcripcion del tribunal, no es transcripcion humana; el WER mide concordancia con esos objetivos, no calidad absoluta frente a oro humano.
- Los datos provienen de un unico tribunal: la sala y los abogados senior se repiten entre audiencias; el split de test reserva casos, no todos los hablantes, por lo que el rendimiento en otros tribunales puede ser inferior.
- Entrenado en sesiones gratuitas de GPU de 12 horas: las comparaciones no se ejecutaron con ajustes identicos (el adaptador de esta version no uso SpecAugment, el ajuste completo si) y cada metodo se ejecuto una sola vez.
- Olvido de ingles general: el adaptador multiplica por 1,36 el WER del base en LibriSpeech; el ajuste completo, por 2,48. No es un ASR de proposito general.
- Version obsoleta: el autor recomienda usar `legal-conformer-ctc-en-wide` para produccion.
- Entrada limitada a 16 kHz mono; requiere segmentacion previa con VAD para grabaciones largas.
- Salida sin puntuacion ni mayusculas y con numeros como palabras, lo que exige postprocesado para actas legibles.
- Licencia cc-by-4.0: permite uso comercial con atribucion; conviene verificar las condiciones del modelo base NVIDIA subyacente.
- Riesgo de alucinacion en ASR: el modelo puede producir palabras plausibles en audio ruidoso o con acentos no vistos; se recomienda revision humana en contextos juridicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnandTharad/legal-conformer-ctc-en-clean
- Version vigente: https://huggingface.co/AnandTharad/legal-conformer-ctc-en-wide
- Modelo base: https://huggingface.co/nvidia/stt_en_conformer_ctc_large
- Dataset: https://huggingface.co/datasets/AnandTharad/Legal-ASR
- Codigo: https://github.com/anandtharad/Legal-ASR
- Informe completo: https://app.notion.com/p/42bc30ca419281f39d30dd9897e0d613
