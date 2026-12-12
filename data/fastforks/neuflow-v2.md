# fastforks/neuflow-v2

## Resumen

NeuFlow v2 es una red neuronal convolucional ligera para la estimación de flujo óptico (optical flow) orientada a robots y dispositivos de borde. El modelo original fue publicado por Zhang, Gupta, Singh y Jiang en 2024, y esta ficha corresponde al repositorio `fastforks/neuflow-v2`, que actúa únicamente como model card y distribuidor de los pesos de los autores originales (no aloja pesos propios). El repositorio verifica la integridad de los pesos mediante SHA-256 y ofrece una implementación portada desde `neufieldrobotics/NeuFlow_v2`.

El problema que resuelve es la estimación densa de movimiento entre dos fotogramas RGB consecutivos, devolviendo por píxel el desplazamiento (dx, dy) del primero al segundo. Su relevancia actual radica en que ofrece un equilibrio entre precisión y coste computacional: en una RTX 5060 Ti de 16 GB procesa un par de imágenes de 1080x1920 en torno a 59,8 ms con el backend de kernels, con un pico de memoria de 490 MiB, lo que lo hace viable para robótica, vehículos autónomos de bajo consumo y sistemas embebidos con GPU.

La arquitectura es una red convolucional plana con cross-attention y matching global a resolución 1/16 para capturar movimientos grandes, seguida de una etapa de refinamiento (una iteración a 1/16 y ocho a 1/8) con correlación 9x9 y convoluciones 3x3, sin GRU, y upsampling convexo. El repositorio no publica el número de parámetros ni la longitud de contexto (no aplica, al ser un modelo de visión).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con cross-attention y matching global a 1/16, refinamiento a 1/16 y 1/8, correlación 9x9, convs 3x3, upsampling convexo (sin GRU) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión por pares de imágenes) |
| Tipos de cuantizacion | fp16 y fp32 (soportados en los backends portable y kernels); no se documentan cuantizaciones de 8 o 4 bits |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (código y pesos de los autores) |
| Formato de pesos | `.pth` (PyTorch); exportable a ONNX y TensorRT según los benchmarks del repositorio |

## Arquitectura y entrenamiento

La red parte de un backbone convolucional plano aplicado sobre la imagen promediada a factores 2, 4 y 8. Sobre esas representaciones se aplica cross-attention y matching global a resolución 1/16 para estimar el flujo inicial, lo que permite capturar movimientos de gran magnitud. Después se ejecuta una etapa de refinamiento compuesta por una iteración a 1/16 y ocho iteraciones a 1/8, cada una con una búsqueda de correlación 9x9 y convoluciones 3x3 simples, prescindiendo de unidades recurrentes tipo GRU. El upsampling final es convexo, lo que produce un campo de flujo denso a resolución completa.

El entrenamiento utiliza múltiples conjuntos de datos: Freiburg SceneFlow (FlyingThings3D, Driving, Monkaa), MPI Sintel, KITTI stereo y optical flow 2012/2015, y el benchmark HCI HD1K; en una de las etapas del pipeline de datos original también se emplea VIPER. El repositorio distribuye tres variantes de pesos de los autores: `neuflow-v2` (checkpoint mixto, el predeterminado), `neuflow-v2-things` (entrenado con FlyingThings3D, pensado para zero-shot en otros dominios) y `neuflow-v2-sintel` (etapa de fine-tuning sobre Sintel). No se documenta el número de tokens ni composición exacta del dataset más allá de la lista de fuentes, ni si hubo RLHF/DPO (no aplica en un modelo de visión).

## Capacidades

- Estimación densa de flujo óptico entre dos fotogramas RGB consecutivos, con salida por píxel de (dx, dy) en píxeles.
- Manejo de movimientos grandes gracias al matching global y la cross-attention a 1/16.
- Entrada de tamaño arbitrario H x W siempre que sea >= 32 y se rellene a múltiplo de 16.
- Tres variantes de pesos para distintos dominios: mixta (por defecto), FlyingThings3D (zero-shot) y Sintel (fine-tune).
- Ejecución en dos backends: `portable` (PyTorch) y `kernels` (kernels optimizados), con soporte de fp16 y fp32.
- Exportación a ONNX y TensorRT para despliegue optimizado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Robótica móvil y navegación: estimar el movimiento aparente entre fotogramas consecutivos de una cámara a bordo para odometría visual y evitación de obstáculos, aprovechando la latencia de ~59,8 ms a 1080x1920 en el backend de kernels.
- Vehículos autónomos y ADAS de bajo coste: detección de movimiento de peatones y vehículos en tiempo casi real con un pico de memoria de 490 MiB, apto para GPUs de borde.
- Estabilización de vídeo y post-proceso: calcular el flujo entre fotogramas para compensar movimiento de cámara y aplicar warping o interpolación de frames.
- Interpolación de fotogramas (frame interpolation): usar el flujo denso como base para generar fotogramas intermedios en pipelines de vídeo.
- Análisis de movimiento en vídeo de vigilancia: detectar desplazamientos anómalos entre pares de fotogramas sin necesidad de un modelo de lenguaje.
- Investigación en visión por computador: servir como baseline ligero y reproducible (pesos verificados por SHA-256) para comparar con otros métodos de flujo óptico.
- Despliegue en dispositivos embebidos con GPU: al caber en GPUs de consumo y tener versiones exportables a TensorRT, es adecuado para sistemas con restricciones de memoria y latencia.

