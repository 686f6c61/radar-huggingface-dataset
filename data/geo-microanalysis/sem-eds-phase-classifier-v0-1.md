# geo-microanalysis/sem-eds-phase-classifier-v0.1

## Resumen

`geo-microanalysis/sem-eds-phase-classifier-v0.1` es un clasificador espectral ligero en formato ONNX para espectros puntuales de SEM-EDS (microscopía electrónica de barrido con espectroscopía de rayos X por dispersión de energía), desarrollado por el usuario `geo-microanalysis`. El paquete incluye dos artefactos: un clasificador de familias de fases geoquímicas (16,3 KiB) y un detector de novedad/out-of-distribution basado en reconstrucción PCA (45,0 KiB). Está pensado para espectros adquiridos a 20 kV en alto vacío (HV) con un detector SDD de 10 mm² (FWHM Mn Kα = 129 eV).

El modelo se entrenó sobre 255 espectros EDS en bruto (int32) procedentes de 59 campos, adquiridos en 2026 en un JEOL JSM-6510(LA), sin entradas de cuantificación del fabricante y con validación agrupada por campo para evitar fugas de datos. Su relevancia radica en que ofrece una alternativa determinista, sin dependencias GPL y de latencia sub-milisegundo (0,0168 ms por espectro en CPU con `batch=1`) para preclasificar fases minerales en flujos de microanálisis, con un mecanismo explícito de rechazo cuando la muestra cae fuera del dominio de entrenamiento.

Se trata de un prototipo `v0.1` con etiquetas de familia de fase generadas por reglas químicas deterministas (10 clases), no identificaciones mineralógicas validadas por experto. El autor prevé una versión `v1.0` tras anotación mineralógica experta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `StandardScaler` + `LogisticRegression` L2-regularizada (clasificador); PCA de 20 componentes + MSE de reconstrucción y Mahalanobis d² (detector OOD) |
| Parametros totales | No disponible (no se reporta el número de coeficientes; el clasificador ocupa 16,3 KiB y el detector OOD 45,0 KiB en disco) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular sobre un vector fijo de 264 bins espectrales) |
| Tipos de cuantizacion | No aplica (modelo ONNX de precisión fija float32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; las etiquetas de clase son cadenas en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 15); clasificador con `zipmap=False` |
| Entrada | Tensor `eds_binned_log` `float32[N, 264]`, bins uniformes de 0,150–15,990 keV con 60 eV/bin, transformación `log1p(b / max(sum(b), 1) * 1e5)` |
| Salidas | Clasificador: `label` (`string[N]`) y `probabilities` (`float32[N, 10]`); detector OOD: `recon_mse` y `mahalanobis_sq` |
| Umbrales OOD calibrados | `p95 = 0,0714`, `p99 = 0,1541` (sobre validación out-of-fold) |
| Librería / runtime | ONNX; consumible desde Python `onnxruntime` y Rust `ort` |

## Arquitectura y entrenamiento

El clasificador es un pipeline lineal: estandarización de las 264 características espectrales seguida de una regresión logística con regularización L2, exportada a ONNX opset 15. La entrada no son cuentas crudas, sino cuentas re-bineadas a 264 bins físicos uniformes de 60 eV entre 0,150 y 15,990 keV y normalizadas mediante una transformación logarítmica invariante a la exposición (`log1p` de la fracción de cuentas escalada por 1e5). Esta construcción hace al modelo invariante al número de canales del detector (2048 frente a 4096) y al tiempo de vida (live time) de la adquisición.

El entrenamiento incorpora un esquema de *Poisson thinning* binomial exacto con seis niveles (`p ∈ {1.0, 0.25, 0.05, 0.01, 0.002, 0.0005}`), que simula espectros con menos cuentas para mejorar la robustez en adquisiciones de baja estadística. La validación se realizó con `StratifiedGroupKFold` de 5 pliegues agrupando por `field_uid`, lo que evita que espectros del mismo campo aparezcan a la vez en entrenamiento y validación. El detector OOD es una PCA pura en ONNX (20 componentes principales) que calcula el error cuadrático medio de reconstrucción y la distancia de Mahalanobis al cuadrado, con umbrales calibrados exclusivamente sobre predicciones out-of-fold.

## Capacidades

- Clasificación de espectros EDS en 10 familias de fases geoquímicas (etiquetas por reglas estequiométricas, no especies mineralógicas).
- Detección de out-of-distribution y novedad mediante `recon_mse` y `mahalanobis_sq` con umbrales calibrados (`p95`, `p99`).
- Robustez a bajo recuento de cuentas gracias al entrenamiento con Poisson thinning (Macro-F1 de 0,882 con ~908 cuentas por espectro y 0,791 con ~458).
- Invarianza a número de canales del detector y a live time gracias al re-bineado físico y la normalización logarítmica.
- Inferencia en CPU con latencia de 0,0168 ms por espectro (`batch=1`, `onnxruntime`) y throughput de ~60.000 espectros/s; 0,00078 ms/espectro con `batch=255`.
- Consumible desde Python (`onnxruntime`) y Rust (`ort`), con contrato de tensores documentado.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un modelo tabular de clasificación.

