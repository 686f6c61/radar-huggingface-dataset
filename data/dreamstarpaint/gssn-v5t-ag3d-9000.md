# DreamStarPaint/GSSN-v5T-AG3D-9000

## Resumen

GSSN-v5T-AG3D-9000 es un modelo experimental de separación de voz y acompañamiento desarrollado por DreamStarPaint (南京绮梦星绘科技有限公司). A diferencia de los separadores convencionales que operan sobre forma de onda o espectrogramas, este modelo trabaja íntegramente en el dominio de coeficientes gaussianos AG3D compact v3 (`c_main`, forma `(B, 2, N_g)`), sin leer audio en bruto ni usar la forma de onda renderizada como objetivo de entrenamiento.

La arquitectura combina cinco ramas de representación (identidad de fuente, timbre y resonancia, comportamiento vocal, estructura temporal y relación de mezcla) con un backbone U-Net 2D ligero de anchura `32,48,64` y un transformador axial con RoPE en el cuello de botella. Con solo 324.423 parámetros entrenables y una ventana de 131.072 gaussianos (aproximadamente 2,97 segundos a 44,1 kHz), el modelo produce una salida estrictamente complementaria (`cv + ci = cm`).

El propio autor advierte de un defecto central: la pista de acompañamiento es relativamente utilizable, pero la pista vocal no está limpia y conserva acompañamiento, música de fondo y componentes instrumentales con timbre o banda frecuencial cercanos a la voz (bajo, erhu suave). Por tanto, es relevante ahora únicamente como candidato para separación de acompañamiento y como línea base experimental de comparación arquitectónica, no como modelo de producción para extracción vocal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GSSN-v5T: cinco ramas de representación en dominio gaussiano AG3D + U-Net 2D ligero + BottleneckRoPEAxialTransformer (atención axial, 2 capas) |
| Parametros totales | 324.423 entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 131.072 gaussianos (aprox. 2,97 s a 44,1 kHz); solapamiento OLA con paso `N_g/2` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible como modelo lingüístico; datos de entrenamiento con canciones en chino e inglés |
| Licencia | MIT (南京绮梦星绘科技有限公司 / DreamStarPaint) |
| Formato de pesos | PyTorch checkpoint (`ckpt_step9000.pt`, 4.272.189 bytes, incluye optimizer/config/val_metrics); entradas y salidas en formato propietario `.ag3d` |

## Arquitectura y entrenamiento

El modelo consume el coeficiente principal gaussiano AG3D compact v3 `c_main` con forma `(B, 2, N_g)` y genera dos salidas complementarias `cv` (voz) y `ci` (acompañamiento) que satisfacen `cv + ci = cm`. Las cinco ramas de representación se expanden linealmente desde el propio dominio de coeficientes gaussianos, sin acceso a audio externo: SI (identidad de fuente, 6 dimensiones), TR (timbre y resonancia, 6), AR (comportamiento vocal/instrumental, 12 dimensiones con 2 capas de atención temporal), TD (estructura temporal, 7 dimensiones con 1 capa de atención temporal) y MI (relación de mezcla, 7 dimensiones). Una compuerta softmax por posición fusiona las cinco evidencias antes del U-Net 2D ligero y del transformador axial con RoPE temporal y atención de contenido frecuencial.

La configuración clave es `arch=gssn5t_v5_rope_tf, n_fft=2048, hop=1024, branch_ch=24, fuse_ch=32, channels=[32,48,64], nhead=4, dropout=0.1, bot_tf_layers=2, bot_tf_ff_mult=2, bot_tf_freq_pool=8, scale_gain=10.0`. El entrenamiento se realizó sobre 500 canciones Muse mixtas chino-inglés (476 pares de entrenamiento y 24 de validación, separados por grupo de canción madre). Las etiquetas de entrenamiento son trayectorias gaussianas AG3D obtenidas tras separar las canciones originales con BS-RoFormer, de modo que el modelo destila pseudoetiquetas en dominio gaussiano puro y su techo de calidad queda limitado por el separador maestro y por el error de codificación AG3D. La pérdida es `v5t_v4_purity_tf_res` con pesos `w_coeff=1.0, w_mag=1.0, w_mask=0.5, w_xtalk=0.8, w_rel=0.4, w_leak_tf=1.0, w_leak_res=0.8, w_leak_res_i=0.25`; no se documenta uso de RLHF ni DPO.

