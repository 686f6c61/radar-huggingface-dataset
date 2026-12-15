# BitesBytesLab/RealESRGAN-General-x4v3-CoreML

## Resumen

RealESRGAN-General-x4v3-CoreML es una conversión a Core ML del modelo de superresolución de imagen Real-ESRGAN General x4v3 (variantes `realesr-general-x4v3` y `realesr-general-wdn-x4v3`, versión 0.2.5.0) publicado por el usuario BitesBytesLab. El modelo original lo desarrolla el equipo de xinntao (Tencent ARC Lab), y esta conversión lo empaqueta para ejecutarse íntegramente en la Apple Neural Engine (ANE) de dispositivos Apple Silicon con iOS 18 o macOS 15 en adelante.

Se trata de una red SRVGGNetCompact de 1,21 millones de parámetros con 34 convoluciones 3×3, 33 activaciones PReLU y un PixelShuffle(4) final, que realiza un aumento de resolución 4× sobre parches de 256×256 píxeles. La conversión incluye tres presets de Deep Network Interpolation (DNI), todos en FP16 puro, con residencia del 100 % de las operaciones en la ANE y latencias de 16,8 ms por parche en un iPhone 17 Pro (A19 Pro).

Su relevancia radica en que demuestra una conversión endurecida y verificada en dispositivo real, con plegado en FP64 de las escalas 1/255 y ×255 en las convoluciones de entrada y salida, eliminando operaciones de CPU y mejorando la precisión numérica en FP16 entre 2,7 y 5,5 dB en escenas de baja luminosidad y alta frecuencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SRVGGNetCompact (34 Conv2d 3×3 + 33 PReLU + PixelShuffle(4)) |
| Parámetros totales | 1,21 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 256×256) |
| Tipos de cuantización | FP16 puro (sin cuantización; INT8 descartado por corrupción en ANE) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | BSD-3-Clause |
| Formato de pesos | Core ML: `.mlmodelc` precompilado y `.mlpackage` (MLProgram iOS 18+) |

## Arquitectura y entrenamiento

El modelo es una red convolucional compacta de tipo SRVGGNetCompact, no un transformer. Consta de 34 capas `Conv2d` de kernel 3×3, 33 activaciones `PReLU` nativas y una capa final `PixelShuffle(4)` que produce la salida 4×. El checkpoint original pesa 1,21 M de parámetros y proviene de Real-ESRGAN v0.2.5.0, orientado a superresolución general con degradaciones realistas.

La conversión aplica varias técnicas de endurecimiento numérico: plegado exacto en FP64 de `1/255` en `body.0.weight` (que tenía un valor atípico de 69,18, reducido a 0,271) y de `×255` en `body.66.{weight,bias}` (de ~0,04 a 11,11). Esto permite usar `ImageType(RGB, scale=1.0)` y `torch.clamp(out, 0.0, 255.0)`, elimina las operaciones `ios18.mul` e `ios18.cast` en CPU y eleva la residencia en ANE de 72/74 a 71/71 (100 %). Además, se mantiene `nn.PReLU` nativo, que resulta un 27 % más rápido que descomponerlo en `relu(x) - alpha * relu(-x)` (23,5 ms frente a 29,9 ms en ANE de Mac, con 71 operaciones frente a 206). Los tres presets DNI se compilan de forma independiente porque la mezcla en espacio de salida diverge hasta 29,81 dB de la DNI real en espacio de pesos, y porque la interpolación de pesos en tiempo de ejecución provoca compilación en frío en cada cambio.

## Capacidades

- Superresolución de imagen 4× sobre parches de 256×256 píxeles (salida 1024×1024, 1,05 MP por llamada).
- Tres niveles de reducción de ruido mediante presets DNI: `dn=1.0` (reducción fuerte), `dn=0.5` (equilibrado, valor por defecto oficial) y `dn=0.0` (preservación de detalle).
- Inferencia 100 % en Apple Neural Engine (71/71 operaciones en ANE, 0 en GPU, 0 en CPU) en iPhone 17 Pro (A19 Pro).
- Entrada y salida con `ImageType(RGB)` sin copia, compatible con `outputBackings` (tasa de acierto 8/8, 100 %).
- Ejecución en iOS 18+ y macOS 15+ mediante MLProgram.
- No soporta tool calling, agentes, razonamiento ni capacidades multilingües: es un modelo puramente de imagen a imagen.

## Casos de uso

- Mejora de fotos en apps de iOS: integrar el preset `dn=0.5` en una app de edición para ampliar imágenes de usuario 4× en 16,8 ms por parche, aprovechando la residencia total en ANE para no consumir GPU ni CPU.
- Restauración de capturas de pantalla y documentos escaneados: el preset `dn=1.0` reduce ruido en textos de alto contraste; la conversión reporta buena paridad numérica en escenarios de documentos escaneados frente a la mezcla ingenua en espacio de salida.
- Ampliación de miniaturas en galerías: procesar miniaturas de 256×256 a 1024×1024 en lote con `outputBackings` preasignados sobre `IOSurface + Metal` para evitar copias y mantener latencias de ~17 ms.
- Mejora de imágenes de baja luminosidad: el plegado FP64 mejora la precisión entre 2,7 y 5,5 dB en escenas oscuras (`low_light_5%`: 62,93 → 68,40 dB), lo que lo hace adecuado para fotografía nocturna.
- Preservación de detalle en imágenes de alta frecuencia: el preset `dn=0.0` evita el suavizado excesivo en texturas finas y patrones de tablero de ajedrez, donde la DNI real supera a la mezcla en espacio de salida en 29,81 dB.
- Procesado por lotes en servidores Mac Apple Silicon: usar la variante macOS 15+ con latencias ANE de 23,2–25,2 ms por parche para pipelines de aumento de resolución en preproducción.
- Integración en apps de escaneo de documentos: seleccionar el preset según el tipo de escena (documento frente a foto) sin recompilar el modelo, ya que los tres `.mlmodelc` suman solo 7,50 MB y recargan en ~13 ms.

