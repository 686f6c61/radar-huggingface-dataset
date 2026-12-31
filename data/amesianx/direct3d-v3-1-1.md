# amesianx/Direct3D-V3-1.1

## Resumen

Direct3D-V3-1.1 es un modelo de difusion para generacion de mallas 3D (image-to-3D) desarrollado por investigadores de la Universidad de Nanjing, DreamTech, la Universidad de Hong Kong y la Universidad de Oxford. A diferencia de los pipelines de difusion latente habituales, modela directamente rejillas de vóxeles SDF (campos de distancia con signo) mediante diffusion transformers sin espacio latente, eliminando el cuello de botella del VAE. El resultado son mallas con detalle de superficie mas fino que el de la version evaluada en el paper.

La version 1.1 reentrena las tres etapas de la cascada (512, 1024 y 1536), aumenta el numero de bloques transformer de 17 a 22 y reduce el tamano oculto del decodificador de 8 a 4. Ademas incorpora un modelo opcional de albedo que genera una textura de color base a partir de la imagen de entrada. El modelo fue aceptado en ACM Transactions on Graphics (SIGGRAPH Asia 2026) y se distribuye con licencia MIT en safetensors, con un repositorio de 24,9 GB.

Su relevancia actual radica en que propone una alternativa sin VAE a la generacion 3D por difusion, con inferencia en cascada a resolucion configurable y un flujo completo (malla gruesa VecShape, refinado y texturizado de albedo) disponible en abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer en dominio de vóxeles nativo (SDF), sin espacio latente; cascada de etapas 512/1024/1536 |
| Parametros totales | no disponible (repositorio de 24,9 GB con varios checkpoints) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion 3D, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (entrada basada en imagen, no en texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | image-to-3d |
| Bloques transformer | 22 (frente a 17 en la version del paper) |
| Tamano oculto del decodificador | 4 (frente a 8 en la version del paper) |
| Condicionamiento de imagen | Features combinadas de 4 capas de DINOv3 ViT-H+ |
| Entrada opcional | Malla gruesa OBJ/GLB/PLY propia mediante `--coarse-mesh` |
| Textura | Modelo opcional de albedo (texture_transformers_1024) |

## Arquitectura y entrenamiento

Direct3D-V3 emplea diffusion transformers que modelan directamente rejillas de vóxeles SDF en su dominio nativo, prescindiendo de un VAE que comprima la geometria a un espacio latente. La generacion se organiza en una cascada de tres etapas a resoluciones de 512, 1024 y 1536; a la resolucion por defecto de 1024 se ejecutan las etapas 512 y 1024, y la etapa 1536 es opcional. El condicionamiento de imagen combina features extraidas de cuatro capas del backbone DINOv3 ViT-H+, lo que aporta senales geometricas mas ricas que una unica capa.

La version 1.1 reentrena las tres etapas con 22 bloques transformer (frente a 17) y un decodificador de tamano oculto 4 (frente a 8), lo que produce patrones de superficie mas definidos, como grabados en armaduras en disenos de personajes. El entrenamiento utiliza el optimizador Muon, que segun el autor acelero la convergencia e mejoro la calidad de las mallas. Como etapa previa, VecShape genera una malla gruesa a partir de la imagen de referencia, que se pasa a la cascada de Direct3D-V3; alternativamente se puede aportar una malla propia alineada. Para el albedo, un modelo adicional genera la textura de color base a partir de la imagen de entrada. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de mallas 3D de alta fidelidad a partir de una imagen de referencia (image-to-3D).
- Refinado de mallas gruesas propias en formato OBJ, GLB o PLY mediante `--coarse-mesh`.
- Generacion en cascada a resoluciones 512, 1024 y 1536, configurable.
- Generacion opcional de textura de albedo (color base) con el modelo `texture_transformers_1024`.
- Condicionamiento con mapas de normales o imagenes de arcilla blanca para mayor detalle geometrico.
- Integracion con VecShape para la etapa de malla gruesa y con DINOv3 ViT-H+ como encoder de imagen.
- Inferencia por linea de comandos (`infer.py`) y demo Gradio (`app.py`).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue, al no ser un modelo de lenguaje.

## Casos de uso

- Prototipado de assets 3D para videojuegos: a partir de una imagen conceptual se genera una malla con detalle de superficie utilizable como base para retopologia y ajuste posterior en un motor como Unreal o Unity.
- Diseno de producto y e-commerce: convertir imagenes de producto en mallas 3D para visores web o renders, usando el modelo de albedo para obtener una textura de color base inicial.
- Refinado de mallas existentes: pasar una malla gruesa propia con `--coarse-mesh` para que la cascada anada detalle geometrico sin depender de VecShape.
- Creacion de personajes y vestuario: la version 1.1 produce patrones de superficie mas definidos (por ejemplo, grabados en armaduras), adecuada para conceptos de personajes.
- Generacion de geometria para impresion 3D o fabricacion digital: la salida en mallas SDF de alta resolucion (hasta etapa 1536) permite obtener superficies cerradas tras el relleno de huecos incluido en el pipeline.
- Investigacion en generacion 3D: servir como linea base de difusion sin latente en dominio de vóxeles para comparar frente a pipelines de difusion latente con VAE.
- Pipeline de contenido aumentado: combinar la generacion de malla con el modelo de albedo para producir activos texturizados de forma automatizada en un flujo de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. El autor indica cualitativamente que la version liberada genera mallas con detalle de superficie sustancialmente mas fino que la version evaluada en el paper, y que la version 1.1 mejora el detalle geometrico en algunos disenos de personajes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio de pesos ocupa 24,9 GB en safetensors y la cascada ejecuta varias etapas, por lo que se requiere una GPU con memoria suficiente para cargar los checkpoints de las etapas activas (512 y 1024 por defecto, o 1536 en modo completo).
- GPU recomendadas: no disponible; el entorno documentado usa CUDA 13.0 y FlashAttention 2, lo que implica GPUs NVIDIA Ampere o superiores compatibles con CUDA 13.
- Cabe en GPU consumer: no disponible; no se documenta el consumo de memoria por etapa.
- Opciones de despliegue: inferencia con PyTorch 2.14.1 y CUDA 13.0 (`infer.py`), demo Gradio (`app.py`), extensiones CUDA propias de voxelizacion y relleno de huecos, y nvdiffrast para el modelo de albedo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni resultados de benchmarks de alternativas de image-to-3D). No disponible.

