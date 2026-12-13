# kurzemnieks/bootstapir-online-onnx

## Resumen

BootsTAPIR Online (ONNX) es una exportación a formato ONNX del modelo BootsTAPIR, un sistema de seguimiento de cualquier punto (tracking-any-point, TAP) en vídeo desarrollado originalmente por investigadores de Google DeepMind. El modelo toma un fotograma y un conjunto de puntos de consulta, y predice la posición de esos puntos en fotogramas sucesivos, manteniendo la identidad a través de desenfoque de movimiento y oclusiones breves. Esta exportación concreta la mantiene el desarrollador kurzemnieks para el nodo Camera Track de ReComp, un compositor de código abierto.

El modelo se distribuye en dos grafos ONNX separados que replican el corte de la demo en vivo original: uno de extracción de características por fotograma y otro de seguimiento causal que arrastra la memoria de cada punto entre fotogramas. El seguimiento es online (causal), lo que significa que procesa los fotogramas en orden y no necesita el vídeo completo por adelantado, a diferencia de variantes bidireccionales.

Es relevante para desarrolladores que necesiten integrar seguimiento de puntos en pipelines de postproducción, visión por computador o efectos visuales sin depender de PyTorch, ya que los ficheros ONNX se ejecutan con onnxruntime en CPU, DirectML y otras plataformas. La exportación fija el número de pistas en 128 y la resolución de trabajo en 512 x 512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de seguimiento de puntos basada en TAPIR (encoder de características por fotograma + refinamiento temporal causal); dos grafos ONNX |
| Parametros totales | no disponible (tamaños de fichero: 115.318.660 bytes el de características, 104.564.475 bytes el de seguimiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa un fotograma por paso con memoria causal entre fotogramas |
| Tipos de cuantizacion | no disponible; los pesos se exportan en float32 |
| Idiomas soportados | no disponible (modelo de visión, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, opset 17, float32 |
| Puntos por ejecucion | 128 fijos |
| Resolucion de entrada | 512 x 512 (RGB, valores 0-1) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TAPIR presentada en ICCV 2023 y el entrenamiento bootstrapped de BootsTAP (ACCV 2024). Se compone de dos etapas: un encoder que extrae rejillas de características de un fotograma a dos resoluciones (lowres 64 x 64 x 256 y hires 128 x 128 x 128) y que también muestrea las características bajo cada punto de consulta; y un módulo de refinamiento temporal que, usando una memoria causal de dimensión `[4, 12, 128, 2, 512]` y `[4, 12, 128, 2, 2048]`, predice la posición de cada pista en el fotograma actual junto con logits de oclusión y distancia esperada.

El entrenamiento original es de Google DeepMind sobre los pesos publicados en google/tapnet, con licencia Apache 2.0. Esta exportación no reentrena nada: convierte el checkpoint causal `causal_bootstapir_checkpoint.pt` (revisión `5d3fb48e...`) al grafo ONNX mediante el script `export_tapir.py` de ReComp. Las modificaciones respecto al original son: resolución fija de 512 x 512 (la demo original corre a 256 x 256, aunque el modelo se entrenó a ambas), número de pistas fijo en 128 para evitar un fallo del proveedor DirectML de onnxruntime 1.24, sustitución de dos productos Einsum por multiplicación y suma (DirectML los calcula mal) y muestreo de las características de consulta en 2D en lugar de sobre el tiempo. El autor verifica que el resultado coincide con el modelo PyTorch hasta la última décima de píxel.

## Capacidades

- Seguimiento de hasta 128 puntos arbitrarios a lo largo de fotogramas de vídeo, fotograma a fotograma.
- Mantenimiento de la identidad de los puntos a través de desenfoque de movimiento y oclusiones breves.
- Predicción de oclusión y de distancia esperada por punto, con umbral de confianza: un punto se considera visible y fiable cuando `(1 - sigmoid(occlusion)) * (1 - sigmoid(expected_dist)) > 0.5`.
- Funcionamiento online (causal): procesa los fotogramas en orden sin necesitar el vídeo completo.
- Extracción reutilizable de características por fotograma, que puede consultarse una sola vez al inicio de una pista.
- Ejecución en onnxruntime sobre CPU y DirectML (verificado); CoreML no verificado.
- No soporta tool calling, agentes, texto, audio ni capacidades multilingües.

## Casos de uso

- Postproducción y composición: el nodo Camera Track de ReComp usa el modelo para arrastrar pistas de puntos a través de fotogramas donde su propio matcher falla, gracias a la memoria causal que mantiene la identidad pese a desenfoque u oclusiones.
- Estabilización y matchmoving: seguir puntos de referencia en una secuencia para estimar el movimiento de cámara, aprovechando las 128 pistas simultáneas y la salida de confianza por punto.
- Rotoscoping asistido: seguir puntos sobre un objeto para guiar máscaras o trayectorias de recorte a lo largo de un plano.
- Análisis de movimiento en vídeo científico o deportivo: rastrear puntos de interés (articulaciones, marcadores, partículas) fotograma a fotograma con salida de posición en píxeles.
- Integración en pipelines sin PyTorch: al ser ONNX opset 17, se puede desplegar con onnxruntime en C++, C# o Python dentro de herramientas de escritorio, evitando la dependencia del framework original.
- Seguimiento en tiempo real sobre GPU de consumo: con 7 ms por fotograma de características y 47 ms por ejecución de 128 pistas en una RTX 5090, es viable para previsualización interactiva.
- Investigación en visión por computador: servir de referencia o baseline causal para experimentos de tracking-any-point sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (como los de TAP-Vid) en la información disponible. El autor sí reporta verificaciones de fidelidad y latencia:

| Prueba | Resultado |
|---|---|
| Diferencia frente a PyTorch (8 fotogramas, CPU) | 0,004 px máximo |
| Diferencia frente a PyTorch (8 fotogramas, DirectML) | 0,007 px máximo |
| Secuencia sintética con desplazamiento de 6,5 px/fotograma y desenfoque de 19 px cada 4 fotogramas | 0,3 px de error en fotogramas nítidos y 1,7 px en desenfocados (mediana) |
| Latencia de características por fotograma (RTX 5090) | 7 ms |
| Latencia de 128 pistas por ejecución (RTX 5090) | 47 ms |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los dos grafos suman unos 220 MB en float32, por lo que la memoria de pesos es modesta y el consumo dominante será el de activaciones y memoria causal.
- GPU recomendadas: RTX 5090 verificada por el autor; cualquier GPU compatible con DirectML u onnxruntime CUDA debería funcionar.
- Cabe en GPU de consumo: sí, por tamaño de pesos; el rendimiento concreto en tarjetas menores no está documentado.
- Opciones de despliegue: onnxruntime con proveedor CPU o DirectML (verificados); CoreML no verificado; CUDA no mencionado explícitamente.
- Latencia y throughput: 7 ms por fotograma de características y 47 ms por ejecución de 128 pistas en RTX 5090; no se documentan cifras en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Pistas | Resolucion | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| BootsTAPIR Online (esta exportacion) | TAP causal, ONNX | 128 fijas | 512 x 512 | ONNX opset 17 | Apache 2.0 | Exportacion para ReComp; verificada contra PyTorch |
| TAPIR original (google-deepmind/tapnet) | TAP, PyTorch | configurable | 256 x 256 en demo | PyTorch | Apache 2.0 | Implementacion de referencia; requiere PyTorch |
| BootsTAPIR checkpoint causal (google/tapnet) | TAP causal, PyTorch | configurable | entrenado a 256 y 512 | PyTorch | Apache 2.0 | Pesos fuente de esta exportacion |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de visión para seguimiento de puntos: no genera texto, no razona, no soporta tool calling ni agentes; no debe evaluarse como un LLM.
- Número de pistas fijo en 128 por ejecución; no se puede variar sin reexportar, debido a un fallo del proveedor DirectML de onnxruntime 1.24.
- Resolución fija de 512 x 512: las imágenes se reescalan al cuadrado, lo que introduce distorsión de aspecto y pérdida de detalle en vídeos no cuadrados.
- Seguimiento causal: no usa información futura, por lo que puede ser menos preciso que variantes bidireccionales en oclusiones largas.
- La memoria causal debe pasarse en orden estricto de fotogramas; alterar el orden rompe el seguimiento.
- Precisión verificada solo en CPU y DirectML; CoreML no comprobado, por lo que el despliegue en Apple Silicon no está garantizado.
- Exportación no oficial: los autores originales y Google no respaldan esta conversión; posibles diferencias sutiles frente al modelo PyTorch más allá de las 8 pruebas reportadas.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda conservar los avisos de atribución a los autores originales.
- Riesgo de deriva en secuencias largas no cuantificado en la información disponible; el autor solo reporta pruebas de 8 fotogramas y una secuencia sintética.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kurzemnieks/bootstapir-online-onnx
- Repositorio ReComp: https://github.com/kurzemnieks/recomp
- Pesos originales en Hugging Face: https://huggingface.co/google/tapnet
- Código y pesos originales en GitHub: https://github.com/google-deepmind/tapnet
- Paper TAPIR (ICCV 2023): no disponible como enlace directo en la información proporcionada
- Paper BootsTAP (ACCV 2024): no disponible como enlace directo en la información proporcionada
