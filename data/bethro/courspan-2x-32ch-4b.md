# Bethro/CourSPAN-2x-32ch-4b

## Resumen

CourSPAN-2x-32ch-4b es un modelo de superresolución de imagen 2x especializado en portadas de anime e ilustraciones, desarrollado por Bethro. Problema que resuelve: reescalar imágenes de bajo tamaño al doble de resolución preservando fondos blancos puros, líneas de dibujo y resultado rápido en dispositivos de bajo consumo (móvil y navegador). Su arquitectura es SPAN sobre bloques `Conv3XC` re-parametrizables, con 32 canales, 4 bloques SPAB y fusión de características de 2 tomas (2-tap), terminando en un `PixelShuffle` 2x.

Técnicamente, el modelo tiene 554.542 parámetros en entrenamiento sin plegar que se reducen a 126.668 al plegar la re-parametrización (folding), lo que explica su huella en disco de 275,22 KiB en formato BloodSR `.bsr` v1 (FP16 zone-aligned en tramos de 16 KiB). Se distribuye en cuatro artefactos: dos checkpoints `safetensors` (F32 EMA) entrenados en dos fases y dos binarios `.bsr` equivalentes; los de etapa 2 son los recomendados por el autor.

Es relevante ahora porque demuestra que la re-parametrización tipo RepVGG aplicada a redes SPAN y la conversión a pesos reducidos (BloodSR) permiten superresolución de calidad superior al baseline HFA2k SPAN con aproximadamente 3 veces menos tamaño y entre 2,69 y 2,84 veces menos latencia, con 55,5 % menos VRAM de activaciones, y con una paridad FP32/FP16 de 72,66 dB de PSNR. Además, preserva blancos puros de fondo dentro de ~1 unidad RGB sin el oscurecimiento típico de modelos genéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SPAN sobre bloques re-parametrizables Conv3XC + activación SiLU + atención `(o3 + x) * (sigmoid(o3) - 0.5)`; fusión 2-tap `conv_cat([conv_1, conv_2])`; salida con PixelShuffle 2x |
| Parametros totales | 554.542 sin plegar (entrenamiento); 126.668 plegados (inferencia) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; sin ventana de contexto textual). Procesa parches de imagen; las pruebas usan una entrada de 225×298 a 450×596 |
| Tipos de cuantizacion | FP32 EMA (safetensors) y FP16 (`.bsr` v1, zone-aligned de 16 KiB); modo de conversión `o8` |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; el dominio es imagen de anime) |
| Licencia | MIT |
| Formato de pesos | `.safetensors` (F32 EMA sin plegar) y `.bsr` v1 (FP16, BloodSR) |

Artefactos publicados:

| Fichero | Etapa / paso | Formato | Tamano | SHA-256 | Notas |
|---|---|---|---|---|---|
| `courspan_32ch_4b_2tap_s2.safetensors` | Etapa 2 / 4.000 | Unfolded F32 EMA | 2,13 MiB | `505fb903baa146de7104475f85803145e79bb983885478200019d7d47bb8356c` | Recomendado; VGG19 + LDL + UNet GAN |
| `courspan_32ch_4b_2tap_s2.bsr` | Etapa 2 / 4.000 | BloodSR v1 FP16 | 275,22 KiB | `68e59c40ef4905725c6d9d19796d62e99fd1be3565e51cffdaf6febc21492748` | Recomendado; Vulkan/WebGPU/CPU |
| `courspan_32ch_4b_2tap_s1.safetensors` | Etapa 1 / 20.000 | Unfolded F32 EMA | 2,13 MiB | `3342a2b5b5c60d276e02f1420b882a8bd72c941afc14cb6c4de418e736940f46` | Pretrain de alto PSNR (Charbonnier + Sobel + FFT) |
| `courspan_32ch_4b_2tap_s1.bsr` | Etapa 1 / 20.000 | BloodSR v1 FP16 | 275,22 KiB | `e5904893d0c396b6ab865887fb508a6b7a57d2c98ee106a0c16ea60e307fcad5` | Referencia de alto PSNR |

## Arquitectura y entrenamiento

La red sigue el backbone SPAN con bloques re-parametrizables `Conv3XC` (34 + 2 ramas de identidad y 2-tap) más activación SiLU y una atención multiplicativa `(o3 + x) * (sigmoid(o3) - 0.5)`. Cuenta con 32 canales de características, 4 bloques SPAB, fusión `conv_cat([conv_1, conv_2])` y una capa `PixelShuffle` de escala 2. Gracias a la re-parametrización, los pesos de entrenamiento (554.542 parámetros) colapsan a 126.668 parámetros en inferencia sin pérdida apreciable: el error de plegado en `float64` es de 1,11e-15 (5,96e-7 en FP32) y la paridad FP32/FP16 plegada de la etapa 2 alcanza 72,66 dB de PSNR con una diferencia máxima de píxel de 0,30/255.

