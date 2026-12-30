# dzimmerdkfz/any2primus

## Resumen

Any2Primus es una familia de modelos fundacionales de imagen médica en 3D desarrollada por dzimmerdkfz (DKFZ). Destila profesores de visión-lenguaje basados en cortes 2D de TC (AnyMC3D-CLIP) en transformers nativos 3D compactos de la familia PrimusV3-S, de aproximadamente 73 millones de parámetros, manteniendo espacios de embedding de informes alineados con CXR-BERT. El objetivo es habilitar recuperación de vocabulario abierto, clasificación zero-shot, grounding de frases en 3D y transferencia a tareas posteriores sobre volúmenes de TC.

El repositorio incluye cuatro checkpoints de inferencia en formato `.pt` (solo pesos, fp32 preservado bit a bit, sin optimizador ni estados EMA duplicados): `base_192`, `base_160`, `v3_full_joint` y `joint3`. Los modelos trabajan con volúmenes de TC preprocesados con ventanas HU (pulmón, mediastino, hueso) y normalización ImageNet, y se entrenaron sobre CT-RATE, Merlin, CancerVerse y nnU-Net. Es relevante porque ofrece una alternativa compacta y de código abierto (Apache 2.0) a modelos de recuperación TC-informe mucho más pesados, con resultados competitivos en los benchmarks oficiales de CT-RATE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer 3D nativo (PrimusV3-S), destilado de profesores 2D basados en cortes (AnyMC3D-CLIP / DINOv2-L) |
| Parametros totales | ~73M (PrimusV3-S) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto generativo) |
| Tipos de cuantizacion | No disponible (pesos fp32 en `.pt`) |
| Idiomas soportados | No disponibles (salida mediante embeddings alineados con CXR-BERT, orientado a informes en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (weights-only, fp32) |

## Arquitectura y entrenamiento

Any2Primus emplea un transformer 3D nativo de ~73M parámetros (PrimusV3-S) que procesa volúmenes de TC directamente, evitando la agregación de predicciones por corte típica de los enfoques 2D. El entrenamiento se basa en destilación en vivo desde profesores de visión-lenguaje 2D (AnyMC3D-CLIP con DINOv2-L, y en `joint3` también DINOv3 y PE-336) sobre cuatro conjuntos de datos de TC: CT-RATE, Merlin, CancerVerse y nnU-Net. Los checkpoints `base_192` y `base_160` se entrenaron durante 11 épocas con destilación de un único profesor DINOv2-L; `joint3` se entrenó 16 épocas con tres cabezas de profesor sobre CT-RATE; `v3_full_joint` parte de `base_192` y aplica 6 épocas de ajuste fino conjunto con InfoNCE global y Pair-OT local no supervisado, incorporando una cabeza `local_adapter` para grounding.

El preprocesado varía según el checkpoint: `base_192` y `v3_full_joint` usan 192 cortes axiales de 192×192 con tres ventanas HU (pulmón, mediastino, hueso); `base_160` usa 160 cortes de 160×160 con el mismo esquema; `joint3` usa un tensor de un canal con remuestreo isotrópico de 2 mm, recorte/relleno a 160³ con -1000 HU y recorte a [-1000, 200] normalizado a [-1, 1]. Los espacios de texto se alinean con CXR-BERT (torres `joint4_cxr_bert`, `v3_full_joint_cxr_bert` y `joint3_{dinov2,dinov3,pe336}_cxr_bert`).

## Capacidades

- Recuperación imagen-texto y texto-imagen de vocabulario abierto sobre volúmenes de TC (I2T y T2I).
- Clasificación zero-shot mediante similitud con embeddings de CXR-BERT.
- Grounding de frases en 3D (cabeza `local_adapter` en `v3_full_joint`).
- Transferencia a tareas posteriores sobre representaciones 3D (downstream transfer).
- Procesamiento de volúmenes de TC en 3D nativo con múltiples ventanas HU.
- Alineación con espacios de embedding de informes clínicos (CXR-BERT).
- No es un modelo generativo de texto: no produce informes ni respuestas en lenguaje natural; opera sobre representaciones vectoriales.
- Soporte de tool calling / function calling: no aplica.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Recuperación de estudios similares en un PACS: indexar los embeddings 3D de todos los volúmenes de TC de un hospital y recuperar los estudios más parecidos a una consulta textual o a un volumen dado, aprovechando la alineación con CXR-BERT y los resultados de Recall@1 en CT-RATE.
- Búsqueda de casos por hallazgo en lenguaje natural: consultar "nódulo pulmonar con derrame pleural" y recuperar volúmenes candidatos mediante el ranking T2I, útil para construcción de cohortes de investigación.
- Clasificación zero-shot de patologías: calcular similitud entre el embedding del volumen y descripciones textuales de hallazgos sin necesidad de entrenamiento específico, gracias a la alineación con el espacio CXR-BERT.
- Grounding de frases en 3D: localizar regiones del volumen asociadas a una frase del informe usando la cabeza `local_adapter` de `v3_full_joint`, para verificación visual o anotación asistida.
- Preentrenamiento de modelos posteriores: usar los embeddings 3D de `base_192` o `v3_full_joint` como características congeladas para tareas de segmentación, detección o clasificación con pocos datos etiquetados.
- Control de calidad y deduplicación de datasets: detectar estudios duplicados o casi duplicados en grandes repositorios de TC comparando embeddings, como se hace en el protocolo COLIPRI del propio repositorio.
- Evaluación de modelos de informes: usar el modelo como recuperador de referencia para medir la coherencia entre informes generados y volúmenes reales en pipelines de validación.

## Benchmarks y rendimiento

Resultados en recuperación oficial CT-RATE (1.493 candidatos, Recall@1 en %):

| Modelo | I2T R@1 | T2I R@1 | Mean R@1 [IC 95%] | R@5 / R@10 | Mean AUC |
|---|---:|---:|---:|---:|---:|
| `base_192` | 30.61 | 29.62 | 30.12 [28.05, 32.25] | 53.33 / 62.85 | 0.9757 |
| `v3_full_joint` | 28.94 | 28.55 | 28.74 [26.60, 30.92] | 52.36 / 61.84 | 0.9694 |
| `base_160` | 27.80 | 28.89 | 28.34 [26.29, 30.45] | 51.02 / 60.27 | 0.9742 |
| `joint3` / PE-336 | 24.45 | 25.20 | 24.82 [22.87, 26.78] | 49.41 / 59.23 | 0.9758 |
| `joint3` / DINOv2 | 24.31 | 23.99 | 24.15 [22.19, 26.18] | 46.67 / 57.42 | 0.9738 |
| `joint3` / DINOv3 | 22.04 | 22.79 | 22.41 [20.54, 24.27] | 44.42 / 54.54 | 0.9716 |
| COLIPRI (autor, 192³) | 26.93 | 27.21 | 27.07 | 50.92 / 60.70 | no disponible |
| RadFinder (reproducido) | 12.73 | 12.94 | 12.83 | 31.26 / 40.94 | no disponible |
| Jolia (reproducido) | 5.36 | 2.68 | 4.02 | 13.16 / 18.96 | no disponible |

Recuperación multi-dataset (Merlin n=4.000, CancerVerse n=1.131, CT-RATE n=1.520, nnU-Net n=1.089):

| Modelo | Merlin Mean R@1 · R@5 | CancerVerse Mean R@1 · R@5 | CT-RATE Mean R@1 | nnU-Net Mean R@1 | Macro 4-DS |
|---|---:|---:|---:|---:|---:|
| `v3_full_joint` | 37.75 · 63.30 | 32.98 · 61.23 | 24.28 | 18.50 | 28.38 |
| `base_192` | 35.15 · 60.71 | 32.71 · 60.26 | 25.36 | 18.41 | 27.91 |
| `base_160` | 34.05 · 58.38 | 31.70 · 59.42 | no disponible | no disponible | no disponible |
| `joint3` (zero-shot) | 0.08–0.13 | 1.86–2.08 | 22.86 | no disponible | no disponible |
| Profesor 2D DINOv2-L (96 cortes) | 19.95 · 42.09 | 22.94 · 46.60 | 17.93 | 15.01 | 18.96 |

Recuperación externa INSPECT CTPA (1.000 estudios, zero-shot):

| Modelo | I2T R@1 | T2I R@1 | Mean R@1 [IC 95%] | Mean R@5 / R@10 | Med Rank (I2T/T2I) | Mean AUC |
|---|---:|---:|---:|---:|---:|---:|
| `v3_full_joint` | 11.20 | 10.10 | 10.65 [8.97, 12.42] | 24.54 / 34.04 | 29.0 / 32.0 | 0.8952 |
| `base_192` | 10.50 | 10.41 | 10.45 [8.80, 12.12] | 24.45 / 34.35 | 29.5 / 27.0 | 0.9000 |
| `base_160` | 8.80 | 10.00 | 9.40 [7.88, 10.94] | 23.30 / 31.87 | 37.0 / 36.0 | 0.8921 |
| `joint3` / DINOv2 | 6.10 | 6.73 | 6.42 [5.19, 7.71] | 15.87 / 22.74 | 75.5 / 63.0 | no disponible (truncado) |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos son fp32 de ~73M parámetros (unos 290 MB por checkpoint); la memoria dominante es la activación del tensor de entrada 192³×3 en fp32 (unos 85 MB por muestra) más las capas intermedias del transformer 3D, por lo que se recomienda al menos 8-16 GB de VRAM para lotes pequeños.
- GPU recomendadas: A100/H100 para evaluación a gran escala, procesamiento por lotes de miles de volúmenes y grounding; RTX 3090/4090 para inferencia de muestras individuales o lotes reducidos.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090) con lotes pequeños y fp32; no se han publicado pesos cuantizados.
- Opciones de despliegue: PyTorch nativo (los checkpoints son `.pt` de solo pesos); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión sin decodificador de texto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | CT-RATE Mean R@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Any2Primus `base_192` | ~73M | 192³×3 canales | 30.12 | Apache 2.0 | Hugging Face (repo público) |
| Any2Primus `v3_full_joint` | ~73M | 192³×3 canales | 28.74 (mejor en Merlin/CancerVerse: 37.75 / 32.98) | Apache 2.0 | Hugging Face |
| COLIPRI (checkpoint del autor) | No disponible | 192³ | 27.07 | No disponible | No disponible en esta ficha |
| RadFinder (reproducido) | No disponible | No disponible | 12.83 | No disponible | No disponible en esta ficha |
| Jolia (reproducido) | No disponible | No disponible | 4.02 | No disponible | No disponible en esta ficha |
| Profesor 2D DINOv2-L (96 cortes) | No disponible | 96 cortes 2D | 19.95 (Merlin) / 17.93 (CT-RATE) | No disponible | No disponible en esta ficha |