## Casos de uso

- Preclasificación automática de fases en rutinas de microanálisis SEM-EDS: el modelo asigna una familia de fase a cada espectro puntual en menos de 0,02 ms, lo que permite procesar sesiones completas de cientos de puntos en tiempo real durante la adquisición o en post-procesado por lotes.
- Filtrado y triaje de espectros anómalos: el detector OOD marca con `OOD_HIGH` los espectros cuya MSE de reconstrucción supera 3× el percentil 99, de modo que el operador puede revisar manualmente solo los puntos dudosos en lugar de toda la sesión.
- Control de calidad en pipelines de cuantificación: al ser invariante a live time y número de canales, el clasificador puede ejecutarse como paso previo a la cuantificación del fabricante para detectar espectros mal adquiridos o contaminados antes de calcular composiciones.
- Clasificación en campo con estadística baja: con ~900 cuentas por espectro el modelo mantiene Macro-F1 de 0,882, lo que lo hace utilizable en adquisiciones rápidas o con tiempos de integración cortos donde otros métodos supervisados fallarían.
- Integración en software de microanálisis en Rust o Python: al exportarse a ONNX opset 15 y consumirse desde `ort` o `onnxruntime`, puede embeberse en aplicaciones de escritorio o servicios de laboratorio sin dependencias GPL.
- Detección de minerales no vistos en entrenamiento: en la prueba de estrés con minerales sintéticos ausentes del conjunto de entrenamiento (molibdenita, circón, cromita, wolframita, barita), el detector OOD marcó 6/6 espectros por encima de `p95` con AUROC de 1,0000, lo que permite enrutar muestras desconocidas a revisión experta.
- Validación temporal de sesiones históricas: en la prueba zero-shot sobre una sesión de mineral de 2023 (3,5 años anterior), el modelo clasificó correctamente 4/4 fases de sulfuro in-distribution con probabilidades de 0,980–0,986 y marcó como `OOD_HIGH` el sulfosalto de Ag no visto, lo que respalda su uso para reanalizar datos de archivo.

## Benchmarks y rendimiento

Validación interna (5 pliegues `StratifiedGroupKFold` por `field_uid`, sin fuga de campo):

| Metrica | Valor |
|---|---:|
| Macro-F1 OOF (IC bootstrap 95 %) | 0,9674 [0,9398, 0,9871] |
| Exactitud OOF | 0,9725 |
| Exactitud balanceada OOF | 0,9667 |
| Macro PR-AUC OOF | 0,9890 |
| Diferencia máxima abs. de probabilidad `scikit-learn` ↔ `onnxruntime` | 4,77e-07 (100 % de coincidencia de etiquetas) |
| Latencia CPU (`batch=1`) | 0,0168 ms/espectro (~60.000 espectros/s) |
| Throughput CPU (`batch=255`) | 0,00078 ms/espectro |

Robustez a bajo recuento (Poisson thinning exacto, OOF de 5 pliegues, 5 sorteos Monte Carlo):

| Thinning `p` | Cuentas medianas / espectro | Macro-F1 OOF (media ± sd) | Exactitud OOF |
|---:|---:|---:|---:|
| 1 | ~907.163 | 0,967 ± 0,000 | 0,973 |
| 0,1 | ~90.703 | 0,958 ± 0,007 | 0,966 |
| 0,02 | ~18.092 | 0,955 ± 0,006 | 0,962 |
| 0,005 | ~4.511 | 0,935 ± 0,011 | 0,943 |
| 0,002 | ~1.799 | 0,903 ± 0,019 | 0,918 |
| 0,001 | ~908 | 0,882 ± 0,009 | 0,900 |
| 0,0005 | ~458 | 0,791 ± 0,019 | 0,854 |
| 0,0002 | ~180 | 0,660 ± 0,032 | 0,755 |

Validación externa zero-shot (sesión de mineral de 2023-06-13, 3,5 años anterior):

| Punto | Mineral de referencia | Clase predicha (prob.) | Segunda opción (prob.) | PCA Recon MSE | Estado OOD |
|---|---|---|---|---:|---|
| P001 | Sulfosalto Ag-Cu-As-Sb | `Cu_Sn_Pb_Oxide_Arsenate` (0,581) | `BaseMetal_Sulfide_Sulfosalt` (0,37) | 0,4959 | OOD_HIGH |
| P002 | Calcopirita (CuFeS2) | `BaseMetal_Sulfide_Sulfosalt` (0,986) | `Fe_Sulfide_Pyrite` (0,01) | 0,0093 | IN_DISTRIBUTION |
| P003 | Pirita (FeS2) | `Fe_Sulfide_Pyrite` (0,980) | `BaseMetal_Sulfide_Sulfosalt` (0,02) | 0,0077 | IN_DISTRIBUTION |
| P004 | Pirita (FeS2) | `Fe_Sulfide_Pyrite` (0,983) | `BaseMetal_Sulfide_Sulfosalt` (0,01) | 0,0085 | IN_DISTRIBUTION |
| P005 | Pirita (FeS2) | `Fe_Sulfide_Pyrite` (0,984) | `BaseMetal_Sulfide_Sulfosalt` (0,01) | 0,0126 | IN_DISTRIBUTION |

