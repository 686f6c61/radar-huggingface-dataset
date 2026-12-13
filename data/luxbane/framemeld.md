# Luxbane/FrameMeld

## Resumen

FrameMeld es una aplicación de escritorio nativa para Windows que integra la interpolación de fotogramas por IA de RIFE con codificación de vídeo acelerada por hardware (AV1, HEVC y H.264) a través de FFmpeg, todo envuelto en una interfaz gráfica ligera. Lo desarrolla Luxbane y se distribuye con licencia MIT. No se trata de un modelo de lenguaje ni de un modelo fundacional: es una herramienta de posprocesado de vídeo que combina un motor de interpolación neuronal (RIFE) con backends de codificación hardware (NVENC, AMF, QSV) o software (SVT-AV1, x265, x264).

El problema que resuelve es el flujo de trabajo tradicional de interpolación de fotogramas, que obliga a extraer manualmente los fotogramas, ejecutar el modelo, y volver a ensamblar y codificar el vídeo desde la terminal. FrameMeld automatiza esas tres fases en un único proceso con detección automática de GPU, presets por proveedor y limpieza de archivos temporales. Es relevante para creadores de contenido y flujos de posproducción que necesitan aumentar la tasa de fotogramas (por ejemplo, de 24 a 60 fps) sin recurrir a cadenas de comandos frágiles.

