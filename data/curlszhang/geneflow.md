# curlszhang/GeneFlow

## Resumen

GeneFlow es un modelo generativo de aprendizaje profundo desarrollado por el autor de Hugging Face `curlszhang` (con codigo companion en el repositorio `ZZhangsm/GeneFlow`) que infiere expresion genica espacialmente resuelta a partir de imagenes de histologia. El problema que aborda es la prediccion de perfiles de expresion genica virtuales a partir de caracteristicas morfologicas de tejido teñido con H&E, una tarea central en transcriptomica espacial que tradicionalmente requiere tecnicas costosas y destructivas como Visium o Slide-seq.

El modelo combina embeddings precomputados de histologia (UNI v1 de 1.024 dimensiones y CONCH de 512 dimensiones), un tokenizador de genes aprendido y un backbone transformer de estilo DiT (Diffusion Transformer) entrenado con flow matching. El repositorio distribuye seis conjuntos de checkpoints preentrenados para cuatro cohortes del dataset HEST: her2st (paneles de 1.000, 3.000 y 11.871 genes), kidney, mouse_brain y PRAD, todos con paneles de 1.000 genes. El repositorio pesa 9,4 GB e incluye tambien caracteristicas de imagen H&E precomputadas para 96 laminas (146.097 spots, 7,18 GB).

La relevancia actual radica en que GeneFlow propone un enfoque eficiente para paneles geneticos grandes (hasta 11.871 genes en her2st), con inferencia mas rapida que alternativas previas, segun el articulo asociado "More Genes, Faster Inference: Efficient Large-Panel Spatial Transcriptomics Prediction from Histology" (OpenReview).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo DiT con flow matching y tokenizador de genes aprendido |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo multimodal biologico, no linguistico) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | PyTorch (`.pt`) con `config.json` y lista de genes asociada |

## Arquitectura y entrenamiento

GeneFlow emplea un backbone transformer de estilo DiT (Diffusion Transformer) entrenado mediante flow matching para generar perfiles de expresion genica virtuales condicionados por embeddings de imagen de histologia. El pipeline combina tres componentes: embeddings precomputados de parches H&E (UNI v1, 1.024 dimensiones; CONCH, 512 dimensiones), un tokenizador de genes aprendido que mapea identidades geneticas a representaciones, y el backbone transformer que modela la distribucion condicional de expresion por spot espacial.

El entrenamiento utiliza el dataset HEST (`MahmoodLab/hest`) con cohortes her2st, kidney, mouse_brain y PRAD. Se emplean embeddings aumentados durante el entrenamiento (siete vistas transformadas por spot, con tensores de forma `[N, 7, D]`) y embeddings no aumentados durante el muestreo. El repositorio incluye caracteristicas precomputadas para 96 laminas y 146.097 spots. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, composicion detallada del dataset ni sobre el uso de RLHF o DPO (no aplicables a este dominio). La innovacion tecnica destacable es el uso de flow matching con un tokenizador de genes para escalar a paneles de hasta 11.871 genes con inferencia eficiente.

## Capacidades

- Inferencia de expresion genica espacialmente resuelta a partir de imagenes de histologia H&E.
- Generacion de perfiles de expresion virtuales para paneles de 1.000, 3.000 y hasta 11.871 genes (segun checkpoint).
- Procesamiento de embeddings de imagen precomputados con UNI v1 (1.024 dimensiones) y CONCH (512 dimensiones).
- Soporte para cuatro cohortes de tejido: her2st (cancer de mama HER2+), kidney (riñon), mouse_brain (cerebro de raton) y PRAD (adenocarcinoma de prostata).
- Entrenamiento con aumentacion de datos (siete vistas transformadas por spot espacial).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades linguisticas o multilingues (es un modelo de dominio biologico, no un LLM).
- No dispone de modo thinking, vision general ni audio.

## Casos de uso

