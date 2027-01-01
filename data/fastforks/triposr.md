# fastforks/triposr

## Resumen

TripoSR es un modelo de reconstruccion 3D a partir de imagen (image-to-3D) de tipo feed-forward, desarrollado originalmente por Stability AI y Tripo AI (Tochilkin et al., 2024). Su funcion es convertir una unica fotografia de un objeto en una malla triangular con color en menos de un segundo, lo que lo sitúa como una de las alternativas mas rapidas dentro de la categoria de reconstruccion 3D monocular.

La entrada es una imagen de un solo objeto sobre fondo uniforme, idealmente preparada con `multiview.object_view` (objeto centrado sobre gris a partir de una imagen RGBA o de una mascara de matting). La salida es una malla triangular coloreada por vertice, generada a partir de la superficie de marching cubes de la densidad de un NeRF en representacion triplane.

Este repositorio, `fastforks/triposr`, es unicamente una model card de integracion: no aloja pesos. fastforks descarga los pesos de los autores desde los enlaces oficiales y los verifica contra un SHA-256. El modelo base subyacente es `stabilityai/TripoSR`, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de imagen DINO ViT-B/16 + transformer de 16 bloques que predice un NeRF triplane (3 x 40 x 64 x 64); extraccion de malla por marching cubes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a 3D, sin contexto textual) |
| Tipos de cuantizacion | fp32 y fp16 (precision de ejecucion); no se documentan cuantizaciones de pesos de bajo bit |
| Idiomas soportados | no disponible (modelo multimodal imagen-3D, sin salida textual) |
| Licencia | MIT |
| Formato de pesos | `model.ckpt` (checkpoint de PyTorch, link autor `stabilityai/TripoSR`) |

## Arquitectura y entrenamiento

TripoSR es un modelo feed-forward basado en transformer. Un encoder de imagen DINO ViT-B/16 procesa la fotografia y condiciona un transformer de 16 bloques que predice un NeRF en representacion triplane de dimensiones 3 x 40 x 64 x 64. A partir de la densidad del campo predicho se extrae la malla mediante marching cubes, coloreando cada vertice con la informacion de color del triplane. El modelo no predice camaras ni mapas de profundidad; solo la malla en un sistema de coordenadas normalizado propio.

El entrenamiento se realizo sobre Objaverse (Deitke et al., 2023): aproximadamente 800.000 objetos 3D de Sketchfab, renderizados con vistas y con iluminacion variada (subconjunto curado segun el informe arXiv 2403.02151). El encoder se inicializa desde DINO ViT-B/16. No se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron fases de RLHF/DPO (habituales en modelos de texto, no aplicables directamente a este tipo de modelo). La integracion de fastforks ofrece dos backends: `portable` (PyTorch) y `kernels` (CUDA), con una fusion del MLP del decoder NeRF en un unico kernel de tensor cores.

## Capacidades

- Reconstruccion 3D monocular: convierte una sola imagen de un objeto en una malla triangular coloreada.
- Generacion rapida: menos de un segundo por objeto en GPU.
- Extraccion de malla mediante marching cubes con color por vertice.
- Generacion de representacion triplane NeRF como salida intermedia (`triplane`) ademas de la malla (`mesh`).
- Ejecucion en dos backends: `portable` (PyTorch, fp16/fp32) y `kernels` (CUDA, con fusion del MLP en tensor cores).
- Compatibilidad con `torch.compile` y TensorRT (preparacion adicional; TensorRT se reporta para la generacion de triplane).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no aplicables a un modelo imagen-3D).
- No predice camaras ni mapas de profundidad; no realiza eliminacion de fondo (se requiere RGBA o mascara de matting externa).

## Casos de uso

- Prototipado rapido de assets 3D en videojuegos: a partir de una fotografia de un objeto real o concepto, generar una malla coloreada inicial para editar en Blender o Maya, aprovechando la generacion subsegundo para iterar rapidamente.
- Catalogos de e-commerce en 3D: convertir fotos de producto sobre fondo uniforme en modelos 3D interactivos para visores web o configuradores, siempre que se prepare una imagen RGBA con el objeto centrado.
- Digitalizacion ligera de objetos fisicos: dado un objeto pegado sobre fondo plano, obtener una malla aproximada para visualizacion o como base de un escaneo posterior con tecnicas de multi-view.
- Generacion de activos para AR/VR: producir mallas para escenas inmersivas cuando se requiere un prototipo rapido y no una fidelidad fotogrametrica.
- Investigacion en reconstruccion 3D: usar TripoSR como baseline o punto de comparacion (incluyendo el protocolo de DTU a 8x512x640) en experimentos de estimacion de profundidad y camaras.
- Integracion basada en kernels CUDA: escenarios de batch de objetos donde el rendimiento importa, como la conversion automatizada de bancos de imagenes a mallas, con el backend `kernels` (360 ms a 75 ms en RTX 5060 Ti a 256 de resolucion).
- Validacion de pipelines de modelos 3D: el repo fastforks permite verificar pesos contra SHA-256 y comprobar paridad numerica con el codigo original (CPU fp32: max |diff| <= 0.05; GPU fp16: mean <= 1 % y p99 <= 5 % del mediano de referencia).

