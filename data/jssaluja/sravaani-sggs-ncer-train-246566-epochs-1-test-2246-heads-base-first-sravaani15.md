# jssaluja/sravaani-sggs-ncer-train-246566-epochs-1-test-2246-heads-base-first-sravaani15

## Resumen

Este checkpoint es un ajuste fino (fine-tune) de reconocimiento automatico del habla (ASR) sobre el codificador FastConformer de SraVaani-1.5, desarrollado por ARTPARK-IISc y adaptado por el usuario jssaluja. El modelo incorpora una nueva cabeza CTC de 1x1 convolucion y un vocabulario SentencePiece (BPE) de 512 piezas especifico de Gurbani, entrenado sobre habla privada de Gurbani en punyabi (paath y kirtan).

Con 433.524.336 parametros (pesos y buffers), el checkpoint resuelve la transcripcion de recitaciones del Sri Guru Granth Sahib y de canto devocional (kirtan) a partir de audio de 16 kHz en mono. Su relevancia radica en que adapta un modelo base multilingue a un dominio muy especializado con un vocabulario reducido, y anade cabezas auxiliares para letras base y letras iniciales.

Es un entrenamiento de 1 epoca en fase de solo cabeza (codificador congelado) y 0 epocas de ajuste completo, con 246.566 filas de entrenamiento y 2.246 de evaluacion. No es un checkpoint de `transformers` ni un `.nemo` autonomo, por lo que su uso requiere el codigo de inferencia de NeMo y el tokenizador incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (codificador SraVaani-1.5) + cabeza CTC de convolucion 1x1 |
| Parametros totales | 433.524.336 (pesos y buffers) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de hasta 400 s por batch en entrenamiento) |
| Tipos de cuantizacion | no disponible (exportacion a ONNX documentada) |
| Idiomas soportados | pan (punyabi, dominio Gurbani) |
| Licencia | no disponible |
| Formato de pesos | `final/model.pt` (diccionarios de estado de codificador y cabeza CTC); no es un `.nemo` autonomo |
| Vocabulario | 512 piezas SentencePiece (BPE) + blank CTC (id 512) |
| Frecuencia de muestreo | 16 kHz mono |
| Frontend | SraVaani de 128 bins |
| Decodificacion | CTC voraz (greedy) |
| Libreria | nemo (fork de AI4Bharat) |
| Tamano del repositorio | 5,2 GB |

## Arquitectura y entrenamiento

El modelo parte del codificador FastConformer preentrenado de SraVaani-1.5 y lo ajusta de extremo a extremo con una cabeza CTC nueva de convolucion 1x1. La salida consta de 512 piezas mas el token blank CTC (id 512, el ultimo). Se aplica un `train_scope` de `verse_only`, es decir, el entrenamiento se restringe a versos.

El entrenamiento uso 246.566 filas (246.016 clips de habla y 550 clips solo de musica con transcripciones vacias, muestreados al 2,5% de cada epoca). La fase 1 congelo el codificador y entreno solo la cabeza durante 1 epoca con tasa de aprendizaje 0,001; la fase 2 (modelo completo) fue de 0 epocas con tasa 5e-05 para el codificador y 10x para la cabeza. Se empleo AdamW con warmup lineal de 1000 pasos, weight decay 0,01, batches con audio rellenado hasta 400 s por batch y agrupados por duracion, seed 42, autocast bf16 y SpecAugment heredado del modelo base. Los pesos finales son la media de la ultima (unica) epoca. Entorno: PyTorch 2.11.0+cu128 y NeMo (fork de AI4Bharat).

Ademas de la cabeza principal, el checkpoint incluye cabezas auxiliares para letras base y letras iniciales, evaluadas de forma independiente en la model card.

## Capacidades

- Reconocimiento automatico del habla en punyabi centrado en Gurbani (paath y kirtan).
- Transcripcion de recitaciones del Sri Guru Granth Sahib y canto devocional.
- Salida de texto acustico crudo mediante decodificacion CTC voraz.
- Cabezas auxiliares para letras base y letras iniciales, con CER propio.
- Deteccion parcial de clips solo musicales: en la evaluacion, 1 de 92 clips de musica genero texto (1,09%).
- No soporta tool calling ni function calling.
- No incluye modo de razonamiento ni capacidades de vision o audio adicionales.
- No es un checkpoint de `transformers`: `pipeline()` no puede cargarlo.

## Casos de uso

