# Iqsannn/Hunyuan3D-2

## Resumen

Hunyuan3D 2.0 es un sistema de síntesis 3D a gran escala desarrollado por Tencent Hunyuan para generar activos 3D texturizados de alta resolución a partir de una imagen de condición. El sistema se compone de dos modelos fundamentales: Hunyuan3D-DiT, un transformer de difusión basado en flujo que genera la geometría (malla sin textura), y Hunyuan3D-Paint, un modelo de síntesis de texturas que produce mapas de textura de alta resolución para mallas generadas o creadas manualmente. Esta separación en dos etapas desacopla las dificultades de generación de forma y textura, y aporta flexibilidad para texturizar mallas ajenas al sistema.

El modelo se publicó el 21 de enero de 2025 junto con el paper "Hunyuan3D 2.0: Scaling Diffusion Models for High Resolution Textured 3D Assets Generation" (arXiv:2501.12202). La arquitectura se basa en un pipeline de dos etapas con un transformer de difusión escalable para la forma y un modelo de difusión con priors geométricos para la textura. El repositorio ocupa 58,4 GB e incluye los pesos en formato safetensors junto con la librería `hunyuan3d-2` y el pipeline `image-to-3d`.

La relevancia del modelo radica en que, según la model card, supera a los principales modelos open source y closed source en métricas de calidad de geometría, alineación con la condición de entrada y calidad de textura (CMMD, FID, FID_CLIP y CLIP-score). Es relevante para desarrolladores que necesitan generar activos 3D texturizados de forma automatizada sin depender de pipelines propietarios, aunque con las restricciones de la licencia comunitaria de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: Hunyuan3D-DiT (transformer de difusión basado en flujo) para forma + Hunyuan3D-Paint (difusión con priors geométricos) para textura |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | tencent-hunyuan-community (license: other) |
| Formato de pesos | safetensors |
| Pipeline | image-to-3d |
| Tamano del repositorio | 58,4 GB |
| Componentes incluidos | Hunyuan3D-DiT-v2-0, Hunyuan3D-Paint-v2-0, Hunyuan3D-Delight-v2-0 |
| Fecha de publicacion | 2025-01-21 |

## Arquitectura y entrenamiento

Hunyuan3D 2.0 emplea un pipeline de generación en dos etapas. La primera etapa, Hunyuan3D-DiT, es un transformer de difusión basado en flujo (flow-based diffusion transformer) a gran escala que genera una malla desnuda alineada con la imagen de condición de entrada. La segunda etapa, Hunyuan3D-Paint, es un modelo de síntesis de texturas que, apoyándose en priors geométricos y de difusión, produce mapas de textura de alta resolución y vívidos para mallas generadas por el sistema o creadas manualmente. Este diseño desacopla los problemas de forma y textura y permite texturizar mallas ajenas al pipeline.

El sistema se complementa con Hunyuan3D-Studio, una plataforma de producción que facilita la recreación de activos 3D y permite manipular o animar las mallas de forma eficiente, tanto para usuarios profesionales como amateur. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible en la documentación proporcionada. El modelo se distribuye con los pesos de Hunyuan3D-DiT-v2-0, Hunyuan3D-Paint-v2-0 y Hunyuan3D-Delight-v2-0, y requiere compilar componentes auxiliares (custom_rasterizer y differentiable_renderer) para la parte de texturizado.

## Capacidades

- Generación de mallas 3D a partir de una imagen de condición (image-to-3d) mediante Hunyuan3D-DiT.
- Síntesis de texturas de alta resolución para mallas generadas o creadas manualmente mediante Hunyuan3D-Paint.
- Generación de activos 3D texturizados de extremo a extremo con el pipeline de dos etapas.
- Texturizado de mallas ajenas al sistema (hand-crafted meshes) gracias al desacoplamiento de las etapas.
- Componente Hunyuan3D-Delight-v2-0 incluido en el repositorio (función de eliminación de iluminación horneada en texturas, según la denominación del componente).
- Manipulación y animación de mallas a través de Hunyuan3D-Studio.
- Soporte de idiomas inglés y chino en la documentación y la interfaz del sistema.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Generación de assets para videojuegos: a partir de un concepto 2D o una imagen de referencia, el pipeline produce una malla texturizada lista para importar en motores como Unity o Unreal, reduciendo el tiempo de modelado manual de props y entornos.
- Prototipado rápido de producto: un diseñador industrial puede introducir una imagen de un objeto y obtener una malla 3D texturizada para revisar volumetría y acabados antes de pasar a CAD.
- Texturizado de mallas escaneadas: Hunyuan3D-Paint permite aplicar texturas de alta resolución a mallas obtenidas por fotogrametría o escaneo 3D, un caso para el que el desacoplamiento de etapas está diseñado explícitamente.
- Creación de contenido para e-commerce: generación de modelos 3D texturizados de productos a partir de fotografías, para vistas interactivas en tiendas online o configuradores.
- Producción de assets para realidad aumentada y virtual: generación de mallas texturizadas que se integran en experiencias AR/VR, donde la calidad de textura y la alineación con la condición de entrada son críticas.
- Animación y manipulación de activos: uso de Hunyuan3D-Studio para manipular o animar mallas generadas, orientado a estudios pequeños que necesitan un flujo de producción 3D sin pipeline propio.
- Investigación en generación 3D: reproducción de los resultados del paper y experimentación con el transformer de difusión de flujo para tareas de forma y textura.

