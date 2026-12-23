# geo-microanalysis/sem-eds-phase-classifier-v0.1

## Resumen

`sem-eds-phase-classifier-v0.1` es un clasificador tabular en formato ONNX desarrollado por `geo-microanalysis` para identificar familias de fases geoquímicas a partir de espectros EDS de microscopía electrónica de barrido (SEM-EDS) adquiridos a 20 kV en alto vacío. No es un modelo de lenguaje ni una red neuronal profunda: el pipeline combina un `StandardScaler` con una regresión logística L2-regularizada (16,3 KiB) y un detector de novedad basado en reconstrucción PCA de 20 componentes (45,0 KiB), ambos exportados a ONNX opset 15.

El interés práctico reside en su diseño para producción industrial: entrada invariante a la exposición (`log1p` sobre recuentos rebinados a 264 bins físicos de 60 eV entre 0,150 y 15,990 keV), robustez explícita ante bajo recuento mediante *Poisson thinning* binomial exacto, y un detector OOD calibrado que marca espectros fuera de dominio en lugar de emitir predicciones confiadas erróneas. El modelo se entrenó con 255 espectros de 59 campos adquiridos en 2026 en un JEOL JSM-6510(LA) con SDD de 10 mm² (FWHM Mn Kα = 129 eV), con validación agrupada por campo para evitar fuga de datos.

Es relevante ahora porque demuestra un patrón útil para microanálisis automatizado: modelos ligeros (kilobytes), ejecutables en CPU a decenas de miles de espectros por segundo, con detección de distribución fuera de dominio integrada, y con un alcance honestamente acotado (etiquetas de familia geoquímica, no especies mineralógicas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline tabular: `StandardScaler` + `LogisticRegression` L2 (clasificador) y PCA de 20 componentes con MSE de reconstrucción y Mahalanobis d² (detector OOD). ONNX opset 15 |
| Parametros totales | No disponible (modelos lineales; tamaños de artefacto: 16,3 KiB clasificador, 45,0 KiB detector OOD) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija de 264 bins espectrales) |
| Tipos de cuantizacion | No aplica; exportación ONNX float32 |
| Idiomas soportados | No disponible (modelo numérico, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`phase_classifier_eds_v0.1.onnx`, `ood_detector_pca_v0.1.onnx`) |

## Arquitectura y entrenamiento

El clasificador es una regresión logística multiclase (10 clases) con regularización L2 sobre características estandarizadas. La entrada es un tensor `float32[N, 264]` denominado `eds_binned_log`: los recuentos brutos `int32` se rebinan a 264 bins uniformes de 60 eV en el rango 0,150–15,990 keV (bordes exactos en `config.json`) y se transforman con `log1p(b / max(sum(b), 1) * 1e5)`. Esta normalización por suma total hace la entrada invariante al número de canales del detector (2048 frente a 4096) y al tiempo vivo de adquisición.

El entrenamiento emplea *Poisson thinning* binomial exacto con seis niveles (`p ∈ {1.0, 0.25, 0.05, 0.01, 0.002, 0.0005}`) para simular espectros de bajo recuento y mejorar la robustez del modelo en condiciones de adquisición pobres. La validación usa `StratifiedGroupKFold` de 5 pliegues agrupado por `field_uid`, garantizando cero fuga entre campos. El detector OOD calcula dos estadísticos en ONNX puro: el error cuadrático medio de reconstrucción PCA (`recon_mse`) y la distancia de Mahalanobis al cuadrado (`mahalanobis_sq`), con umbrales calibrados exclusivamente sobre predicciones out-of-fold (`p95 = 0,0714`, `p99 = 0,1541`). Las salidas del clasificador son `label` (string[N]) y `probabilities` (float32[N, 10]), consumibles directamente desde Python (`onnxruntime`) y Rust (`ort`).

## Capacidades

- Clasificación de espectros EDS de 20 kV en 10 familias geoquímicas (etiquetas deterministas derivadas de reglas estequiométricas, no identificación experta de especies mineralógicas).
- Detección de distribución fuera de dominio (OOD) mediante dos estadísticos independientes: MSE de reconstrucción PCA y Mahalanobis d².
- Robustez ante bajo recuento gracias al entrenamiento con *Poisson thinning* binomial exacto.
- Invarianza a número de canales (2048/4096) y tiempo vivo de adquisición.
- Ejecución en CPU con latencia de 0,0168 ms por espectro (`batch=1`) y throughput de ~60.000 espectros/s.
- Compatibilidad con Python (`onnxruntime`) y Rust (`ort`).
- No dispone de tool calling, agentes, capacidades multilingües, visión ni modo de razonamiento: es un clasificador tabular puro.

