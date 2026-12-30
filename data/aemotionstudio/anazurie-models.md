# AEmotionStudio/anazurie-models

## Resumen

Anazurie-models es un repositorio espejo mantenido por AEmotionStudio que agrupa copias de los modelos utilizados por el proyecto Anazurie. No se trata de un único modelo, sino de una colección de 33 carpetas con modelos de terceros (segmentación de imagen, reconstrucción 3D, generación de texturas, motion capture, generación de imagen, codificación de texto, entre otros) que se conservan para garantizar que el proyecto siga funcionando aunque las páginas originales desaparezcan o cambien.

El repositorio ocupa 151,2 GB y combina formatos ONNX y safetensors. Cada carpeta mantiene su licencia original, que puede ir desde MIT o Apache-2.0 hasta licencias no comerciales (FLUX Non-Commercial License v2.1, Qwen Research License, CC BY-NC 4.0, NVIDIA Open Model License). No es, por tanto, un modelo entrenado por AEmotionStudio ni una release con pesos nuevos: es un archivo de dependencias con implicaciones legales y técnicas específicas.

Es relevante para desarrolladores que necesiten reproducir pipelines de Anazurie o que quieran disponer de copias estables de modelos 3D y de imagen que a menudo se publican, se modifican o se retiran de Hugging Face. Su uso en producción exige revisar la licencia de cada subcarpeta individualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio agregado con modelos heterogéneos: transformers, difusión, encoders de visión, modelos 3D y de motion) |
| Parametros totales | no disponible (varía por carpeta; incluye modelos de 0,6B hasta 9B, como FLUX.2 klein base 9B, Qwen-Image 2.1, TRELLIS.2-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en general; la carpeta `hi3d` se ofrece reducida a INT8; el resto en formatos originales (safetensors/ONNX) |
| Idiomas soportados | no disponible |
| Licencia | varias, según carpeta (`several-see-each-folder`); ver LICENSES.md |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El repositorio no tiene una arquitectura propia: es una colección de checkpoints de terceros. Las carpetas cubren varias familias técnicas. Por un lado, modelos de segmentación y visión como BiRefNet, BiRefNet-V2 (pesos DIS5K), BEN3, DINOv3, DINOv2 ViT-L/14, GeoSAM2, Face Parsing (SegFormer-B2) y MediaPipe Face Landmarker en ONNX. Por otro, modelos 3D y de reconstrucción como TRELLIS.2, Pixal3D, Direct3D-V3, VecShape, Hi3D, LATO.2, SkinTokens, HairDeck, GeoSAM2 y Dora-VAE 1.1. También incluye modelos de mo-cap y animación como MoCapAnything V2, Kimodo-SOMA-RP v1.2, Mesh2Motion y los text encoders de HY-Motion (Qwen3-8B y CLIP).

Además hay modelos generativos de imagen (FLUX.2 klein 4B, FLUX.2 klein base 9B con UltraTex, Qwen-Image 2.1 y MOSS-Image), un modelo de partes semánticas (PartLLM), el modelo UniMate y su encoder FLAN-T5 base, y los text encoders pequeños para Kimodo (Qwen3-Embedding-0.6B con adaptador). No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO, ya que no se entrenó ningún modelo en este repositorio. El autor indica que los archivos son copias sin modificar salvo donde una carpeta incluya un archivo NOTICE.

## Capacidades

- Segmentación de imagen y recorte de objetos de alta calidad (BiRefNet, BiRefNet-V2, BEN3, GeoSAM2).
- Extracción de características visuales y embeddings (DINOv3, DINOv2 ViT-L/14).
- Reconstrucción y generación 3D a partir de una o varias imágenes (TRELLIS.2-4B, Pixal3D, Direct3D-V3, VecShape, Hi3D en INT8).
- Generación de texturas para mallas 3D (UltraTex sobre FLUX.2 klein base 9B).
- Generación de imagen de propósito general (Qwen-Image 2.1, MOSS-Image, FLUX.2 klein 4B).
- Captura de movimiento y animación a partir de vídeo (MoCapAnything V2, Kimodo-SOMA-RP v1.2, Mesh2Motion).
- Segmentación de partes semánticas de objetos (PartLLM) y modelado de cabello (HairDeck, SkinTokens).
- Tokenización facial y rigging basado en ICT-FaceKit Light y MediaPipe Face Landmarker.
- Encoders de texto para condicionamiento multimodal (Qwen3-8B, CLIP, T5 base, FLAN-T5 base, Qwen3-Embedding-0.6B con adaptador Kimodo).
- Segmentación facial por píxel (Face Parsing, SegFormer-B2).

## Casos de uso

- Reconstrucción 3D de productos a partir de fotos: usando TRELLIS.2-4B o Pixal3D se genera una malla 3D texturizada a partir de una única imagen, adecuada para catálogos de e-commerce que quieran ofrecer vistas 360 grados.
- Generación automática de texturas: UltraTex sobre FLUX.2 klein base 9B permite producir texturas de alta resolución para mallas existentes, útil en pipelines de videojuegos o de diseño de producto donde el artista solo aporta una geometría sin textura.
- Segmentación de primer plano para edición y vídeo: BiRefNet y BiRefNet-V2 permiten generar máscaras de recorte limpias en pipelines de postproducción, cambio de fondo o generación de thumbnails.
- Captura de movimiento sin hardware especializado: MoCapAnything V2 y Kimodo-SOMA-RP v1.2 extraen animaciones de personajes a partir de vídeo consumido en GPU, útil para prototipado de animación en estudios pequeños.
- Rigging y animación facial: la combinación de MediaPipe Face Landmarker, ICT-FaceKit Light y Face Parsing permite construir visemas y blendshapes faciales para avatares en tiempo real.
- Segmentación semántica de partes para alimentar etiquetado: PartLLM descompone objetos en partes (ruedas, puertas, asas) y facilita flujos de anotación automática de datasets 3D.
- Generación de imagen condicionada para concept art: FLUX.2 klein 4B (Apache-2.0) o MOSS-Image (Apache-2.0) permiten integrar generación de imagen en productos que necesiten licencias permisivas.
- Generación de cabello con nube de puntos: HairDeck con Dora-VAE 1.1 cubre un nicho específico de modelado de cabello en personajes 3D.
- Análisis de imágenes con encoders reutilizables: DINOv3 y DINOv2 ViT-L/14 sirven como backbone para clasificación, recuperación visual o clustering.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma consolidada; depende de la carpeta. Como referencia por tamaño, modelos de 0,6B–1B pueden ejecutarse en 4–8 GB de VRAM en FP16, los de 4B en torno a 8–16 GB, y los de 9B (FLUX.2 klein base 9B) en torno a 18–24 GB en FP16 o 10–14 GB con cuantización a 8 bits.
- GPU recomendadas: A100 40/80 GB o H100 para los modelos más grandes (9B, 4B); RTX 4090 o L40S para modelos de 4B en FP16; RTX 3090/4080 o superiores para los modelos pequeños y segmentadores.
- Cabe en GPU de consumo: sí para los segmentadores (BiRefNet, Face Parsing, MediaPipe en ONNX), DINOv2/ViT-L, encoders pequeños y FLUX.2 klein 4B con cuantización. Los modelos de 9B y TRELLIS.2-4B son viables en 4090 con cuantización.
- Opciones de despliegue: los pesos ONNX pueden desplegarse con ONNX Runtime; los safetensors con Transformers, diffusers (FLUX, Qwen-Image, MOSS-Image), vLLM o TGI para los modelos tipo LLM/encoder (Qwen3-8B, Qwen3-Embedding-0.6B); llama.cpp/Ollama son posibles para encoders de texto si se convierten a GGUF, aunque no se publica GGUF en el repo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Anazurie-models | ZhengPeng7/BiRefNet | microsoft/TRELLIS.2-4B | Qwen/Qwen-Image-2.1 |
|---|---|---|---|---|
| Tipo | Repositorio espejo multi-modelo | Segmentación de imagen | Reconstrucción 3D | Generación de imagen |
| Parámetros | Variable por carpeta | no disponible | 4B | no disponible en esta ficha |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Licencia | Varias por carpeta | MIT | MIT (con DINOv3 License en clip_vision) | Qwen Research License |
| Disponibilidad | Espejo (enlace) | Original | Original | Original |
| Rendimiento | no disponible | no disponible | no disponible | no disponible |

Frente a usar cada página original, este repositorio ofrece la ventaja de una única descarga y de la integridad de versiones concretas, pero pierde la trazabilidad de actualizaciones y añade riesgo legal al mezclar licencias no comerciales en la misma release.

## Limitaciones y advertencias

- Cada carpeta tiene su propia licencia. Cuatro carpetas (`ultratex`, `qwen-image`, `unimate` y `partllm`) son solo para uso no comercial; el resto mezcla MIT, Apache-2.0, DINOv3 License, Hi3D Open License Agreement 1.0, FLUX Non-Commercial License v2.1 y NVIDIA Open Model License.
- `ben3`, `birefnet-v2`, `trellis2`, `pixal3d` y `lato2` contienen DINOv3/DINOv2, cuyos términos deben respetarse aunque el resto del modelo sea MIT.
- `face-parsing` está entrenado sobre CelebAMask-HQ, cuyas imágenes son solo para investigación no comercial; conviene revisar cómo afecta al uso comercial.
- `partllm` incluye el encoder Utonia bajo CC BY-NC 4.0, lo que convierte la carpeta en no comercial.
- `hy-motion` no está en este repositorio porque su licencia aplica solo fuera de la UE, Reino Unido y Corea del Sur; vive en un repo aparte.
- Los modelos son copias sin verificar rendimiento ni sesgos por parte del mantenedor del espejo; no hay benchmarks publicados.
- No se garantiza integridad temporal: un cambio posterior en los originales no se refleja aquí.
- El repositorio no incluye GGUF ni cuantizaciones para LLM salvo el INT8 de Hi3D; el resto debe cuantizarse por el usuario.
- La fecha de creación (19 de diciembre de 2026) y 0 descargas indican un repositorio reciente y sin adopción comunitaria demostrada; conviene verificar cada carpeta antes de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AEmotionStudio/anazurie-models
- Licencias del repositorio: https://huggingface.co/AEmotionStudio/anazurie-models/blob/main/LICENSES.md
- Proyecto Anazurie: https://github.com/AEmotionStudio/Anazurie
- Repositorio HY-Motion separado: https://huggingface.co/AEmotionStudio/anazurie-hy-motion
- Modelos originales citados en la model card: ZhengPeng7/BiRefNet, PramaLLC/BEN3, ZhengPeng7/BiRefNet-V2-DIS5K, facebookresearch/dinov3, microsoft/TRELLIS.2-4B, TencentARC/Pixal3D, wushuang98/Direct3D-V3-1.1, wushuang98/VecShape, hi3d-official/Hi3Dv1.0, black-forest-labs/FLUX.2-klein-base-9B, yiboz2001/UltraTex, Qwen/Qwen-Image-2.1, black-forest-labs/FLUX.2-klein-4B, OpenMOSS-Team/MOSS-Image-SFT, LoHhhha/LATO.2, VAST-AI/SkinTokens, Qwen/Qwen3-8B, openai/CLIP, nvidia/Kimodo-SOMA-RP-v1.2, Qwen/Qwen3-Embedding-0.6B, ubaada/kimodo-qwen3-0.6b-adapter, Linzhan/UniMate, google/flan-t5-base, hyz317/HairDeck, Seed3D/Dora-VAE-1.1, kehong/MoCapAnythingV2-weights, facebook/dinov2-large, google-t5/t5-base, VAST-AI/GeoSAM2, Czvvd/PartLLM, yakhyo/mediapipe-face-mesh-onnx, yakhyo/face-parsing, ICT-VGL/ICT-FaceKit, zhojyu/nedo, Mesh2Motion/mesh2motion-app.
