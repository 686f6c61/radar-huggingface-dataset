# heartwise/deepcoro_clip_generic

## Resumen

DeepCORO-CLIP es un modelo de clasificación de vídeo desarrollado por HeartWise AI para el análisis automatizado de angiografías coronarias invasivas. A partir de las secuencias cineangiográficas de un estudio, estima para cada uno de los 18 segmentos coronarios el porcentaje de estenosis del diámetro y la probabilidad de estenosis significativa, calcificación, oclusión total crónica (CTO) y trombo. El modelo se distribuye como checkpoint de PyTorch con licencia CC BY-NC 4.0 y está etiquetado explícitamente como uso exclusivo de investigación, no como dispositivo médico.

La arquitectura se basa en un codificador de vídeo mViT que procesa 16 fotogramas de 224 x 224 píxeles por secuencia cine, con hasta 10 secuencias por estudio y un mecanismo de attention pooling sobre las secuencias. La salida son 90 valores por estudio (5 predicciones para cada uno de los 18 segmentos coronarios), lo que lo convierte en una herramienta de segmentación funcional orientada a la lectura asistida de angiografías.

El modelo es relevante por su enfoque multimodal vídeo-etiqueta estructurada en un dominio clínico de alta complejidad, y por publicar umbrales de decisión calibrados por segmento con métricas de sensibilidad y especificidad en un conjunto de test interno de 3.194 estudios. No obstante, sus probabilidades no están calibradas y el valor predictivo positivo es bajo, lo que limita su uso a escenarios de cribado o apoyo a la investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mViT (video transformer) con attention pooling sobre secuencias cine |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 16 fotogramas a 224 x 224 por secuencia, hasta 10 secuencias por estudio |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen/vídeo, sin procesamiento de lenguaje) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | PyTorch (.pt); checkpoint `best_model_epoch_11.pt` |
| Tamano del repo | 1.8 GB |
| Pipeline | video-classification |
| Entrada | 16 frames a 224 x 224, hasta 10 cine runs por estudio |
| Salida | 90 valores por estudio (5 por segmento x 18 segmentos) |

## Arquitectura y entrenamiento

El modelo emplea un codificador de vídeo mViT que procesa cada secuencia cineangiográfica como una secuencia de 16 fotogramas de 224 x 224 píxeles. Las representaciones de hasta 10 secuencias por estudio se agregan mediante attention pooling, lo que permite al modelo ponderar las proyecciones más informativas para cada segmento coronario. La cabeza de salida es lineal y produce, para cada uno de los 18 segmentos, cinco valores: una regresión del porcentaje de estenosis y cuatro probabilidades (estenosis significativa, calcificación, CTO y trombo).

Las etiquetas provienen del informe estructurado de angiografía del operador (evaluación visual), con un valor por segmento y estudio. La estenosis significativa se define como 70% o más en la mayoría de segmentos y 50% o más en el tronco común izquierdo. La calcificación se considera positiva si es moderada o severa, o si hay nódulo calcificado. El entrenamiento se realizó sobre datos del Montreal Heart Institute y el conjunto de test interno comprende 3.194 estudios. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Clasificación de vídeo médico: procesa secuencias cineangiográficas coronarias y extrae representaciones espacio-temporales.
- Regresión de estenosis: estima el porcentaje de estenosis del diámetro por segmento en escala 0-100, sin recorte.
- Clasificación binaria por segmento: probabilidad de estenosis significativa, calcificación moderada/severa, CTO y trombo.
- Cobertura de 18 segmentos coronarios: `prox_rca`, `mid_rca`, `dist_rca`, `pda`, `posterolateral`, `left_main`, `prox_lad`, `mid_lad`, `dist_lad`, `D1`, `D2`, `prox_lcx`, `mid_lcx`, `dist_lcx`, `om1`, `om2`, `bx` (ramus) y `lvp`.
- Agregación multi-secuencia: combina hasta 10 cine runs por estudio mediante attention pooling.
- Integración con pipeline clínico: filtrado de secuencias con VasoVision y conversión DICOM a vídeo mediante el repositorio de GitHub.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual.

## Casos de uso

- Lectura asistida de angiografías: el modelo genera un borrador de 90 predicciones por estudio que el cardiólogo intervencionista puede revisar, reduciendo el tiempo de documentación del informe estructurado.
- Cribado de estenosis significativa en grandes volúmenes: con umbrales bajos por segmento y alta sensibilidad (hasta 0,92 en RCA distal), puede priorizar estudios con hallazgos para revisión urgente, aceptando un PPV bajo.
- Investigación retrospectiva: permite anotar cohortes históricas de angiografías con variables continuas y binarias por segmento para estudios epidemiológicos o de outcomes.
- Control de calidad de informes: comparar la estimación automática con el informe del operador para detectar discrepancias en segmentos concretos.
- Docencia y formación: visualizar predicciones por segmento sobre casos reales para entrenar a residentes en la identificación de CTO, trombo o calcificación.
- Desarrollo de modelos aguas abajo: las representaciones del codificador mViT y las 90 salidas sirven como features para modelos de predicción de revascularización o eventos adversos.
- Validación externa y regulación: servir como referencia metodológica en estudios de reproducibilidad de modelos de imagen cardíaca antes de un eventual proceso regulatorio.

## Benchmarks y rendimiento

Resultados en el conjunto de test interno retenido (3.194 estudios) para estenosis significativa, con umbrales de decisión calibrados por segmento:

