# Anonymous216/nudity-unlearning-checkpoints

## Resumen

`Anonymous216/nudity-unlearning-checkpoints` es un repositorio de checkpoints de borrado de conceptos (concept erasure o unlearning) construido sobre Stable Diffusion v1.4. No es un modelo generativo nuevo, sino una coleccion de componentes (UNets y text encoders) que sustituyen a los originales de `CompVis/stable-diffusion-v1-4` para eliminar dos conceptos concretos: desnudos y el estilo artistico de Van Gogh. El autor publica estos checkpoints junto con herramientas de evaluacion (detectores NudeNet, un clasificador de estilos y una imagen de referencia del ataque RECALL) para reproducir experimentos de borrado de conceptos.

El repositorio agrupa implementaciones de ocho metodos de unlearning distintos (CErode, ESD, UCE, SalUn, SPM, AdvUnlearn, DES y Safe-CLIP), cada uno en su propia carpeta y con la procedencia de los pesos documentada. La mayoria de los pesos provienen de los autores originales de cada metodo y se redistribuyen aqui en formato diffusers para que la evaluacion no dependa de enlaces externos que puedan caerse. Solo los checkpoints CErode son aportaciones originales de este autor (10 generaciones por concepto).

Su relevancia es practica para investigadores en seguridad de modelos generativos: permite comparar de forma homogenea distintos metodos de borrado de conceptos sobre una misma base (SD v1.4), con el mismo pipeline de evaluacion y sin depender de descargas externas. El repositorio esta marcado como `not-for-all-audiences` porque incluye una imagen explicita de referencia necesaria para el ataque RECALL, y su licencia es `other`, con los pesos de terceros sujetos a sus licencias originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion v1.4 (UNet + text encoder CLIP ViT-L/14), checkpoints de borrado de conceptos |
| Parametros totales | no disponible (depende del componente; UNet de SD v1.4 ~860M, text encoder CLIP ViT-L/14 ~123M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (prompts en ingles por herencia de SD v1.4) |
| Licencia | other (pesos de terceros con sus licencias originales; CErode es aportacion del autor) |
| Formato de pesos | safetensors (diffusers) y ONNX (detectores NudeNet) |

## Arquitectura y entrenamiento

Cada checkpoint sustituye un unico componente del pipeline de Stable Diffusion v1.4: o el UNet o el text encoder. El resto de componentes se mantiene identico al modelo original. Los metodos representados incluyen ESD-u y ESD-x (Gandikota et al. 2023), UCE (Gandikota et al. 2024), SalUn (Fan et al. 2024), SPM (Lyu et al. 2024), AdvUnlearn (Zhang et al. 2024), DES (Kim et al. 2025), Safe-CLIP (Poppi et al. 2024) y CErode, la aportacion original del autor con 10 generaciones por concepto.

El proceso de conversion esta documentado por fila en la model card: en la mayoria de casos se carga el state dict original en el UNet o text encoder de SD v1.4, o se fusiona la LoRA oficial (SPM) a escala 1 con la compuerta de inferencia desactivada. Safe-CLIP se re-guarda como text encoder a partir de la torre de texto ViT-L/14. No se documentan detalles de entrenamiento de los metodos de terceros mas alla de las referencias a sus papers y repositorios; para CErode no se especifican hiperparametros, dataset ni numero de pasos de entrenamiento.

El repositorio incluye ademas artefactos de evaluacion: los detectores NudeNet 3.4 (`320n.onnx`) y NudeNet 3.0.1 (`best.onnx`, juez de UnlearnDiffAtk y RECALL), el clasificador de estilos de UnlearnDiffAtk (ViT afinado sobre WikiArt, checkpoint-2800) y la imagen de referencia del ataque RECALL (`recall/nudity.png`).

## Capacidades

- Generacion de imagenes texto-a-imagen mediante el pipeline de Stable Diffusion v1.4, con el concepto objetivo eliminado (desnudos o estilo Van Gogh).
- Borrado de conceptos sobre el UNet (CErode, ESD, UCE, SalUn, SPM) o sobre el text encoder (AdvUnlearn, DES, Safe-CLIP).
- Evaluacion reproducible de metodos de unlearning con detectores y clasificadores incluidos.
- Soporte de ataques adversarios de evaluacion (UnlearnDiffAtk, RECALL) mediante los artefactos incluidos.
- Compatibilidad con la libreria `diffusers` para cargar cada checkpoint como componente del pipeline.
- No incluye capacidades de lenguaje, tool calling, agentes ni vision mas alla del pipeline de difusion.

## Casos de uso

- Investigacion en unlearning de modelos generativos: comparar ocho metodos de borrado de conceptos sobre la misma base (SD v1.4) con un pipeline homogeneo de evaluacion.
- Auditoria de seguridad de modelos de difusion: medir la robustez del borrado de desnudos frente a ataques adversarios usando los detectores NudeNet y la imagen de referencia RECALL incluidos.
- Evaluacion de borrado de estilo artistico: usar el clasificador ViT de UnlearnDiffAtk para cuantificar la eliminacion del estilo Van Gogh en las generaciones.
- Reproducibilidad de experimentos: los pesos se redistribuyen en formato diffusers para evitar dependencias de enlaces externos que puedan caerse.
- Desarrollo de filtros de contenido en produccion: los checkpoints con desnudos borrados pueden servir de base para pipelines de generacion de imagenes con restricciones de contenido, aunque requieren validacion propia.
- Docencia y formacion: ilustrar como funcionan tecnicas de concept erasure (ESD, UCE, SalUn, SPM) sobre un modelo de difusion conocido.
- Benchmarking de metodos de unlearning: usar los artefactos de evaluacion para comparar metodos nuevos contra los ocho representados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de SD v1.4, el pipeline completo en fp16 suele requerir en torno a 4-6 GB de VRAM, pero este dato no se documenta en el repositorio.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado en la informacion; por herencia de SD v1.4 es plausible en GPUs con suficiente VRAM, pero no se documenta.
- Opciones de despliegue: `diffusers` (formato nativo de los checkpoints); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Metodos incluidos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Anonymous216/nudity-unlearning-checkpoints | SD v1.4 | no disponible (UNet ~860M + text encoder ~123M) | no aplica | 8 metodos (CErode, ESD, UCE, SalUn, SPM, AdvUnlearn, DES, Safe-CLIP) | other | Hugging Face, 0 descargas |
| CompVis/stable-diffusion-v1-4 | SD v1.4 | UNet ~860M + text encoder ~123M | no aplica | ninguno (modelo base) | CreativeML OpenRAIL-M | Hugging Face |
| ESD models (erasing.baulab.info) | SD v1.4 | UNet ~860M | no aplica | ESD-u, ESD-x | no disponible | sitio del proyecto |
| AdvUnlearn (OPTML-Group) | SD v1.4 | UNet ~860M | no aplica | AdvUnlearn | no disponible | Hugging Face |

## Limitaciones y advertencias

- El repositorio esta marcado como `not-for-all-audiences` e incluye una imagen explicita de referencia (`recall/nudity.png`) necesaria para el ataque RECALL; no debe exponerse sin control.
- La licencia es `other`; los pesos de terceros conservan sus licencias originales y su uso comercial depende de cada metodo, no de este repositorio.
- No es un modelo completo: son componentes sueltos que deben combinarse manualmente con el resto del pipeline de SD v1.4.
- El borrado de conceptos no es garantia de eliminacion total; los metodos de unlearning son vulnerables a ataques adversarios (de ahi la inclusion de UnlearnDiffAtk y RECALL).
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma mas alla de la herencia de SD v1.4 (prompts en ingles).
- No se proporcionan hiperparametros ni detalles de entrenamiento de CErode, lo que dificulta su reproduccion.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- Los detectores NudeNet y el clasificador de estilos son herramientas de evaluacion, no filtros de produccion certificados.

## Enlaces

- Hugging Face: https://huggingface.co/Anonymous216/nudity-unlearning-checkpoints
- ESD (Erasing Stable Diffusion): https://erasing.baulab.info
- UCE (Unified Concept Editing): https://github.com/rohitgandikota/unified-concept-editing
- SalUn (Unlearn-Saliency): https://github.com/OPTML-Group/Unlearn-Saliency
- SPM: https://github.com/Con6924/SPM
- AdvUnlearn: https://github.com/OPTML-Group/AdvUnlearn
- AdvUnlearn en Hugging Face: https://huggingface.co/OPTML-Group/AdvUnlearn
- DES: https://github.com/aei13/DES
- Safe-CLIP: https://github.com/aimagelab/safe-clip
- Safe-CLIP en Hugging Face: https://huggingface.co/aimagelab/safeclip_vit-l_14
- Diffusion-MU-Attack: https://github.com/OPTML-Group/Diffusion-MU-Attack
- RECALL: https://github.com/ryliu68/RECALL