## Limitaciones y advertencias

- Requiere solicitar acceso a DINOv3 ViT-H+ en Hugging Face y autenticarse con `hf auth login` antes de la primera ejecucion; sin acceso aprobado el pipeline no funciona.
- Depende de una malla gruesa previa (VecShape o una malla propia alineada); no genera mallas desde cero sin esa etapa.
- El autor recomienda preparar mapas de normales o imagenes de arcilla blanca (por ejemplo con GPT Image 2.5 o Lotus-2) para obtener mejor detalle geometrico; la calidad depende de la imagen de condicionamiento.
- El modelo de material (no solo albedo) aun no se ha liberado, y el codigo de entrenamiento tampoco; el TODO del repositorio lo indica como pendiente.
- No se documentan sesgos, tasas de alucinacion geometrica ni limitaciones de idioma (la entrada es imagen, no texto).
- Restricciones de licencia: MIT permite uso comercial, pero las dependencias externas (DINOv3, VecShape, nvdiffrast) tienen sus propias condiciones que deben revisarse.
- Entorno de ejecucion muy concreto: Python 3.12, PyTorch 2.14.1, CUDA 13.0, compilador C++20 y FlashAttention 2 con soporte C++20, lo que puede complicar el despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el modelo es reciente (publicado el 2026-12-31) y su validacion por la comunidad es limitada.
- Los datos de benchmarks numericos no estan disponibles, por lo que las afirmaciones de mejora son cualitativas.

## Enlaces

- Hugging Face: https://huggingface.co/amesianx/Direct3D-V3-1.1
- Pesos del modelo de albedo: https://huggingface.co/wushuang98/Direct3D-V3-1.1/tree/main/texture_transformers_1024
- Pagina del proyecto: https://dreamtechai.github.io/Direct3D-V3
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/wushuang98/Direct3D-V3
- Repositorio GitHub: https://github.com/DreamTechAI/Direct3D-V3
- Paper (ACM DL): https://dl.acm.org/doi/10.1145/3842524
- arXiv: https://arxiv.org/abs/2611.26511
- VecShape (generador de malla gruesa): https://github.com/DreamTechAI/VecShape
- Lotus-2 (prediccion de mapas de normales): https://github.com/EnVision-Research/Lotus-2
- DINOv3 ViT-H+ (encoder de imagen): https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
