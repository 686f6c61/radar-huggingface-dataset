# jiaweichen-pjlab/VLM3D2025-Task1-ReportGeneration

## Resumen

VLM3D2025-Task1-ReportGeneration es un modelo multimodal de generacion de informes radiologicos a partir de tomografias computarizadas (TC) de torax en 3D, desarrollado por el equipo Medical Image Insights en colaboracion con la Xi'an Jiaotong University, la Tsinghua University y la Shanghai Jiaotong University. Se trata de la propuesta presentada al track de Report Generation del challenge VLM3D@MICCAI 2025, donde obtuvo el primer puesto en la clasificacion oficial.

El modelo sigue la arquitectura MedM-VL: combina un codificador visual SigLIP2-so400m-patch14-384 con un modelo de lenguaje Qwen3-8B, unidos mediante un conector entrenado. El checkpoint publicado corresponde al ajuste fino sobre el dataset CT-RATE, orientado a generar descripciones textuales estructuradas de hallazgos en TC de torax condicionadas por etiquetas diagnosticas previas (CT_CLS8).

Su relevancia radica en que aborda una tarea clinica compleja (generacion automatica de informes a partir de volumenes 3D) con un enfoque guiado por priors anatomicos y diagnosticos, y lo hace con pesos abiertos bajo licencia no comercial. El repositorio ocupa 19,4 GB y se distribuye en cuatro shards de safetensors junto con configuracion y tokenizer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MedM-VL (codificador visual SigLIP2 + LLM Qwen3-8B + conector) |
| Parametros totales | no disponible (el autor indica que el recuento no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC 4.0 (solo uso no comercial) |
| Formato de pesos | safetensors (4 shards) + config y tokenizer |

## Arquitectura y entrenamiento

El modelo emplea un esquema de vision-lenguaje con tres componentes: un codificador de imagen `google/siglip2-so400m-patch14-384`, un modelo de lenguaje `Qwen/Qwen3-8B` y un conector que proyecta las representaciones visuales al espacio del LLM. El checkpoint publicado se denomina `final-MedM-VL-siglip-384-qwen3-8b-finetune`.

El entrenamiento se realizo sobre el dataset CT-RATE (volumenes de TC de torax con informes asociados). El proceso consta de dos fases: una fase de preentrenamiento en la que el codificador y el LLM permanecen congelados y solo se entrena el conector durante 1 epoca; y una fase de ajuste fino en la que se entrenan codificador, LLM y conector durante 1 epoca adicional. La inferencia se condiciona a etiquetas predichas por el modelo de clasificacion CT_CLS8, lo que introduce un prior diagnostico antes de la generacion del informe (en linea con el titulo del paper, "Diagnose Before Reporting").

## Capacidades

- Generacion de informes radiologicos en texto a partir de volumenes de TC de torax 3D.
- Procesamiento de imagenes medicas 3D (volumenes CT) mediante codificador SigLIP2 adaptado.
- Condicionamiento por etiquetas diagnosticas (CT_CLS8) para guiar la generacion.
- Generacion de texto en lenguaje natural con el backbone Qwen3-8B.
- No se documenta soporte de tool calling, function calling ni modo agente.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- No se documentan capacidades de vision general fuera del dominio de TC de torax, ni audio, ni modo thinking explicito.

## Casos de uso

- Generacion asistida de informes de TC de torax: el modelo produce un borrador de informe a partir del volumen y las etiquetas predichas, que el radiologo revisa y edita, reduciendo el tiempo de dictado.
- Triage y priorizacion en radiologia: al condicionar la generacion a etiquetas CT_CLS8, permite generar informes preliminares para estudios con hallazgos detectados, agilizando la lectura de casos urgentes.
- Investigacion en imagenes medicas: sirve como baseline reproducible para experimentos de generacion de informes sobre CT-RATE, con codigo de inferencia publicado.
- Evaluacion comparativa de modelos medicos: al ser el primer puesto del leaderboard VLM3D 2025, se usa como referencia para medir nuevos enfoques con las metricas BLEU-4, ROUGE-L, CIDEr y RadBERT F1.
- Docencia y formacion: permite ilustrar como un pipeline vision-lenguaje transforma un volumen 3D en texto estructurado, con pesos y codigo abiertos para uso academico.
- Prototipado de sistemas de soporte a la decision: integrado en un flujo donde primero se ejecuta el clasificador de anomalias (Task 2) y despues el generador de informes (Task 1).

## Benchmarks y rendimiento

Evaluacion local sobre CT-RATE `valid_fixed` (3.039 volumenes CT), condicionada a etiquetas CT_CLS8 predichas. El autor advierte que `valid` estaba incluido en los datos de ajuste fino, por lo que son cifras in-sample.

| Metrica | Valor |
|---|---:|
| BLEU-4 | 0.2146 |
| BLEU-mean | 0.3000 |
| ROUGE-L | 0.3424 |
| CIDEr | 0.1975 |
| RadBERT Macro F1 | 0.5494 |
| RadBERT Micro F1 | 0.5963 |
| CRG | 0.5431 |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el autor no verifica el recuento de parametros. El repositorio ocupa 19,4 GB en safetensors, lo que da una cota inferior del espacio en disco necesario.
- GPU recomendadas: no disponibles en la documentacion. Por el tamano del checkpoint (19,4 GB) y el backbone Qwen3-8B, se requiere una GPU con al menos ~24 GB de VRAM para cargar los pesos en precision nativa; no es un dato confirmado por el autor.
- Cabe en GPU consumer: no confirmado; probablemente no en GPUs de 16 GB sin cuantizacion adicional.
- Opciones de despliegue: el autor proporciona codigo de inferencia en `code/report_generation/inference/` del repositorio GitHub; SigLIP2 y Qwen3-8B se cargan desde sus model cards publicas. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El modelo ocupa el puesto #1 en el leaderboard oficial de VLM3D 2025 CT Report Generation, pero no se detallan los resultados de los competidores ni sus caracteristicas en la documentacion proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial de los pesos sin autorizacion adicional.
- Las cifras de evaluacion son in-sample (CT-RATE `valid` estaba en el ajuste fino), por lo que el rendimiento real en datos no vistos es desconocido y probablemente inferior.
- Dominio muy restringido: solo TC de torax; no se documenta generalizacion a otras modalidades ni a otras regiones anatomicas.
- No se incluyen imagenes CT-RATE, informes ni identificadores de pacientes en el repositorio; los datos deben obtenerse por separado respetando sus licencias.
- Riesgo de alucinacion en la generacion de hallazgos: como todo modelo generativo en dominio clinico, no debe usarse sin supervision de un profesional.
- Idiomas soportados no documentados; no se garantiza la calidad en castellano.
- El recuento de parametros no esta verificado por el autor; no deben inferirse requisitos de VRAM a partir de el.
- Las licencias de los modelos upstream (SigLIP2, Qwen3-8B) y del dataset CT-RATE aplican a sus respectivos activos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jiaweichen-pjlab/VLM3D2025-Task1-ReportGeneration
- Paper (arXiv): https://arxiv.org/abs/2612.21761
- Leaderboard oficial: https://research.forithmus.com/challenges/ct-report-generation#leaderboard
- Codigo e inferencia: https://github.com/yinghemedical/VLM3D-2025
- Pesos del track de clasificacion: https://huggingface.co/yinghemedical/VLM3D2025-Task2-AbnormalityClassifications
- Dataset CT-RATE: https://huggingface.co/datasets/ibrahimhamamci/CT-RATE
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch14-384
- Modelo de lenguaje: https://huggingface.co/Qwen/Qwen3-8B
