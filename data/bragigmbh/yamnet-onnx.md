# bragigmbh/yamnet-onnx

## Resumen

YAMNet es un clasificador de eventos sonoros desarrollado originalmente por Google dentro del proyecto AudioSet. Este repositorio concreto, publicado por Bragi GmbH, no contiene un modelo nuevo sino una conversion de formato: el checkpoint oficial `yamnet.h5` reexportado a ONNX con el front end de preprocesado (STFT y banco de filtros log-mel) integrado dentro del grafo. El resultado es un artefacto que acepta directamente forma de onda de audio cruda, sin necesidad de calcular espectrogramas fuera del modelo.

La arquitectura subyacente es MobileNetV1 aplicada sobre parches log-mel, con una cabeza de clasificacion de 521 clases sigmoideas siguiendo la ontologia de AudioSet. El modelo es deliberadamente pequeno (unos 16 MB en el fichero ONNX) y esta pensado para inferencia ligera en CPU o dispositivos con recursos limitados, no para competicion en benchmarks de precision.

Su relevancia practica es la portabilidad: al eliminar la dependencia de TensorFlow y del pipeline de preprocesado externo, se puede desplegar en runtimes ONNX (onnxruntime, etc.) en cualquier plataforma, con paridad numerica verificada frente a la version de referencia de TF Hub (diferencia maxima de 6.0e-6 en las puntuaciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV1 sobre parches log-mel (YAMNet), front end STFT + log-mel integrado en el grafo |
| Parametros totales | no disponible (pesos sin cambios respecto al checkpoint original de YAMNet) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 15600 muestras mono a 16 kHz (0,975 s por ventana) |
| Tipos de cuantizacion | no disponible (el artefacto publicado esta en float32) |
| Idiomas soportados | no aplica (clasificacion de audio, no texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17); fichero `yamnet_wave15600.onnx` de 16 061 896 bytes |

Otros datos tecnicos: entrada `waveform` de forma `[15600]`, float32, muestras en [-1, 1]; salida `scores` de forma `[1, 521]`, float32, puntuaciones sigmoideas por clase en el orden de la ontologia AudioSet. Se incluye `yamnet_class_map.csv` (14 096 bytes) con el mapeo indice de clase a id de AudioSet y nombre de visualizacion. Fichero `SHA256SUMS` para verificacion de integridad.

## Arquitectura y entrenamiento

El modelo es una CNN MobileNetV1 que opera sobre parches de espectrograma log-mel. En esta exportacion, la cadena de preprocesado (ventana STFT compatible con la implementacion `tflite_compatible` y banco de filtros mel) se ha incorporado al grafo ONNX, de modo que el modelo consume directamente audio PCM a 16 kHz. Los pesos son exactamente los del checkpoint oficial de Google (`yamnet.h5`, sha256 `13c3308955bbfaef262f175ac9c40e47b134573a93984f009220dd7cc12a1744`), sin reentrenamiento ni ajuste fino.

La exportacion se realizo con tf2onnx 1.17.0, opset 17, a partir del codigo de `tensorflow/models` en `research/audioset/yamnet` (commit `c14bf9ad`). El autor advierte que reexportar produce un fichero con salidas identicas pero no byte a byte identico, por lo que el sha256 del artefacto publicado es el que fija la reproducibilidad. La fidelidad se valido contra TF Hub `google/yamnet/1` sobre 5 clips y 43 ventanas, con una diferencia absoluta maxima de 6.0e-6. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento original (composicion, numero de ejemplos) mas alla de su asociacion con AudioSet.

## Capacidades

- Clasificacion de eventos sonoros en 521 clases de la ontologia AudioSet (musica, voz, animales, vehiculos, electrodomesticos, sonidos ambientales, etc.).
- Salida multi-etiqueta: 521 puntuaciones sigmoideas independientes, no una unica clase ganadora, lo que permite detectar varios sonidos simultaneos.
- Preprocesado integrado: acepta forma de onda cruda mono a 16 kHz, sin calculo externo de espectrogramas.
- Inferencia ligera: modelo de ~16 MB apto para CPU y entornos embebidos.
- No soporta tool calling, agentes, generacion de texto ni razonamiento multi-paso; es un clasificador puro.
- No dispone de capacidades multilingues ni de vision; su dominio es exclusivamente audio.
- Ventana de analisis fija de 0,975 s por llamada; el analisis de audio largo requiere troceado y agregacion por parte del usuario.

## Casos de uso

- Deteccion de eventos acusticos en tiempo real en dispositivos edge: al aceptar audio crudo y pesar ~16 MB, se puede ejecutar en onnxruntime sobre CPU de un Raspberry Pi o un movil para monitorizar sonidos concretos (cristales rotos, alarmas, ladridos) sin infraestructura cloud.
- Etiquetado y enriquecimiento de archivos de audio: procesar una biblioteca de grabaciones troceandola en ventanas de 0,975 s y agregando las puntuaciones por clase para generar metadatos de contenido sonoro.
- Moderacion de contenido en plataformas de audio: detectar presencia de musica, voz o sonidos potencialmente problematicos en subidas de usuarios como paso previo a revision humana.
- Monitorizacion ambiental y acustica urbana: clasificar sonidos de trafico, obras o naturaleza en sensores desplegados en campo, aprovechando la ligereza del modelo para despliegues de bajo consumo.
- Preprocesado para pipelines de speech: usar las puntuaciones de clases relacionadas con voz y musica para segmentar o filtrar audio antes de pasarlo a un sistema ASR o de diarizacion.
- Prototipado rapido en investigacion: el artefacto ONNX con paridad verificada frente a TF Hub sirve como referencia reproducible para comparar tecnicas de clasificacion de audio sin arrastrar dependencias de TensorFlow.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la fidelidad numerica frente a la referencia: diferencia absoluta maxima de 6.0e-6 en las puntuaciones contra TF Hub `google/yamnet/1`, medida sobre 5 clips y 43 ventanas. No se proporcionan cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM/ memoria: al ser un modelo de ~16 MB en float32, la huella de memoria es minima; cabe holgadamente en cualquier GPU consumer e incluso en memoria de sistemas embebidos.
- GPU recomendadas: no requiere GPU. Cualquier GPU moderna (RTX 4090, A100, H100) lo ejecutaria sobradamente, pero el cuello de botella no sera el computo.
- GPU consumer: cabe en cualquier GPU consumer y en CPU. Es un caso de uso tipico de inferencia en CPU.
- Opciones de despliegue: onnxruntime (recomendado, dado el formato), y en general cualquier runtime compatible con ONNX opset 17. No aplica llama.cpp, Ollama ni vLLM, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Formato |
|---|---|---|---|---|---|
| YAMNet (este artefacto) | no disponible (~16 MB) | waveform 15600 muestras, 16 kHz | 521 (AudioSet) | Apache-2.0 | ONNX opset 17 |
| YAMNet original (Google, TF Hub) | mismos pesos | waveform, pipeline TF | 521 (AudioSet) | Apache-2.0 | TensorFlow / H5 |
| PANNs (CNN14, referencia) | no disponible en esta ficha | log-mel externo | 527 (AudioSet) | no disponible en esta ficha | PyTorch |
| AST (Audio Spectrogram Transformer) | no disponible en esta ficha | espectrograma | 527 (AudioSet) | no disponible en esta ficha | PyTorch |

La comparacion relevante es contra el YAMNet original: misma precision (paridad de 6.0e-6), misma licencia, pero sin dependencia de TensorFlow y con el preprocesado embebido. Frente a alternativas mas pesadas como PANNs o AST, este modelo prioriza ligereza y portabilidad sobre precision absoluta; no se dispone en la informacion proporcionada de cifras comparativas de mAP en AudioSet para cuantificar la diferencia.

## Limitaciones y advertencias

- Ventana de analisis fija de 0,975 s: sonidos mas largos o eventos que cruzan los limites de ventana requieren troceado y agregacion manual, con posible perdida de eventos cortos o solapados.
- Entrada estrictamente mono a 16 kHz en [-1, 1]: audio en otro formato, frecuencia de muestreo o numero de canales debe remuestrearse y convertirse antes de la inferencia.
- Ontologia cerrada de 521 clases: los sonidos fuera de AudioSet no se detectaran correctamente; las puntuaciones sigmoideas pueden ser bajas y poco calibradas para clases poco representadas.
- Riesgo de falsos positivos en clases acusticamente proximas y en entornos con ruido de fondo, dado el tamano reducido de la red.
- Sesgos del dataset AudioSet: la distribucion de clases y la calidad de las anotaciones originales condicionan el comportamiento; clases con pocos ejemplos tienden a un rendimiento inferior.
- Licencia Apache-2.0 permite uso comercial, pero exige mantener la atribucion a Google y a la conversion de Bragi GmbH; el autor indica que los pesos y el codigo son de Google.
- Reproducibilidad: reexportar no genera un fichero byte a byte identico; para produccion conviene fijar el sha256 del artefacto publicado.
- No es un modelo generativo: no produce texto, no razona y no admite instrucciones; cualquier uso conversacional o de agentes esta fuera de su alcance.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bragigmbh/yamnet-onnx
- YAMNet original (tensorflow/models): https://github.com/tensorflow/models/tree/master/research/audioset/yamnet
- Checkpoint oficial: https://storage.googleapis.com/audioset/yamnet.h5
- Modelo de referencia en TF Hub: https://tfhub.dev/google/yamnet/1
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Proyecto AudioSet: https://research.google.com/audioset/