| Segmento | Umbral | Positivos / 3.194 | AUROC | Sensibilidad | Especificidad | PPV |
|---|---|---|---|---|---|---|
| Proximal RCA | 0,1079 | 462 | 0,91 | 0,84 | 0,83 | 0,46 |
| Mid RCA | 0,1284 | 431 | 0,92 | 0,84 | 0,83 | 0,43 |
| Distal RCA | 0,0327 | 215 | 0,90 | 0,92 | 0,71 | 0,18 |
| PDA | 0,0299 | 146 | 0,82 | 0,84 | 0,62 | 0,10 |
| Posterolateral | 0,0209 | 107 | 0,82 | 0,80 | 0,72 | 0,09 |
| Left main | 0,0546 | 271 | 0,93 | 0,86 | 0,84 | 0,33 |
| Proximal LAD | 0,1145 | 489 | 0,90 | 0,84 | 0,78 | 0,41 |
| Mid LAD | 0,1754 | 589 | 0,88 | 0,79 | 0,79 | 0,46 |
| Distal LAD | 0,0373 | 102 | 0,77 | 0,65 | 0,76 | 0,08 |
| D1 | 0,1308 | 326 | 0,77 | 0,69 | 0,69 | 0,20 |
| D2 | 0,0568 | 198 | 0,77 | 0,72 | 0,67 | 0,13 |
| Proximal LCx | 0,0830 | 351 | 0,89 | 0,85 | 0,76 | 0,31 |
| Mid LCx | 0,0597 | 219 | 0,84 | 0,83 | 0,73 | 0,19 |
| Distal LCx | 0,0105 | 49 | 0,79 | 0,78 | 0,61 | 0,03 |
| OM1 | 0,0723 | 182 | 0,79 | 0,64 | 0,75 | 0,13 |
| OM2 | 0,0767 | 201 | 0,83 | 0,81 | 0,70 | 0,15 |
| Ramus | 0,0299 | 105 | 0,80 | 0,83 | 0,66 | 0,08 |

La model card advierte de dos errores frecuentes: usar 0,5 como umbral de probabilidad (sensibilidad media 0,18) o usar 70 como umbral sobre la regresión (sensibilidad media 0,08). No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El checkpoint ocupa aproximadamente 1,8 GB en disco; con el codificador mViT y procesamiento de hasta 10 secuencias de 16 frames a 224 x 224, se estima un consumo moderado, aunque no se publica la cifra exacta.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del repo y la carga de vídeo, una GPU con al menos 8-16 GB de VRAM es razonable para inferencia; A100 o H100 para procesamiento por lotes de cohortes completas.
- GPU de consumo: probablemente cabe en RTX 3090, RTX 4090 o similares con 24 GB, aunque no hay confirmación oficial.
- Opciones de despliegue: PyTorch nativo; el repositorio de GitHub incluye pipeline Docker completo (DICOM a vídeo, filtrado con VasoVision y modelo). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparativas con otras soluciones de análisis de angiografía coronaria. Se puede indicar que el modelo se sitúa en la categoría de video-classification médica con salida estructurada por segmento, pero no se han publicado tablas comparativas con alternativas como modelos de segmentación coronaria o de detección de estenosis basados en imágenes estáticas.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepCORO-CLIP | no disponible | 16 frames 224x224, hasta 10 runs | CC BY-NC 4.0 | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivo de investigación: no es un dispositivo médico y no debe emplearse para decisiones clínicas.
- Probabilidades no calibradas: los umbrales publicados son puntos operativos balanceados, con sesgo hacia la sensibilidad y PPV bajo (desde 0,03 en distal LCx hasta 0,46 en proximal RCA y mid LAD).
- Etiquetas de referencia subjetivas: provienen de la evaluación visual del operador en el informe estructurado, no de gold standard cuantitativo (QCA).
- Regresión comprimida hacia valores bajos: no usar 70 como umbral sobre la salida de regresión; la sensibilidad media cae a 0,08.
- Umbrales específicos del deployment de HeartWise: calibrados en datos internos del Montreal Heart Institute; pueden no transferirse a otras poblaciones o equipos.
- Rendimiento desigual por segmento: AUROC entre 0,77 (distal LAD, D1, D2) y 0,93 (left main); los segmentos distales y ramos menores son los más débiles.
- Licencia CC BY-NC 4.0: prohíbe el uso comercial; cualquier explotación comercial requiere licencia adicional.
- Sin soporte multilingüe ni de texto: no procesa informes ni lenguaje natural; solo vídeo.
- Riesgo de alucinación en el sentido de predicciones falsas positivas en segmentos con baja prevalencia, derivado del PPV bajo.
- Dependencia de pipeline externo: requiere VasoVision para filtrado de secuencias y conversión DICOM a vídeo; un fallo en esos pasos afecta a la inferencia.
- Checkpoints anteriores (`cnw09vn8_01062025-140448/`, `threshold_70/`) no son compatibles con los umbrales publicados en esta página.

## Enlaces

- Hugging Face: https://huggingface.co/heartwise/deepcoro_clip_generic
- Repositorio GitHub (código, Docker, configuración): https://github.com/HeartWise-AI/DeepCORO_CLIP
- Paper: https://arxiv.org/abs/2603.17675
- VasoVision (filtrado de secuencias): https://huggingface.co/heartwise/VasoVision
