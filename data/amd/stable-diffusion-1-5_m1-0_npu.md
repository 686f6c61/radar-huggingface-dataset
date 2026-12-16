# amd/stable-diffusion-1.5_m1.0_npu

## Resumen

`amd/stable-diffusion-1.5_m1.0_npu` es una exportación cuantizada y optimizada de Stable Diffusion 1.5 publicada por AMD para su ejecución sobre NPU (unidades de procesamiento neuronal) de la plataforma Ryzen AI. Se distribuye en formato ONNX con cuantización específica para el motor de inferencia de AMD, de modo que el pipeline de generación de imagen a partir de texto pueda ejecutarse en hardware de PC con aceleración NPU en lugar de depender exclusivamente de GPU dedicada.

El modelo resuelve el problema de desplegar difusión latente en portátiles y equipos de sobremesa con Ryzen AI, donde el consumo energético y la disponibilidad de VRAM son limitados. Al estar basado en Stable Diffusion 1.5, hereda su arquitectura de difusión latente con un UNet, un codificador de texto CLIP ViT-L/14 y un VAE, con una resolución nativa de 512x512 píxeles.

Es relevante ahora porque AMD está empujando el ecosistema Ryzen AI para cargas de IA local, y esta ficha representa el camino oficial para llevar generación de imágenes a NPU con pesos ya cuantizados, evitando al desarrollador tener que exportar y calibrar el modelo por su cuenta. El repositorio ocupa 13,9 GB y el acceso está restringido: requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet + CLIP ViT-L/14 + VAE), exportada a ONNX |
| Parametros totales | No disponible en la informacion proporcionada (Stable Diffusion 1.5 ronda los 860 M en el UNet, dato no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; el prompt se trunca a 77 tokens de CLIP) |
| Tipos de cuantizacion | Cuantizacion ONNX para Ryzen AI NPU (esquema exacto no disponible) |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | ONNX (cuantizado para NPU) |

## Arquitectura y entrenamiento

El modelo es una conversión de Stable Diffusion 1.5, un modelo de difusión latente que genera imágenes a partir de ruido gaussiano guiado por un prompt de texto. El pipeline consta de tres componentes: un codificador de texto CLIP ViT-L/14 que proyecta el prompt a embeddings, un UNet que realiza la denoising iterativa en el espacio latente y un VAE que decodifica el latente a imagen RGB de 512x512. La exportación a ONNX y la cuantización están orientadas a la NPU de Ryzen AI, con el objetivo de reducir el coste computacional y la huella de memoria en inferencia.

No se dispone en la información proporcionada de detalles sobre el proceso de cuantización (número de bits, calibración, capas cuantizadas) ni sobre reentrenamiento adicional. El modelo base Stable Diffusion 1.5 fue entrenado por Stability AI con datos de LAION y publicado bajo CreativeML OpenRAIL-M; esta ficha de AMD no aporta información sobre el dataset de entrenamiento original ni sobre técnicas de alineación como RLHF o DPO, que no aplican a este tipo de modelo de difusión.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con resolución nativa de 512x512.
- Ejecución acelerada en NPU de Ryzen AI mediante ONNX cuantizado.
- Prompts en inglés (el codificador CLIP ViT-L/14 está entrenado principalmente en inglés).
- No soporta tool calling ni function calling.
- No es un modelo de agentes ni de razonamiento multi-paso.
- No dispone de modo thinking, visión de entrada ni audio.
- No soporta edición de imagen por instrucciones (inpainting/outpainting) de forma nativa en esta exportación, salvo que el pipeline ONNX lo exponga (no disponible).

## Casos de uso

