# kimjh123/kriolvox-lid-cr-ko

## Resumen

KriolVox LID es un clasificador binario de identificacion de idioma hablado (spoken language identification, LID) que distingue entre criollo de Guinea-Bisau (clase `0`) y coreano (clase `1`). Lo desarrolla el usuario kimjh123 y se publica bajo licencia Apache 2.0. El modelo resuelve un problema muy concreto de enrutamiento previo al reconocimiento automatico del habla (ASR): dado un fragmento de audio, decidir en menos de 0,2 ms en CPU que reconocedor debe invocarse, evitando cargar o ejecutar el modelo de ASR equivocado.

La arquitectura, denominada TinyLIDNet, combina una CNN 2D con convoluciones separables en profundidad y un pooling estadistico atencional (attentive statistics pooling), con solo 87.746 parametros. El artefacto principal pesa 0,36 MB en FP32 y 0,12 MB en INT8, lo que lo hace apto para despliegues en dispositivos de borde, entornos embebidos o pipelines de audio de muy baja latencia.

Es relevante por su relacion rendimiento/tamano: alcanza un 98,63 % de accuracy en test y un 99,9 % de recall en criollo de Guinea-Bisau, con una latencia declarada de 0,15 ms por clip de 2 segundos en CPU. Su alcance es deliberadamente estrecho: solo cubre dos idiomas y no sustituye a un LID generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyLIDNet: CNN 2D con convoluciones separables en profundidad + attentive statistics pooling |
| Parametros totales | 87.746 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de audio; clips de entrenamiento de 1-3 s) |
| Tipos de cuantizacion | FP32 (ONNX y PyTorch) e INT8 dinamica (ONNX) |
| Idiomas soportados | coreano (`ko`) y criollo de Guinea-Bisau (`pov`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`lid_cr_ko.onnx`, `lid_cr_ko.int8.onnx`) y PyTorch (`best_lid.pt`) |

## Arquitectura y entrenamiento

TinyLIDNet es una red convolucional 2D que opera sobre espectrogramas mel logaritmicos. Usa convoluciones separables en profundidad para reducir el coste computacional y agrega la informacion temporal mediante attentive statistics pooling, que pondera los frames mas informativos antes de la capa de clasificacion. La entrada es un tensor `mel` de forma `[batch, 1, 80, time_frames]` en float32, con el eje temporal rellenado a multiplos de 8, y la salida son dos logits (`0`: criollo, `1`: coreano).

El entrenamiento empleo 12.000 clips de criollo de Guinea-Bisau procedentes del corpus KriolVox (divididos por frases) y 12.000 clips de coreano del dataset `kresnik/zeroth_korean`. Se entrenaron 10 epocas con SpecAugment, recorte aleatorio variable de 1 a 3 segundos, ganancia y ruido aleatorios, y normalizacion CMVN por enunciado. El preprocesado fijo es: `n_fft=400`, `hop_length=160`, `n_mels=80`, `f_min=20.0`, `f_max=7600.0`, `log(clamp(mel, 1e-6))` y normalizacion media/desviacion por enunciado.

## Capacidades

- Clasificacion binaria de idioma hablado a partir de audio a 16 kHz mono.
- Distincion especifica entre criollo de Guinea-Bisau y coreano.
- Inferencia en CPU con latencia declarada de 0,15 ms por clip de 2 segundos (FP32) y menos de 0,2 ms en INT8.
- Ejecucion via ONNX Runtime con `CPUExecutionProvider`, sin necesidad de GPU.
- Modelo extremadamente ligero (0,12-0,36 MB), apto para entornos con memoria muy limitada.
- No soporta tool calling, generacion de texto, vision, audio a texto ni razonamiento multi-paso; es exclusivamente un clasificador.
- No es un modelo multilingue general: su espacio de etiquetas se limita a los dos idiomas indicados.

## Casos de uso

