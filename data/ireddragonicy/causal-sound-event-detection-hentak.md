# IRedDragonICY/causal-sound-event-detection-hentak

## Resumen

El modelo `causal-sound-event-detection-hentak`, publicado por IRedDragonICY, es un detector de eventos sonoros (sound event detection, SED) a nivel de trama con arquitectura causal, distribuido en formato ONNX. Resuelve el problema de etiquetar audio en tiempo casi real: recibe una ventana de 1,92 s y devuelve las dos tramas de 40 ms situadas en el borde derecho de esa ventana, de modo que cada predicción solo depende de audio pasado y nunca de audio futuro. Esto lo hace apto para despliegue en streaming y en dispositivos con recursos limitados.

La red es pequena: 3.793.080 parametros en total, con un backbone MobileNetV3 de ancho 1.0 (`frame_mn10` de PretrainedSED, inicializado desde ese checkpoint) y dos cabezas, una de etiquetas multiclase independientes (sigmoide por clase) y otra de nivel relativo en decibelios. Trabaja sobre 12 clases de eventos (gun, explosion, impact, swing, skill, fire, footstep, engine, ui, voice, music, ambience) y se distribuye con licencia MIT, lo que permite uso comercial sin restricciones adicionales.

Su relevancia practica esta en el binomio latencia/eficiencia: segun las mediciones del autor, una llamada sobre la ventana de 1,92 s tarda 1,1 ms de mediana y 4,4 ms en el percentil 99 en el Hexagon HTP de un telefono, con una variante cuantizada (`model_qdq.onnx`) que practicamente replica las salidas del grafo float32. Es, por tanto, un modelo pensado para inferencia en el borde y no para servidores de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN causal: MobileNetV3 (ancho 1.0, configuracion `frame_mn10` de PretrainedSED) como backbone, rama de banda alta y readout convolucional con padding izquierdo |
| Parametros totales | 3.793.080 (2.996.064 backbone, 786.688 convolucion de mezcla, 4.160 banda alta, 3.084 por cabeza) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de entrada de 1,92 s (192 tramas de 10 ms); salida de 2 tramas de 40 ms por llamada |
| Tipos de cuantizacion | float32 (`model.onnx`) y QDQ para Hexagon NPU: activaciones de 16 bits, pesos de 16 bits en convoluciones 2D y de 8 bits en el resto de convoluciones y GEMMs (`model_qdq.onnx`) |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX, opset 17 |

## Arquitectura y entrenamiento

El grafo publicado consta de tres partes. El backbone es una MobileNetV3 de ancho 1.0 con la configuracion `frame_mn10` de PretrainedSED (Florian Schmid, MIT), inicializada desde ese checkpoint. Recibe un canal con 128 bins mel y 192 tramas; un stem con stride 2 y un bloque posterior con stride 2 en tiempo reducen la secuencia por 4 (de 10 ms a 40 ms, de 192 a 48 tramas) y la frecuencia se reduce a un unico bin. Una convolucion 1x1 final produce 960 canales, dejando una salida de `1 x 48 x 960`. Las convoluciones usan el padding centrado propio de MobileNetV3 y las squeeze-and-excitation operan sobre canales con reduccion por maximo. La rama de banda alta aplica una convolucion de 16 bandas a 64 canales (kernel 4, stride 4) seguida de GELU, agrupando las cuatro tramas de 10 ms de cada paso de 40 ms sin solapamiento ni padding. El readout concatena las secuencias de 960 y 64 canales y aplica dos tramas de padding izquierdo y una convolucion de kernel 3 (1024 a 256, luego GELU), de modo que cada paso de 40 ms depende de ese paso y de los dos anteriores; dos convoluciones de kernel 1 mapean los 256 canales a 12 logits de etiqueta y 12 valores de nivel. El grafo aplica sigmoide a los logits y conserva los dos ultimos pasos de ambas cabezas. La cabeza lineal de 447 dimensiones de `frame_mn10` no forma parte del grafo.

El entrenamiento minimizo entropia cruzada binaria con logits sobre las 12 etiquetas mas Smooth L1 entre la cabeza de nivel y el objetivo de nivel dividido por 20, aplicado solo donde existe objetivo. Las tramas anteriores a las dos ultimas se ponderan por 0,1 y las dos ultimas por 1. Se ejecutaron 40.000 pasos con batch 64, AdamW, tasa de aprendizaje 2,19e-4 (la mitad para el backbone), weight decay 2,98e-4, schedule one-cycle con 10 % de warmup y clipping de gradiente en 5. Los pesos publicados son la media uniforme de los checkpoints en los pasos 30.000, 35.000 y 40.000, con estadisticas de BatchNorm recalculadas tras el promedio. La definicion de etiqueta positiva exige que una fuente portadora de la clase este a menos de 30 dB de su propio pico y a menos de 18 dB de la mezcla; el nivel objetivo es la potencia sumada de esas fuentes relativa a la mezcla en dB, recortada a [-40, 6], y la cabeza predice ese valor dividido por 20.

## Capacidades

- Deteccion de eventos sonoros a nivel de trama con 12 clases independientes y activacion simultanea (sigmoide por clase).
- Estimacion de nivel relativo en decibelios por clase y trama (salida `level * 20` en dB respecto a la mezcla).
- Inferencia causal estricta: el readout esta left-padded, por lo que puntuar una trama no usa audio posterior al final de la ventana.
- Funcionamiento en streaming con puntuacion cada 40 ms sobre una ventana deslizante de 1,92 s.
- Procesamiento en el borde: grafo ONNX de 3,79 M de parametros con variante QDQ para Hexagon NPU.
- No incluye front end: el calculo de log-mel (16 kHz, 128 bins) y de banda alta (32 kHz, 16 bandas) es externo y debe implementarse por separado segun `config.json`.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades linguisticas o multimodales de vision/audio generativo.

