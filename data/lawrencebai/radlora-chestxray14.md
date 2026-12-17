# LawrenceBai/radlora-chestxray14

## Resumen

ChestTag es un clasificador multi-etiqueta de 14 patologías torácicas sobre radiografías de tórax, publicado por LawrenceBai (repositorio `LawrenceBai/radlora-chestxray14`). No es un modelo completo: el repositorio contiene únicamente adaptadores LoRA de rango 16 insertados en todas las capas lineales de un backbone ViT-B/14 congelado (`microsoft/rad-dino`), más una cabeza de attention pooling y 14 cabezas de clasificación. El peso empaquetado (`best.pt`) ocupa 55,44 MB y requiere cargar el backbone por separado.

El modelo se entrenó sobre el dataset público NIH ChestX-ray14 y se evaluó mediante re-inferencia independiente sobre el split de test oficial (25.596 imágenes), obteniendo un macro AUROC de 0,8461682051163447 (citado como 0,8462 en el repositorio de código) y un micro AUROC de 0,8845. Es relevante como artefacto de investigación reproducible: incluye checksums, tests y scripts de evaluación, y documenta de forma explícita el ruido de etiquetas del dataset y el desplazamiento de distribución en datos externos.

La licencia es de solo uso en investigación (`research-use-only-derivatives`), derivada de una discrepancia entre la licencia MIT publicada en el Hub para el backbone y la descripción "research-only" del catálogo de Azure ML. El autor adopta la interpretación más restrictiva y prohíbe explícitamente cualquier uso clínico, diagnóstico o triaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/14 congelado (DINOv2, `microsoft/rad-dino`) + LoRA rango 16 en todas las capas lineales + attention pooling + 14 cabezas de clasificación |
| Parametros totales | No disponible (solo se publican adaptadores: `best.pt` de 55,44 MB; el backbone se carga aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada 518 px según el ejemplo de uso) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh (etiquetas del repositorio; el modelo procesa imágenes, no texto) |
| Licencia | `research-use-only-derivatives` (código MIT; uso clínico prohibido) |
| Formato de pesos | `best.pt` (torch zip, 642 miembros) con tensores `lora_*` y `head_*`; sin pesos del backbone |

## Arquitectura y entrenamiento

El modelo parte de un backbone ViT-B/14 congelado (`microsoft/rad-dino`, DINOv2 preentrenado en imágenes médicas) y añade adaptadores LoRA de rango 16 con alpha 16 en todas las capas lineales. Sobre las representaciones del backbone se aplica una cabeza de attention pooling que alimenta 14 cabezas de clasificación multi-etiqueta, una por patología. La configuración del checkpoint `r16_all_aug_g37` es: r16 / alpha16 / all-linear / con aumentación de datos / attention pooling / scheduler coseno / learning rate 1e-4 / batch size 16 / grid de búsqueda 37 / 5 épocas.

El entrenamiento se realizó sobre NIH ChestX-ray14, cuyas etiquetas provienen de extracción NLP de informes FreeText y presentan ruido considerable. El propio autor documenta una correlación de −0,697 entre la tasa de ruido de etiquetas por clase en entrenamiento y el AUROC por clase; aplicando una corrección de ruido, la media alcanzaría 0,9445. No se mencionan fases de RLHF ni DPO, algo esperable en un clasificador supervisado. La innovación técnica principal es el bajo coste de adaptación (55,44 MB de adaptadores sobre un backbone congelado) y la evaluación reproducible mediante re-inferencia independiente.

## Capacidades

- Clasificación multi-etiqueta de 14 patologías torácicas sobre radiografías de tórax (dataset NIH ChestX-ray14).
- Puntuación por clase con AUROC por patología entre 0,7148 (Infiltration) y 0,9548 (Emphysema).
- Umbralización por clase mediante el índice de Youden, con F1 por clase entre 0,0852 (Pneumonia) y 0,5558 (Effusion); Hernia 0,1043.
- Extracción de representaciones de imagen médica mediante el backbone Rad-DINO congelado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de imagen, no un modelo generativo.
- No dispone de modo de razonamiento (thinking), visión generativa, audio ni generación de texto.

## Casos de uso