Prueba de estrés OOD con minerales sintéticos no vistos (AUROC = 1,0000, 6/6 marcados por encima de `p95`):

| Espectro no visto | Clase principal del clasificador | PCA Recon MSE | Marca OOD |
|---|---|---:|---|
| `OOD_Molybdenite_MoS2` | `BaseMetal_Sulfide_Sulfosalt` (0,77) | 1,373 | OOD_HIGH |
| `OOD_Zircon_ZrSiO4` | `Au_Ag_Alloy` (0,54) | 1,095 | OOD_HIGH |
| `OOD_Chromite_FeCr2O4` | `Fe_Ti_C_Oxide_Carbonate` (0,96) | 4,738 | OOD_HIGH |
| `OOD_Wolframite_FeWO4` | `Silica_Quartz` (0,93) | 3,046 | OOD_HIGH |
| `OOD_Barite_BaSO4` | `Accessory_Ti_REE_Silicate` (0,74) | 2,981 | OOD_HIGH |
| `OOD_Flat_White_Noise` | No disponible (truncado en la model card) | No disponible | OOD_HIGH |

## Requisitos de hardware

- VRAM estimada: prácticamente nula (los artefactos ONNX suman ~61 KiB en disco); la inferencia se ejecuta en CPU.
- GPU recomendadas: innecesaria; cualquier CPU moderna es suficiente. El modelo no está pensado para aceleración GPU.
- Consumer GPU: sí, cabe en cualquier GPU, aunque no aporta ventaja frente a CPU.
- Opciones de despliegue: `onnxruntime` (Python) y `ort` (Rust), ambos soportados explícitamente por la model card; cualquier runtime compatible con ONNX opset 15 es candidato.
- Latencia y throughput: 0,0168 ms/espectro con `batch=1` y ~60.000 espectros/s en CPU; 0,00078 ms/espectro con `batch=255`.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El autor no referencia alternativas de clasificación SEM-EDS ni modelos OOD comparables. Como referencia de categoría, el propio paquete se describe como una alternativa determinista y sin GPL frente a las rutinas de cuantificación del fabricante, pero no se aportan métricas de esas rutinas para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `geo-microanalysis/sem-eds-phase-classifier-v0.1` | No disponible (16,3 KiB + 45,0 KiB) | No aplica (264 bins) | Macro-F1 OOF 0,9674; AUROC OOD 1,0000 | Apache-2.0 | Hugging Face, ONNX |
| Alternativas de clasificación SEM-EDS | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Etiquetas de familia de fase "silver": las 10 clases proceden de reglas químicas deterministas (`silver_geochem_class`) derivadas de composiciones estequiométricas, no de identificaciones mineralógicas por experto. No deben interpretarse como especies minerales confirmadas.
- Dominio restringido a HV 20 kV: el modelo solo se entrenó con espectros SDD a 20 kV en alto vacío de un JEOL JSM-6510(LA). Artefactos de gas-skirt en bajo vacío (LV) u otras tensiones de aceleración (por ejemplo 15 kV) quedan fuera del dominio y deben filtrarse con el detector OOD.
- Polimorfos indistinguibles: SEM-EDS no puede separar polimorfos (pirita frente a marcasita, rutilo frente a anatasa) sin EBSD o microscopía óptica; el modelo hereda esta limitación física.
- Riesgo de alucinación de clase: en espectros fuera de dominio el clasificador puede emitir una clase con confianza alta aunque errónea (por ejemplo `OOD_Chromite_FeCr2O4` se clasifica como `Fe_Ti_C_Oxide_Carbonate` con 0,96). Es imprescindible consultar siempre el detector OOD y no confiar solo en la probabilidad del clasificador.
- Umbrales OOD calibrados sobre un conjunto pequeño (255 espectros OOF): los percentiles `p95` y `p99` pueden no generalizar a distribuciones de laboratorio muy distintas.
- Sesgo de instrumento y sesión: el entrenamiento proviene de un único instrumento y de adquisiciones de 2026; la validación temporal de 2023 mostró buen comportamiento en sulfuros, pero el conjunto de prueba externo es de solo 5 puntos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no hay cláusulas de uso ético adicionales documentadas.
- Caveat de producción: al ser un prototipo `v0.1` con 0 descargas y 0 likes, no hay evidencia de uso en producción ni de mantenimiento continuado; el autor anuncia una `v1.0` tras anotación experta, lo que implica que la interfaz y los umbrales pueden cambiar.
- El repositorio ocupa 0,0 GB según la metadata de Hugging Face, coherente con artefactos de decenas de KiB, pero no se listan los ficheros de configuración (`config.json`) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/geo-microanalysis/sem-eds-phase-classifier-v0.1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
