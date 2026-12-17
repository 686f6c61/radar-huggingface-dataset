# BitesBytesLab/SAM2.1-Hiera-Tiny-CoreML

## Resumen

SAM2.1-Hiera-Tiny-CoreML es una exportación a Core ML del modelo `facebook/sam2.1-hiera-tiny` de Meta FAIR, realizada por BitesBytesLab. Se trata de un modelo de segmentación de imágenes interactiva (pipeline `mask-generation`) convertido al formato `MLProgram` de Core ML para su ejecución en Apple Silicon con iOS 18 o macOS 15 en adelante, aprovechando la GPU Metal y la Apple Neural Engine.

El modelo base tiene 38,96 millones de parámetros totales (31,44 millones corresponden al codificador de imagen). La exportación reorganiza el grafo original en una arquitectura estática de dos modelos: un codificador de imagen que se ejecuta una vez por imagen a 1024×1024 y un decodificador conjunto de prompt y máscara que se ejecuta en cada interacción del usuario. Se ofrecen dos variantes del codificador (FP16 puro de 67,25 MB y mixta FP16+LUT8 de 49,90 MB) que comparten el mismo decodificador FP16 de 12,72 MB.

La relevancia de esta ficha reside en que documenta una conversión técnicamente endurecida frente a la exportación dinámica heredada (`apple/coreml-sam2.1-tiny`), con formas 100 % estáticas, atención escalada nativa de iOS 18 y cuantización selectiva LUT8 en las capas MLP profundas, lo que reduce el tamaño un 22 % sin pérdida medible en las características de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiera (transformer jerárquico) para el codificador de imagen; PromptEncoder + MaskDecoder estáticos para el decodificador; exportado como Core ML `MLProgram` |
| Parametros totales | 38,96 M (31,44 M en el codificador de imagen; 4,22 M en el decodificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen fija a 1024×1024 RGB) |
| Tipos de cuantizacion | FP16; mixta FP16 + palettization LUT8 con agrupación por canal `g=32` (K-Means) en las 18 capas lineales MLP de `blk 3..11` |
| Idiomas soportados | no disponible (modelo de segmentación de imágenes, sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML: `.mlmodelc` (precompilado) y `.mlpackage` (sin compilar) |

## Arquitectura y entrenamiento

El modelo base `facebook/sam2.1-hiera-tiny` emplea un codificador de imagen Hiera, un transformer jerárquico con particionado de ventanas, que procesa la imagen a 1024×1024 píxeles y produce tres mapas de características en `FLOAT16` (8,39 MB en total). El decodificador combina el `PromptEncoder` (unos 6 000 parámetros) y el `MaskDecoder` (4,21 M de parámetros) en un único paso interactivo de forma estática.

La conversión introduce varias decisiones técnicas destacables. En primer lugar, se eliminan todas las formas dinámicas: el decodificador usa 16 ranuras estáticas de prompt (`MAX_PROMPTS = 16`) y una máscara `token_key_mask` de 44 bytes en `FLOAT16` que anula las ranuras no usadas con `-10000.0`, de modo que `exp(-10000) == 0` en FP16 y el resultado es matemáticamente equivalente a un número dinámico exacto de prompts sin excepciones del runtime E5RT. En segundo lugar, se precalcula en FP32 el `pos_embed` bicúbico de Hiera para la rejilla de 256×256 parches y se pliega como constante, eliminando la aproximación bicúbico-a-bilineal. En tercer lugar, la normalización ImageNet por canal (`mean = [0.485, 0.456, 0.406]`, `std = [0.229, 0.224, 0.225]`) se aplica dentro del grafo en lugar de usar un escalar único aproximado.

Otras optimizaciones incluyen la sustitución de las 15 capas GELU por un compuesto exacto `ane_gelu` sin desbordamiento, la conversión de las dos `ConvTranspose2d(k=2, s=2)` en `Conv2d 1×1 + pixel_shuffle(2)` con una diferencia máxima de 5,96e-7 frente a PyTorch, y el uso de `ios18.scaled_dot_product_attention` nativo (12 operaciones en el codificador, 3 sin máscara en el decodificador). El `model.mil` compilado verifica 0 `inf/nan`, 0 `gelu`, 0 `silu` y 0 `conv_transpose` en las tres variantes. La variante mixta aplica LUT8 solo a las capas MLP profundas `blk 3..11`, manteniendo en FP16 los bloques de alta resolución `blk 0..2`, toda la atención, `PatchEmbed`, `Neck`, `conv_s0/s1` y el decodificador completo.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Segmentación interactiva de imágenes a partir de prompts de punto, caja o máscara, con hasta 16 prompts estáticos simultáneos.
- Generación de máscaras de segmentación (`mask-generation`) sobre imágenes RGB de 1024×1024.
- Ejecución en Apple Silicon (iOS 18+ / macOS 15+) mediante Core ML `MLProgram`, con aceleración en GPU Metal y Apple Neural Engine.
- Dos niveles de precisión intercambiables en el codificador (FP16 puro y mixta FP16+LUT8) que comparten el mismo decodificador.
- Atención escalada nativa de iOS 18 (`ios18.scaled_dot_product_attention`) fusionada en el grafo.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al ser un modelo exclusivamente de visión.

## Casos de uso

- Edición fotográfica en iOS: el modelo permite seleccionar objetos con un toque o un trazo y generar máscaras precisas en la app, aprovechando la ejecución local en la Neural Engine sin enviar imágenes a la nube.
- Recorte y eliminación de fondos en apps de consumo: el decodificador estático de 12,72 MB responde en cada interacción del usuario con un coste de carga bajo (715 ms en la variante mixta), lo que hace viable la edición interactiva en tiempo real.
- Anotación asistida en herramientas de etiquetado: los 16 slots de prompt permiten pasar varios puntos o cajas en una sola inferencia, acelerando la creación de máscaras de entrenamiento para otros modelos.
- Segmentación en dispositivos con privacidad por diseño: al ejecutarse íntegramente en local en iOS 18 o macOS 15, es adecuado para aplicaciones médicas o de documentación donde no se pueden subir imágenes a servidores externos.
- Automatización de flujos de visión en macOS: el codificador se ejecuta una vez por imagen y cachea 8,39 MB de características, por lo que se puede reutilizar para múltiples consultas sobre la misma imagen en pipelines de análisis.
- Prototipado de segmentación en Apple Silicon para investigación: la variante FP16 puro ofrece 43–62 dB de SNR en características y 0,988–1,000 de mIoU, adecuada para validar resultados antes de integrar la variante mixta más ligera.

## Benchmarks y rendimiento

Los datos de rendimiento disponibles provienen de la model card del autor y se refieren a métricas de fidelidad de la conversión, no a benchmarks estándar de segmentación sobre datasets públicos.

| Metrica | FP16 puro | Mixta FP16+LUT8 |
|---|---|---|
| Tamano total (codificador + decodificador) | 79,97 MB | 62,62 MB (-22 %) |
| SNR de caracteristicas | 43-62 dB | 0,0 dB de perdida en `feats_s0/s1` |
| mIoU | 0,988-1,000 | 0,985-0,994 (box mIoU) |
| Tiempo de carga | no disponible | 715 ms |
| Latencia en GPU | no disponible | ~159 ms (sin penalizacion) |

No se han publicado resultados de benchmarks estándar (por ejemplo, sobre SA-1B o COCO) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 0,1 GB y el codificador FP16 ocupa 67,25 MB en disco, por lo que la huella en memoria es reducida.
- GPU recomendadas: Apple Silicon con iOS 18+ o macOS 15+ (GPU Metal y Apple Neural Engine); no se especifican modelos concretos de chip.
- Cabe en hardware de consumo Apple: sí, al estar diseñado para iPhone, iPad y Mac con Apple Silicon.
- Opciones de despliegue: Core ML (`MLProgram`) en iOS 18+ y macOS 15+; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: ~159 ms de latencia en GPU para la variante mixta y 715 ms de carga; no se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM2.1-Hiera-Tiny-CoreML (este) | 38,96 M | Imagen 1024×1024 | mIoU 0,985-1,000; latencia ~159 ms (mixta) | Apache 2.0 | Hugging Face, Core ML |
| `facebook/sam2.1-hiera-tiny` | 38,96 M | Imagen 1024×1024 | no disponible | Apache 2.0 | Hugging Face, PyTorch |
| `apple/coreml-sam2.1-tiny` | no disponible | Dinámica (3 modelos) | no disponible | no disponible | Hugging Face, Core ML |

La diferencia principal frente a `apple/coreml-sam2.1-tiny` es la arquitectura de dos modelos con formas 100 % estáticas frente a la exportación dinámica de tres modelos, lo que elimina excepciones del runtime E5RT y reduce el número de sesiones `MLModel`.

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no procesa texto ni tiene capacidades de generación o razonamiento lingüístico.
- Requiere iOS 18+ o macOS 15+ para el formato `MLProgram`; no es ejecutable en versiones anteriores ni en plataformas no Apple.
- La variante mixta FP16+LUT8 introduce una pérdida de precisión en las capas MLP profundas (`blk 3..11`), con mIoU de caja de 0,985–0,994 frente a 0,988–1,000 de la variante FP16 puro; para aplicaciones que exijan máxima fidelidad conviene usar FP16 puro.
- No se han publicado datos sobre sesgos, tasas de alucinación ni comportamiento en dominios específicos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `facebook/sam2.1-hiera-tiny`.
- El repositorio tiene 19 descargas y 0 likes, por lo que la validación comunitaria es escasa.
- No se dispone de información sobre el dataset de entrenamiento ni sobre el número de tokens, lo que limita la evaluación de riesgos de generalización.

## Enlaces

- Hugging Face: https://huggingface.co/BitesBytesLab/SAM2.1-Hiera-Tiny-CoreML
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Exportación heredada: https://huggingface.co/apple/coreml-sam2.1-tiny
- Paper de referencia: https://arxiv.org/abs/2408.00714