## Capacidades

- Separación voz/acompañamiento en dominio gaussiano AG3D con salida estrictamente complementaria (`cv + ci = cm`).
- Procesamiento por ventanas deslizantes con solapamiento y suma ponderada Hann (OLA), lo que permite aplicar el modelo a pistas más largas que la ventana de 131.072 gaussianos.
- Encoder y renderizador AG3D v3 incluidos para convertir audio WAV/FLAC/MP3 a `.ag3d` y renderizar previsualizaciones WAV de cada pista.
- Inferencia en CPU y GPU mediante scripts Python (`infer_gssn5t.py`), con control de tamaño de lote de ventanas (`--batch-windows`) y selección de dispositivo (`--device`).
- Capacidad de evaluación offline sobre el conjunto de validación mediante `evaluate_gssn5t.py`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo thinking; no es un modelo de lenguaje ni multimodal.

## Casos de uso

- Separación de pistas de acompañamiento para karaoke experimental: el modelo genera `*_instrumental.ag3d` y una previsualización WAV a partir de un MP3 o FLAC codificado previamente; es el único uso recomendado por el autor porque la calidad del acompañamiento es la parte más utilizable del sistema.
- Preprocesado dentro de una cadena de investigación sobre AG3D: usar la pista instrumental como señal de entrada para pipelines que requieran eliminar la voz dominante antes de un análisis tímbrico o de mezcla, asumiendo posibles fugas vocales leves.
- Comparación de arquitecturas de separación en dominio gaussiano: servir como línea base ligera (324 mil parámetros) frente a modelos de mayor tamaño y para evaluar el impacto de representaciones AG3D frente a espectrogramas o formas de onda.
- Prototipado de herramientas de edición musical en entornos de baja capacidad: al ejecutarse en CPU y con un checkpoint de 4,27 MB, es viable integrarlo en pruebas locales o contenedores pequeños; por ejemplo, una prueba de concepto de 10 segundos de audio tarda unos 27 segundos en CPU.
- Generación de datasets etiquetados en dominio gaussiano: a partir de mezclas codificadas con AG3D v3, el modelo permite obtener pares voz/acompañamiento para entrenar o evaluar otros sistemas, siempre que se audite manualmente la calidad de la pista vocal.
- Investigación sobre pérdidas de pureza y fuga entre fuentes: las métricas de crosstalk y los scripts `losses_gssn5t.py` y `evaluate_gssn5t.py` permiten reproducir experimentos de fuga espectral/temporal y estudiar cómo varían con la arquitectura y los pesos de pérdida.

## Benchmarks y rendimiento

| Metrica | step 6000 | step 9000 |
|---|---:|---:|
| Validacion principal `over_eq_avg` | +8.478 dB | +10.189 dB |
| SNR de coeficientes (voz) | 6.55 dB | 8.26 dB |
| SNR de coeficientes (acompañamiento) | 14.34 dB | 16.05 dB |
| Crosstalk de coeficientes (voz / acompañamiento) | -16.81 / -21.90 dB | -20.24 / -20.74 dB |
| SNR de forma de onda renderizada (voz / acompañamiento) | 6.911 / 14.474 dB | 8.621 / 16.184 dB |
| SI-SDR de forma de onda renderizada (voz / acompañamiento) | 5.573 / 13.807 dB | 5.588 / 15.544 dB |

Medición de canciones completas con step 9000 (2 canciones): `suno_cn_000059_0` obtiene 13.55 dB en voz y 14.18 dB en acompañamiento, con proporción de proyección residual de 0.0576 y residuo relativo mediano de -29.13 dB en voz; `suno_cn_000060_0` obtiene 11.66 dB en voz y 11.61 dB en acompañamiento, con proyección residual 0.14 y residuo mediano de -25.69 dB. El autor advierte que estos números provienen de conjuntos pseudoetiquetados y ventanas fijas (K=64) y no representan la limpieza percibida de la voz; la evaluación auditiva manual concluye que la voz no está limpia y que el acompañamiento sí es utilizable. No se han publicado comparativas con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 324.423 parámetros entrenables y un checkpoint de 4,27 MB, el requisito de memoria es mínimo y la inferencia es viable incluso en CPU.
- GPU recomendadas: no hay recomendaciones publicadas; por tamaño del modelo cabría en cualquier GPU consumer, incluyendo GTX/RTX de gama media y RTX 4090, pero el autor no aporta datos de rendimiento en GPU.
- Cabe en GPU consumer: sí, por tamaño del modelo; no obstante, el cuello de botella real es el coste del codificador AG3D y del renderizador, no el modelo GSSN-v5T.
- Opciones de despliegue: scripts Python (`infer_gssn5t.py`) con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje. Existe un espacio de demostración en ModelScope Studio con CPU gratuita y concurrencia 1.
- Latencia y throughput estimados: en el ejemplo del README, 10 segundos de audio tardan aproximadamente 27 segundos en separación más codificación en CPU (variable según la máquina); para audio largo se recomienda `--batch-windows 1`. No se aportan cifras de throughput en GPU.
- Dependencias: Python 3.10+, PyTorch, NumPy, SoundFile, SciPy y zstandard.