## Casos de uso

- Clasificación en tiempo real durante adquisición SEM-EDS: el modelo procesa cada espectro en 0,0168 ms en CPU, permitiendo etiquetado instantáneo de puntos mientras el operador recorre la muestra, sin GPU ni infraestructura adicional.
- Control de calidad automatizado en campañas de microanálisis: integrado en el pipeline de adquisición, marca cada espectro como `IN_DISTRIBUTION` u `OOD_HIGH` y desvía los anómalos a revisión experta, evitando que un mineral no visto reciba una etiqueta confiada errónea.
- Triaje de minerales en estudios de menas: para sulfuros comunes (calcopirita, pirita), el modelo alcanza precisión del 98–98,6 % en validación temporal zero-shot con 3,5 años de separación, adecuado para preclasificación antes de cuantificación con estándares.
- Detección de minerales portadores de metales críticos ausentes del dominio de entrenamiento: el detector OOD marca molibdenita, circón, cromita, wolframita y barita sintéticas con AUROC 1,0000, útil para alertar de fases no modeladas en una muestra.
- Automatización de mapas composicionales: el throughput de ~60.000 espectros/s permite etiquetar mallas de puntos EDS de alta densidad en segundos, generando mapas de familias de fases para inspección visual posterior.
- Screening de condiciones de adquisición fuera de dominio: espectros adquiridos a 15 kV o en bajo vacío (LV) se marcan como OOD, sirviendo de control de calidad para pipelines que mezclan configuraciones de instrumento.
- Integración en software de microanálisis de terceros: al ser ONNX de 16,3 KiB y licencia Apache 2.0 sin componentes GPL, puede embeberse en aplicaciones de escritorio o servicios en la nube sin restricciones de redistribución.

## Benchmarks y rendimiento

Validación interna (5-Fold `StratifiedGroupKFold` por `field_uid`, sin fuga entre campos):

| Métrica | Valor |
|---|---:|
| Macro-F1 OOF (IC bootstrap 95 %) | 0,9674 [0,9398, 0,9871] |
| Accuracy OOF | 0,9725 |
| Balanced accuracy OOF | 0,9667 |
| Macro PR-AUC OOF | 0,9890 |
| Diferencia máxima de probabilidad `scikit-learn` ↔ `onnxruntime` | 4,77e-07 (100 % coincidencia de etiquetas) |
| Latencia CPU (`batch=1`) | 0,0168 ms/espectro (~60.000 espectros/s) |
| Throughput CPU (`batch=255`) | 0,00078 ms/espectro |

Validación temporal externa zero-shot (sesión de mena de 2023-06-13, 3,5 años anterior al entrenamiento):

| Punto | Mineral de referencia | Clase predicha (prob.) | Runner-up (prob.) | PCA Recon MSE | Estado OOD |
|---|---|---|---|---:|---|
| P001 | Sulfosalto Ag-Cu-As-Sb | `Cu_Sn_Pb_Oxide_Arsenate` (0,581) | `BaseMetal_Sulfide_Sulfosalt` (0,37) | 0,4959 | OOD_HIGH |
| P002 | Calcopirita (CuFeS2) | `BaseMetal_Sulfide_Sulfosalt` (0,986) | `Fe_Sulfide_Pyrite` (0,01) | 0,0093 | IN_DISTRIBUTION |
| P003 | Pirita (FeS2) | `Fe_Sulfide_Pyrite` (0,980) | `BaseMetal_Sulfide_Sulfosalt` (0,02) | 0,0077 | IN_DISTRIBUTION |
| P004 | Pirita (FeS2) | `Fe_Sulfide_Pyrite` (0,983) | `BaseMetal_Sulfide_Sulfosalt` (0,01) | 0,0085 | IN_DISTRIBUTION |
| P005 | Pirita (FeS2) | `Fe_Sulfide_Pyrite` (0,984) | `BaseMetal_Sulfide_Sulfosalt` (0,01) | 0,0126 | IN_DISTRIBUTION |

Robustez ante bajo recuento (Poisson thinning binomial, 5-Fold OOF, 5 réplicas MC):