El repositorio de Hugging Face ocupa 1,5 GB, lo que corresponde a los binarios y pesos del motor RIFE empaquetados, no a un checkpoint de un LLM. La model card no documenta parámetros, contexto ni idiomas porque no aplican a esta categoría de herramienta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicación nativa C++17 (Win32) que orquesta RIFE (red neuronal de interpolación de fotogramas) y FFmpeg para codificación |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (herramienta de vídeo, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (RIFE se distribuye en variantes CUDA y NCNN; no se detallan niveles de cuantización) |
| Idiomas soportados | no disponible (interfaz de usuario; la model card no especifica idiomas de la GUI) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repo contiene binarios y runtime descargable; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

FrameMeld no entrena ningún modelo propio: es un orquestador. Su núcleo de interpolación es RIFE, una red neuronal convolucional diseñada para estimar el flujo óptico entre dos fotogramas consecutivos y sintetizar fotogramas intermedios. La herramienta ofrece dos implementaciones de RIFE: una variante CUDA (exclusiva de NVIDIA, la más rápida) y una variante NCNN que se ejecuta sobre Vulkan y cubre GPU de NVIDIA, AMD e Intel. La selección del motor es independiente de la del codificador.

La capa de codificación se apoya en FFmpeg con cuatro backends: NVENC (NVIDIA), AMF (AMD), QSV (Intel) y software puro (SVT-AV1, x265, x264). La herramienta detecta las GPU instaladas y deshabilita las opciones de codificador no soportadas, y ajusta automáticamente los presets al backend elegido (p1–p7 en NVENC, speed/balanced/quality en AMF, veryfast–veryslow en QSV y software). La extracción de fotogramas también se acelera por hardware (NVDEC en NVIDIA, decodificación basada en DirectX en el resto). El binario principal arranca en menos de 0,05 s y ocupa unos 25 MB de RAM; el runtime (FFmpeg y el motor de interpolación) se descarga en el primer arranque. No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF/DPO porque no aplican.

## Capacidades

- Interpolación de fotogramas por IA con RIFE en dos modos: CUDA (solo NVIDIA) y NCNN sobre Vulkan (NVIDIA, AMD e Intel).
- Codificación acelerada por hardware en AV1, HEVC y H.264 mediante NVENC, AMF y QSV, con fallback a codificación software (SVT-AV1, x265, x264).
- Detección automática de GPU y desactivación de opciones de codificador no soportadas por el hardware instalado.
- Extracción de fotogramas acelerada por hardware (NVDEC en NVIDIA, DirectX en el resto) para reducir la carga de CPU.
- Presets específicos por proveedor que cambian automáticamente según el codificador seleccionado.
- Control configurable de CQ/CRF para ajustar calidad y tamaño de salida.
- Vista previa automática de la información del vídeo de entrada (resolución, tasa de fotogramas, número de fotogramas, duración).
- Generación automática del nombre de archivo de salida con el patrón `{nombre} {fps}fps.{ext}`.
- Interfaz con modo claro y oscuro, detección del tema del sistema y persistencia de ajustes.
- Panel de descargas auto-colapsable y registro filtrado con seguimiento de progreso porcentual en tiempo real.
- Limpieza automática de archivos temporales al finalizar o cancelar una ejecución.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto: no es un modelo de lenguaje.

## Casos de uso

- Conversión de metraje cinematográfico de 24 fps a 60 fps: se selecciona el vídeo de entrada, se elige RIFE CUDA en un equipo NVIDIA y se codifica la salida en HEVC con NVENC; el flujo completo evita extraer y reensamblar fotogramas a mano.
- Suavizado de grabaciones de gameplay para subida a plataformas: la interpolación a 60 o 120 fps con salida AV1 vía NVENC (RTX 40 o superior) reduce el peso del archivo manteniendo fluidez en el movimiento.
- Restauración de vídeo antiguo de baja tasa de fotogramas: se interpola a una tasa superior y se codifica con x265 en modo software si el equipo no dispone de codificador hardware, manteniendo compatibilidad con cualquier CPU.
- Posproducción en equipos AMD o Intel sin GPU NVIDIA: el motor RIFE NCNN sobre Vulkan permite interpolar en GPUs AMD e Intel, y AMF o QSV se encargan de la codificación acelerada.
- Procesado por lotes de clips cortos en un flujo de edición: la generación automática de nombres de salida y la limpieza de temporales facilitan encadenar ejecuciones sin acumular PNG intermedios en disco.
- Creación de material de demostración para pantallas de alta frecuencia: la interpolación a 120 fps con salida H.264 permite generar clips de prueba ligeros y compatibles con la mayoría de reproductores.
- Previsualización rápida de resultados de interpolación en un portátil con GPU dedicada: la GUI nativa arranca en menos de 0,05 s y consume unos 25 MB de RAM, lo que permite iterar sobre ajustes de CQ/CRF sin sobrecarga de herramientas externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (la model card no publica cifras de VRAM para RIFE; el consumo dependerá de la resolución del vídeo y del motor elegido).
- GPU recomendadas: NVIDIA con soporte NVENC para la ruta más rápida (RIFE CUDA + NVENC); AV1 NVENC requiere RTX 40 o superior, mientras que HEVC y H.264 NVENC cubren generaciones anteriores. Para AMD, GPU con soporte AMF; para Intel, GPU con soporte QSV. RIFE NCNN funciona en NVIDIA, AMD e Intel vía Vulkan.
- GPU de consumo: sí, siempre que exista una GPU dedicada con soporte de codificación hardware para el códec objetivo. La model card desaconseja expresamente su uso en portátiles finos con GPU integrada únicamente (Intel Arc Graphics, Iris Xe, AMD Radeon 600M/700M/800M), tras registrar temperaturas del die de hasta 107 °C en pruebas reales.
- Opciones de despliegue: aplicación de escritorio nativa para Windows con runtime descargable en el primer arranque (FFmpeg más el motor de interpolación elegido). No se contemplan vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta herramienta.
- Latencia y throughput: no disponibles. La model card solo indica que RIFE CUDA es el motor más rápido y que la codificación software es más lenta que la hardware.

## Comparativa con modelos similares

| Herramienta | Tipo | Aceleración GPU | Códec soportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FrameMeld | GUI de escritorio + RIFE + FFmpeg | CUDA y NCNN/Vulkan; NVENC, AMF, QSV | AV1, HEVC, H.264 | MIT | Hugging Face, GitHub, itch.io |
| Flowframes | GUI de interpolación (RIFE y otros) | CUDA y NCNN | H.264, HEVC y otros vía FFmpeg | no disponible en la información proporcionada | Distribución independiente |
| SVFI (Squirrel Video Frame Interpolation) | GUI de interpolación | CUDA y NCNN | H.264, HEVC, AV1 | no disponible en la información proporcionada | Distribución independiente |
| FFmpeg con filtro minterpolate | CLI | No (interpolación por movimiento, no neuronal) | Amplio | LGPL/GPL | Repositorios de paquetes |

La comparación se limita a categorías y características generales; no se dispone de datos de rendimiento medidos para establecer diferencias cuantitativas entre estas herramientas.

## Limitaciones y advertencias

- Advertencia térmica crítica: el uso en portátiles finos con GPU integrada únicamente puede provocar temperaturas del die de hasta 107 °C, con apagados de emergencia, throttling severo y degradación permanente del hardware. El autor declara no responsabilizarse de daños térmicos.
- La versión gratuita escribe decenas de miles de archivos PNG temporales en SSD, lo que eleva la carga de CPU y las temperaturas; la versión Pro de pago (5 USD en itch.io) incluye un pipeline de streaming directo por RAM que reduce las temperaturas a 60–75 °C.
- Solo se distribuye build para Windows; no se mencionan builds para Linux ni macOS.
- Requiere conexión a internet en el primer arranque para descargar el runtime (FFmpeg y el motor de interpolación).
- La interpolación de fotogramas puede generar artefactos en escenas con oclusiones complejas, movimiento rápido o cambios de plano; la model card no documenta la calidad subjetiva del resultado.
- No se especifican sesgos, riesgos de alucinación ni limitaciones de idioma porque no es un modelo de lenguaje.
- La licencia MIT permite uso comercial, pero conviene verificar las licencias de los componentes de terceros empaquetados (FFmpeg, códecs y RIFE), que la model card no detalla.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la model card aparece truncada en la información disponible; la documentación puede estar incompleta.

## Enlaces

- Hugging Face: https://huggingface.co/Luxbane/FrameMeld
- Repositorio GitHub: https://github.com/Luxbane/FrameMeld
- Página itch.io: https://luxbane.itch.io/framemeld
- Matriz de soporte de codificadores y decodificadores NVIDIA: https://developer.nvidia.com/video-encode-and-decode-gpu-support-matrix-new
- Licencia MIT: https://opensource.org/licenses/MIT
