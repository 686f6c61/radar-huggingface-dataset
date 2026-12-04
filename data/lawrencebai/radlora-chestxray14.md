# LawrenceBai/radlora-chestxray14

## Resumen

Rad-LoRA · ChestX-ray14 es un conjunto de adaptadores LoRA para clasificación multi-etiqueta de 14 patologías torácicas sobre radiografías de tórax. Lo publica el usuario LawrenceBai sobre el backbone congelado `microsoft/rad-dino` (ViT-B/14), un codificador de imagen médica entrenado con el paradigma DINOv2. No es un modelo completo: el repositorio solo contiene los pesos de los adaptadores y de la cabeza de clasificación, de modo que el backbone debe descargarse por separado desde Hugging Face.

El modelo resuelve el problema de la clasificación débilmente supervisada en radiografía de tórax usando el dataset público NIH ChestX-ray14. Sobre el split de test oficial (25.596 imágenes) reporta un AUROC macro de 0,8462 y micro de 0,8845, con una reevaluación independiente del checkpoint. La relevancia actual está en que ofrece un punto de partida reproducible y ligero (55,44 MB de pesos) para investigación en visión médica, con la advertencia explícita de que no es un dispositivo médico.

El contexto de uso es estrictamente de investigación: la licencia derivada es research-only y el autor desaconseja cualquier aplicación clínica. La información disponible sobre arquitectura y entrenamiento es detallada en la model card, pero no hay datos publicados sobre benchmarks comparativos con otros modelos de la misma tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/14 (backbone congelado `microsoft/rad-dino`) + LoRA rank-16 en todas las capas lineales + cabeza de attention pooling sobre 14 patologías |
| Parametros totales | No disponible (el repositorio solo contiene adaptadores y cabeza; el backbone se carga aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de imagen; resolución de entrada 518 px) |
| Tipos de cuantizacion | No disponible (pesos en torch fp; no se documentan variantes GGUF ni int8) |
| Idiomas soportados | en, zh (según metadatos; la tarea es clasificación de imagen, no generación de texto) |
| Licencia | research-use-only-derivatives (código del repositorio bajo MIT) |
| Formato de pesos | `best.pt` (torch zip, 55,44 MB, 642 miembros) + `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/rad-dino`, un ViT-B/14 preentrenado con DINOv2 sobre imágenes médicas, y lo mantiene congelado. Sobre él se insertan adaptadores LoRA de rango 16 y alpha 16 en todas las capas lineales, más una cabeza de attention pooling que agrega los tokens en una representación única para las 14 salidas de patología. La configuración del checkpoint `r16_all_aug_g37` incluye aumento de datos, programación de learning rate coseno, learning rate 1e-4, batch size 16 y 5 épocas.

El entrenamiento se realizó sobre NIH ChestX-ray14, un dataset cuyas etiquetas provienen de extracción NLP sobre informes de texto libre, lo que introduce ruido de etiqueta considerable. El autor documenta una correlación de −0,697 entre la tasa de ruido por clase en entrenamiento y el AUROC por clase, y estima que la corrección del ruido elevaría el AUROC medio hasta 0,9445. No se documenta uso de RLHF ni DPO, al tratarse de una tarea de clasificación supervisada.

## Capacidades

- Clasificación multi-etiqueta de 14 patologías torácicas: Atelectasis, Cardiomegaly, Effusion, Infiltration, Mass, Nodule, Pneumonia, Pneumothorax, Consolidation, Edema, Emphysema, Fibrosis, Pleural_Thickening y Hernia (orden exacto en el repositorio de código).
- Salida de probabilidades por clase, apta para umbralización con el umbral de Youden documentado.
- Extracción de representaciones de imagen médica mediante el backbone Rad-DINO congelado.
- Evaluación reproducible con scripts y 42 tests (9 core + 33 de inferencia) sobre Python 3.12.
- No soporta tool calling, agentes, generación de texto ni razonamiento multi-paso: es un clasificador de imagen puro.
- Capacidades multilingües limitadas a los metadatos (en, zh); no hay procesamiento de lenguaje natural.

## Casos de uso