## Casos de uso

- Deteccion de disparos y explosiones en vigilancia acustica urbana: el modelo puntua cada 40 ms y distingue `gun` de `explosion` e `impact`, con nivel relativo en dB que permite filtrar por energia y desplegarse en dispositivos empotrados sin backend.
- Monitorizacion de seguridad en el borde para wearables o telefonos: la inferencia en Hexagon HTP (1,1 ms de mediana por ventana) permite ejecutar el detector de forma continua sin agotar bateria ni enviar audio a la nube.
- Alertas de interfaz y usabilidad en dispositivos: la clase `ui` (beep, click, alert) permite detectar notificaciones y sonidos de sistema en grabaciones de sesiones o en pruebas automatizadas de dispositivos.
- Analisis de contenido audiovisual: etiquetado automatico de pistas de audio en bibliotecas de video para indexacion por presencia de `music`, `voice`, `ambience`, `engine` o `footstep`, con marcas temporales cada 40 ms.
- Deteccion de pasos y motores en robotica o automocion: las clases `footstep` y `engine` con nivel en dB sirven para tareas de percepcion acustica de bajo coste en robots moviles o sistemas de cabina.
- Investigacion en SED causal: al ser un grafo ONNX pequeno con pesos y configuracion publicados, sirve como linea base reproducible para comparar arquitecturas causales frente a no causales en deteccion de eventos sonoros.
- Prototipado rapido en Python: la API de `onnxruntime` con dos tensores de entrada (`mel` y `hi`) permite integrar el detector en pipelines de analisis de audio en pocas lineas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (el autor no reporta MMLU, HumanEval, GSM8K ni metricas SED estandar como PSDS o F1 por clase). Los unicos datos medidos que se aportan son de latencia y de divergencia entre grafos:

| Medicion | Valor |
|---|---|
| Latencia en Hexagon HTP (mediana, por llamada de 1,92 s) | 1,1 ms |
| Latencia en Hexagon HTP (percentil 99) | 4,4 ms |
| Front end en host (misma ventana) | 1,5 ms |
| Diferencia absoluta media `model_qdq.onnx` vs `model.onnx` | 0,002 |
| Diferencia absoluta maxima `model_qdq.onnx` vs `model.onnx` | 0,054 |
| Probabilidad de `gun` en una grabacion (telefono vs host) | 0,54 vs 0,55 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,79 M de parametros en float32 el grafo ocupa del orden de decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no hay recomendaciones del autor; el modelo esta orientado a CPU y NPU. En GPU, cualquier tarjeta con soporte de ONNX Runtime (RTX 4090, A100, H100) ejecutaria la inferencia sin problema, pero no se aportan cifras de throughput en GPU.
- Cabe en GPU consumer: si, por tamano; no se publican mediciones en ese escenario.
- Opciones de despliegue: ONNX Runtime (CPU y proveedores de ejecucion como Hexagon HTP), con `model.onnx` para float32 y `model_qdq.onnx` para cuantizacion QDQ en NPU.
- Latencia y throughput: 1,1 ms de mediana y 4,4 ms en p99 por llamada en Hexagon HTP; el front end anade 1,5 ms en host. No se publica throughput agregado ni latencia en otras plataformas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de deteccion de eventos sonoros ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El front end no forma parte del grafo: hay que implementar el calculo de log-mel (16 kHz, 128 bins, 192 tramas) y de banda alta (32 kHz, 16 bandas) segun `config.json`, lo que introduce riesgo de discrepancias si no se replica exactamente.
- La ventana es fija de 1,92 s y la salida solo cubre las dos ultimas tramas de 40 ms; no es un modelo de audio completo ni de transcripcion.
- Las 12 clases son un conjunto cerrado y especifico; eventos fuera de ese vocabulario no se detectan y pueden confundirse con clases cercanas.
- La definicion de etiqueta positiva depende de umbrales (30 dB respecto al pico de la fuente, 18 dB respecto a la mezcla) que condicionan el comportamiento en mezclas densas.
- El autor no publica analisis de sesgos, tasas de falsos positivos/negativos ni evaluacion en dominios distintos al de entrenamiento; no hay datos de robustez ante ruido, reverberacion o codecs.
- No se especifican los datos de entrenamiento (composicion, numero de horas, fuentes) ni si hubo validacion independiente, lo que limita la evaluacion de generalizacion.
- La licencia MIT permite uso comercial, pero el modelo se apoya en un checkpoint de terceros (`frame_mn10` de PretrainedSED, MIT); conviene verificar la cadena de licencias en produccion.
- La variante QDQ esta optimizada para Hexagon NPU; su uso en otras plataformas no esta documentado y la divergencia medida (maximo 0,054) puede variar segun el hardware.
- El tamano del repositorio figura como 0.0 GB y el modelo tiene 55 descargas y 2 likes, lo que indica una validacion externa muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IRedDragonICY/causal-sound-event-detection-hentak
- Paper del modelo: `paper.pdf` (referenciado en la model card, dentro del repositorio de Hugging Face)
- PretrainedSED (checkpoint `frame_mn10` de Florian Schmid, MIT): no se proporciona URL en la informacion disponible
- Repositorio o demo adicional: no disponible
