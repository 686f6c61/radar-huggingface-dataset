# marako06/phare-admet-innovation-report

## Resumen

`phare-admet-innovation-report` no es un modelo entrenado, sino un informe técnico publicado en un repositorio de Hugging Face por el usuario marako06 como contribución a la ML Innovation Award del reto OpenADMET × Phare Bio ADMET Blind Challenge. El trabajo evalúa si los valores censurados (`<` o `>`) de los ensayos ADMET pueden aportar información útil al modelado, en lugar de descartarlos. Parte de 6.509 compuestos en entrenamiento y 2.789 en el conjunto ciego, con endpoints de aclaramiento intrínseco en microsomas hepáticos humanos (HLM), permeabilidad MDCK-MDR1, unión a proteína plasmática (PPB), citotoxicidad RPTEC e inhibición de hERG.

La aportación principal es negativa y luego positiva: los enfoques de imputación Tobit-EM y de verosimilitud gaussiana censurada fallan aisladamente (RAE de 0,9051 y 0,9405 frente a 0,8625 del modelo LightGBM sin censura), pero un blend preespecificado 60/40 entre LightGBM y Tobit-EM mejora la RAE en HLM de 0,8625 a 0,8332 (−3,4 %) y en las 5 de 5 particiones de validación cruzada por clústeres.