## Limitaciones y advertencias

- No es un modelo generativo: no produce informes ni texto; solo representaciones vectoriales y rankings de similitud.
- Rendimiento moderado en recuperación oficial CT-RATE (Mean R@1 en torno al 30 %): no es adecuado como sistema único de diagnóstico ni para decisiones clínicas sin supervisión.
- En el conjunto externo INSPECT CTPA el rendimiento cae a Mean R@1 de ~10,65 %, lo que indica degradación fuera de dominio (TC de tórax con protocolo de angio-TC pulmonar).
- `joint3` está entrenado solo con datos de tórax y su rendimiento zero-shot en Merlin y CancerVerse es muy bajo (Mean R@1 inferior al 2,1 %), por lo que no debe usarse fuera de dominio torácico.
- Los modelos trabajan con preprocesados muy específicos (ventanas HU, normalización ImageNet o recorte [-1000, 200]); usar otro preprocesado degrada los resultados.
- Riesgo de sesgo por la composición de los datasets de entrenamiento (CT-RATE, Merlin, CancerVerse, nnU-Net), no documentada en detalle en la información disponible.
- La alineación textual depende de CXR-BERT, orientado a informes en inglés; el soporte multilingüe no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías ni validación regulatoria para uso clínico.
- No se han publicado pesos cuantizados ni recetas de despliegue optimizadas (vLLM, TensorRT, ONNX), lo que limita el despliegue en producción de baja latencia.

## Enlaces

- Hugging Face: https://huggingface.co/dzimmerdkfz/any2primus
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