El entrenamiento se organiza en dos etapas. La etapa 1 (20.000 pasos) es un pretrain de alto PSNR con pérdida Charbonnier más términos Sobel (bordes) y FFT (frecuencia); el resultado es el checkpoint S1. La etapa 2 (4.000 pasos) aplica una pérdida VGG19 + LDL + discriminador UNet GAN para afinar textura y nitidez; es la versión recomendada (S2). No se especifican en la ficha el número de imágenes, la resolución de entrenamiento ni la composición exacta del dataset. Para usar el modelo, la normalización es `x = rgb8 / 255 - [0.4488, 0.4371, 0.4040]` y se revierte al final con un clamp en [0, 1]. La conversión de `.safetensors` a `.bsr` se realiza con el CLI `bsr_convert` en modo `o8`.

## Capacidades

- Superresolución de imagen 2x (`225×298 → 450×596` y tamaños equivalentes) sobre ilustraciones y portadas de anime.
- Especialización en líneas de dibujo y texturas planas propias del anime, preservando blancos puros (reducción de ~1 unidad RGB respecto a la entrada frente a una degradación típica de 26,10 % en el baseline).
- Atención a los bordes y frecuencias gracias a los términos Sobel y FFT en el pretrain y la pérdida perceptual/GAN en la etapa 2.
- Ejecución en dispositivos de bajo consumo: 275,22 KiB de pesos FP16 y 17,43 MB de VRAM total en Vulkan, con 4 búferes físicos.
- Soporte de backend BloodSR en Vulkan, WebGPU y CPU; paridad CPU/Vulkan de 1 LSB máximo y 0 NaN.
- Entrada de imagen RGB en `uint8` normalizada por canal; salida RGB `uint8` con clamp.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes, audio ni visión semántica.

## Casos de uso

- Ampliación de portadas de manga/anime en catálogos web: el modelo duplica la resolución de miniaturas 225×298 a 450×596 en ~225-237 ms medianos en Vulkan, lo que permite generar versiones de calidad para fichas de catálogo sin procesos offline ni reentrenamiento.
- Reescalado en navegador mediante WebGPU: los pesos de 275,22 KiB y las activaciones de 17,43 MB caben en la memoria de un móvil o de una tarjeta integrada; la superresolución se puede hacer en cliente mientras el usuario lee la ficha del cómic.
- Aplicación móvil de lectura de viñetas: el runtime BloodSR con 4 búferes físicos puede ejecutarse intersticialmente entre páginas; su preservación de blancos evita pérdida de contraste en fondos y bocadillos.
- Pipeline de restauración de fondos y portadas en editoriales: la baja degradación de blancos (de 26,10 % de entrada a 0,02 % en el baseline y 23,49 % en S2) permite sustituir fondos y reescalar sin retoque manual posterior.
- Herramienta de mejora de escaneos a baja resolución en producción editorial: el checkpoint S1 ofrece el mayor PSNR para entradas borrosas; S2 se usa cuando se prioriza textura.
- Demostración de re-parametrización en recursos educativos: el par de checkpoints (F32 sin plegar y `.bsr` FP16 plegado) sirve para enseñar plegado Conv3XC y verificar paridad numérica con `bsr_convert`.

## Benchmarks y rendimiento

Medido en Vulkan en host (`bloodsr_cli_host --bench --backend vk`, mediana de 3 pruebas de 10 ejecuciones tras 5 calentamientos) sobre una portada de anime WebP de 225×298 a 450×596 (`val_mal/04_mal_35247`):

| Modelo | Tamano `.bsr` | Latencia mediana en caliente | Aceleracion | Arena de activaciones | VRAM total | Bufers fisicos | Pixeles blanco puro (`255,255,255`) |
|---|---|---|---|---|---|---|---|
| `span_o8_f16.bsr` (baseline HFA2k) | 835,16 KiB | 638,04 ms | 1,00x | 38,62 MB | 39,46 MB | 6 | 0,02 % (entrada: 26,10 %) |
| CourSPAN S1 | 275,22 KiB | 224,73 ms | 2,84x | 17,17 MB | 17,43 MB | 4 | 24,65 % |
| CourSPAN S2 | 275,22 KiB | 237,27 ms | 2,69x | 17,17 MB | 17,43 MB | 4 | 23,49 % |