## Benchmarks y rendimiento

El repositorio publica mediciones de velocidad y memoria sobre una RTX 5060 Ti de 16 GB (sm_120), con entrada sintética de 1080x1920:

| Modelo | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico kernels (MiB, asignada/reservada) |
|---|---|---|---|---|---|---|
| `neuflow-v2` | 171 | 75,6 | 72,0 | 59,8 | 1,3x | 490 / 636 |
| `neuflow-v2-sintel` | 171 | 75,7 | 71,3 | 58,9 | 1,3x | 790 / 896 |
| `neuflow-v2-things` | 172 | 75,8 | 71,4 | 58,9 | 1,3x | 779 / 896 |

Además, se documentan tiempos de carga y primera llamada (por ejemplo, `neuflow-v2` carga en 0,20 s con el backend original y 0,96 s con kernels) y comparativas con `torch.compile` (91,4 ms) y TensorRT fp16 (65,0 ms) para 1080x1920. La sección de precisión (EPE y Fl-all sobre datasets públicos) aparece truncada en la información disponible, por lo que no se pueden presentar los valores numéricos de exactitud.

## Requisitos de hardware

- VRAM estimada: el pico asignado es de 490 MiB con el backend de kernels y 2327 MiB con el portable a 1080x1920; a 1024x2048 se alcanzan 8,2 GiB asignados y 9,0 GiB reservados con el backend portable en fp16.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks), A100, H100 y GPUs de consumo con al menos 8-16 GB para resoluciones altas.
- Cabe en GPUs de consumo: sí, con el backend de kernels y resoluciones moderadas; para 1024x2048 en portable se recomienda 16 GB.
- Opciones de despliegue: PyTorch nativo (backend portable), kernels optimizados, exportación a ONNX y TensorRT, y `torch.compile`.
- Latencia y throughput: ~59,8 ms por par a 1080x1920 con kernels; 65,0 ms con TensorRT fp16; 72,0 ms con portable. La preparación de TensorRT (ONNX + engine) tarda unos 104 s y consume 8710 MiB de pico.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de flujo óptico en la información proporcionada para establecer una comparativa con cifras verificables. Se indica "no disponible".

## Limitaciones y advertencias

- El repositorio no aloja pesos: solo contiene la model card y descarga los pesos desde enlaces de los autores, verificándolos por SHA-256. Sin acceso a esos enlaces externos, el modelo no es utilizable.
- La sección de precisión (EPE, Fl-all) está truncada en la información disponible; no se pueden confirmar los valores de exactitud frente a otros métodos.
- El modelo está entrenado con datasets de escenas de conducción y sintéticas (SceneFlow, Sintel, KITTI, HD1K, VIPER); su generalización a dominios muy distintos (interiores, médicos, satélite) no está garantizada.
- La variante `neuflow-v2-things` está pensada para zero-shot y puede rendir peor en escenas reales que el checkpoint mixto.
- Aunque la licencia es Apache-2.0, la model card advierte que el paquete original es de uso de investigación y recomienda revisar las cadenas de licencia antes de otros usos.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües.
- El rendimiento medido se limita a una RTX 5060 Ti; en otras GPUs la latencia y el consumo de memoria pueden variar.
- Riesgo de alucinación no aplica; el riesgo principal es la imprecisión del flujo en regiones oclusivas, texturas repetitivas o movimientos muy grandes fuera del rango entrenado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/neuflow-v2
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original de los autores: https://github.com/neufieldrobotics/NeuFlow_v2
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Evidencia de licencia: https://huggingface.co/Study-is-happy/neuflow-v2/blob/79ae2f4589456d4d369aaef4955c7db5918c3436/README.md