- Prediccion de expresion genica en cancer de mama HER2+: usar el checkpoint `her2st_all` (11.871 genes) para inferir perfiles de expresion a partir de laminas H&E de pacientes con cancer HER2+, permitiendo caracterizar heterogeneidad espacial sin secuenciacion destructiva.
- Analisis de tejido renal en investigacion traslacional: emplear `kidney_1k` para generar expresiones virtuales de 1.000 genes en laminas de riñon, facilitando estudios de enfermedad renal donde el tejido es escaso.
- Estudio de neurociencia en modelos murinos: usar `mouse_brain_1k` para predecir expresion espacial en cerebro de raton, acelerando experimentos de mapeo transcriptomico en modelos animales.
- Caracterizacion de adenocarcinoma de prostata: aplicar `PRAD_1k` para inferir expresion genica en laminas de prostata y priorizar regiones de interes para validacion experimental.
- Priorizacion de regiones para secuenciacion espacial: usar GeneFlow para predecir expresion en laminas H&E completas y seleccionar spots candidatos antes de ejecutar Visium o Slide-seq, reduciendo costes.
- Integracion en pipelines de patologia computacional: combinar los embeddings UNI/CONCH precomputados con GeneFlow para enriquecer analisis morfologicos con informacion transcriptomica virtual en flujos de investigacion.
- Validacion de biomarcadores en cohortes grandes: aplicar los checkpoints de 1.000 genes sobre las 96 laminas con caracteristicas precomputadas (146.097 spots) para explorar asociaciones gen-morfologia a escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El articulo asociado ("More Genes, Faster Inference: Efficient Large-Panel Spatial Transcriptomics Prediction from Histology", OpenReview) podria contener metricas comparativas, pero no se han incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo pesa 9,4 GB, pero el tamaño por checkpoint individual no se detalla; los checkpoints de paneles grandes (her2st_all con 11.871 genes) probablemente requieran mas memoria que los de 1.000 genes.
- GPU recomendadas: no disponible. El README indica que los scripts por defecto apuntan a GPUs CUDA, pero no especifica modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: scripts de PyTorch con entorno Conda (`environment.yml`), descarga via `huggingface_hub` (`snapshot_download`, `hf_hub_download`) o CLI `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles. El titulo del articulo sugiere "Faster Inference" como contribucion, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. GeneFlow pertenece a la categoria de modelos de prediccion de transcriptomica espacial desde histologia (junto con enfoques como los evaluados en el benchmark HEST), pero no se han incluido datos de alternativas concretas en la documentacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeneFlow | no disponible | no disponible | no disponible | cc-by-nc-4.0 | Hugging Face (curlszhang/GeneFlow) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion expresa; solo permite uso no comercial.
- Modelo de dominio biologico especifico: no es un LLM ni un modelo multimodal general; no debe usarse fuera de tareas de transcriptomica espacial desde histologia.
- Cobertura limitada a cuatro cohortes (her2st, kidney, mouse_brain, PRAD) y a paneles de genes predefinidos por checkpoint; no generaliza automaticamente a otros tejidos o paneles.
- Dependencia de embeddings precomputados de UNI v1 y CONCH: el rendimiento depende de la calidad y disponibilidad de estas caracteristicas, que deben generarse o descargarse por separado.
- Riesgo de alucinacion biologica: al ser un modelo generativo, puede producir perfiles de expresion plausibles pero no reales; requiere validacion experimental.
- Sin datos publicados de benchmarks en la informacion disponible, lo que impide evaluar su precision frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion limitado.
- Tamaño del repositorio (9,4 GB) y de las caracteristicas (7,18 GB adicionales) implican requisitos de almacenamiento considerables.
- No se especifican requisitos de VRAM ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/curlszhang/GeneFlow
- Checkpoints: https://huggingface.co/curlszhang/GeneFlow/tree/main/checkpoints
- Caracteristicas precomputadas: https://huggingface.co/curlszhang/GeneFlow/tree/main/features
- Codigo (GitHub): https://github.com/ZZhangsm/GeneFlow
- Articulo (OpenReview): https://openreview.net/forum?id=w1eSNwUusO
- Dataset HEST: https://github.com/mahmoodlab/HEST
- Imagen de vision general: https://raw.githubusercontent.com/ZZhangsm/GeneFlow/main/assets/overview.png
