# 22ppw/manga-reader-coreml-models

## Resumen

MangaReader Core ML Super-Resolution Models es una colección de seis modelos de superresolución de imágenes convertidos a formato Core ML en FP16, publicada por el usuario 22ppw. Su propósito es el reescalado (upscaling) de viñetas de manga e ilustraciones en dispositivos iOS, aprovechando el Apple Neural Engine mediante procesamiento por teselas pequeñas. Los modelos no son entrenados desde cero por el autor, sino conversiones de pesos de terceros (MangaJaNai, IllustrationJaNai y Waifu2x en sus variantes SwinUNet y CUNet) optimizadas para inferencia en el ecosistema Apple.

La colección cubre factores de escala 2x y 4x, con tamaños de entrada que van de 128x128 a 192x192 píxeles y salidas de 256x256 a 768x768. Los pesos son extremadamente ligeros (entre 2,28 MB y 29,47 MB por modelo), lo que los hace aptos para ejecutarse en iPhone y iPad sin requerir hardware dedicado de escritorio. Es relevante para desarrolladores de aplicaciones de lectura de manga que necesiten mejorar la calidad visual de imágenes de baja resolución de forma local y con baja latencia.

La información disponible es escasa: no se detallan arquitecturas internas, datos de entrenamiento ni resultados de benchmarks. La licencia figura como "other", sin aclarar los términos exactos de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de superresolución (SwinUNet, CUNet y variantes MangaJaNai/IllustrationJaNai); detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP16 (Core ML) |
| Idiomas soportados | No aplica (procesamiento de imágenes) |
| Licencia | other (términos no especificados) |
| Formato de pesos | Core ML `.mlpackage.zip` |

Detalle por modelo:

| Modelo | Entrada | Salida | Escala | Tamano |
|---|---|---|---|---|
| MangaJaNai-V1-2x-1600p | 192x192 | 384x384 | 2x | 29,47 MB |
| MangaJaNai-V1-2x-1400p | 192x192 | 384x384 | 2x | 29,47 MB |
| IllustrationJaNai-V3-2x-FDAT-M | 128x128 | 256x256 | 2x | 7,14 MB |
| Waifu2x-SwinUNet-ArtScan-4x | 192x192 | 768x768 | 4x | 7,73 MB |
| Waifu2x-SwinUNet-Art-2x | 192x192 | 384x384 | 2x | 6,76 MB |
| Waifu2x-CUNet-Art-2x | 128x128 | 256x256 | 2x | 2,28 MB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de cada modelo más allá de los nombres, que remiten a familias conocidas de superresolución: SwinUNet (basada en transformers con ventanas desplazadas), CUNet (red convolucional compacta) y las variantes MangaJaNai e IllustrationJaNai, orientadas específicamente a arte de manga e ilustración. Todos los modelos se distribuyen como conversiones Core ML en FP16, con procesamiento por teselas pequeñas (128x128 o 192x192) para adaptarse a las restricciones de memoria del Apple Neural Engine.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento, el uso de técnicas de refinamiento (RLHF, DPO u otras) ni innovaciones técnicas específicas más allá de la propia conversión a Core ML y la estrategia de teselado. El autor no documenta el proceso de conversión ni las herramientas empleadas.

## Capacidades

- Superresolución de imágenes de manga e ilustración con factores de escala 2x y 4x.
- Procesamiento por teselas pequeñas (128x128 o 192x192), adecuado para ejecución en Apple Neural Engine.
- Optimización para iOS mediante formato Core ML en FP16.
- Variantes especializadas: MangaJaNai para páginas de manga, IllustrationJaNai para ilustraciones, Waifu2x para arte y escaneos.
- No incluye generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni otras capacidades más allá del upscaling de imágenes.

## Casos de uso

- Lectura de manga en iOS: la app puede aplicar MangaJaNai-V1-2x sobre cada viñeta o página de baja resolución para mejorar la nitidez en pantallas Retina, aprovechando el Neural Engine y el procesamiento por teselas para mantener la latencia baja.
- Restauración de escaneos de manga antiguos: la variante Waifu2x-SwinUNet-ArtScan-4x permite reescalar escaneos con ruido o compresión a 4x, útil en pipelines de digitalización y archivo.
- Mejora de ilustraciones en visores de arte: IllustrationJaNai-V3-2x-FDAT-M, con solo 7,14 MB, es adecuada para apps de galería que necesiten upscaling ligero en tiempo real sin consumir recursos excesivos.
- Previsualización de miniaturas: Waifu2x-CUNet-Art-2x, el modelo más pequeño (2,28 MB), puede generar miniaturas de mayor calidad en listados y carruseles dentro de la app.
- Integración en apps de terceros para iOS: cualquier lector de cómics o visor de imágenes puede empaquetar estos `.mlpackage` y ejecutarlos localmente, sin depender de servicios en la nube ni enviar contenido del usuario a servidores externos.
- Procesamiento por lotes en dispositivos Apple: dado el reducido tamaño de los pesos, es viable encadenar varios modelos (por ejemplo, 2x y luego 4x) para alcanzar factores mayores en un iPhone o iPad reciente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; al ejecutarse en Core ML sobre Apple Neural Engine, el consumo de memoria es reducido gracias a los pesos de 2,28 a 29,47 MB y al teselado de 128x128 o 192x192.
- GPU recomendadas: Apple Neural Engine de chips A-series y M-series (iPhone, iPad, Mac con Apple Silicon).
- Compatibilidad con GPU de consumo: no está pensado para GPU NVIDIA o AMD; requiere el stack Core ML de Apple.
- Opciones de despliegue: Core ML / Core ML Tools, integración en apps iOS y macOS mediante Vision o Core ML directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Tamano | Formato | Licencia |
|---|---|---|---|---|---|
| MangaReader Core ML (esta coleccion) | Superresolucion manga/ilustracion | 2x / 4x | 2,28–29,47 MB | Core ML FP16 | other |
| Waifu2x (original) | Superresolucion arte | 2x / 4x | No disponible | Diversos (ONNX, etcétera) | No disponible en esta ficha |
| Real-ESRGAN | Superresolucion general | 2x / 4x | Decenas de MB | PyTorch, ONNX | BSD-3-Clause (habitual) |
| SwinIR | Superresolucion general | 2x / 4x | Variable | PyTorch | Apache 2.0 (habitual) |

Los datos de los modelos comparativos no provienen de la información proporcionada y deben verificarse en sus respectivas fichas. La ventaja diferencial de esta colección es su empaquetado nativo para Core ML y su tamaño reducido, orientado a inferencia en dispositivo Apple.

## Limitaciones y advertencias

- La licencia figura como "other" sin especificar condiciones; es imprescindible contactar con el autor o revisar los términos antes de un uso comercial.
- No se documentan sesgos, pero al ser modelos de superresolución pueden introducir artefactos, halos o texturas inventadas en imágenes con ruido o compresión severa.
- Riesgo de alucinación visual: los modelos pueden generar detalles que no existen en la imagen original, especialmente en trazos finos o tramados de manga.
- El procesamiento por teselas pequeñas puede producir costuras visibles entre bloques si no se aplica solapamiento o postprocesado.
- No se especifican los datasets de entrenamiento ni su procedencia, lo que dificulta evaluar la cobertura de estilos artísticos.
- Solo es compatible con el ecosistema Apple (Core ML); no se distribuyen pesos en PyTorch, ONNX ni GGUF.
- No hay información sobre el rendimiento real ni sobre la calidad objetiva (PSNR, SSIM) de los modelos convertidos.

## Enlaces

- Hugging Face: https://huggingface.co/22ppw/manga-reader-coreml-models
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
