# mitra-research/ct-idp

## Resumen

CT-IDP (`merlin-22d-v2`) es un conjunto de clasificadores lineales dispersos publicados por mitra-research para cuantificar fenotipos derivados de imagen (image-derived phenotypes, IDP) en tomografías computarizadas (TC) abdominales y clasificar 22 hallazgos prespecificados. No es una red neuronal profunda: cada hallazgo se modela con una regresión logística dispersa (elastic-net) entrenada sobre 260 mediciones físicas 3D extraídas de segmentaciones de TotalSegmentator, con una mediana de 14 predictores activos por hallazgo.

El modelo se entrena sobre la cohorte Stanford MERLIN (15.175 exploraciones para ajuste y normalización, 5.018 para optimización) y se distribuye como coeficientes lineales (`model_weights.json`), estadísticas de normalización z-score (`feature_stats.json`) y configuración (`config.json`). Su relevancia radica en que ofrece un clasificador interpretable, ligero (inferencia en CPU del orden de milisegundos sobre características precalculadas) y con garantía de privacidad, ya que no contiene imágenes, identificadores de pacientes ni texto de informes.

Frente a comparadores de visión profunda como DINOv3 ViT-B/16, el modelo reporta una mejora de +0,0164 AUROC macro en el test interno de MERLIN y +0,0242 en evaluación externa zero-shot sobre AMOS-MM/FLARE24, manteniendo transparencia total en los pesos y en las curvas de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica dispersa por hallazgo (C = 0.1, l1_ratio = 0.5, pesos de clase balanceados, solver SAGA) |
| Parametros totales | 260 predictores unicos (250 con peso distinto de cero); mediana de 14 predictores activos por hallazgo (rango 3-41) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos lineales en JSON) |
| Idiomas soportados | No disponibles (modelo de imagen medica, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (`model_weights.json`, `feature_stats.json`, `config.json`) |

## Arquitectura y entrenamiento

El modelo aplica, para cada uno de los 22 hallazgos prespecificados (7 de morfometría, 6 de densitometría y 9 de topología), una regresión logística con penalización elastic-net ajustada con el solver SAGA, `C = 0.1`, `l1_ratio = 0.5` y pesos de clase balanceados. Antes del ajuste se realiza una poda de correlación por pares con umbral `|r| > 0.95` y una selección de características mediante validación cruzada estratificada de 5 pliegues, reteniendo las variables presentes en al menos 3 de 5 pliegues y con un mínimo de 3 características por hallazgo. El espacio de entrada son 260 mediciones físicas 3D extraídas de máscaras de TotalSegmentator >= 2.5.0 (`total` a 1,5 mm, `body` a 6,0 mm y `kidney_cysts` a 1,5 mm), con preprocesado automático a 1,5 mm isotrópico en orientación RAS para NIfTI en bruto.

El entrenamiento se realizó sobre la cohorte Stanford MERLIN Abdominal CT (15.175 exploraciones de entrenamiento y 5.018 de optimización). Las estadísticas de normalización z-score se calcularon estrictamente sobre las 15.175 exploraciones de entrenamiento y los valores faltantes se imputaron por la media (z = 0,0). Las etiquetas de entrenamiento se derivaron mediante prompting automatizado sobre informes radiológicos (0 negativo, 1 positivo, -1 incierto excluido por hallazgo). No se emplearon técnicas de RLHF ni DPO, al no tratarse de un modelo generativo.

## Capacidades

- Clasificación binaria de 22 hallazgos radiológicos prespecificados en TC abdominal a partir de fenotipos cuantitativos derivados de imagen.
- Extracción y uso de mediciones físicas 3D de morfometría, densitometría y topología (260 variables, 250 con peso no nulo).
- Inferencia interpretable mediante coeficientes lineales y curvas de respuesta condicionales 1D.
- Predicción desde tres niveles de entrada: características precalculadas (parquet), TC NIfTI con máscaras de TotalSegmentator, o TC NIfTI en bruto con segmentación automática en GPU.
- Preprocesado automático de TC a 1,5 mm isotrópico en orientación RAS.
- Ejecución en CPU para la ruta de características precalculadas (del orden de 2 ms) y en CPU/GPU para la ruta con segmentación (del orden de 6 s en CPU a 1,5 mm).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Investigación en imagen médica cuantitativa: uso de los coeficientes lineales para reproducir los 22 fenotipos del manuscrito CT-IDP y comparar metodologías de clasificación interpretable frente a modelos de visión profunda.
- Auditoría retrospectiva institucional: aplicación sobre cohortes históricas con TC y máscaras ya disponibles, como en la cohorte externa reportada (1.487 exploraciones, 21 hallazgos, AUROC macro 0,877).
- Benchmarking metodológico: evaluación zero-shot sobre conjuntos públicos como AMOS-MM/FLARE24 (8 hallazgos, 1.107 exploraciones, AUROC macro 0,780) para medir generalización de fenotipos cuantitativos.
- Pipelines de fenotipado a gran escala: ejecución sobre características precalculadas en parquet (del orden de 2 ms por caso en CPU) para procesar miles de exploraciones sin GPU.
- Validación de reproducibilidad: verificación de pesos, estadísticas de normalización y configuración en entornos de investigación sin acceso a datos de pacientes, gracias a la garantía de privacidad del paquete.
- Análisis de sensibilidad e interpretabilidad: estudio de curvas de respuesta condicionales 1D para entender cómo varía la probabilidad de cada hallazgo al mover un predictor manteniendo el resto en la mediana de entrenamiento.
- Integración en flujos de segmentación existentes: uso de las máscaras de TotalSegmentator >= 2.5.0 ya generadas en un servicio de radiología para obtener predicciones sin reentrenar modelos.

## Benchmarks y rendimiento

| Cohorte | Hallazgos | Exploraciones | CT-IDP AUROC macro (IC 95 %) | CT-IDP AP macro | DINOv3 ViT-B/16 AUROC (AP) | Delta AUROC pareado (CT-IDP - DINOv3) |
|---|---|---|---|---|---|---|
| Stanford MERLIN (test interno) | 22 | 5.082 | 0,897 (0,888-0,904) | 0,713 | 0,880 (0,685) | +0,0164 (+0,0073 a +0,0253) |
| AMOS-MM / FLARE24 (externo zero-shot) | 8 | 1.107 | 0,780 (0,763-0,797) | 0,399 | 0,756 (0,348) | +0,0242 (+0,0067 a +0,0436) |
| Cohorte externa institucional (auditoría histórica) | 21 | 1.487 | 0,877 (0,864-0,889) | 0,760 | No disponible | No disponible |

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita; la ruta de características precalculadas no requiere GPU y la ruta con segmentación puede ejecutarse en CPU (del orden de 6 s a 1,5 mm) o en GPU.
- GPU recomendadas: no se especifican modelos concretos; la segmentación con TotalSegmentator >= 2.5.0 admite ejecución en GPU (`device="gpu"`).
- Cabe en GPU de consumo: sí, siempre que se use la ruta de características precalculadas (sin GPU) o una GPU capaz de ejecutar TotalSegmentator; no se detallan requisitos mínimos.
- Opciones de despliegue: paquete Python `ct_idp` con las funciones `predict_from_features`, `predict_from_ct_and_masks` y `predict_from_raw_ct`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: del orden de 2 ms por caso en CPU para características precalculadas; del orden de 6 s por caso en CPU a 1,5 mm para la ruta con segmentación. No se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / entradas | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CT-IDP (`merlin-22d-v2`) | Clasificadores lineales dispersos sobre 260 fenotipos 3D | 260 predictores (250 con peso no nulo) | No aplica | AUROC macro 0,897 en MERLIN; 0,780 en AMOS-MM/FLARE24 | Apache 2.0 | Hugging Face y GitHub |
| DINOv3 ViT-B/16 (comparador) | Vision transformer auto-supervisado | No disponible en la informacion | No aplica | AUROC macro 0,880 en MERLIN; 0,756 en AMOS-MM/FLARE24 | No disponible en la informacion | Repositorio comparador en Hugging Face |
| TotalSegmentator | Segmentacion de 104 estructuras anatomicas en TC | No disponible en la informacion | No aplica | No reportado en la informacion | No disponible en la informacion | Zenodo y publicacion en Radiology: AI |

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigación y benchmarking metodológico; no es un dispositivo diagnóstico clínico aprobado.
- Las etiquetas de entrenamiento en MERLIN se derivaron mediante prompting automatizado de informes, con etiquetas inciertas (-1) excluidas por hallazgo, lo que puede introducir ruido de etiquetado.
- Un volumen de quiste renal registrado como 0,0 cm³ codifica tanto ausencia biológica como máscara ausente o vacía, lo que puede confundir la interpretación de esa variable.
- Las curvas de respuesta condicionales 1D describen el comportamiento del modelo manteniendo el resto de entradas en las medianas de entrenamiento, no efectos biológicos causales.
- El rendimiento en cohorts externas zero-shot cae respecto al test interno (AUROC macro 0,780 frente a 0,897), y la precisión media (AP) en AMOS-MM/FLARE24 es baja (0,399), lo que limita su uso directo en escenarios con prevalencia baja.
- No se han evaluado sesgos demográficos ni de adquisición en la información disponible; la generalización a equipos, protocolos o poblaciones fuera de las cohortes reportadas no está garantizada.
- La ruta end-to-end depende de TotalSegmentator >= 2.5.0 y de un preprocesado a 1,5 mm isotrópico; cambios en la segmentación o en el remuestreo pueden alterar los fenotipos y, por tanto, las predicciones.
- La licencia Apache 2.0 permite uso comercial del código y los pesos, pero la advertencia de uso de investigación y la ausencia de validación regulatoria deben respetarse en cualquier despliegue.
- Los datos de ejemplo incluidos (`examples/s0013_ct.nii.gz`) se redistribuyen bajo CC BY 4.0 desde el conjunto TotalSegmentator y requieren atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mitra-research/ct-idp
- Space interactivo (paper en vivo): https://huggingface.co/spaces/mitra-research/ct-idp
- Repositorio GitHub: https://github.com/mitra-research/ct-idp
- Repositorio comparador DINOv3 ViT-B/16: https://huggingface.co/mitra-research/ct-idp-dinov3-vitb16
- Conjunto de datos TotalSegmentator (Zenodo): https://doi.org/10.5281/zenodo.10047292
- Publicación TotalSegmentator: Wasserthal J, Breit H-C, Meyer MT, et al. Radiology: Artificial Intelligence. 2023;5(5):e230024. https://doi.org/10.1148/ryai.230024
