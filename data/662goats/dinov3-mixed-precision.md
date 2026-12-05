# 662goats/dinov3-mixed-precision

## Resumen

PRISM (Precision Recovery through Importance and Sensitivity Mapping) es un proyecto academico de la asignatura ECE662 que investiga cuanto rendimiento de clasificacion se puede recuperar restaurando selectivamente pesos cuantizados en backbones de vision congelados. El repositorio, publicado por el usuario 662goats bajo el identificador `dinov3-mixed-precision`, no contiene un modelo generativo ni un checkpoint entrenado de proposito, sino el codigo de experimentacion y los resultados guardados (CSV y JSON) de barridos de cuantizacion sobre DINOv3 ViT-B/16 y ConvNeXt-B.

El trabajo emplea los backbones DINOv3 ViT-B/16 (entrada de 256x256) y ConvNeXt-B (224x224) mediante implementaciones de `timm`, congelados, y ajusta un clasificador lineal fijo en caracteristicas FP32 para cada combinacion de modelo y dataset. Sobre esa base se realizan barridos de falsa INT4 (fake-INT4) que miden top-1 accuracy y macro-F1 con ejecucion en FP32, ademas de benchmarks de despliegue nativo que comparan implementaciones NVFP4 e INT8 frente a BF16 denso.

La relevancia actual del proyecto es metodologica: propone siete funciones de puntuacion (error cuadratico, error normalizado, magnitud de peso, aleatorio, error de activacion, error de gradiente y Hessiano diagonal con signo) para decidir que pesos restaurar a mayor precision bajo un presupuesto fijo, y evalua la recuperacion de precision en Imagenette, ImageNet-100 e ImageNet-1k. Es material de referencia para quienes investigan cuantizacion post-entrenamiento selectiva en modelos de vision, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv3 ViT-B/16) y CNN (ConvNeXt-B), ambos congelados con clasificador lineal |
| Parametros totales | No disponible (depende del backbone; ViT-B y ConvNeXt-B son de escala base, cifra exacta no publicada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada ViT 256x256, ConvNeXt 224x224) |
| Tipos de cuantizacion | Fake-INT4 (granularidad por canal o por tensor), NVFP4 nativo, INT8 nativo, BF16 denso como referencia |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | No disponible en el repositorio; los pesos DINOv3 subyacentes se rigen por la licencia DINOv3 de Meta |
| Formato de pesos | `model.safetensors` (checkpoints de timm cargados desde el Hub o en local) |

## Arquitectura y entrenamiento

El proyecto no entrena backbones: usa DINOv3 ViT-B/16 y ConvNeXt-B preentrenados y congelados, y ajusta un clasificador lineal sobre caracteristicas FP32 para cada par modelo-dataset. La experimentacion se centra en la cuantizacion: los barridos fake-INT4 simulan precision reducida manteniendo la ejecucion en FP32, mientras que los benchmarks nativos comparan NVFP4 e INT8 reales contra BF16 denso. La restauracion selectiva se controla con `--granularity` (canal o tensor) y `--restore-granularity` (peso, canal, capa, cabeza, bloque32 o bloque128), y el presupuesto se mide sobre pesos Linear y Conv2d elegibles.

Las siete funciones de puntuacion son `squared_error`, `normalized_error`, `weight_magnitude`, `random`, `activation_error` (residuos cuadraticos ponderados por activaciones de entrada), `gradient_error` (residuos absolutos ponderados por gradientes de perdida por imagen) y `hessian_signed` (Hessiano diagonal con signo por mitad del residuo cuadratico, donde las puntuaciones negativas reducen la prioridad de restauracion). La calibracion de regiones salientes usa estadisticas de activacion del cuarto superior de regiones espaciales rankeadas. El entorno de referencia de los runs guardados es una RTX 5080 Laptop GPU bajo WSL, Python 3.13, PyTorch 2.14.1 con CUDA 13.0, torchvision 0.29.1, timm 1.0.30 y Triton 3.8.0; NVFP4 requiere una GPU SM120 y una build que exponga `torch.nn.functional.scaled_mm`.

## Capacidades