## Benchmarks y rendimiento

Los datos disponibles son de velocidad y memoria (no de calidad de malla). Hardware: RTX 5060 Ti 16 GB (sm_120), entrada 512x512.

| Metrica | Original fp32 | Portable (fp16) | Kernels (CUDA) | TensorRT (fp16) |
|---|---|---|---|---|
| Tiempo (ms) | no disponible | 360 | 74.6 | 43.1 (solo triplane) |
| Aceleracion frente a portable | – | 1x | 4.8x | no disponible |
| Memoria pico asignada (MiB) | no disponible | 1603 | 1025 | 1810 (engine + torch) |
| Memoria pico reservada (MiB) | no disponible | 1786 | 1086 | 1834 |

Arranque y primera llamada (entrada 512x512):

| Metrica | Original | Portable | Kernels |
|---|---|---|---|
| Carga de modelo (s) | 11.06 | 0.35 | 0.42 |
| Primera llamada (s) | 3.25 | 0.82 | 0.45 |

`torch.compile`: 279 ms tras una compilacion en frio de 46.9 s. TensorRT: 43.1 ms (solo generacion de triplane) tras 74.5 s de build de ONNX y engine. Resolucion de entrada probada hasta 3000x4000 en portable fp16 (1.8 GiB pico asignado, 2.0 GiB reservado). No se han publicado resultados de benchmarks en la informacion disponible para metricas de calidad (por ejemplo, PSNR, Chamfer distance o IoU en OmniObject3D).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1.0-1.6 GiB asignados segun backend a 512x512 en fp16 (menor con `kernels`); el pico crece con la resolucion de salida (mencion: `resolution=512` cuesta aproximadamente 6x `resolution=256`).
- GPU recomendadas: el benchmark de referencia usa RTX 5060 Ti 16 GB; otras consumidoras con soporte CUDA (por ejemplo RTX 4090, RTX 3090) son adecuadas. No se publican datos especificos para A100 o H100.
- Cabe en GPU de consumo: si, en cualquier GPU CUDA con al menos ~2 GiB libres a 512x512 en fp16.
- Opciones de despliegue: fastforks (modo `portable` en PyTorch y `kernels` en CUDA), `torch.compile`, exportacion ONNX + TensorRT. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo imagen-3D).
- Latencia y throughput: 360 ms (portable), 74.6 ms (kernels) y 43.1 ms (TensorRT, solo triplane) a 512x512; la primera llamada tras carga es de 0.45-0.82 s segun backend. No se reporta throughput en objetos por segundo.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos de imagen-a-3D en la informacion proporcionada. Los datos disponibles son exclusivamente del modelo base `stabilityai/TripoSR` y de la implementacion `fastforks/triposr`.

## Limitaciones y advertencias

- Un solo objeto por llamada y una sola vista: la entrada debe mostrar un objeto centrado sobre fondo uniforme (`multiview.object_view`); escenas completas o con desorden generan formas deficientes.
- No devuelve camaras ni mapas de profundidad.
- La malla se expresa en el marco normalizado de TripoSR (interior de un cubo de semilado 0.87) con escala desconocida y sin alineacion con ninguna camara.
- Eliminacion de fondo: no forma parte del modelo; es necesario pasar una imagen RGBA o una mascara de matting (el codigo original usa rembg).
- El coste de computo se concentra en el MLP del decoder NeRF sobre la rejilla de resolucion^3; `resolution=512` multiplica por unas 6 veces el coste respecto a 256 en el backend portable.
- Riesgo de alucinacion geometrica: al reconstruir desde una sola vista, la geometria de las zonas ocultas se infiere, por lo que la fidelidad no es fotogrametrica.
- Sesgos conocidos: no se documentan sesgos especificos, pero el entrenamiento sobre Objaverse (Sketchfab) puede sesgar la distribucion hacia categorias y estilos presentes en esa fuente.
- Licencia de uso comercial: MIT, con uso comercial permitido segun la model card; la model card advierte que se trata de un paquete de investigacion y pide revisar las condiciones antes de otros usos.
- En produccion, la paridad numerica esta verificada (CPU fp32 y GPU fp16 con los umbrales indicados), pero el repo `fastforks/triposr` es experimental y solo contiene la model card, no los pesos.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/fastforks/triposr
- Weights oficiales (Stability AI): https://huggingface.co/stabilityai/TripoSR
- Model card del autor base: https://huggingface.co/stabilityai/TripoSR/blob/5b521936b01fbe1890f6f9baed0254ab6351c04a/README.md
- Repositorio de codigo fastforks: https://github.com/kleinicke/fastforks
- Card de especificaciones de fastforks: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/multiview/models/triposr/card.toml
- Backend de kernels: https://huggingface.co/fastforks/kernel-libs
- Codigo original TripoSR (VAST-AI-Research): https://github.com/VAST-AI-Research/TripoSR
- Informe TripoSR (arXiv): https://arxiv.org/abs/2403.02151
- Benchmark y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Licencia original: https://github.com/VAST-AI-Research/TripoSR/blob/107cefdc244c39106fa830359024f6a2f1c78871/LICENSE