Notas: el baseline HFA2k SPAN tiene un tamaño 3,03 veces mayor (835,16 KiB frente a 275,22 KiB) y 55,5 % más de VRAM de activaciones; CourSPAN consigue entre 2,69 y 2,84 veces menos latencia.

Paridad numérica publicada:
- Error de plegado `Conv3XC` en `float64`: 1,11e-15 (5,96e-7 en FP32).
- Paridad FP32/FP16 plegada S2: 72,66 dB de PSNR y diferencia máxima de píxel 0,30/255.
- Paridad CPU/Vulkan `.bsr`: 1 LSB máximo y 0 NaN.

## Requisitos de hardware

- VRAM para inferencia: 17,43 MB totales en Vulkan (17,17 MB de arena de activaciones) a 450×596; el baseline HFA2k necesita 39,46 MB.
- GPU recomendadas: cualquier GPU con Vulkan compatible (portátiles e integradas incluidas); también WebGPU en navegador o CPU. No requiere A100, H100 ni RTX 4090.
- Consumer GPU: cabe con holgura en cualquier GPU consumer con soporte de Vulkan, incluida una iGPU con ~64 MB de VRAM libre.
- Tamaño en disco: 275,22 KiB para el binario `.bsr`; 2,13 MiB para el `.safetensors` sin plegar.
- Despliegue: BloodSR (backend Vulkan, WebGPU o CPU) mediante `bloodsr_cli_host` y `bsr_convert`; los `.safetensors` se pueden cargar en PyTorch/otras runtimes que soporten la arquitectura SPAN de 32 canales y 4 bloques.
- Latencia medida: 224,73 ms (S1) y 237,27 ms (S2) en Vulkan sobre 225×298 → 450×596; el throughput exacto en otras GPUs no está disponible.
- No hay soporte oficial para llama.cpp, vLLM ni Ollama, ya que no es un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto / entrada | Rendimiento (latencia, 225×298 → 450×596) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CourSPAN-2x-32ch-4b S2 | 126.668 (plegados) | 275,22 KiB `.bsr` | Imagen 2x; 225×298 en pruebas | 237,27 ms; 17,43 MB VRAM | MIT | Hugging Face (Bethro) |
| HFA2k SPAN (`span_o8_f16.bsr`) | No disponible | 835,16 KiB `.bsr` | Imagen 2x; 225×298 en pruebas | 638,04 ms; 39,46 MB VRAM | No disponible | BloodSR / HFA2k |
| HFA2k SPAN S1 | No disponible | 275,22 KiB `.bsr` | Imagen 2x; 225×298 en pruebas | 224,73 ms; 17,43 MB VRAM | MIT | Hugging Face (Bethro) |
| Otros modelos de superresolución anime (p. ej. Real-ESRGAN, waifu2x) | No disponible en la ficha | No disponible | Imagen 2x/4x | No comparados en la fuente | No disponible | No evaluados en la fuente |

## Limitaciones y advertencias

- Dominio restringido: entrenado para portadas e ilustraciones de anime; el comportamiento en fotografía, imágenes médicas o satelitales no está documentado.
- Solo escala 2x: no incluye variantes 3x/4x; para otros factores hay que componer múltiples pasadas o redimensionar.
- Entrada de anchura/altura debe cumplir las restricciones de `PixelShuffle` 2x (dimensiones pares recomendadas); no se documentan manejadores de padding.
- Sesgos de dominio: el énfasis en preservar blancos evita oscurecer fondos puros, pero puede reducir el detalle en altas luces si la imagen original no tiene blancos reales; los porcentajes de blanco puro en salida (24,65 % S1, 23,49 % S2) difieren de la entrada (26,10 %).
- El modelo no tiene salida de incertidumbre ni detección de artefactos: puede generar líneas inventadas en zonas muy comprimidas o con JPEG agresivo.
- No es un modelo de lenguaje: no hay prompt, tool calling ni razonamiento; los metadatos de "idiomas" no aplican.
- Licencia MIT para pesos, configuración y metodología; los pesos se pueden usar comercialmente. La ficha indica que no se distribuyen imágenes con derechos de autor del dataset, por lo que la responsabilidad sobre entrenamiento con datos de terceros recae en quien reutilice el checkpoints.
- En producción conviene fijar la normalización por canal (`[0.4488, 0.4371, 0.4040]`) y el modo de conversión `o8`, y verificar los hashes SHA-256; no hay versión cuantizada a 8 bits ni soporte de tamaños superiores a los probados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bethro/CourSPAN-2x-32ch-4b
- Repositorio BloodSR (herramienta y CLI): https://github.com/bethropolis/bloodsr
- Documentación no disponible en la ficha: paper, demo y blog del autor no enlazados.
