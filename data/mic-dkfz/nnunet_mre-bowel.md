# MIC-DKFZ/nnUNet_mre-bowel

## Resumen

nnU-Net MRE-Bowel es un modelo de segmentación semántica 3D de imágenes médicas desarrollado por MIC-DKFZ (División de Imágenes Médicas Computacionales del Centro Alemán de Investigación del Cáncer, DKFZ). Se trata de una instancia entrenada del framework nnU-Net v2 sobre el dataset público "MR enterography bowel segment dataset" (Zhong et al.), que contiene resonancias magnéticas por enterografía (coronal HASTE, ponderación T2) de 114 pacientes con enfermedad inflamatoria intestinal, anotadas por radiólogos en diez segmentos intestinales.

El modelo segmenta vóxel a vóxel el tracto gastrointestinal en diez clases anatómicas (estómago, duodeno, intestino delgado, apéndice, ciego, colon ascendente, transverso, descendente, sigmoideo y recto) además del fondo. La variante por defecto emplea una arquitectura ResEnc M 3D con 141 millones de parámetros, parche de 24×256×256 vóxeles y espaciamiento de 4,8×1,406×1,406 mm, alcanzando un Dice medio de validación cruzada de 0,7888.

Es relevante porque demuestra el flujo de trabajo reproducible de nnU-Net v2 publicado en el hub (carga directa con `nnunetv2.hub`), con pesos abiertos bajo CC-BY-4.0 y resultados de validación cruzada completos (predicciones de los 5 folds y `summary.json`) incluidos en el repositorio, lo que facilita la auditoría y la reproductibilidad en investigación clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D con bloques residuales (ResEnc M por defecto; variantes U-Net estándar y ResEnc L) |
| Parametros totales | 141 M (ResEnc M y ResEnc L); 45 M (U-Net por defecto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de segmentación de imágenes; parche de entrada 24×256×256 vóxeles en ResEnc M, 24×320×256 en U-Net, 28×320×320 en ResEnc L) |
| Tipos de cuantizacion | No disponible (pesos en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo de imagen médica; sin procesamiento de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos nnU-Net v2 (checkpoint `.pth` del framework); entrada y salida en NIfTI `.nii.gz` |

## Arquitectura y entrenamiento

El modelo sigue el paradigma nnU-Net v2, un framework auto-configurable de segmentación biomédica. La variante por defecto es `nnUNetTrainer_onlyMirror01__nnUNetResEncUNetMPlans__3d_fullres`: una U-Net 3D con bloques residuales (ResEnc M) de 141 M de parámetros, entrenada en modo `3d_fullres` con un parche de 24×256×256 vóxeles y reescalado de la imagen a un espaciamiento isotrópico-anisotrópico de 4,8×1,406×1,406 mm. El entrenamiento usa data augmentation con espejado limitado (`onlyMirror01`, ejes 0 y 1), y la inferencia puede activar test-time mirroring con `--tta` (hasta 8× más lenta, con mejora leve).

Los datos de entrenamiento provienen íntegramente del dataset público de Zhong et al. (Zenodo, registro 13839321, publicado el 25-09-2024), con 114 pacientes y anotaciones de radiólogo en 10 segmentos intestinales, sin modificaciones respecto al original. Se entrenaron cinco folds de validación cruzada y se publican las predicciones de validación de cada fold junto con `summary.json` (valores por etiqueta y por caso). No se documenta uso de RLHF, DPO ni técnicas de refinamiento posteriores; el entrenamiento es supervisado estándar con pérdida compuesta típica de nnU-Net (Dice + entropía cruzada).

## Capacidades

- Segmentación semántica 3D multi-clase de imágenes de resonancia magnética por enterografía (MRE), con 11 etiquetas (fondo + 10 segmentos intestinales).
- Entrada en formato NIfTI (`.nii.gz`) con un único canal (MRE).
- Salida en la geometría del volumen de entrada, con valores de etiqueta 0–10.
- Inferencia vía CLI (`nnUNetv2_hub predict`) y API Python (`nnunetv2.hub.load`).
- Test-time mirroring opcional (`--tta`) para mejorar ligeramente los resultados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- Sin modo de visión general: es un modelo especializado en segmentación médica, no un modelo multimodal de propósito general.

## Casos de uso

- Planificación quirúrgica y radioterápica asistida: el modelo proporciona una segmentación automática de los diez segmentos intestinales sobre la MRE, lo que permite a los equipos clínicos obtener contornos reproducibles sin anotación manual y reducir la variabilidad interobservador.
- Investigación en enfermedad inflamatoria intestinal: cuantificación volumétrica de segmentos afectados (por ejemplo, engrosamiento o dilatación del intestino delgado) a partir de las etiquetas generadas, útil en estudios longitudinales de Crohn o colitis.
- Construcción de datasets anotados a gran escala: el modelo puede pre-anotar volúmenes MRE nuevos y servir como inicialización para revisión humana, acelerando la creación de cohortes etiquetadas.
- Control de calidad de anotaciones existentes: comparar la predicción automática con anotaciones de radiólogo para detectar errores u omisiones en segmentos pequeños (apéndice, duodeno).
- Desarrollo de pipelines de imagen médica: integración en flujos de preprocesado (NIfTI, reescalado, inferencia con `nnunetv2.hub`) para investigación reproducible en entornos con GPU.
- Validación metodológica y benchmarking: al publicar los cinco folds y `summary.json`, sirve como referencia para comparar nuevos métodos de segmentación 3D sobre el mismo dataset.
- Docencia y formación en imagen médica computacional: ejemplo completo y reproducible de nnU-Net v2 con pesos abiertos y métricas de validación cruzada.

## Benchmarks y rendimiento

Resultados de validación cruzada publicados en la model card (Dice medio por etiqueta, con predicciones de los 5 folds agrupadas):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer_onlyMirror01__nnUNetResEncUNetMPlans__3d_fullres` (por defecto) | 0,7888 | sí |
| `nnUNetTrainer_onlyMirror01__nnUNetResEncUNetLPlans__3d_fullres` | 0,7875 | sí |
| `nnUNetTrainer_onlyMirror01__nnUNetPlans__3d_fullres` | 0,7865 | sí |

Nota de la model card: el CV Dice de nnU-Net no es comparable con métricas de challenge como el Dice por lesión; se calcula por etiqueta y caso, promediando después, de modo que las etiquetas pequeñas y raras pesan igual que las grandes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con parches 3D de 24×256×256 vóxeles y 141 M de parámetros, es esperable un consumo en el rango de varios GB a decenas de GB según el tamaño del volumen de entrada y el uso de `--tta` (hasta 8× más lento), pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible en la información proporcionada. El framework nnU-Net v2 es compatible con GPU NVIDIA (CUDA) estándar; no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No disponible. La model card no indica requisitos mínimos ni si el modelo cabe en tarjetas como RTX 4090.
- Opciones de despliegue: nnU-Net v2 (`nnUNetv2_hub predict` para CLI y `nnunetv2.hub.load` para Python). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible. La model card solo indica que `--tta` es hasta 8× más lento que la inferencia sin test-time mirroring.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información proporcionada. La model card solo compara las tres variantes internas del propio nnU-Net sobre el mismo dataset (ver tabla de benchmarks). No se dispone de datos de otros modelos de segmentación de intestino en MRE para comparar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó exclusivamente con 114 pacientes del dataset de Zhong et al.; su generalización a otras poblaciones, protocolos de adquisición o equipos de RM no está validada.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de segmentaciones erróneas en segmentos pequeños o poco contrastados (apéndice, duodeno) y en casos con anatomía atípica o artefactos de movimiento.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada debe ser NIfTI `.nii.gz` con el canal MRE y el preprocesado esperado (reescalado al espaciamiento indicado). Volúmenes con geometría o intensidades fuera de distribución pueden degradar el resultado.
- Restricciones de licencia: pesos y datos bajo CC-BY-4.0, que permite uso comercial con atribución; es necesario citar nnU-Net y el dataset (Zhong et al.) según indica la model card.
- Caveats para producción: el CV Dice de 0,7888 es una métrica de investigación y no equivale a métricas clínicas por lesión; el modelo no está certificado como dispositivo médico y no debe usarse como única fuente en decisiones clínicas. La inferencia con `--tta` mejora ligeramente los resultados pero es hasta 8× más lenta. No se documentan requisitos de hardware ni latencias, por lo que el dimensionamiento debe validarse empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_mre-bowel
- Dataset original (Zenodo, registro 13839321): https://zenodo.org/records/13839321
- Artículo del dataset (Zhong et al., Scientific Data 2025): https://doi.org/10.1038/s41597-025-04760-z
- nnU-Net (Nature Methods 2021): Isensee et al., https://doi.org/10.1038/s41592-020-01008-z
- nnU-Net Revisited (MICCAI 2024): Isensee et al., https://doi.org/10.1007/978-3-031-72114-4_1