## Comparativa con modelos similares

| Modelo | Tipo de entrada/salida | Parametros | Ventana o contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| GSSN-v5T-AG3D-9000 | AG3D compact v3 (`c_main`) a AG3D voz/acompañamiento | 324.423 | 131.072 gaussianos (aprox. 2,97 s, OLA con paso N_g/2) | MIT | Hugging Face y ModelScope; demo en ModelScope Studio |
| BS-RoFormer (usado como separador maestro para las etiquetas AG3D) | Audio a pistas separadas | No disponible | No disponible | No disponible | No disponible en esta ficha |
| Separadores convencionales sobre espectrogramas | Audio a forma de onda o espectrograma | No disponible | No disponible | No disponible | No disponible en esta ficha |

No se han publicado comparativas cuantitativas directas contra modelos alternativos en la información disponible; las únicas referencias son las métricas internas de step 6000 frente a step 9000.

## Limitaciones y advertencias

- Defecto central documentado por el autor: la pista vocal no es limpia; conserva acompañamiento, música de fondo y parte de instrumentos con timbre o banda cercanos a la voz (bajo, erhu suave). No es un resultado aislado, sino una limitación que el modelo actual no elimina.
- La pista de acompañamiento también puede mostrar fugas leves de voz y distorsión de fase o transitorios; el autor recomienda escucharla antes de usarla.
- Techo de calidad derivado de la destilación de pseudoetiquetas: las etiquetas provienen de BS-RoFormer aplicado a las 500 canciones Muse originales, de modo que los errores del maestro y de la codificación AG3D v3 se heredan.
- Cobertura reducida: solo 500 canciones mixtas chino-inglés (476 de entrenamiento, 24 de validación, separadas por grupo de canción madre); se espera degradación en estilos poco comunes, mezclas extremas, directos y pistas largas.
- Formato restringido: solo soporta audio 44,1 kHz estéreo codificado como AG3D compact v3; cualquier WAV, FLAC o MP3 debe pasar antes por el codificador, que introduce errores adicionales, y el renderizador de previsualización es solo para escucha, no para producción.
- Los indicadores numéricos de validación se calculan sobre un conjunto pseudoetiquetado con ventana fija y no equivalen a la limpieza vocal percibida; la evaluación auditiva humana prevalece.
- Riesgo de alucinación en sentido estricto no aplica, pero sí existe riesgo de artefactos e interferencias espectrales por la fusión gaussiana y el solapamiento aditivo OLA en音频 largo.
- Licencia MIT para código y pesos, con aviso de que si el dataset Muse o BS-RoFormer tienen cláusulas adicionales es obligatorio cumplirlas también.
- No se recomienda su uso productivo para extracción vocal, karaoke en seco, publicación musical o entrega con derechos; la pista vocal debe tratarse como resultado intermedio experimental y verificarse manualmente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DreamStarPaint/GSSN-v5T-AG3D-9000
- Repositorio en ModelScope: https://modelscope.cn/models/DreamStarPaint/GSSN-v5T-AG3D-9000
- Demostración en ModelScope Studio: https://modelscope.cn/studios/DreamStarPaint/GSSN-v5T-AG3D-Demo
- Dataset de voz: https://modelscope.cn/datasets/DreamStarPaint/Muse500-AG3D-Gaussian-Vocals
- Dataset de acompañamiento: https://modelscope.cn/datasets/DreamStarPaint/Muse500-AG3D-Gaussian-Instrumental
- Dataset original: https://modelscope.cn/datasets/DreamStarPaint/Muse500-AG3D-Gaussian-Original
