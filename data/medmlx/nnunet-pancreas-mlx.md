# MedMLX/nnunet-pancreas-mlx

## Resumen

nnunet-pancreas-mlx es un repositorio de inferencia que empaqueta el checkpoint PancCTMultiTalentV2 del modelo nnU-Net (variante ResEncUNet-L) para segmentación 3D de páncreas y cáncer pancreático en tomografías computarizadas (CT). El modelo original fue desarrollado por Omer Durugol, Maximilian Rokuss y coautores en el marco del proyecto MIC-DKFZ/nnUNet, y este repositorio lo convierte a formato MLX safetensors para su ejecución en Apple Silicon mediante Metal, sin reentrenamiento.

La arquitectura subyacente es una red convolucional 3D completa (nnU-Net en su configuración ResEncUNet-L), diseñada específicamente para segmentación de imágenes médicas volumétricas. El modelo recibe volúmenes NIfTI de CT pancreático y produce máscaras de segmentación para páncreas y tumor. La conversión a MLX permite inferencia local en hardware Apple, lo que resulta relevante para investigación y educación en imagen médica sin depender de infraestructura GPU en la nube.

El repositorio ocupa 0,4 GB y está etiquetado como modelo de investigación, no validado para uso clínico. Su licencia es CC-BY-4.0, con advertencias sobre las licencias de los datasets de entrenamiento originales (incluyendo PANORAMA, CC-BY-NC-4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net ResEncUNet-L (red convolucional 3D completa, encoder-decoder con conexiones residuales) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors MLX; no se especifican cuantizaciones) |
| Idiomas soportados | inglés (etiqueta de idioma del repositorio; el modelo procesa imágenes, no texto) |
| Licencia | CC-BY-4.0 (con advertencias sobre licencias de datasets de entrenamiento) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una red convolucional 3D completa basada en nnU-Net, en su variante ResEncUNet-L, que incorpora bloques residuales en el encoder y decoder. Está especializada en segmentación volumétrica de páncreas y cáncer pancreático en CT. El checkpoint original, PancCTMultiTalentV2, proviene del método PANTHER (arXiv:2508.21775), una estrategia de fine-tuning multi-etapa y ensamblado para segmentación de tumores pancreáticos en MRI diagnóstica y terapéutica. El preentrenamiento se basa en MultiTalent (arXiv:2303.14444), un enfoque multi-dataset para segmentación de imágenes médicas.

La conversión a MLX se realizó sin reentrenamiento: MedMLX adaptó los pesos a safetensors MLX y ajustó los metadatos de fold y trainer. No se dispone de información sobre el número de tokens, composición exacta del dataset, ni si se aplicaron técnicas de RLHF/DPO (no aplicables a un modelo de segmentación). No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal, al no ser un modelo de lenguaje.

## Capacidades

- Segmentación 3D de páncreas y cáncer pancreático en volúmenes CT en formato NIfTI.
- Procesamiento de imágenes médicas volumétricas con entrada NIfTI y salida de máscaras de segmentación.
- Inferencia local en Apple Silicon mediante MLX y Metal.
- Integración con CLI de MedMLX y servidor MCP para flujos de trabajo automatizados.
- Ejecución mediante paquete Python independiente (nnunet-mlx) con API programática.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües (es un modelo de segmentación de imágenes, no de lenguaje).
- No dispone de modo thinking, visión general ni audio.

## Casos de uso

