# ilintar/direct3d-v3-gguf

## Resumen

Direct3D-V3-1.1 GGUF es una conversión a formato GGUF de los pesos del modelo Direct3D-V3-1.1, un sistema de reconstrucción 3D a partir de una sola imagen RGB (image-to-3D) desarrollado originalmente por el autor wushuang98. Esta versión, publicada por el usuario ilintar, empaqueta los transformadores de forma (shape transformers) en tres resoluciones de vóxeles dispersos (512³, 1024³ y 1536³) junto con el codificador de imagen DINOv3 ViT-H/16+, todo en precisión F16, para su uso con el motor trellis.cpp (versión 0.9.0 o superior).

El modelo resuelve el problema de generar mallas 3D con texturas PBR a partir de una única fotografía, mediante una arquitectura de difusión (Diffusion Transformer, DiT) que opera sobre vóxeles dispersos. La cascada de resoluciones permite un refinamiento progresivo: primero una reconstrucción gruesa a 512³ y después refinamientos a 1024³ y 1536³. Es relevante porque permite ejecutar un pipeline de generación 3D de alta resolución en entornos locales mediante el formato GGUF, sin depender de infraestructura en la nube.

El repositorio ocupa 10,8 GB e incluye cuatro archivos GGUF. No se dispone de información sobre el número de parámetros, la longitud de contexto (no aplica a un modelo de imagen) ni los idiomas soportados. La licencia de los pesos de Direct3D-V3-1.1 es MIT, mientras que el codificador DINOv3 queda sujeto a la licencia de Meta para DINOv3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) sobre vóxeles dispersos, con codificador de imagen DINOv3 ViT-H/16+ |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo image-to-3D, no lingüístico) |
| Tipos de cuantizacion | F16 (única precisión publicada en este repo) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | MIT (pesos Direct3D-V3-1.1); DINOv3 sujeto a licencia de Meta |
| Formato de pesos | GGUF / GGML |

## Arquitectura y entrenamiento

El modelo se compone de dos bloques principales. Por un lado, un codificador de imagen DINOv3 ViT-H/16+ (procedente de `timm/vit_huge_plus_patch16_dinov3.lvd1689m`) que extrae características de la imagen de entrada a partir de las capas 4, 8, 16 y 32, proyectándolas a una dimensión de 5120. Por otro, tres transformadores de difusión (DiT) que operan sobre vóxeles dispersos con profundidad 22 y un decodificador de dimensión C_dec=4, correspondientes a las resoluciones 512³, 1024³ y 1536³.

La generación sigue un esquema en cascada: una primera etapa gruesa a 512³ produce una malla inicial, que puede refinarse sucesivamente a 1024³ y 1536³. El pipeline completo, tal como se describe en la model card, encadena una reconstrucción coarse de TRELLIS.2 a resolución 512 con el modelo Direct3D-V3 y finaliza con el texturizado PBR de TRELLIS.2 para producir un GLB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Reconstrucción 3D a partir de una única imagen RGB (image-to-3D).
- Generación de mallas con refinamiento en cascada a 512³, 1024³ y 1536³.
- Texturizado PBR mediante integración con el pipeline de TRELLIS.2 (requiere `shape_enc.gguf`).
- Refinamiento de mallas gruesas previamente alineadas (`--coarse-mesh`).
- Modo "clay" (sin textura) mediante el flag `--no-texture`.
- Extracción de características visuales mediante DINOv3 ViT-H/16+.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües por tratarse de un modelo no lingüístico.

## Casos de uso

- Digitalización de objetos físicos: a partir de una fotografía se genera una malla 3D texturizada en formato GLB, útil para catalogar productos o piezas de museo sin escáner 3D dedicado.
- Prototipado en videojuegos: generación rápida de assets 3D con texturas PBR a resolución 1536³ para incorporar directamente en motores como Unity o Unreal.
- Comercio electrónico: creación de modelos 3D de productos a partir de imágenes de catálogo para vistas interactivas o realidad aumentada.
- Impresión 3D: exportación de mallas en modo clay (`--no-texture`) para validar geometría antes de imprimir.
- Diseño industrial y arquitectura: refinamiento iterativo de bocetos o mallas gruesas existentes mediante la cascada 512³ → 1024³ → 1536³.
- Investigación en visión por computador: banco de pruebas local para estudiar la generación 3D con DiT sobre vóxeles dispersos usando trellis.cpp.
- Flujos offline y de privacidad: al ejecutarse con trellis.cpp en local, permite procesar imágenes sensibles sin enviarlas a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 10,8 GB; los cuatro archivos GGUF suman aproximadamente 10,8 GB en F16 (DINOv3: 1,68 GB; cada DiT: 3,04 GB).
- Para cargar la cascada completa (codificador + tres DiT) se necesita VRAM o memoria unificada suficiente para alojar los pesos en F16; el refinamiento puede hacerse por etapas para reducir el pico de memoria.
- GPU recomendadas: no disponible de forma explícita; por el tamaño de los pesos, se requiere una GPU con al menos 12-16 GB de VRAM para una etapa individual y más para la cascada completa.
- No se confirma que quepa en GPU de consumo; depende de la etapa cargada y del backend de trellis.cpp.
- Despliegue mediante trellis.cpp (v0.9.0+) con la CLI `trellis-cli`; requiere además los archivos de `ilintar/trellis2-gguf` en el mismo directorio `--models`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Resoluciones | Formato | Licencia |
|---|---|---|---|---|
| Direct3D-V3-1.1 GGUF (este) | DiT sobre vóxeles dispersos + DINOv3 | 512³ / 1024³ / 1536³ | GGUF (F16) | MIT (pesos); DINOv3 con licencia de Meta |
| Direct3D-V3-1.1 original (wushuang98) | DiT sobre vóxeles dispersos | 512³ / 1024³ / 1536³ | pesos originales (no GGUF) | MIT |
| TRELLIS.2 (ilintar/trellis2-gguf) | Pipeline 3D complementario | res-512 coarse | GGUF | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo no lingüístico: no procesa texto ni mantiene conversaciones; las etiquetas de idioma no aplican.
- Solo se publican pesos en F16; no hay cuantizaciones de menor precisión (Q8, Q4, etc.) en este repositorio, lo que limita el despliegue en hardware modesto.
- Dependencia estricta de trellis.cpp v0.9.0+ y de los archivos de `ilintar/trellis2-gguf`, incluido `shape_enc.gguf` para el texturizado PBR.
- La licencia MIT cubre los pesos de Direct3D-V3-1.1, pero el codificador DINOv3 ViT-H/16+ está sujeto a la licencia de Meta para DINOv3; es necesario revisarla antes de un uso comercial.
- No se dispone de información sobre sesgos, tasa de alucinación geométrica ni limitaciones de generalización del modelo.
- Al ser una conversión de pesos de terceros, la fidelidad respecto al modelo original no está verificada con benchmarks en la información disponible.
- El refinamiento a 1536³ incrementa el coste computacional y de memoria; conviene validar la calidad a resoluciones menores antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ilintar/direct3d-v3-gguf
- Modelo original Direct3D-V3-1.1: https://huggingface.co/wushuang98/Direct3D-V3-1.1
- Codificador DINOv3 ViT-H/16+: https://huggingface.co/timm/vit_huge_plus_patch16_dinov3.lvd1689m
- Motor trellis.cpp: https://github.com/pwilkin/trellis.cpp
- Pesos complementarios TRELLIS.2 GGUF: https://huggingface.co/ilintar/trellis2-gguf