## Benchmarks y rendimiento

Los datos publicados en la model card se centran en rendimiento de ejecución y paridad numérica, no en métricas de calidad tipo PSNR/SSIM sobre datasets estándar.

| Escenario | Preset | Latencia ANE (A19 Pro) | Latencia GPU | Latencia CPU (BNNS) | Recarga en caché | Residencia ANE |
|---|---|---:|---:|---:|---:|---:|
| 256×256 → 1024×1024 | `x4v3` (dn=1.0) | 16,77 ms | 23,94 ms | 56,67 ms | 12,7 ms | 71/71 (100 %) |
| 256×256 → 1024×1024 | `dni05` (dn=0.5) | 16,81 ms | 22,89 ms | 55,86 ms | 13,0 ms | 71/71 (100 %) |
| 256×256 → 1024×1024 | `wdn` (dn=0.0) | 16,83 ms | 22,96 ms | 57,30 ms | 13,8 ms | 71/71 (100 %) |

| Escenario de paridad numérica | Mejora con plegado FP64 |
|---|---:|
| `low_light_5%` | 62,93 → 68,40 dB |
| `checker_2px` | 56,70 → 59,36 dB |
| ANE frente a GPU | 61,5 → 66,9 dB |

| Comparación | Diferencia |
|---|---:|
| Mezcla en espacio de salida frente a DNI real (texto/tablero de alto contraste) | 29,81 dB (máx. 174,6/255) |
| Mezcla en espacio de salida frente a DNI real (documentos escaneados) | 35,40 dB |

En Mac Apple Silicon, la latencia en caliente es de 23,2–25,2 ms en ANE frente a 33,3–34,0 ms en GPU, con residencia 71/71 en ANE.

## Requisitos de hardware

- Residencia en Apple Neural Engine: requiere Apple Silicon con iOS 18+ o macOS 15+ (MLProgram).
- Tamaño por preset: 2,50 MB en `.mlmodelc` y 2,49 MB en `.mlpackage`; los tres presets suman 7,50 MB.
- Memoria en dispositivo: `phys_footprint` pico de 139,1–144,6 MB en iPhone 17 Pro.
- GPU recomendadas: no aplica para ejecución óptima; el modelo está diseñado para ANE. En Mac Apple Silicon funciona en ANE (23,2–25,2 ms) o GPU (33,3–34,0 ms).
- No cabe en GPU de consumo x86 ni es desplegable en vLLM, llama.cpp, Ollama o TGI: es un modelo Core ML exclusivo de la plataforma Apple.
- Compilación en frío: 698,6–769,6 ms por preset en A19 Pro; recarga en caché de 12,7–13,8 ms.
- Throughput estimado: ~60 parches por segundo en ANE de iPhone 17 Pro (16,8 ms por parche de 1,05 MP de salida).

## Comparativa con modelos similares

| Modelo | Parámetros | Escala | Plataforma | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| RealESRGAN-General-x4v3-CoreML (este) | 1,21 M | 4× | Core ML / ANE (iOS 18+, macOS 15+) | BSD-3-Clause | Hugging Face (BitesBytesLab) |
| RealESRGAN-x4plus-CoreML | no disponible en la información | 4× | Core ML | no disponible | no disponible |
| Real-ESRGAN General x4v3 (original PyTorch) | 1,21 M | 4× | PyTorch (GPU/CPU) | BSD-3-Clause | GitHub xinntao/Real-ESRGAN |

Frente a `RealESRGAN-x4plus-CoreML`, la model card indica que este modelo es 8,9× más rápido por píxel de salida (16,8 ms para 1024×1024 frente a 37,4 ms para 512×512). Frente al original en PyTorch, la ventaja es la residencia total en ANE y la ausencia de dependencias de PyTorch en dispositivo, a costa de una entrada fija de 256×256.

## Limitaciones y advertencias

- Modelo exclusivo de Apple: no se puede ejecutar en Linux, Windows ni GPU NVIDIA; requiere Core ML y Apple Silicon.
- Entrada fija de 256×256: las imágenes mayores deben trocearse en parches, con posible aparición de costuras si no se solapan.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, tool calling ni multilingües.
- La cuantización INT8 de las convoluciones 3×3 corrompe la salida en ANE de A19 Pro, por lo que no se recomienda reducir precisión más allá de FP16.
- La interpolación de pesos DNI en tiempo de ejecución no es viable en ANE (provoca compilación en frío); hay que elegir entre los tres presets precompilados.
- La mezcla en espacio de salida de los presets no equivale a la DNI real (divergencias de hasta 29,81 dB), por lo que no debe sustituirse por un blend posterior.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; revisar los términos del modelo original de xinntao.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es 0,0 GB pese a que la model card describe ficheros de 2,5 MB por preset; conviene verificar la integridad de los artefactos antes de producción.
- Riesgo de artefactos en escenas muy degradadas o con ruido extremo, inherente a los modelos de superresolución.

## Enlaces

- Hugging Face: https://huggingface.co/BitesBytesLab/RealESRGAN-General-x4v3-CoreML
- Repositorio original Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
