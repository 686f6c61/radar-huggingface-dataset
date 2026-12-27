# AEmotionStudio/anazurie-models

## Resumen

Anazurie Models es un repositorio espejo alojado por AEmotionStudio que agrupa copias sin modificar de los modelos que emplea el proyecto Anazurie, una herramienta open source para generacion 3D. No es un modelo entrenado por el autor del repositorio: es una coleccion de pesos de terceros (BiRefNet, DINOv3, TRELLIS.2, Pixal3D, UltraTex, FLUX.2, Qwen-Image, Kimodo, UniMate, MoCapAnything, GeoSAM2, PartLLM y otros) mantenida para que el proyecto Anazurie siga funcionando aunque las paginas originales se muevan o desaparezcan.

El repositorio ocupa 150,6 GB y contiene mas de treinta carpetas, cada una con su propia licencia. Cuatro de ellas (`ultratex`, `qwen-image`, `unimate` y `partllm`) restringen el uso al ambito no comercial. Los formatos incluyen safetensors y ONNX, y el repositorio cubre tareas muy distintas: segmentacion de imagen, reconstruccion 3D, generacion de texturas, captura de movimiento, animacion facial y parsing de rostro.

Su relevancia actual es practica: sirve como referencia de dependencias 3D con licencias heterogeneas y como copia de seguridad reproducible para pipelines de IA generativa 3D. No debe interpretarse como un modelo unico desplegable, sino como un conjunto de artefactos con propositos y condiciones legales independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio espejo con multiples modelos: transformers, CNN, codificadores de imagen, modelos de difusion, etc.) |
| Parametros totales | Variable por carpeta; no se indican cifras agregadas. Ejemplos citados: TRELLIS.2-4B (4B), Qwen-Image 2.1 (no disponible), Qwen3-8B en `hy-motion-text-encoders`, FLAN-T5 base, Qwen3-Embedding-0.6B |
| Parametros activos | No disponible (no se especifica que haya modelos MoE en las carpetas) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX (p. ej. MediaPipe Face Landmarker); Hi3D reducido a INT8; resto en safetensors sin cuantizar segun la model card |
| Idiomas soportados | No disponibles |
| Licencia | `several-see-each-folder` (cada carpeta tiene su propia licencia; ver LICENSES.md). Incluye MIT, Apache-2.0, CC0 1.0, DINOv3 License, NVIDIA Open Model License, CC BY-NC 4.0, Qwen Research License y FLUX Non-Commercial License v2.1 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio. Cada carpeta contiene pesos originales de terceros: modelos de segmentacion como BiRefNet y GeoSAM2, backbones visuales como DINOv2 ViT-L/14 y DINOv3, generadores 3D como TRELLIS.2-4B y Pixal3D, modelos de difusion de imagen como Qwen-Image 2.1 y FLUX.2 klein (4B y 9B), modelos de textura como UltraTex y MOSS-Image, codificadores de texto como FLAN-T5 base, T5 base, Qwen3-8B y CLIP, y modelos de movimiento y forma como HY-Motion, Kimodo-SOMA-RP v1.2, MoCapAnything V2, UniMate, LATO.2 y HairDeck.

Los unicos cambios respecto a los originales son empaquetados: por ejemplo, Hi3D esta reducido a INT8, MediaPipe Face Landmarker se distribuye en ONNX e ICT-FaceKit Light va empaquetado. La model card indica que el resto de archivos son copias sin modificar salvo que el `NOTICE` de la carpeta lo especifique. No se documentan procesos de entrenamiento, RLHF, DPO ni innovaciones tecnicas propias, ya que el autor declara explicitamente no haber creado estos modelos.

## Capacidades