- Investigación en clasificación de patologías torácicas: servir como línea base reproducible para comparar adaptadores LoRA sobre Rad-DINO en ChestX-ray14, con evaluación independiente y checksums verificables.
- Estudio de ruido de etiquetas: el modelo y los artefactos asociados permiten analizar cómo el ruido de las etiquetas NLP de ChestX-ray14 afecta al AUROC por clase, usando la correlación de −0,697 documentada como punto de partida.
- Análisis de desplazamiento de distribución: el gap de 0,0973 AUROC entre datos vistos y no vistos en un paquete externo de 4.313 imágenes lo convierte en un caso de estudio para métodos de generalización fuera de dominio.
- Prototipado de pipelines de clasificación multi-etiqueta: integrar el adaptador con PEFT sobre el backbone para validar arquitecturas de attention pooling y umbralización por clase antes de escalar a otros datasets.
- Auditoría de reproducibilidad: el repositorio de código incluye 42 tests (9 core + 33 de inferencia) y CI en Python 3.12, útil como referencia de buenas prácticas de empaquetado de adaptadores.
- Docencia y formación en visión médica: ejemplo completo de adaptación eficiente (LoRA) de un encoder médico congelado, con métricas por clase y advertencias explícitas sobre limitaciones.

## Benchmarks y rendimiento

| Metrica | Valor | Fuente |
|---|---|---|
| Macro mean AUROC (test oficial) | 0,8461682051163447 (citado como 0,8462) | `eval_reproduce.json` → `reproduced_mean_auc` |
| Micro AUROC | 0,8845131377751853 (0,8845) | `eval_reproduce.json` → `micro_auc` |
| Imagenes de test evaluadas | 25.596 | `eval_reproduce.json` → `test_n` |
| Rango AUROC por clase | 0,7148 (Infiltration) – 0,9548 (Emphysema) | `eval_reproduce.json` → `per_class` |
| Rango F1 por clase (umbral Youden) | 0,0852 (Pneumonia) – 0,5558 (Effusion); Hernia 0,1043 | `eval_reproduce.json` → `per_class` |
| AUROC medio corregido por ruido de etiquetas | 0,9445 | Model card |
| Gap AUROC visto vs no visto (paquete externo, 4.313 imagenes) | 0,0973 | Model card |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador pesa 55,44 MB; el backbone ViT-B/14 en precisión completa se sitúa en el orden de cientos de MB a ~1 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU con al menos ~2-4 GB de VRAM debería ser suficiente para inferencia en precisión completa del backbone ViT-B/14 a 518 px.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no hay mediciones publicadas.
- Opciones de despliegue: carga mediante `transformers` (`Dinov2Model`, `BitImageProcessor`) y fusión de adaptadores con `peft`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChestTag (este modelo) | Adaptadores LoRA r16 sobre ViT-B/14 congelado (55,44 MB) | Imagen 518 px | Macro AUROC 0,8462 en ChestX-ray14 test | Research-use-only-derivatives | Hugging Face + GitHub |
| `microsoft/rad-dino` (backbone) | ViT-B/14 | Imagen médica | No disponible en la información proporcionada | MIT en el Hub; research-only en Azure ML | Hugging Face |
| Alternativas de clasificación multi-etiqueta en ChestX-ray14 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa numérica con otros clasificadores de ChestX-ray14.

## Limitaciones y advertencias

- No es un dispositivo médico: prohibido su uso para diagnóstico, triaje o cualquier decisión clínica.
- Ruido de etiquetas dominante: las etiquetas de NIH ChestX-ray14 provienen de extracción NLP de informes; la correlación de −0,697 entre ruido por clase y AUROC indica que parte del rendimiento bajo (F1 de 0,0852 en Pneumonia, 0,1043 en Hernia) refleja la supervisión, no solo el modelo.
- Desplazamiento de distribución real: el gap de 0,0973 AUROC entre datos vistos y no vistos en un paquete externo de 4.313 imágenes implica que 0,846 no debe leerse como estimación en condiciones reales.
- Licencia restrictiva: `research-use-only-derivatives`; el código es MIT, pero los adaptadores no admiten uso comercial ni clínico. La discrepancia entre la licencia MIT del backbone en el Hub y la descripción research-only de Azure ML se resuelve adoptando la lectura más estricta.
- El repositorio no contiene los pesos del backbone: es obligatorio cargar `microsoft/rad-dino` por separado y aplicar el mapeo de claves documentado en el repositorio de código.
- Los JSON de evaluación con arrays por imagen no se publican en el repositorio de código; solo se citan campos concretos en `docs/results.md`.
- Sesgos conocidos: no documentados explícitamente en la información disponible.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y negativos en la clasificación, especialmente en clases con F1 muy bajo.

## Enlaces

- Hugging Face: https://huggingface.co/LawrenceBai/radlora-chestxray14
- Backbone: https://huggingface.co/microsoft/rad-dino
- Repositorio de código: https://github.com/NextBai/chesttag
- Paper del backbone (Rad-DINO): arXiv:2401.10815 — Pérez-García, Sharma, Bond-Taylor et al., *Exploring scalable medical image encoders beyond text supervision*, Nature Machine Intelligence (2025)
- Dataset: Wang et al., *ChestX-ray8: Hospital-scale Chest X-ray Database and Benchmarks on Weakly-Supervised Classification of 14 Pathologies*, CVPR 2017