- Generación de ilustraciones y assets en local para prototipado de UI: el modelo permite crear imágenes de 512x512 en un portátil con Ryzen AI sin depender de servicios en la nube, útil para maquetas y placeholders.
- Creación de contenido para marketing y redes sociales: con prompts en inglés y la licencia OpenRAIL-M, se pueden generar variaciones de banners y fondos de forma reproducible en el propio equipo.
- Herramientas creativas de escritorio: integración en aplicaciones de diseño o edición que quieran ofrecer generación de imágenes offline aprovechando la NPU y reduciendo el consumo energético frente a GPU.
- Automatización de generación de thumbnails y portadas: el pipeline ONNX puede ejecutarse en lotes desde scripts para producir imágenes consistentes en pipelines de publicación de contenido.
- Educación y demostraciones de IA en el borde: sirve para mostrar difusión latente en hardware Ryzen AI en entornos académicos o de formación, sin necesidad de GPU dedicada.
- Prototipado de pipelines de difusión para investigación: al estar en ONNX, permite inspeccionar y modificar el grafo, medir latencias en NPU y comparar con ejecuciones en CPU o GPU.
- Generación de fondos y texturas para videojuegos indie: con 512x512 nativo y ejecución local, encaja en flujos de trabajo de estudio pequeño que no quieren depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible en la información proporcionada; el repositorio ocupa 13,9 GB, lo que da una cota superior del espacio en disco necesario.
- GPU/NPU recomendadas: NPU de Ryzen AI (requisito de la exportación); no se especifican modelos concretos de CPU ni de NPU en la ficha.
- Compatibilidad con GPU de consumo: no está garantizada por esta exportación, que está orientada a NPU; para RTX 4090 u otras GPU conviene usar la versión original de Stable Diffusion 1.5 en PyTorch o Diffusers.
- Opciones de despliegue: runtime de Ryzen AI para ONNX; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `amd/stable-diffusion-1.5_m1.0_npu` | No disponible (base SD 1.5) | 512x512, prompt 77 tokens | No disponible | CreativeML OpenRAIL-M | Gated en Hugging Face |
| Stable Diffusion 1.5 (Stability AI) | ~860 M UNet (dato de referencia, no confirmado en la ficha) | 512x512, prompt 77 tokens | Benchmark publico en la model card original | CreativeML OpenRAIL-M | Publico en Hugging Face |
| Stable Diffusion XL | No disponible en esta ficha | 1024x1024 | No disponible en esta ficha | CreativeML OpenRAIL++-M | Publico en Hugging Face |
| SD 1.5 ONNX (exportaciones comunitarias) | No disponible | 512x512 | No disponible | CreativeML OpenRAIL-M | Publico en Hugging Face |

La comparativa se limita a señalar que esta ficha es una exportación específica para NPU de Ryzen AI; no se dispone de datos de rendimiento que permitan comparar numéricamente con las alternativas.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso (no generar contenido ilegal, dañino o que viole derechos); conviene revisar los términos completos antes de producción.
- Solo inglés: los prompts en castellano pueden degradar la calidad de la generación.
- Resolución nativa de 512x512: generar a resoluciones mayores requiere upscaling posterior o técnicas adicionales no incluidas en esta exportación.
- Riesgo de sesgos y estereotipos heredados del dataset LAION y del modelo base Stable Diffusion 1.5.
- Riesgo de alucinación visual: el modelo puede generar anatomías incorrectas, texto ilegible y artefactos, especialmente en prompts complejos.
- Dependencia de hardware: la exportación está optimizada para NPU Ryzen AI; en otros hardware el rendimiento puede no ser el esperado o puede requerir reexportación.
- No se dispone de información sobre la cuantización exacta ni sobre precisión numérica, lo que dificulta estimar la pérdida de calidad frente al modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/amd/stable-diffusion-1.5_m1.0_npu
- Paper Stable Diffusion (arXiv:2112.10752): https://arxiv.org/abs/2112.10752
- Paper CLIP (arXiv:2103.00020): https://arxiv.org/abs/2103.00020
- Paper LAION-5B (arXiv:2205.11487): https://arxiv.org/abs/2205.11487
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