- Segmentacion y extraccion de fondo (BiRefNet, BEN3 con DINOv3, GeoSAM2).
- Reconstruccion y generacion 3D a partir de imagen y texto (TRELLIS.2-4B, Pixal3D, Direct3D-V3, VecShape, Hi3D).
- Generacion de texturas para mallas (UltraTex sobre FLUX.2 klein 9B, MOSS-Image).
- Generacion de imagen (Qwen-Image 2.1, FLUX.2 klein 4B/9B).
- Captura de movimiento e inferencia de poses (MoCapAnything V2, HY-Motion, Mesh2Motion).
- Animacion facial y seguimiento de landmarks (MediaPipe Face Landmarker, ICT-FaceKit Light, Face Parsing SegFormer-B2, NeDO).
- Codificacion de texto para condicionamiento multimodal (FLAN-T5 base, T5 base, Qwen3-8B, CLIP, Qwen3-Embedding-0.6B con adaptador).
- Modelado de partes y estructura de objetos 3D (PartLLM, UniMate, SkinTokens, HairDeck, LATO.2).
- No hay informacion sobre capacidades de tool calling, agentes o modo razonamiento, porque estos artefactos no son LLMs conversacionales.

## Casos de uso

- Pipeline de reconstruccion 3D a partir de una imagen: usar TRELLIS.2-4B o Pixal3D con BiRefNet para segmentar el objeto y generar la malla. Adecuado por la combinacion de segmentacion y reconstruccion disponibles en el mismo repositorio.
- Generacion de texturas PBR sobre una malla existente: emplear UltraTex con FLUX.2 klein 9B como base. Solo valido para investigacion o uso interno, por la licencia no comercial de FLUX.2 y UltraTex.
- Captura y retargeting de movimiento desde video: MoCapAnything V2 con DINOv2 ViT-L/14 y T5 base para extraer poses y luego HY-Motion (fuera de EU, UK y Corea del Sur) para generar movimiento condicionado por texto.
- Animacion facial a partir de camara: MediaPipe Face Landmarker en ONNX para landmarks, ICT-FaceKit Light para rig y Face Parsing SegFormer-B2 para segmentacion; util en aplicaciones en tiempo real.
- Segmentacion de partes de objetos 3D: PartLLM con su codificador Utonia permite dividir mallas en componentes semanticos; restringido a uso no comercial por la licencia CC BY-NC 4.0 de Utonia.
- Generacion de assets para videojuegos indies: VecShape, Direct3D-V3, SkinTokens y HairDeck bajo licencias permisivas (MIT/Apache-2.0) son adecuados para prototipado.
- Agente de generacion de imagen condicionado por texto: Qwen-Image 2.1 y MOSS-Image pueden servir como modelos de difusion; Qwen-Image 2.1 queda restringido al Qwen Research License, mientras que MOSS-Image es Apache-2.0.
- Reproducibilidad de entornos 3D en servidor: el repositorio espejo evita roturas por borrado de pesos originales; util para pipelines en produccion interna que dependan de estos modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones propias ni compara con modelos similares; cada carpeta remite a la pagina original de su modelo para datos de rendimiento.

## Requisitos de hardware

- VRAM estimada: variable segun la carpeta. TRELLIS.2-4B y FLUX.2 klein 9B requieren GPU de gama alta (tipicamente 16-24 GB en fp16/bf16); modelos auxiliares como BiRefNet, DINOv2 ViT-L/14, FLAN-T5 base, T5 base, MediaPipe Face Landmarker (ONNX) e ICT-FaceKit caben en 4-8 GB. Hi3D esta en INT8 y reduce requisitos respecto al original.
- GPU recomendadas: A100, H100 o RTX 4090 para los modelos de difusion y reconstruccion 3D; RTX 3080/4080 o inferiores para segmentacion, parsing facial y codificadores de texto.
- Cabe en consumer GPU: si, para la mayoria de modelos auxiliares (BiRefNet, DINOv3, MediaPipe Face, Face Parsing, FLAN-T5 base, Qwen3-Embedding-0.6B). Los generadores 3D y de difusion de 4B y 9B son mas exigentes y pueden requerir cuantizacion o resolver en la nube.
- Despliegue: no se especifica en la model card. Los formatos safetensors permiten cargar con PyTorch, Transformers y diffsusers; el ONNX de MediaPipe Face se usa con ONNX Runtime. No se documenta integracion con vLLM, Ollama o llama.cpp (no son modelos de lenguaje general en su mayoria).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

