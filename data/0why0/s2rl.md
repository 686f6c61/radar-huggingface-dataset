# 0why0/S2RL

## Resumen

S²-RL (Sample-Set Dual Reinforcement Learning) es un conjunto de adaptadores LoRA y datasets destilados para segmentación semántica generativa, desarrollado por Haoyu Wang, Fei Zhou, Qingqing Qiu, Lei Zhang, Wei Wei y Chen Ding (Universidad Politécnica del Noroeste y Universidad de Correos y Telecomunicaciones de Xi'an, según los perfiles enlazados). El repositorio no contiene un modelo de lenguaje, sino los artefactos experimentales del artículo arXiv:2610.35491: dos adaptadores LoRA (uno para ADE20K y otro para COCO) montados sobre Stable Diffusion 3.5 Medium, junto con 10 archivos de datos que suman 21.700 pares imagen-máscara.

El problema que aborda es el de la destilación de datasets para segmentación semántica: generar un conjunto reducido de imágenes sintéticas con pseudo-etiquetas que permita entrenar un segmentador downstream con un presupuesto de datos muy inferior al del dataset original. S²-RL emplea un esquema de aprendizaje por refuerzo dual sobre conjuntos de muestras para seleccionar y refinar esas imágenes generadas. Es relevante porque propone una alternativa generativa al muestreo clásico (Random, Uniform, Herding, K-Center) y publica tanto los adaptadores como los datasets destilados para reproducir los experimentos.

El repositorio ocupa 3,0 GB, usa la librería PEFT, está etiquetado como `text-to-image` y `semantic-segmentation`, y se distribuye bajo licencia MIT. No es un modelo de propósito general: es material de investigación orientado a reproducir y evaluar el método S²-RL.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre Stable Diffusion 3.5 Medium (modelo base de difusión texto-a-imagen) |
| Parámetros totales | No disponible (el repositorio contiene adaptadores LoRA, no pesos completos; el tamaño del repo es de 3,0 GB incluyendo datasets) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (el pipeline es texto-a-imagen; los prompts del artículo son en inglés según los ejemplos de la model card) |
| Licencia | MIT (las contribuciones de S²-RL; los componentes de terceros mantienen sus licencias originales) |
| Formato de pesos | Safetensors (`adapter_model.safetensors` + `adapter_config.json`), más archivos `.tar.gz` con datasets en JPEG y PNG |

## Arquitectura y entrenamiento

El componente entrenable son dos adaptadores LoRA de bajo rango aplicados sobre Stable Diffusion 3.5 Medium, uno por dataset (ADE20K y COCO). El método S²-RL se describe en el artículo como "Sample-Set Dual Reinforcement Learning for Generative Semantic Segmentation Dataset Distillation": un esquema de RL dual que opera sobre conjuntos de muestras para destilar datasets de segmentación mediante generación de imágenes y pseudo-etiquetas. La model card no detalla la arquitectura interna del módulo de RL, el número de pasos de entrenamiento, el tamaño del dataset de entrenamiento ni si se usó RLHF o DPO; esos datos deben consultarse en el paper y en el repositorio de código.

Los datasets publicados cubren tres presupuestos por dataset y cinco conjuntos por presupuesto. En ADE20K las ratios son 0,0025, 0,005 y 0,01, con 50, 101 y 202 pares imagen-máscara por conjunto. En COCO las ratios son 0,000625, 0,00125 y 0,0025, con 73, 147 y 295 pares por conjunto. Las máscaras de ADE20K usan etiquetas 1..150 con 0 ignorado; las de COCO usan 0..132 con 255 ignorado. Se incluyen además subconjuntos de datos reales seleccionados con cuatro líneas base (Random, Uniform, Herding, K-Center) para comparar.

## Capacidades

- Generación de imágenes condicionada por texto mediante el modelo base Stable Diffusion 3.5 Medium.
- Generación de pares imagen-máscara de segmentación semántica para ADE20K (150 clases) y COCO (133 clases).
- Destilación de datasets: producción de conjuntos reducidos de imágenes sintéticas con pseudo-etiquetas para entrenar segmentadores downstream.
- Selección de subconjuntos de datos reales mediante líneas base de muestreo (Random, Uniform, Herding, K-Center).
- Integración con el ecosistema PEFT para cargar los adaptadores LoRA sobre el modelo base.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades multilingües documentadas.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Reproducción de experimentos de destilación de datasets: cargar los adaptadores LoRA de ADE20K o COCO sobre Stable Diffusion 3.5 Medium y ejecutar el script de generación del repositorio de código para regenerar los conjuntos destilados y comparar métricas con las líneas base.
- Entrenamiento de segmentadores con presupuesto reducido: usar los archivos `S2RL.tar.gz` como dataset de entrenamiento para un segmentador downstream y evaluar la caída de rendimiento frente al dataset completo, aprovechando que cada conjunto contiene entre 50 y 295 pares según presupuesto.
- Investigación en destilación generativa: emplear los subconjuntos Random, Uniform, Herding y K-Center como referencias controladas para medir la ganancia del esquema de RL dual frente a métodos de selección clásicos.
- Aumento de datos para segmentación: combinar las imágenes sintéticas con pseudo-etiquetas de S²-RL con datos reales para cubrir clases poco representadas en ADE20K o COCO.
- Benchmarking de métodos de selección de datos: usar los manifiestos `_manifest.json` y los cinco conjuntos por presupuesto para evaluar la varianza de los métodos de muestreo en tareas de segmentación.
- Desarrollo de pipelines de segmentación semántica en entornos con anotación escasa: sustituir parte del etiquetado manual por pseudo-etiquetas generadas, siempre que el dominio objetivo se parezca a ADE20K o COCO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente enlaza al artículo arXiv:2610.35491 y al repositorio de código, sin incluir tablas de métricas (mIoU u otras) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia general, Stable Diffusion 3.5 Medium en precisión completa requiere del orden de 10-16 GB de VRAM; con cuantización o descarga de componentes puede reducirse, pero no hay cifras oficiales en la información proporcionada.
- GPU recomendadas: no disponible. El modelo base Stable Diffusion 3.5 Medium es ejecutable en GPUs de consumo de gama alta (por ejemplo, RTX 4090) y en GPUs de datacenter (A100, H100), pero la model card no especifica requisitos.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 16 GB o más de VRAM, aunque no está confirmado en la documentación.
- Opciones de despliegue: los adaptadores se cargan con PEFT sobre Stable Diffusion 3.5 Medium; el repositorio de código en GitHub describe el script de generación. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros adaptadores LoRA de destilación de datasets ni con otros métodos de destilación de segmentación semántica. Los únicos puntos de comparación mencionados son las líneas base de selección de datos (Random, Uniform, Herding, K-Center), que no son modelos sino métodos de muestreo.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje ni un modelo de propósito general: es un conjunto de adaptadores LoRA y datasets para un artículo de investigación concreto.
- Los adaptadores están entrenados específicamente para ADE20K y COCO; su uso fuera de esos dominios o esquemas de clases no está validado.
- El pipeline es texto-a-imagen con prompts en inglés según los ejemplos de la model card; no hay soporte multilingüe documentado.
- Riesgo de alucinación en el sentido de imágenes generadas que no se corresponden fielmente con las pseudo-etiquetas; la model card no reporta métricas de fidelidad.
- Las licencias de los componentes de terceros (Stable Diffusion 3.5 Medium y los datasets originales ADE20K y COCO) se mantienen y deben revisarse antes de uso comercial; la licencia MIT solo cubre las contribuciones de S²-RL.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es material reciente y poco validado por la comunidad.
- No se proporcionan datos de sesgo, robustez ni evaluación cualitativa en la información disponible.
- El tamaño del repositorio (3,0 GB) incluye los datasets; descargar solo los adaptadores requiere seleccionar los archivos `adapter_model.safetensors` y `adapter_config.json` concretos.

## Enlaces

- Hugging Face: https://huggingface.co/0why0/S2RL
- Artículo arXiv: https://arxiv.org/abs/2610.35491
- Página del proyecto: https://00why00.github.io/S2RL/
- Repositorio de código: https://github.com/00why00/S2RL
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Licencia: https://github.com/00why00/S2RL/blob/main/LICENSE
- Perfil del autor principal: https://haoyuwang.com
