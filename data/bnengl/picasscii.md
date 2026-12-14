# BNENGL/picasscii

## Resumen

picasscii es un decodificador de latentes desarrollado por BNENGL que sustituye al decodificador del VAE de vídeo de Wan 2.1. En lugar de reconstruir píxeles, transforma los latentes de un modelo de vídeo en las capas (tono, color, profundidad, máscara de figura y brillo) a partir de las cuales un shader WebGL2 compone un fotograma dibujado con caracteres ASCII. Es el modelo visual del proyecto Méliès, un sistema que convierte una historia narrada en un cortometraje animado en tiempo real sobre una única GPU de consumo.

El modelo tiene 35,7 millones de parámetros y adopta una arquitectura convolucional 3D causal con doce bloques ConvNeXt y atención espacial cada cuatro bloques, seguida de dos etapas de sobremuestreo. Su relevancia radica en que permite decodificar vídeo a una representación ASCII de forma eficiente (unas 220 imágenes por segundo en una RTX 3090 con bf16), desplazando el cuello de botella al modelo generativo de vídeo y no al decodificador.

La ficha se basa únicamente en la model card y los metadatos del Hub; no se dispone de información sobre benchmarks estándar de NLP, idiomas soportados ni pipeline declarado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador convolucional 3D causal (12 bloques ConvNeXt con atención espacial cada 4, más 2 etapas de sobremuestreo de 2 bloques 3D cada una) |
| Parámetros totales | 35.708.273 (35,7 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (procesa latentes de vídeo por bloques; ejemplo de 81 fotogramas con latentes 52x30) |
| Tipos de cuantización | No disponible (pesos en safetensors; inferencia en bf16 con autocast) |
| Idiomas soportados | No disponible (el modelo no procesa texto; el idioma depende del modelo de vídeo y del sistema Méliès) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

picasscii es un decodificador convolucional 3D causal de 35,7 M de parámetros. Procesa latentes de Wan 2.1 con forma (B, 16, T, h, w) mediante doce bloques ConvNeXt a resolución de latente, con atención espacial insertada después de cada cuarto bloque, y dos etapas de sobremuestreo compuestas por dos bloques 3D cada una. El carácter causal en el eje temporal garantiza que el modelo nunca consulta latentes que aún no se han generado, lo que permite decodificar por bloques y en streaming sin recalcular el vídeo completo.

El entrenamiento partió de 2.865 escenas cortas generadas con LongLive (Wan 2.1, 1,3B) a resolución de latentes 52x30. Las etiquetas se obtuvieron con un pipeline docente: profundidad de Depth Anything V2 Small, clases de escena de UperNet ConvNeXt-Tiny, máscara de figura de BiRefNet, y tono, líneas y brillo mediante procesado de imagen. El calendario fue de 10.000 pasos más 3.000 pasos de ajuste fino sobre la máscara de figura de BiRefNet. No se realizaron ablaciones.

## Capacidades

- Decodificación de latentes de vídeo Wan 2.1 a capas ASCII: `dots` (416x240x3, tono, contornos y profundidad), `color` (208x120x3, color por celda de carácter) y `aux` (208x120x2, máscara de figura y brillo de fuentes de luz).
- Decodificación en streaming: `stream(z)` sobre bloques consecutivos produce el mismo resultado que una llamada sobre el vídeo completo.
- Salida por bloques de 3 latentes (12 fotogramas, 0,75 s de película).
- Generación de capas en tiempo real sobre una GPU de consumo (unas 220 imágenes por segundo en RTX 3090 con bf16).
- El aspecto visual final (glifos, color, puesta en escena, profundidad) se aplica en un shader WebGL2 externo, por lo que puede modificarse sin reentrenar el modelo.
- No procesa texto ni lenguaje natural: no tiene capacidad multilingüe, tool calling ni razonamiento de agentes. Es un componente de un pipeline mayor (Méliès).

## Casos de uso

- Producción de cortometrajes ASCII en tiempo real: el modelo decodifica cada bloque de latentes generado por Wan 2.1 en capas de caracteres, lo que permite renderizar una película animada en vivo sobre una sola GPU de consumo.
- Integración en el sistema Méliès: se usa como decodificador visual del pipeline que convierte una historia narrada en un vídeo ASCII; la instalación se realiza con `pip install git+https://github.com/Benedikts-stuff/Melies` y la clase `PicassciiDecoder`.
- Streaming de vídeo generativo sin longitud fija: gracias a la decodificación causal y a `stream(z)`, se puede emitir fotograma a fotograma a medida que el modelo de vídeo genera latentes, sin necesidad de conocer la duración total.
- Prototipado de estilos visuales alternativos: al separar las capas (tono, color, profundidad, figura, brillo) del shader final, es posible experimentar con nuevos looks ASCII sin reentrenar el modelo.
- Investigación sobre decodificadores alternativos a VAE: sirve como referencia para estudiar la sustitución del decodificador de píxeles por un decodificador de representaciones simbólicas o de capas intermedias.
- Demos interactivas y arte generativo: el bajo consumo de memoria (unos 1,5 GB en RTX 3090) y la velocidad (14 veces tiempo real) lo hacen adecuado para instalaciones artísticas o demos en vivo.

## Benchmarks y rendimiento

Resultados sobre 60 escenas reservadas, comparados con el pipeline docente:

| Métrica | Valor |
|---|---|
| Tone L1 | 0,028 |
| Depth L1 | 0,104 |
| Line IoU | 0,34 |
| Figure matte IoU | 0,84 |
| Glow IoU | 0,64 |

Rendimiento de inferencia: en una RTX 3090 con autocast bf16, un bloque de 3 latentes (12 fotogramas, 0,75 s de película) a 52x30 se decodifica en 55 ms, es decir, unas 220 imágenes por segundo o 14 veces tiempo real, con unos 1,5 GB de memoria gráfica en uso. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: unos 1,5 GB en RTX 3090 con bf16 autocast durante la inferencia en streaming.
- GPU recomendadas: RTX 3090 (medido por el autor); cualquier GPU con soporte de bf16 y suficiente memoria (el consumo es bajo, por lo que cabe en la mayoría de GPU de consumo modernas).
- Cabe en GPU de consumo: sí, con amplio margen (1,5 GB de VRAM).
- Opciones de despliegue: carga directa con PyTorch mediante `PicassciiDecoder.from_pretrained("BNENGL/picasscii")`; el paquete se instala desde el repositorio de Méliès. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 55 ms por bloque de 12 fotogramas en RTX 3090; unas 220 imágenes por segundo; 14 veces tiempo real. En el pipeline en vivo, el modelo de vídeo marca el ritmo, no este decodificador.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de decodificación de latentes de vídeo a capas ASCII. Como referencia de categoría, el decodificador VAE de Wan 2.1 reconstruye píxeles, mientras que picasscii produce capas simbólicas; no se dispone de datos de rendimiento del VAE de Wan 2.1 para comparar directamente.

## Limitaciones y advertencias

- Entrenado únicamente a resolución de latentes 52x30 y sobre las imágenes de LongLive, en su mayoría de estilo anime. Otros checkpoints de Wan 2.1 comparten el espacio latente pero no se probaron.
- En material en vivo, la máscara de figura es menos estable que en las escenas reservadas y puede marcar un elemento de escenario junto a una figura pequeña; la etapa Méliès la suaviza temporalmente.
- Un solo entrenamiento y sin ablaciones, por lo que no se conoce la contribución individual de cada componente.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües.
- La licencia del modelo es MIT, pero los modelos usados para generar y etiquetar los datos de entrenamiento (LongLive, Wan 2.1, Depth Anything V2, UperNet, BiRefNet) tienen sus propias licencias, que deben revisarse para uso comercial.
- Riesgo de alucinación no aplicable en el sentido de NLP, pero sí de artefactos visuales en la máscara de figura y en la coherencia temporal fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BNENGL/picasscii
- Repositorio Méliès: https://github.com/Benedikts-stuff/Melies
- Página de showcase: https://melies-orcin.vercel.app
- LongLive: https://github.com/NVlabs/LongLive
- Depth Anything V2 Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
- UperNet ConvNeXt-Tiny: https://huggingface.co/openmmlab/upernet-convnext-tiny
- BiRefNet: https://huggingface.co/ZhengPeng7/BiRefNet
