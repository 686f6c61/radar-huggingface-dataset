# mmalicki/olmicro-275m-kanade-meanflow-pilot-v2

## Resumen

Olmicro 275M Kanade MeanFlow Pilot v2 es un checkpoint de investigacion de 275 millones de parametros desarrollado por el usuario mmalicki, derivado del modelo base Olmicro 275M de Ai2 (Allen Institute for AI). El modelo combina un backbone de lenguaje tipo transformer con una cabeza temporal especializada que genera representaciones de habla discretizadas mediante codigos FSQ (finite scalar quantization), permitiendo generar texto y habla simultaneamente a partir de una entrada de texto en ingles.

La propuesta tecnica principal es evaluar si una cabeza temporal pequena con acceso a la ortografia de las palabras (una ruta de "spelling" que recupera hasta 16 caracteres ASCII a partir de los cinco BPE anteriores) puede mejorar la inteligibilidad del habla generada cuando el backbone de texto solo se ejecuta una vez por token BPE. El modelo incorpora ademas tecnicas de MeanFlow para modelar residuales de los codigos acusticos, junto con una cabeza de duracion que predice entre 0 y 40 frames (hasta 1,6 s por palabra).

Es relevante ahora porque explora la frontera de los modelos de lenguaje pequenos que generan habla directamente desde texto sin un modulo G2P o etiquetas IPA intermedias, y porque combina arquitecturas recientes de generacion de audio (Kanade 25 Hz, MeanFlow, ConvNeXt temporal) en un unico modelo de 275 M de parametros entrenable en una sola RTX 4090. No obstante, se trata de un checkpoint experimental con advertencias explicitas de errores en el habla generada, cero descargas y cero likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Olmicro) con cabeza temporal acustica convolucional (ConvNeXt-style) y cabeza de duracion; MeanFlow para residuales FSQ |
| Parametros totales | 275 M (214.485.653 entrenables segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de BPE; la cabeza usa 5 BPE previos + 1 BPE de contexto derecho) |
| Tipos de cuantizacion | no disponible (BF16/FP32 en entrenamiento; no se documentan GGUF ni 4-bit/8-bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible (derivado de Ai2 Olmicro bajo Apache 2.0; datos con CC BY 4.0 y CC BY-SA 4.0) |
| Formato de pesos | PyTorch (repo de 2,3 GB; modulo PyTorch personalizado, requiere codigo remoto) |

## Arquitectura y entrenamiento

El backbone es Olmicro 275M de Ai2, un transformer de lenguaje. Sobre el se anade una cabeza acustica que combina el estado oculto actual y el previo, dos bloques convolucionales causales estilo ConvNeXt con campo receptivo de nueve posiciones, y una ruta de ortografia que recupera hasta 16 letras ASCII o apostrofos desde los cinco BPE anteriores mediante una tabla de busqueda congelada construida a partir de Olmicro. Las letras se codifican con dos bloques convolucionales cortos y se muestrean segun la posicion relativa en el frame. Cuatro bloques temporales adicionales procesan la palabra actual y la pausa, operando en paralelo dentro de una palabra y con un BPE de contexto derecho. La cabeza no usa G2P ni etiquetas IPA.

El entrenamiento se realizo en una RTX 4090 con PyTorch 2.11, BF16 autocast, pesos FP32, AdamW en 8 bits y clipping de gradiente en 1,0. Todos los bloques del backbone y la cabeza de salida de texto se entrenan; la tabla de embeddings de entrada permanece fija con una actualizacion entrenable de rango 16. Los learning rates alcanzan 5e-6 para el backbone, 3e-6 para la cabeza LM, 1e-4 para la actualizacion de embeddings y 4e-4 para el habla, con 200 pasos de calentamiento y decaimiento coseno hasta el 20 %. La mezcla de datos por ciclo de diez pasos es de 7 lotes de audiolibros, 2 de dialogo y 1 de chat, con 32 ejemplos de habla o 16 de chat por lote. Los conjuntos suman 121.734 elementos de LibriTTS-R, 19.751 turnos de DailyTalk y 6.330 intercambios de SmolTalk. La perdida combina MSE del centro FSQ (x2), CE auxiliar de coordenadas FSQ (x2), perdida MeanFlow (x0,45), CE de duracion (x0,22) y CE de texto, con pesos de 0,15 para LibriTTS-R y 0,45 para DailyTalk. Cada estado predice el siguiente token de texto y el habla de la palabra que termina un token antes; un EOS vacia la ultima palabra y el habla no retroalimenta las predicciones de texto.

## Capacidades

- Generacion de texto en ingles (continuacion de texto de entrada).
- Generacion de habla en ingles de forma conjunta mediante codigos discretizados FSQ (Kanade 25 Hz) a partir de texto, sin G2P ni IPA explicitos.
- Prediccion de duracion de palabra (hasta 40 frames, 1,6 s por palabra).
- Recuperacion de ortografia de palabras (ruta de spelling con hasta 16 caracteres ASCII/apostrofos).
- Modo chat basado solo en CE de texto (entrenamiento con SmolTalk).
- Decodificacion con distintos modos: centro determinista (`--steps 0`), correccion MeanFlow de un paso (`--steps 1 --noise 0`) y argmax por coordenada (`--auxiliary`).
- No se documentan capacidades de vision, audio de entrada, tool calling, function calling ni agentes.

## Casos de uso

- Investigacion sobre generacion conjunta de texto y habla: el modelo permite reproducir experimentos sobre cabezas temporales y MeanFlow en un unico GPU de consumo (RTX 4090) con 275 M de parametros.
- Evaluacion de la ruta de ortografia en sintesis de voz: sirve para estudiar si la recuperacion de letras ASCII mejora la inteligibilidad del habla cuando el backbone procesa una vez por token BPE.
- Generacion de voz para audiolibros experimentales: entrenado parcialmente con LibriTTS-R, puede generar habla de palabras con duraciones de hasta 1,6 s, util como baseline para comparar fidelidad acustica.
- Dialogo hablado conversacional en ingles: la mezcla con DailyTalk (19.751 turnos) permite generar habla de dialogo y estudiar el comportamiento en intercambios conversacionales.
- Continuacion de texto en ingles: el backbone Olmicro puede usarse como modelo de lenguaje de 275 M para tareas de continuacion, con la ventaja de que la CE de texto se reporta en las metricas.
- Prototipado de pipelines de TTS sin G2P: la ausencia de etiquetas IPA permite integrarlo en flujos de generacion de voz con menos modulos intermedios, a costa de la advertencia de errores de habla.
- Investigacion sobre cuantizacion FSQ y MeanFlow: los codigos Kanade 25 Hz discretizados y la perdida MeanFlow son utiles para estudios de modelado residual en audio.

## Benchmarks y rendimiento

El autor publica metricas de evaluacion tras 15.000 actualizaciones adicionales. No se reportan MMLU, HumanEval, GSM8K ni benchmarks estandar; los datos disponibles son CE de texto, F1 de emision y MAE de duracion.

| Pool | Filas | Text CE v1 | Text CE v2 | F1 emision v2 | MAE duracion v2 (ms) |
|---|---:|---:|---:|---:|---:|
| chat | 319 | 1.492 | 1.632 | — | — |
| libri | 1391 | 3.937 | 3.956 | 0.9998 | 62,2 |
| daily | 884 | 2.384 | 2.566 | 0.9988 | 79,6 |

La model card menciona ademas una seccion de "Word error rates" sobre 48 ejemplos, pero los valores no estan disponibles en la informacion proporcionada. El autor indica que v2 empeora ligeramente la CE de texto respecto a v1 en los tres pools, y que los cambios de arquitectura y de tiempo de entrenamiento no permiten atribuir las diferencias a una sola modificacion.

## Requisitos de hardware

- Entrenamiento realizado en una RTX 4090 (24 GB de VRAM) con BF16 autocast y optimizador AdamW en 8 bits, lo que indica que el modelo es apto para GPU de consumo.
- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 2,3 GB, lo que sugiere que la inferencia en BF16/FP32 cabe con holgura en GPUs de 24 GB.
- GPU recomendadas: RTX 4090 (la usada por el autor); no se documentan A100, H100 ni otras.
- Opciones de despliegue: solo se documenta inferencia via script PyTorch (`infer.py`) con modulo personalizado y codigo remoto; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Dependencias: entorno CUDA con Python 3.12, `requirements.txt`, descarga del modelo base mediante `fetch.py`, y revision del codigo Ai2 antes de habilitar `trust_remote_code`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmicro 275M Kanade MeanFlow Pilot v2 (este) | 275 M (214,5 M entrenables) | no disponible | CE texto 1,63/3,96/2,57; F1 emision ~0,999 | no disponible (base Apache 2.0) | Hugging Face, 0 descargas |
| Ai2 Olmicro 275M Base | 275 M | no disponible | no disponible en esta informacion | Apache 2.0 | Hugging Face (allenai/olmicro-275m-base) |
| Kanade Tiny 25 Hz | no disponible | no disponible | no disponible (solo usado para evaluacion y render) | no disponible en esta informacion | Hugging Face (mmalicki/kanade-tiny-25hz) |
| Olmicro 275M Kanade MeanFlow Pilot v1 | 275 M | no disponible | CE texto 1,492/3,937/2,384 | no disponible | Hugging Face (mmalicki/olmicro-275m-kanade-meanflow-pilot) |

## Limitaciones y advertencias

- Checkpoint experimental: el propio autor advierte "Expect speech errors" (esperese errores en el habla generada) y lo etiqueta como investigacion, no para produccion.
- Sin datos de sesgos conocidos; al estar entrenado con LibriTTS-R, DailyTalk y SmolTalk en ingles, hereda las limitaciones de dominio y estilo de esas fuentes.
- Solo ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion en las continuaciones de texto no evaluado empiricamente.
- Licencia del modelo no especificada en la model card; el modelo base es Apache 2.0, pero los datos derivados tienen CC BY 4.0 (LibriTTS-R) y CC BY-SA 4.0 (DailyTalk), cuyas condiciones de atribucion y comparticion deben revisarse antes de uso comercial.
- Requiere codigo remoto y modulo PyTorch personalizado; la model card pide revisar el codigo fijado de Ai2 antes de habilitarlo.
- Los caches pickle solo deben cargarse si son locales y de confianza.
- El CLI recalcula prefijos por simplicidad; no se documenta optimizacion de inferencia ni servidor de produccion.
- El habla no retroalimenta las predicciones de texto, lo que puede limitar la coherencia en generaciones largas.
- Las metricas publicadas son de validacion interna del autor y no de benchmarks externos estandar.
- Cero descargas y cero likes en Hugging Face: no hay evidencia comunitaria de uso ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmalicki/olmicro-275m-kanade-meanflow-pilot-v2
- Modelo base (v1): https://huggingface.co/mmalicki/olmicro-275m-kanade-meanflow-pilot/tree/45adb9a828c4cce8ed3424e0ff1946e28dd1291f
- Olmicro base de Ai2: https://huggingface.co/allenai/olmicro-275m-base
- Dataset LibriTTS-R derivado: https://huggingface.co/datasets/mmalicki/libritts-r-kanade-25hz-clean-200h
- Dataset DailyTalk derivado: https://huggingface.co/datasets/mmalicki/dailytalk-kanade-25hz-clean
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Kanade Clean: https://huggingface.co/frothywater/kanade-25hz-clean
- Kanade Tiny (evaluacion y render): https://huggingface.co/mmalicki/kanade-tiny-25hz
- Paper MeanFlow: https://arxiv.org/abs/2505.13447
- LibriTTS-R original (Koizumi et al.): https://www.openslr.org/141/
