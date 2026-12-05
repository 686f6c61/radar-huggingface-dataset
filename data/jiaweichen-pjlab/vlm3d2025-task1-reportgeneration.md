# jiaweichen-pjlab/VLM3D2025-Task1-ReportGeneration

## Resumen

VLM3D2025-Task1-ReportGeneration es un modelo de visión-lenguaje especializado en la generación automática de informes radiológicos a partir de volúmenes de tomografía computarizada (TC). Lo desarrolla el equipo Medical Image Insights, con participación de la Xi'an Jiaotong University, Tsinghua University y Shanghai Jiaotong University, y se presentó a la pista de Report Generation del reto VLM3D@MICCAI 2025, donde obtuvo el primer puesto en la clasificación oficial.

El modelo sigue la arquitectura MedM-VL: combina un codificador visual SigLIP2-so400m-patch14-384 con el modelo de lenguaje Qwen3-8B mediante un conector entrenable. El checkpoint publicado (`final-MedM-VL-siglip-384-qwen3-8b-finetune`) contiene cuatro shards de safetensors y ocupa 19,4 GB en el repositorio. Los pesos publicados suman 734.144 parámetros en safetensors, dato que no concuerda con el tamaño declarado del modelo base (Qwen3-8B) y que conviene verificar antes de cualquier despliegue.

Su relevancia es doble: por un lado, demuestra que un pipeline de dos fases (preentrenamiento del conector con encoder y LLM congelados, seguido de un ajuste fino completo) es suficiente para liderar una tarea de generación de informes 3D; por otro, libera los pesos bajo CC BY-NC 4.0, lo que lo hace útil para investigación y evaluación, pero no para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MedM-VL (codificador visual SigLIP2 + LLM Qwen3-8B + conector) |
| Parámetros totales | 734.144 (según safetensors del repo); el LLM base Qwen3-8B declara 8B, discrepancia no aclarada |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (los informes de CT-RATE están en inglés) |
| Licencia | CC BY-NC 4.0 (solo uso no comercial) |
| Formato de pesos | safetensors (4 shards) + config y tokenizer |

## Arquitectura y entrenamiento

El modelo es un VLM multimodal construido sobre MedM-VL. El codificador de imagen es `google/siglip2-so400m-patch14-384`, que procesa las rebanadas del volumen de TC, y el decodificador de texto es `Qwen/Qwen3-8B`. Entre ambos se sitúa un conector entrenable que proyecta las representaciones visuales al espacio del LLM. No se especifica en la información disponible el mecanismo exacto de agregación de las rebanadas 3D ni el número de tokens visuales por volumen.

El entrenamiento se realizó sobre el dataset CT-RATE en dos fases: un preentrenamiento de una época en el que el encoder y el LLM permanecen congelados y solo se entrena el conector, y un ajuste fino posterior de una época en el que se actualizan encoder, LLM y conector. No se documentan el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO. La evaluación local se hizo sobre `valid_fixed` (3.039 volúmenes de TC) condicionada a las etiquetas predichas por el modelo de clasificación CT_CLS8 del mismo equipo.

## Capacidades

- Generación de informes radiológicos en texto a partir de volúmenes de TC 3D.
- Procesamiento de imágenes médicas volumétricas mediante codificador SigLIP2.
- Generación de texto condicionada a etiquetas de clasificación (CT_CLS8) como entrada auxiliar.
- Razonamiento textual y generación en inglés heredados del LLM Qwen3-8B.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; el entrenamiento se limita a informes de CT-RATE en inglés.
- Modo thinking: no disponible.
- Visión 2D general, audio: no disponible; el modelo está especializado en TC.

## Casos de uso

- Generación de borradores de informes de TC: el modelo recibe un volumen de TC y produce un informe estructurado que el radiólogo revisa y edita, reduciendo el tiempo de dictado en estudios con hallazgos estándar.
- Investigación en generación de informes médicos: sirve como baseline reproducible y con pesos abiertos para comparar nuevas arquitecturas VLM en la tarea de report generation sobre CT-RATE.
- Evaluación de métricas clínicas: permite reproducir los resultados de BLEU-4, ROUGE-L, CIDEr y RadBERT F1 publicados y analizar la correlación entre métricas automáticas y calidad clínica.
- Docencia y simulación: genera informes de ejemplo a partir de volúmenes anonimizados para formación de residentes en radiología.
- Etiquetado asistido de datasets: el modelo puede preanotar informes sobre nuevos volúmenes de TC para su posterior revisión y corrección manual, acelerando la construcción de corpus.
- Estudio de sesgos y robustez: al estar entrenado solo con CT-RATE, permite analizar cómo generaliza un VLM médico a distintas poblaciones, equipos y protocolos de adquisición.
- Integración en pipelines de investigación clínica: combinado con el modelo de clasificación del mismo equipo (Task2-AbnormalityClassifications), permite construir un flujo completo de clasificación más generación de informe.