## Benchmarks y rendimiento

La model card incluye una comparación con los principales modelos open source y closed source, sin nombrarlos explícitamente (se etiquetan como "Top Open-source Model1", "Top Close-source Model1/2/3"). Los resultados son los siguientes:

| Modelo | CMMD (↓) | FID_CLIP (↓) | FID (↓) | CLIP-score (↑) |
|---|---|---|---|---|
| Top Open-source Model1 | 3,591 | 54,639 | 289,287 | 0,787 |
| Top Close-source Model1 | 3,600 | 55,866 | 305,922 | 0,779 |
| Top Close-source Model2 | 3,368 | 49,744 | 294,628 | 0,806 |
| Top Close-source Model3 | 3,218 | 51,574 | 295,691 | 0,799 |
| Hunyuan3D 2.0 | **3,193** | **49,165** | **282,429** | **0,809** |

Según la model card, Hunyuan3D 2.0 supera a todos los baselines en calidad de activos 3D texturizados y en capacidad de seguir la condición de entrada. No se proporcionan resultados desglosados por etapa (forma y textura) ni comparaciones con modelos identificados por nombre.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 58,4 GB, por lo que se necesita espacio en disco suficiente para alojar los pesos de los tres componentes (DiT, Paint y Delight).
- GPU recomendadas: no disponible. La model card no especifica modelos de GPU concretos ni requisitos mínimos de VRAM.
- Compatibilidad con GPU de consumo: no disponible. No se confirma si cabe en tarjetas consumer como la RTX 4090.
- Opciones de despliegue: la model card documenta el uso mediante código Python (instalación de PyTorch y dependencias vía `requirements.txt`) y una aplicación Gradio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de generación 3D.
- Dependencias de compilación: para el texturizado es necesario compilar `custom_rasterizer` (con `setup.py install`) y `differentiable_renderer` (con `compile_mesh_painter.sh` en Linux o `setup.py install` en Windows).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card compara Hunyuan3D 2.0 con cuatro baselines anonimizados (un modelo open source y tres closed source), sin identificarlos. No se dispone de una comparativa nominal con alternativas concretas de la misma categoría en la información proporcionada.

| Criterio | Hunyuan3D 2.0 | Top Open-source Model1 | Top Close-source Model2 | Top Close-source Model3 |
|---|---|---|---|---|
| Parametros | no disponible | no disponible | no disponible | no disponible |
| Contexto | no aplica | no aplica | no aplica | no aplica |
| CMMD (↓) | 3,193 | 3,591 | 3,368 | 3,218 |
| FID (↓) | 282,429 | 289,287 | 294,628 | 295,691 |
| CLIP-score (↑) | 0,809 | 0,787 | 0,806 | 0,799 |
| Licencia | tencent-hunyuan-community | no disponible | no disponible | no disponible |
| Disponibilidad | pesos en Hugging Face | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `tencent-hunyuan-community` (license: other): es necesario revisar el texto completo de la licencia antes de cualquier uso comercial, ya que puede imponer restricciones de uso, atribución o distribución.
- La model card indica `extra_gated_eu_disallowed: true`, lo que sugiere restricciones de acceso para usuarios de la Unión Europea; conviene verificar las condiciones de acceso en el repositorio original de Tencent.
- El repositorio es una réplica (ID `Iqsannn/Hunyuan3D-2`) con 0 descargas y 0 likes; el repositorio oficial de referencia es `tencent/Hunyuan3D-2`, por lo que se recomienda descargar los pesos desde el origen para garantizar integridad y soporte.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas más allá de los idiomas en y zh.
- La información sobre requisitos de hardware, cuantización y latencia no está disponible, lo que dificulta planificar un despliegue en producción.
- El sistema requiere compilar componentes nativos (rasterizador y renderer diferenciable), lo que añade complejidad al despliegue y puede generar problemas de compatibilidad entre plataformas.
- Al ser un modelo de generación 3D y no de lenguaje, no aplican las salvaguardas típicas de modelos LLM (tool calling, filtros de contenido conversacional), pero sí deben evaluarse los riesgos de generar geometrías o texturas inapropiadas a partir de imágenes de entrada.

## Enlaces

- Repositorio en Hugging Face (réplica): https://huggingface.co/Iqsannn/Hunyuan3D-2
- Repositorio oficial en Hugging Face: https://huggingface.co/tencent/Hunyuan3D-2
- Paper Hunyuan3D 2.0 (arXiv:2501.12202): https://huggingface.co/papers/2501.12202
- Paper adicional referenciado (arXiv:2411.02293): no disponible como enlace directo en la información proporcionada
- Repositorio de código en GitHub: https://github.com/Tencent/Hunyuan3D-2
- Informe técnico (PDF): https://github.com/Tencent/Hunyuan3D-2/blob/main/assets/report/Tencent_Hunyuan3D_2_0.pdf
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/tencent/Hunyuan3D-2
- Página del producto: https://3d.hunyuan.tencent.com
- Página de modelos 3D: https://3d-models.hunyuan.tencent.com/
- Servidor de Discord: https://discord.gg/GuaWYwzKbX
- Licencia: https://huggingface.co/tencent/Hunyuan3D-2/blob/main/LICENSE.txt