- Enrutamiento previo a ASR: colocar el clasificador delante de dos reconocedores (uno de coreano y otro de criollo) para invocar solo el adecuado y ahorrar memoria y computo en servidores con multiples modelos cargados.
- Despliegue en dispositivos de borde: con 0,12 MB en INT8 y latencia inferior a 0,2 ms en CPU, cabe en telefonos, Raspberry Pi o microcontroladores con runtime ONNX y decide el idioma localmente sin conexion.
- Filtrado de audio en pipelines de recogida de datos: descartar automaticamente grabaciones que no corresponden al idioma objetivo antes de enviarlas a un pipeline de transcripcion o anotacion, reduciendo costes de almacenamiento y proceso.
- Telefonia y atencion al cliente: detectar en la primera frase si el usuario habla coreano o criollo de Guinea-Bisau para enrutar la llamada al agente o al modelo de ASR correcto.
- Investigacion linguistica y preservacion del criollo: separar de forma automatica corpus mezclados de audio para construir datasets especificos del criollo de Guinea-Bisau con bajo coste computacional.
- Preprocesado en sistemas de subtitulado en tiempo real: clasificar cada segmento de audio antes de la transcripcion para mantener la coherencia de idioma en emisiones bilingues.
- Control de calidad en pipelines de ASR: marcar segmentos donde el clasificador y el reconocedor discrepan de idioma para revision manual.

## Benchmarks y rendimiento

Datos publicados en la model card:

| Artefacto | Precision | Tamano | Latencia CPU (clip 2 s) | Accuracy dev | Accuracy test |
|---|---|---:|---:|---:|---:|
| `lid_cr_ko.onnx` | FP32 | 0,36 MB | 0,15 ms | 100,00 % | 98,63 % |
| `lid_cr_ko.int8.onnx` | INT8 dinamica | 0,12 MB | < 0,2 ms | 100,00 % | ~98,6 % |
| `best_lid.pt` | FP32 PyTorch | 0,37 MB | no disponible | 100,00 % | 98,63 % |

Recall por clase en test: criollo de Guinea-Bisau 99,9 %, coreano 95,8 %. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un clasificador de audio.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para CPU.
- Memoria RAM estimada: inferior a 50 MB incluyendo runtime ONNX y buffers de audio.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En GPU solo tendria sentido dentro de un pipeline mayor.
- Cabe en cualquier GPU de consumo, pero no la necesita; tambien cabe en dispositivos embebidos y de borde.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`), integracion en Python con `onnxruntime`, `soundfile` y `torchaudio` para el preprocesado mel. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 0,15 ms por clip de 2 s en FP32 y menos de 0,2 ms en INT8 segun el autor. Throughput no disponible.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros clasificadores LID en la informacion proporcionada. Como referencia cualitativa, los LID generalistas (por ejemplo, los basados en ECAPA-TDNN o en modelos tipo Whisper para deteccion de idioma) cubren decenas de idiomas pero pesan ordenes de magnitud mas y requieren GPU o CPU con mayor coste. Este modelo es especifico de dos idiomas y esta optimizado para latencia y tamano minimos.

| Modelo | Parametros | Idiomas | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KriolVox LID (este modelo) | 87.746 | 2 (ko, pov) | 0,12-0,37 MB | Apache 2.0 | Hugging Face |
| LID generalista tipo ECAPA-TDNN | no disponible | decenas | no disponible | variable | variable |
| Deteccion de idioma via Whisper | no disponible | ~99 | cientos de MB | MIT/variable | Hugging Face |

Los datos de las filas comparativas no proceden de la model card y se indican solo como contexto de categoria; no se han verificado en esta ficha.

## Limitaciones y advertencias

- Alcance muy restringido: solo distingue criollo de Guinea-Bisau y coreano; cualquier otro idioma se forzara a una de las dos clases.
- El recall en coreano (95,8 %) es inferior al del criollo (99,9 %), por lo que los falsos negativos de coreano son mas probables.
- El entrenamiento uso 12.000 clips por idioma durante solo 10 epocas; puede degradarse con dominios acusticos distintos (ruido de fondo intenso, telefonia de baja calidad, acentos regionales).
- Riesgo de sobreajuste al corpus: el criollo proviene de KriolVox y el coreano de `kresnik/zeroth_korean`, con posibles sesgos de grabacion, hablantes y condiciones.
- No es un modelo generativo: no alucina texto, pero puede asignar con alta confianza una clase incorrecta en audios ambiguos o muy cortos.
- Requiere replicar exactamente el preprocesado mel (parametros y CMVN) para obtener los resultados declarados; desviaciones degradan la precision.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento originales (KriolVox y Zeroth Korean) si se redistribuye el modelo.
- No se documentan evaluaciones con audio multilingue, cambios de idioma dentro del clip ni segmentos inferiores a 1 segundo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kimjh123/kriolvox-lid-cr-ko
- Dataset coreano de referencia: https://huggingface.co/datasets/kresnik/zeroth_korean
- ONNX Runtime: https://onnxruntime.ai/
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales asociados al modelo.
