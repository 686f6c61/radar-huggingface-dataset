# algoprog/FlashVSR-Plus-Turbo-MLX

## Resumen

FlashVSR-Plus-Turbo-MLX es una conversión a MLX de FlashVSR+ Turbo, un modelo de superresolución de vídeo basado en difusión que amplía y regenera detalles de vídeo en un único paso de difusión. El modelo original lo desarrolla OpenImagingLab y esta versión ha sido convertida por el usuario algoprog para ejecutarse en Apple Silicon con la biblioteca MLX, empaquetando el transformer, el módulo de proyección de entrada y el decodificador en un único fichero safetensors de 1,9 GB.

La relevancia de esta conversión reside en que no requiere PyTorch ni CUDA: los pesos grandes se cuantizan a 8 bits con `mx.quantize` (grupos de 64) y el resto se mantiene en punto flotante de 16 bits, con el prompt fijo, el paso temporal único y el factor de ampliación precalculados. El resultado se puede usar directamente desde el reproductor de vídeo Beryl o desde su motor C++ `beryl-redraw`, sin copiar el fichero a memoria gracias a la alineación de cada etapa en páginas de 16 KB. Está diseñado para hardware Mac con 16 GB de memoria unificada.

No se ha entrenado nada en esta conversión: los pesos provienen de la revisión `1168fe35adad72cd7d4d51a0289591d6b0186f3e` de `ruchangyao/FlashVSR_plus`, con licencia Apache-2.0, y el decodificador deriva de TAEHV (MIT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión en un solo paso (transformer DiT + proyecciones convolucionales causales + decodificador TAEHV) |
| Parametros totales | No disponible en la información proporcionada (fichero de 1.891.631.104 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; el prompt fijo tras el embedding de texto tiene 62 palabras |
| Tipos de cuantizacion | 8 bits (grupos de 64, `weight`/`scales`/`biases` de MLX) en matrices grandes; 16 bits en el resto |
| Idiomas soportados | No disponible (modelo video-to-video, sin entrada de texto libre) |
| Licencia | Apache-2.0 (decodificador TAEHV bajo MIT) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de FlashVSR+: un transformer de difusión (DiT) de 30 bloques (`b0` a `b29`) que recibe el fotograma de baja resolución a través de dos convoluciones causales desplegadas en `proj.*` (nueve matrices cada una) y un prompt fijo de 62 palabras ya proyectado (`context`). La dimensión temporal se incorpora como embedding sumado a `mod`. La salida pasa por `head` y por un decodificador (`dec.*`, basado en TAEHV) cuyas convoluciones están ordenadas en alto, ancho y entrada; las etapas `dec.u1` a `dec.u3` realizan el aumento de resolución y la convolución posterior en un solo paso.

El modelo original se apoya en Wan2.1-T2V-1.3B y funciona en modo Turbo: un único paso de difusión con paso temporal fijo, lo que evita la generación iterativa habitual en difusión. Esta conversión no ha reentrenado pesos: ha redondeado los tensores grandes a 8 bits, precalculado el prompt y el paso temporal y unido el transformer, la proyección de entrada y el decodificador en un solo safetensors. Cada etapa arranca en una página de memoria de 16 KB para poder usarlo en su sitio sin cargarlo en memoria.

## Capacidades

- Superresolución de video-to-video: amplía fotogramas y regenera detalle en un único paso de difusión.
- Restauración de vídeo: el pipeline `video-to-video` está etiquetado como `video-super-resolution` y `video-restoration`.
- Procesamiento por bloques de 16 fotogramas con solape de vecinos, lo que permite reanudar conversiones interrumpidas mediante la opción `--pieces`.
- Control de tamaño de salida mediante `--box` (por ejemplo, `1280x720`).
- Ejecución nativa en Apple Silicon sobre MLX sin dependencias de PyTorch ni CUDA.
- No incluye tool calling, agentes, razonamiento multilingüe ni visión por texto: es exclusivamente un modelo de vídeo.

## Casos de uso

- Restauración de grabaciones domésticas: ampliar vídeo antiguo o de baja resolución a 720p o 1080p con detalle regenerado; está pensado para ejecutarse en un Mac de 16 GB con unos 6-9 GB de memoria en inferencia.
- Reproductor Beryl con «redraw» integrado: el reproductor descarga el safetensors bajo demanda y aplica la superresolución sobre vídeos locales mediante `lada-engine convert` con `--redraw`.
- Post-producción en flujos de Apple Silicon: convertir material de 512×384 o inferior a HD sin GPU dedicada, con un coste aproximado de 0,4 segundos por bloque de 128×128 píxeles en un M2 Pro de 16 núcleos gráficos.
- Reanudación de conversiones largas: el parámetro `--pieces` guarda los bloques completados, de modo que una conversión interrumpida continúa desde el último bloque terminado.
- Prototipado de algoritmos de vídeo: los ficheros `convert_flashvsr.py` documentan el mapeo exacto de tensores y permiten reproducir la conversión o portar los pesos a otros entornos MLX.
- Integración en editor de vídeo ligero de escritorio: al ser un único archivo de 1,9 GB y no requerir copia en memoria, se puede distribuir con la aplicación y cargar en caliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks públicos en la información disponible. El autor reporta una comparación directa con la implementación original en PyTorch sobre un clip neutro de 29 fotogramas a 512×384: 58,8 dB de PSNR de diferencia para los primeros fotogramas y 46,4 dB para los posteriores (la diferencia mayor en los tardíos es intencionada, ya que cada bloque ve a todos sus vecinos).

Datos de rendimiento del autor:

| Métrica | Valor |
|---|---|
| Velocidad (M2 Pro, 16 núcleos gráficos) | ~0,4 s por bloque de 128×128 píxeles |
| Estimación a 1280×720, 24 fps | ~40 minutos por minuto de vídeo |
| Memoria a 1280×720 | ~6 GB |
| Memoria a 1920×1080 | ~9 GB |

## Requisitos de hardware

- Memoria unificada estimada: hasta ~6 GB a 1280×720 y ~9 GB a 1920×1080; un Mac con 16 GB es suficiente.
- Hardware objetivo: Apple Silicon (MLX). El autor lo prueba en un Apple M2 Pro con 16 núcleos gráficos.
- No es compatible con GPU NVIDIA ni AMD: los pesos están en formato MLX y el programa de referencia (`beryl-redraw`) es C++ sobre MLX.
- Opciones de despliegue: no es un drop-in para `diffusers` ni `mlx-video`; se ejecuta mediante el motor de Beryl (`engine/build.sh` y `engine/dist/lada-engine convert in.mp4 out.mp4 --redraw flashvsr-plus-turbo-8bit.safetensors --pieces <carpeta> --box 1280x720`) o escribiendo un programa propio MLX que replique el mapeo de tensores documentado.
- Velocidad estimada: ~0,4 s por bloque de 128×128 píxeles; ~40 minutos por minuto de vídeo a 1280×720 y 24 fps.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| FlashVSR-Plus-Turbo-MLX | No disponible (1,9 GB en 8/16 bits) | Vídeo hasta 1080p en bloques de 16 fotogramas | Apache-2.0 (TAEHV MIT) | Hugging Face, MLX |
| FlashVSR+ original (PyTorch) | No disponible | Vídeo, resolución original del pipeline | Apache-2.0 | `ruchangyao/FlashVSR_plus` |
| Wan2.1-T2V-1.3B | 1,3 B | Texto a vídeo, 1,3 B | Apache-2.0 | `Wan-AI/Wan2.1-T2V-1.3B` |
| TAEHV (decodificador) | No disponible | Decodificador de vídeo | MIT | `madebyollin/taehv` |

FlashVSR+ original es la referencia funcional; esta conversión mantiene los pesos pero los reempaqueta para MLX en 8/16 bits, con la contrapartida de que no se ha medido en benchmarks públicos. Wan2.1-T2V-1.3B es la base declarada por el autor del modelo original, pero es un modelo texto a vídeo, no de superresolución.

## Limitaciones y advertencias

- Alucinación de detalle: el modelo inventa detalles que encajan en la imagen pero no son fieles a lo que había; el autor advierte explícitamente que no se use el resultado para identificar personas ni para leer texto. El texto pequeño suele salir como otras letras.
- Sin benchmarks públicos: no se ha medido en benchmarks estándar; solo hay una comparación PSNR con la implementación PyTorch sobre un clip neutro de 29 fotogramas.
- No es un reemplazo directo: no funciona con `diffusers` ni `mlx-video`; requiere el motor de Beryl o una implementación propia que respete el mapeo de tensores.
- Restricción de hardware: solo Apple Silicon con MLX; no hay soporte para CUDA ni ROCm.
- Ventana de proceso fija: bloques de 16 fotogramas y un prompt fijo de 62 palabras; no admite control textual ni cambio de prompt.
- Licencia: Apache-2.0 compatible con uso comercial, con la obligación de preservar los avisos de TAEHV (MIT) para el decodificador.
- Procesado por bloques con solape: los fotogramas posteriores del bloque difieren algo más respecto al modelo original que los primeros (46,4 dB frente a 58,8 dB de PSNR).

## Enlaces

- Hugging Face: https://huggingface.co/algoprog/FlashVSR-Plus-Turbo-MLX
- Modelo base: https://huggingface.co/ruchangyao/FlashVSR_plus
- Repositorio FlashVSR+: https://github.com/OpenImagingLab/FlashVSR_Plus
- Paper arXiv: https://arxiv.org/abs/2610.17552
- Beryl (reproductor y motor `beryl-redraw`): https://github.com/algoprog/beryl
- Beryl redraw: https://github.com/algoprog/beryl/tree/main/engine/src/redraw
- MLX: https://github.com/ml-explore/mlx
- TAEHV: https://github.com/madebyollin/taehv
- Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