- Investigación en clasificación débilmente supervisada: sirve como baseline reproducible para estudiar el efecto del ruido de etiqueta en NIH ChestX-ray14, con la ventaja de que el checkpoint y el script de reevaluación están liberados.
- Comparación de estrategias de adaptación eficiente: al ser un LoRA rank-16 sobre un backbone congelado, permite contrastar PEFT frente a fine-tuning completo en visión médica con un coste de cómputo reducido.
- Prototipado de pipelines de imagen médica: integrable en entornos de investigación que carguen el backbone Rad-DINO y apliquen los adaptadores para obtener probabilidades por patología en lotes de radiografías.
- Estudio de calibración y umbralización: los umbrales de Youden por clase y las curvas AUROC permiten analizar el compromiso entre sensibilidad y especificidad en cada patología.
- Docencia y formación técnica: el repositorio incluye tests y código de inferencia que ilustran un flujo completo de adaptación LoRA sobre un ViT médico.
- Evaluación de robustez ante cambio de distribución: el autor documenta una brecha de 0,0973 de AUROC entre clases vistas y no vistas en un pack externo de 4.313 imágenes, útil para diseñar experimentos de generalización.
- No es adecuado para diagnóstico, triaje ni ninguna decisión clínica, tal como advierte la propia model card.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUROC macro (test oficial, 25.596 imágenes) | 0,8461682051163447 |
| AUROC micro | 0,8845131377751853 |
| Rango de AUROC por clase | 0,7148 (Infiltration) – 0,9548 (Emphysema) |
| F1 por clase en umbral de Youden | 0,0852 (Pneumonia) – 0,5558 (Effusion); Hernia 0,1043 |
| Brecha de AUROC en pack externo (4.313 imágenes) | 0,0973 (vistas vs. no vistas) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con backbone ViT-B/14 a 518 px y batch pequeño, el consumo típico se sitúa en el rango de una GPU consumer moderna, aunque el autor no publica cifras.
- GPU recomendadas: no documentadas; el tamaño del checkpoint (55,44 MB) y la naturaleza del backbone sugieren que una GPU con al menos 8-16 GB de VRAM es suficiente para inferencia en fp32/fp16.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del backbone ViT-B y la resolución de entrada, aunque no hay mediciones publicadas.
- Opciones de despliegue: carga vía `transformers` (`Dinov2Model`, `BitImageProcessor`) más `torch.load` del checkpoint y fusión con `peft`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | AUROC macro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rad-LoRA · ChestX-ray14 | No disponible (adaptadores LoRA sobre ViT-B/14) | Imagen 518 px | 0,8462 (test oficial) | research-use-only-derivatives | Hugging Face + GitHub |
| `microsoft/rad-dino` (backbone) | ViT-B/14 | Imagen | No aplica (es un encoder, no clasificador de 14 clases) | MIT en HF Hub; research-only según catálogo Azure ML | Hugging Face |
| Alternativas de clasificación en ChestX-ray14 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de otros clasificadores de las 14 patologías en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: prohibido su uso en diagnóstico, triaje o cualquier decisión clínica.
- Ruido de etiqueta elevado en NIH ChestX-ray14 (etiquetas extraídas por NLP de informes), con correlación de −0,697 entre ruido por clase y AUROC; el F1 bajo en Hernia y Pneumonia refleja en parte la supervisión, no solo el modelo.
- Cambio de distribución real: brecha de 0,0973 de AUROC entre clases vistas y no vistas en un pack externo, por lo que 0,846 no debe interpretarse como estimación en condiciones reales.
- Licencia derivada restrictiva (research-only) y discrepancia entre las declaraciones upstream de Rad-DINO (MIT en HF Hub frente a research-only en Azure ML), resuelta por el autor con la lectura más estricta.
- Solo se distribuyen adaptadores y cabeza; el backbone debe obtenerse por separado y su licencia aplica de forma independiente.
- Idiomas declarados (en, zh) irrelevantes para la tarea, que es puramente visual.
- Sin datos publicados de latencia, throughput ni requisitos de VRAM, lo que dificulta planificar despliegues en producción.
- Riesgo de sesgo poblacional inherente al dataset NIH, no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/LawrenceBai/radlora-chestxray14
- Repositorio de código: https://github.com/NextBai/chest-xray-radlora
- Backbone: https://huggingface.co/microsoft/rad-dino
- Paper del backbone: Pérez-García, Sharma, Bond-Taylor et al., *Exploring scalable medical image encoders beyond text supervision*, Nature Machine Intelligence (2025); arXiv:2401.10815 — https://arxiv.org/abs/2401.10815
- Dataset: Wang et al., *ChestX-ray8: Hospital-scale Chest X-ray Database and Benchmarks on Weakly-Supervised Classification of 14 Pathologies*, CVPR 2017.