El repositorio no es un modelo unico, por lo que la comparativa se centra en el conjunto como dependencia frente a alternativas de distribucion:

| Aspecto | Anazurie Models (espejo) | Descargar cada original | Modelo unico 3D (p. ej. TRELLIS.2-4B) |
|---|---|---|---|
| Proposito | Copia mantenida de dependencias 3D | Acceso a pesos oficiales y actualizaciones | Reconstruccion 3D a partir de imagen |
| Tamano | 150,6 GB agregados | Variable por modelo | ~4B parametros |
| Licencias | Mixtas, algunas no comerciales | Igual que el original | MIT con DINOv3 en codificador |
| Mantenimiento | A cargo de AEmotionStudio | A cargo de cada autor | A cargo de Microsoft |
| Facilidad de despliegue | Requiere orquestar multiples carpetas | Gestionar varias fuentes | Un unico modelo |

## Limitaciones y advertencias

- Repositorio espejo, no entrenado por AEmotionStudio; los creadores originales no respaldan esta copia.
- Licencias heterogeneas: cuatro carpetas (`ultratex`, `qwen-image`, `unimate`, `partllm`) son solo para uso no comercial; FLUX.2 klein base 9B se rige por FLUX Non-Commercial License v2.1 aplicable tambien a las salidas generadas; Qwen-Image 2.1 usa Qwen Research License; Kimodo usa NVIDIA Open Model License.
- HY-Motion no esta aqui por sus restricciones geograficas; alojado aparte y aplica solo fuera de EU, UK y Corea del Sur.
- `face-parsing` se entreno con CelebAMask-HQ, cuyas imagenes son solo para investigacion no comercial, por lo que el modelo hereda esa restriccion.
- `BEN3`, `TRELLIS.2-4B` y `Pixal3D` contienen DINOv3 bajo la DINOv3 License, con condiciones adicionales respecto al MIT.
- Riesgo de alucinacion o errores en generacion 3D y de imagen: no cuantificado por el autor.
- No hay informacion sobre idiomas soportados, sesgos o evaluaciones de robustez.
- Algunas carpetas tienen reducciones de precision (Hi3D a INT8) que pueden afectar a la calidad frente al original.
- El autor se reserva la posibilidad de eliminar contenido a peticion de titulares de derechos; conviene fijar versiones concretas por commit para pipelines en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AEmotionStudio/anazurie-models
- Lista de licencias: https://huggingface.co/AEmotionStudio/anazurie-models/blob/main/LICENSES.md
- Proyecto Anazurie (GitHub): https://github.com/AEmotionStudio/Anazurie
- HY-Motion en repositorio aparte: https://huggingface.co/AEmotionStudio/anazurie-hy-motion
- Paginas originales de modelos citadas en la model card (seleccion): 
  - https://huggingface.co/ZhengPeng7/BiRefNet
  - https://huggingface.co/facebookresearch/dinov3
  - https://huggingface.co/microsoft/TRELLIS.2-4B
  - https://huggingface.co/TencentARC/Pixal3D
  - https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9B
  - https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
  - https://huggingface.co/Qwen/Qwen-Image-2.1
  - https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
  - https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2
  - https://huggingface.co/Qwen/Qwen3-8B
  - https://huggingface.co/google/flan-t5-base
  - https://huggingface.co/VAST-AI/GeoSAM2
  - https://huggingface.co/kehong/MoCapAnythingV2-weights
- Repositorios originales adicionales citados: https://github.com/yakhyo/mediapipe-face-mesh-onnx, https://github.com/yakhyo/face-parsing, https://github.com/ICT-VGL/ICT-FaceKit, https://github.com/Mesh2Motion/mesh2motion-app, https://github.com/zhojyu/nedo