- Investigación en segmentación pancreática: el modelo permite reproducir y evaluar la segmentación de páncreas y tumor en CT usando el checkpoint PancCTMultiTalentV2 en hardware Apple Silicon, facilitando experimentos locales sin GPU en la nube.
- Educación y formación en imagen médica: estudiantes e investigadores pueden ejecutar el modelo en un Mac con Apple Silicon para visualizar y comprender la segmentación volumétrica de páncreas y cáncer pancreático en CT.
- Prototipado de pipelines de análisis de imagen médica: la API Python (`nnunet_mlx.named_models.pancreas.run`) permite integrar la segmentación en scripts de procesamiento de volúmenes NIfTI para investigación.
- Automatización de flujos de trabajo con MCP: el servidor MCP de MedMLX permite invocar la segmentación desde agentes o herramientas externas en entornos de investigación.
- Evaluación comparativa de métodos de segmentación: el modelo sirve como referencia para comparar resultados de segmentación pancreática en CT frente a otras implementaciones.
- Desarrollo de aplicaciones de investigación en Apple Silicon: el formato MLX safetensors permite desplegar inferencia local en Mac para estudios de imagen médica sin depender de servicios en la nube.
- Reproducibilidad de resultados del paper PANTHER: al estar convertido desde el checkpoint publicado sin reentrenamiento, permite reproducir la segmentación del método original en un entorno MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,4 GB en disco; el modelo está diseñado para Apple Silicon con Metal, no para GPU NVIDIA.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte Metal. No se especifican GPUs NVIDIA.
- Cabe en consumer GPU: no aplica en el sentido tradicional; está orientado a Apple Silicon, no a GPUs NVIDIA consumer.
- Opciones de despliegue: MLX (Apple Silicon), CLI de MedMLX (`medmlx run nnunet-pancreas`), paquete Python `nnunet-mlx>=0.12.0`, servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.
- Requisitos de entorno: Python 3.13, Apple Silicon, Metal.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnunet-pancreas-mlx | nnU-Net ResEncUNet-L (CNN 3D) | no disponible | no aplica | CC-BY-4.0 | MLX safetensors, Apple Silicon |
| Checkpoint original PancCTMultiTalentV2 (MIC-DKFZ/nnUNet) | nnU-Net ResEncUNet-L (CNN 3D) | no disponible | no aplica | CC-BY-4.0 (Zenodo) | Pesos originales en Zenodo 17212158 |
| Otros modelos de segmentación pancreática | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No validado para uso clínico: el repositorio indica explícitamente que es para investigación y educación.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje; el riesgo es de segmentación incorrecta en casos fuera de distribución.
- Limitaciones de contexto o idioma: no aplica (modelo de imagen); el etiquetado de idioma es inglés pero el modelo no procesa texto.
- Restricciones de licencia: el checkpoint original se publica bajo CC-BY-4.0, pero el modelo upstream fue entrenado con datasets que incluyen PANORAMA, licenciado CC-BY-NC-4.0. El `dataset.json` upstream contiene un campo de licencia CC-BY-SA-4.0. Las implicaciones para uso downstream no se han resuelto de forma independiente. Se debe citar el release de Zenodo de Omer Durugol y Maximilian Rokuss e identificar cambios al redistribuir.
- Caveats para producción: no se incluyen imágenes de entrenamiento en el repositorio; la conversión a MLX se hizo sin reentrenamiento; el modelo depende de Apple Silicon y Metal, lo que limita su despliegue a ese ecosistema; no hay benchmarks publicados en la información disponible.
- El repositorio tiene 137 descargas y 0 likes en el momento de la consulta, lo que indica adopción limitada.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/nnunet-pancreas-mlx
- Página del modelo MedMLX: https://medmlx.org/models/nnunet-mlx/
- Guía de inicio MedMLX: https://medmlx.org/get-started/
- GitHub MedMLX nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- Archivos del repositorio: https://huggingface.co/MedMLX/nnunet-pancreas-mlx/tree/main
- Paper MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Repositorio original nnU-Net: https://github.com/MIC-DKFZ/nnUNet
- Paper original PANTHER: https://arxiv.org/abs/2508.21775
- Pesos originales en Zenodo: https://zenodo.org/records/17212158
- DOI del release Zenodo: https://doi.org/10.5281/zenodo.17212158
- Documentación de ejecución MedMLX: https://github.com/MedMLX/nnunet-mlx/blob/main/README.md#run
- Paper MultiTalent: https://arxiv.org/abs/2303.14444
- Repositorio MedMLX CLI: https://github.com/MedMLX/medmlx