## Benchmarks y rendimiento

Evaluación local sobre CT-RATE `valid_fixed` (3.039 volúmenes), condicionada a etiquetas CT_CLS8. El autor advierte que `valid` formó parte de los datos de ajuste fino, por lo que son métricas in-sample y no comparables con evaluaciones held-out.

| Métrica | Valor |
|---|---:|
| BLEU-4 | 0,2146 |
| BLEU-mean | 0,3000 |
| ROUGE-L | 0,3424 |
| CIDEr | 0,1975 |
| RadBERT Macro F1 | 0,5494 |
| RadBERT Micro F1 | 0,5963 |
| CRG | 0,5431 |

El modelo obtuvo el puesto 1 en la clasificación oficial del reto VLM3D 2025 (pista de Report Generation), según el enlace al leaderboard incluido en la model card.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 19,4 GB en safetensors; con el LLM Qwen3-8B en bf16 se necesitan del orden de 16-20 GB solo para los pesos del LLM, más el codificador SigLIP2 y el conector. Una estimación razonable para inferencia en bf16 es de 24-32 GB de VRAM, aunque no se publica una cifra oficial.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para inferencia cómoda; RTX 4090 (24 GB) puede ser ajustada y requerir cuantización o descarga parcial.
- GPU de consumo: cabe en RTX 4090 con cuantización, pero no se documentan recetas de cuantización ni pesos GGUF.
- Opciones de despliegue: el autor proporciona código de inferencia en `code/report_generation/inference/` del repositorio GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; la integración con estos frameworks requeriría trabajo adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLM3D2025-Task1-ReportGeneration | 734.144 (safetensors declarados); LLM base 8B | no disponible | Report generation en TC 3D | CC BY-NC 4.0 | Pesos abiertos en HF |
| VLM3D2025-Task2-AbnormalityClassifications (mismo equipo) | no disponible | no disponible | Clasificación de anomalías en TC | no disponible | Pesos abiertos en HF |
| MedM-VL (arquitectura base) | no disponible | no disponible | VLM médico general | no disponible | Referencia en la model card |
| Qwen3-8B (LLM base) | 8B | no disponible | LLM de texto general | no disponible | Pesos abiertos |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorización expresa; además aplican las licencias de los modelos y datos upstream (SigLIP2, Qwen3-8B, CT-RATE).
- Las métricas publicadas son in-sample: `valid` estaba en el conjunto de ajuste fino, por lo que el rendimiento real en datos no vistos será inferior y debe medirse de forma independiente.
- Discrepancia en el recuento de parámetros: los safetensors declaran 734.144 parámetros frente a los 8B del LLM base; verificar la integridad del checkpoint antes de desplegar.
- Especialización estrecha: entrenado solo con CT-RATE (TC de tórax en inglés); no se espera buen rendimiento en otras modalidades, regiones anatómicas o idiomas.
- Riesgo de alucinación clínica: como todo modelo generativo médico, puede inventar hallazgos o omitir los reales; no apto para uso diagnóstico sin supervisión de un radiólogo.
- Sesgos de población y adquisición: el dataset CT-RATE procede de un número limitado de centros y equipos, lo que puede introducir sesgos demográficos y técnicos.
- Sin datos de contexto, cuantización ni latencia: dificulta planificar despliegues en producción.
- No se documentan salvaguardas de seguridad clínica, filtros de contenido ni evaluación de robustez ante artefactos de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jiaweichen-pjlab/VLM3D2025-Task1-ReportGeneration
- Modelo de clasificación del mismo equipo: https://huggingface.co/jiaweichen-pjlab/VLM3D2025-Task2-AbnormalityClassifications
- Código e inferencia: https://github.com/yinghemedical/VLM3D-2025
- Leaderboard oficial del reto: https://research.forithmus.com/challenges/ct-report-generation#leaderboard
- Dataset CT-RATE: https://huggingface.co/datasets/ibrahimhamamci/CT-RATE
- Codificador visual SigLIP2: https://huggingface.co/google/siglip2-so400m-patch14-384
- LLM base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