- Transcripcion de paath para archivos devocionales: el modelo convierte grabaciones de recitacion en texto acustico para indexacion y busqueda, con un CER de 0,1904 en el split Paath.
- Subtitulado de kirtan en directo o grabado: genera transcripciones con contexto de audio largo (batches de hasta 400 s en entrenamiento), aunque con mayor tasa de error (CER 0,3584 en Kirtan).
- Investigacion linguistica sobre Gurbani: permite alinear audio y texto para estudios de pronunciacion y variantes de recitacion, usando las cabezas auxiliares de letras base e iniciales.
- Filtrado de contenido musical en pipelines de ASR: el modelo casi no produce texto sobre musica (1/92 clips), lo que ayuda a descartar segmentos instrumentales.
- Prototipado de asistentes de lectura devocional: como etapa de transcripcion previa a un emparejamiento con el texto canonico del Gurbani antes de mostrarlo al usuario.
- Evaluacion comparativa de modelos ASR especializados: sirve como referencia para medir WER/CER en dominios de bajo recurso con vocabulario reducido de 512 piezas.
- Exportacion a ONNX para despliegue en entornos con NeMo limitado, siguiendo el script `export_sravaani_onnx.py`.

## Benchmarks y rendimiento

Resultados declarados por el autor (tasas de error como fracciones; menor es mejor):

| Split | Clips | WER | CER | NCER | CCER | Clips de musica con texto |
|:--|--:|--:|--:|--:|--:|--:|
| Overall | 2246 | 0,5824 | 0,2144 | 0,1750 | 0,2429 | - |
| Paath | 1569 | 0,5600 | 0,1904 | 0,1466 | 0,2191 | - |
| Kirtan | 677 | 0,7164 | 0,3584 | 0,3415 | 0,3820 | - |
| Music | 92 | - | - | - | - | 1 (1,09%) |

Cabezas auxiliares de letras (CER de cada cabeza frente a las mismas letras tomadas de la salida principal):

| Split | CER letras base | Mismas, salida principal | CER primeras letras | Mismas, salida principal |
|:--|--:|--:|--:|--:|
| Overall | 0,1098 | 0,1750 | 0,1513 | 0,1387 |
| Paath | 0,0805 | 0,1466 | 0,1135 | 0,1069 |
| Kirtan | 0,2820 | 0,3415 | 0,3771 | 0,3284 |

Resultados por epoca: identicos a los anteriores, al tratarse de la epoca 1 unica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 433,5 M de parametros en bf16 el peso ronda 0,87 GB, mas el estado de la cabeza y buffers. Se recomienda al menos 2-4 GB de VRAM para audio corto y margen adicional para audio largo.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM, aunque no hay cifras oficiales.
- Opciones de despliegue: NeMo (fork de AI4Bharat) con `final/model.pt`, tokenizador `final/gurbani_512.model` y frontend de 128 bins de SraVaani; exportacion a ONNX documentada en `export_sravaani_onnx.py`. No es compatible con `pipeline()` de `transformers`. No se confirma soporte directo en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|:--|:--|:--|:--|:--|:--|
| jssaluja/sravaani-sggs-ncer-train-246566-epochs-1-test-2246-heads-base-first-sravaani15 | 433.524.336 | no disponible | WER 0,5824 / CER 0,2144 (overall) | no disponible | Hugging Face, 0 descargas |
| ARTPARK-IISc/SraVaani-1.5 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos ASR punyabi | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El WER global es alto (0,5824), especialmente en kirtan (0,7164), por lo que la salida no es fiable sin postprocesado.
- La salida es texto acustico crudo; segun el autor, debe emparejarse con el Gurbani real antes de mostrarse a usuarios.
- Entrenado con una sola epoca en fase de cabeza y 0 epocas de ajuste completo, lo que puede limitar la calidad frente a un fine-tune completo.
- Los datos de entrenamiento son privados y las colecciones fuente no estan publicadas, lo que impide auditar sesgos y cobertura.
- Idioma limitado a punyabi en dominio Gurbani; no se garantiza su comportamiento en punyabi general u otros idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- No es un checkpoint de `transformers` ni un `.nemo` autonomo; requiere NeMo y el tokenizador especifico.
- Los archivos ONNX de otras releases no son pesos validos para este checkpoint.
- Riesgo de alucinacion: aunque solo 1 de 92 clips musicales produjo texto, puede generar transcripciones espurias en audio no previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-246566-epochs-1-test-2246-heads-base-first-sravaani15
- Modelo base SraVaani-1.5: https://huggingface.co/ARTPARK-IISc/SraVaani-1.5
- Historial de entrenamiento (TensorBoard): https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-246566-epochs-1-test-2246-heads-base-first-sravaani15/tensorboard
- Script de exportacion a ONNX: https://github.com/jsaluja/gurbani-asr-tools/blob/main/export_sravaani_onnx.py