- Extraccion de caracteristicas de imagen con backbones DINOv3 ViT-B/16 y ConvNeXt-B mediante `timm`.
- Clasificacion de imagenes con clasificador lineal fijo sobre caracteristicas congeladas en Imagenette (10 clases), ImageNet-100 (100 clases) e ImageNet-1k (1.000 clases).
- Evaluacion de cuantizacion fake-INT4 con siete estrategias de puntuacion de importancia y sensibilidad.
- Restauracion selectiva de pesos bajo presupuesto, con granularidades de peso, canal, capa, cabeza y bloques de 32 o 128.
- Benchmarks de despliegue nativo NVFP4 e INT8 frente a BF16 denso.
- Calibracion por regiones espaciales salientes en ViT y ConvNeXt.
- Soporte de ejecucion en CPU, GPU CUDA y WSL; no incluye generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Investigacion en cuantizacion post-entrenamiento: sirve para comparar estrategias de seleccion de pesos a restaurar bajo un presupuesto fijo y medir la recuperacion de top-1 y macro-F1 en clasificacion de imagenes.
- Evaluacion de robustez de backbones de vision: permite cuantificar cuanto degrada la INT4 falsa a DINOv3 y ConvNeXt en Imagenette, ImageNet-100 e ImageNet-1k antes de comprometerse con un despliegue real.
- Seleccion de hardware para despliegue en el borde: los benchmarks NVFP4 e INT8 frente a BF16 ayudan a decidir que precision nativa usar en GPUs SM120 y entornos con memoria limitada.
- Reproducibilidad academica: el repositorio incluye codigo, CSV y JSON de resultados, util para replicar experimentos de la asignatura ECE662 o extenderlos con nuevas funciones de puntuacion.
- Estudio de calibracion por regiones: los runners de parches salientes permiten analizar si priorizar regiones espaciales de alta activacion mejora la recuperacion de precision frente a metricas puramente de pesos.
- Base para pipelines de feature extraction congelada: el clasificador lineal fijo sobre caracteristicas FP32 sirve como linea base reproducible para tareas de clasificacion con backbone congelado.
- Analisis comparativo ViT frente a CNN bajo cuantizacion: el diseno emparejado (mismo dataset, mismo protocolo) permite contrastar la sensibilidad a INT4 de un transformer y de una ConvNeXt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la metodologia y los comandos de ejecucion, pero no incluye cifras concretas de top-1 accuracy, macro-F1 ni latencia.

## Requisitos de hardware

- VRAM estimada: no disponible. Los backbones ViT-B y ConvNeXt-B son de escala base y caben con holgura en GPUs de consumo en BF16, pero la model card no publica cifras de memoria.
- GPU de referencia de los runs guardados: RTX 5080 Laptop GPU bajo WSL.
- NVFP4 nativo: requiere GPU con capacidad de computo SM120 y una build de PyTorch que exponga `torch.nn.functional.scaled_mm`.
- CPU: soportada para evaluacion mediante las wheels CPU de PyTorch.
- Despliegue: scripts propios en Python con PyTorch, torchvision, timm y Triton; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PRISM (dinov3-mixed-precision) | Backbones base (ViT-B/16, ConvNeXt-B) | 256x256 (ViT), 224x224 (ConvNeXt) | Clasificacion y extraccion de caracteristicas con cuantizacion | No disponible en el repo; pesos DINOv3 bajo licencia de Meta | Hugging Face, codigo y resultados |
| DINOv3 ViT-B/16 (original) | Escala base | 256x256 | Extraccion de caracteristicas y vision autosupervisada | Licencia DINOv3 de Meta | Hugging Face y Meta |
| ConvNeXt-B (original) | Escala base | 224x224 | Clasificacion y extraccion de caracteristicas | No disponible | Hugging Face y timm |

## Limitaciones y advertencias

- No es un modelo entrenado ni un checkpoint listo para produccion: es un repositorio de experimentos con backbones congelados y un clasificador lineal fijo.
- Los barridos fake-INT4 no ejecutan cuantizacion real; simulan INT4 en FP32, por lo que sus resultados no equivalen al rendimiento de un despliegue cuantizado nativo.
- Los benchmarks nativos NVFP4 requieren hardware SM120 especifico y una build concreta de PyTorch; no son reproducibles en cualquier GPU.
- La licencia del repositorio no esta declarada; los pesos DINOv3 subyacentes se rigen por la licencia DINOv3 de Meta, lo que condiciona el uso comercial.
- No hay informacion sobre sesgos, alucinacion ni limitaciones idiomaticas porque el modelo no genera texto.
- El entrenamiento con ImageNet-1k requiere aceptar los terminos del dataset, autenticarse y disponer de unos 350 GB libres para descargas y caches Arrow.
- El proyecto es de alcance academico (ECE662) y no declara validacion fuera de los tres datasets evaluados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/662goats/dinov3-mixed-precision
- Pesos ViT: https://huggingface.co/darrenli003/vit_base_patch16_dinov3.lvd1689m
- Pesos ConvNeXt: https://huggingface.co/darrenli003/convnext_base.dinov3_lvd1689m
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
- Imagenette: https://github.com/fastai/imagenette
- Espejo de ImageNet-100: https://huggingface.co/datasets/asafaa/imagenet100-cmc
- Dataset ImageNet-1k: https://huggingface.co/datasets/ILSVRC/imagenet-1k
- Matriz de wheels de PyTorch: https://pytorch.org/get-started/previous-versions/
- Instalador de PyTorch: https://pytorch.org/get-started/locally/