El informe se publica con código en el propio repositorio y es relevante para desarrolladores e investigadores de quimioinformática y descubrimiento de antibióticos, porque documenta un mecanismo de fallo de la imputación latente en ensayos ADMET reales y una forma de convertir un modelo perdedor en una ganancia validada por endpoint. No se indica arquitectura de red neuronal ni tamaño de modelo; el cuerpo de trabajo son modelos tabulares (LightGBM) y estadísticos sobre descriptores moleculares (ECFP4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: informe técnico con modelos tabulares (LightGBM como baseline, imputación Tobit-EM y likelihood gaussiana censurada) sobre descriptores moleculares y ECFP4 |
| Parametros totales | No disponible (no es un modelo neuronal publicado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (repo de 0.0 GB; contiene informe y código en `src/`) |

## Arquitectura y entrenamiento

El trabajo opera sobre la liberación model-ready del conjunto de Phare Bio, con 6.509 compuestos alineados en entrenamiento y 2.789 en test ciego (solo SMILES e identificadores). El endpoint hERG cuenta con 6.479 compuestos etiquetados (30 ausentes) y el fichero bruto tiene 6.514 filas; 5 filas contienen únicamente un valor RPTEC censurado por la izquierda en 0 y sin características moleculares en caché, de ahí la tabla de 6.509 filas.

Las mediciones censuradas son abundantes: 3.458 medidas de regresión censuradas en total, un 31,0 % de los valores etiquetados de HLM_CLint, un 15,5 % en MDCK-MDR1_Papp, un 13,6 % en PPB_fu y un 12,4 % en RPTEC_Cytotoxicity. El informe compara tres enfoques en HLM: baseline LightGBM sin censura, imputación Tobit-EM y una verosimilitud gaussiana censurada directa. Los diagnósticos indican que Tobit gaussiano sobreimputa valores censurados por la izquierda por debajo del límite del ensayo y está mal especificado para endpoints asimétricos y de colas pesadas.

Como innovaciones técnicas el autor cita: un mapeo de pliegues seguro frente a fugas para las filas censuradas, una validación matemática y sintética de la implementación, la caracterización del mecanismo de fallo de la imputación latente ingenua, el blend anidado con selección de pesos leave-one-fold-out y un control con ensemble de semillas sin censura que solo alcanza 0,8601, demostrando que la ganancia es específica de la información censurada. Para hERG se modela como regresión continua de % de inhibición y se eligen los dos umbrales de tier en pliegues retenidos, lo que sube el MCC multiclase de 0,4715 a 0,5101 (0,5167 si umbrales y evaluación se hacen sobre las mismas predicciones OOF, reportado solo como exploratorio). El stacking entre endpoints es mixto: mejora MDCK (0,7838 → 0,7699) y ligeramente PPB y RPTEC, pero empeora HLM, y el meta-stacking es claramente perjudicial.

## Capacidades

- Modelado de regresión tabular para ADMET con datos censurados: HLM_CLint, MDCK-MDR1_Papp, PPB_fu y RPTEC_Cytotoxicity.
- Clasificación por tiers de inhibición de hERG a partir de regresión continua de % de inhibición a 10 µM.
- Aprendizaje sensible a censura mediante imputación Tobit-EM y verosimilitud gaussiana censurada, con validación cruzada por clústeres de esqueleto.
- Blending de expertos por endpoint con selección de pesos anidada leave-one-fold-out.
- Stacking entre endpoints (augmentation de características) y meta-stacking evaluado de forma explícita.
- Análisis de techo de ruido usando estadísticas de réplicas técnicas del ensayo y distancia química ECFP4 para separar error irreducible de ruido de etiqueta.
- Diagnóstico de optimismo de la validación cruzada respecto al test ciego.
- No disponible: generación de texto, tool calling, agentes, multimodalidad o capacidades conversacionales.

## Casos de uso

- Priorización de compuestos en descubrimiento de antibióticos: usar el blend LightGBM + Tobit-EM para ordenar bibliotecas por aclaramiento intrínseco previsto, explotando el 31,0 % de valores HLM censurados que el modelo-ready descarta.
- Filtrado de riesgo cardiaco en cribado temprano: emplear la predicción continua de % de inhibición de hERG con umbrales ajustados para clasificar compuestos en tiers de inhibición con MCC de 0,5101 en validación OOF.
- Evaluación de permeabilidad de compuestos polares y básicos: aplicar el modelo de MDCK-MDR1 con augmentation entre endpoints (RAE 0,7838 → 0,7699) para priorizar candidatos con acumulación gramnegativa.
- Descarte de citotoxicidad renal: usar el endpoint RPTEC para identificar el techo de ruido irreducible del ensayo antes de invertir en validación experimental adicional.
- Diseño de pipelines de validación reproducibles: reutilizar el mapeo de pliegues seguro frente a fugas y la selección anidada de pesos para evaluar honestamente cualquier modelo entrenado con mediciones censuradas.
- Auditoría de calidad de datos ADMET: aplicar la metodología de contraste entre réplicas técnicas y distancias ECFP4 para distinguir límites de ensayo de ruido de etiqueta en nuevas campañas.
- Selección de estrategia de modelado en retos tipo blind challenge: comparar baseline sin censura frente a experto Tobit-EM y control de ensemble de semillas antes de adoptar un método de censura en producción.

## Benchmarks y rendimiento

| Endpoint / Metrica | Baseline | Tobit-EM | Censored likelihood | Blend 60/40 |
|---|---:|---:|---:|---:|
| HLM_CLint, RAE (cluster-CV) | 0,8625 | 0,9051 | 0,9405 | 0,8332 |
| HLM_CLint, RAE tras clipping al rango medido (blend) | — | — | — | 0,8326 |
| HLM_CLint, RAE (control ensemble de semillas sin censura) | — | — | — | 0,8601 |
| MDCK-MDR1_Papp, RAE sin augmentation | 0,7838 | — | — | — |
| MDCK-MDR1_Papp, RAE con augmentation | 0,7699 | — | — | — |

| hERG, metrica | Baseline (3 clases) | Regresion continua + umbrales OOF | Regresion con umbrales ajustados y evaluados en OOF (exploratorio) |
|---|---:|---:|---:|
| MCC multiclase | 0,4715 | 0,5101 | 0,5167 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- No disponible: el informe no publica arquitectura de red neuronal, tamaño ni requisitos de inferencia.
- Los modelos implicados (LightGBM y Tobit-EM sobre descriptores moleculares y ECFP4) son tabulares y de huella química, por lo que su entrenamiento y su inferencia sobre 6.509 / 2.789 compuestos son viables en CPU.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible como dato explícito; por la naturaleza de los modelos, el cálculo puede ejecutarse en CPU.
- Opciones de despliegue: no disponible; el repositorio publica código en `src/` y no pesos desplegables en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables ni resultados frente a otros sistemas ADMET (por ejemplo, modelos de grafos o baselines de la literatura). El único contraste interno es frente a LightGBM sin censura, coincidence ratio, el control de ensemble de semillas y el meta-stacking dentro del propio informe.

## Limitaciones y advertencias

- Los métodos de censura aislados fallan: Tobit-EM (RAE 0,9051) y likelihood censurada (0,9405) son peores que el baseline sin censura (0,8625) en HLM; solo el blend 60/40 mejora.
- El blending no es universal: mejora HLM, empeora en cambio MDCK hasta cierto punto con augmentation y el meta-stacking resulta dañino; los pesos son específicos de endpoint.
- La mejora de hERG de 0,5167 se obtiene ajustando y evaluando sobre las mismas predicciones OOF y el propio autor la marca como exploratoria; el resultado defendible es 0,5101.
- Los umbrales de tier y los pesos del blend dependen de los pliegues de validación; transferirlos a un dominio distinto requiere reajuste con validación anidada.
- La validación cruzada por clústeres de esqueleto es optimista respecto al test ciego ciego.
- En RPTEC el error es en gran medida irreducible por techo de ruido del ensayo, de modo que mejoras algorítmicas marginales no se traducirán en ganancia real.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial del código o del informe sin consultar al autor.
- No hay modelo publicado, pesos ni pipeline de inferencia; el repositorio es un informe con código, de 0.0 GB y sin descargas ni likes registrados.
- Los datos provienen de ensayos ADMET de un reto concreto con límites de ensayo propios; la extrapolación a otros laboratorios o quimiotipos no está validada.

## Enlaces

- Hugging Face: https://huggingface.co/marako06/phare-admet-innovation-report
- Código: https://huggingface.co/marako06/phare-admet-innovation-report/tree/main/src
- Referencia citada en el informe: GBD 2021 AMR Collaborators, *Lancet* 2024 (carga de resistencia antimicrobiana; no se incluye URL en la información disponible).