| Thinning `p` | Recuentos medianos / espectro | Macro-F1 OOF (media ± sd) | Accuracy OOF |
|---:|---:|---:|---:|
| 1 | ~907.163 | 0,967 ± 0,000 | 0,973 |
| 0,1 | ~90.703 | 0,958 ± 0,007 | 0,966 |
| 0,02 | ~18.092 | 0,955 ± 0,006 | 0,962 |
| 0,005 | ~4.511 | 0,935 ± 0,011 | 0,943 |
| 0,002 | ~1.799 | 0,903 ± 0,019 | 0,918 |
| 0,001 | ~908 | 0,882 ± 0,009 | 0,900 |
| 0,0005 | ~458 | 0,791 ± 0,019 | 0,854 |
| 0,0002 | ~180 | 0,660 ± 0,032 | 0,755 |

Prueba de estrés OOD con minerales sintéticos no vistos: AUROC de 1,0000 separando 255 espectros OOF en distribución frente a 6 espectros sintéticos fuera de distribución (6/6 marcados por encima de p95). MSE de reconstrucción por espectro: molibdenita 1,373; circón 1,095; cromita 4,738; wolframita 3,046; barita 2,981.

## Requisitos de hardware

- VRAM: no aplica; el modelo corre en CPU (artefactos ONNX de 16,3 KiB y 45,0 KiB, entrada de 264 float32).
- GPU: no necesaria; cualquier CPU moderna ejecuta el modelo a decenas de miles de espectros por segundo.
- Cabe en cualquier equipo, incluidos sistemas embebidos o portátiles de campo junto al SEM.
- Despliegue: `onnxruntime` en Python o `ort` en Rust; no requiere vLLM, llama.cpp ni TGI.
- Latencia: 0,0168 ms/espectro con `batch=1`; throughput de 0,00078 ms/espectro con `batch=255` (~60.000 espectros/s).
- Memoria: no se especifica en la información disponible; por el tamaño de los artefactos, es despreciable frente a la del sistema operativo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los clasificadores comerciales de fases SEM-EDS (por ejemplo, soluciones integradas en software de instrumento) no publican arquitectura, parámetros ni licencia, y no se han encontrado alternativas open source equivalentes en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sem-eds-phase-classifier-v0.1` | No disponible (lineal; 16,3 KiB + 45,0 KiB) | No aplica (264 bins) | Macro-F1 OOF 0,9674; AUROC OOD 1,0000 | Apache 2.0 | Hugging Face |
| Alternativas comerciales | No disponible | No disponible | No disponible | Propietaria | No disponible |
| Alternativas open source | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las etiquetas son familias geoquímicas derivadas de reglas estequiométricas deterministas (`silver_geochem_class`), no identificaciones expertas de especies mineralógicas; el autor prevé actualizar a v1.0 tras anotación mineralógica experta.
- Dominio restringido a espectros EDS de 20 kV en alto vacío con SDD JEOL; espectros a otras tensiones (p. ej. 15 kV) o en bajo vacío (LV) con artefactos de gas-skirt quedan fuera del dominio y deben filtrarse con el detector OOD.
- SEM-EDS no separa polimorfos (pirita frente a marcasita, rutilo frente a anatasio) sin EBSD o microscopía óptica.
- En el punto P001 de validación temporal (sulfosalto de Ag con Sb no cuantificado), el clasificador emitió una predicción errónea con probabilidad 0,581; el detector OOD lo marcó correctamente como `OOD_HIGH`, pero el sistema debe enrutar esos casos a revisión experta y no confiar en la etiqueta.
- El rendimiento cae con recuentos muy bajos: Macro-F1 de 0,791 a ~458 recuentos y 0,660 a ~180 recuentos.
- El conjunto de entrenamiento es pequeño (255 espectros de 59 campos), lo que limita la cobertura de clases y la generalización a matrices mineralógicas no representadas.
- No se han documentado sesgos específicos más allá de los derivados del dominio de entrenamiento (instrumento, tensión, vacío y matriz).
- Licencia Apache 2.0: permite uso comercial y redistribución con atribución; no incluye componentes GPL según la model card.
- El modelo no proporciona cuantificación composicional ni incertidumbres calibradas más allá de las probabilidades del clasificador y los estadísticos OOD.

## Enlaces

- Hugging Face: https://huggingface.co/geo-microanalysis/sem-eds-phase-classifier-v0.1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
