# geo-microanalysis/sem-eds-phase-classifier-v0.2

## Resumen

`sem-eds-phase-classifier-v0.2` es un paquete de modelos ONNX para microanálisis por espectroscopía de dispersión de energía (SEM-EDS), desarrollado por el usuario `geo-microanalysis`. Su componente principal es un detector de valores atípicos (OOD) por píxel individual basado en NMF con divergencia KL y deviance de Poisson sobredispersado (binomial negativa), que corrige un fallo crítico de la versión 0.1: la explosión del score OOD ante ruido de disparo de Poisson en píxeles de bajo recuento (explosiones de hasta 1.611× entre 266 y 907k cuentas).

La versión 0.2 es relevante porque permite clasificar píxeles individuales de mapas EDS rápidos (`~266–648` cuentas/píxel) sin necesidad de pooling espacial `8×8`, que difuminaba inclusiones minerales de 1–3 µm de alto valor. Además, atribuye automáticamente la energía de la línea X sin explicar (p. ej. `Cr Kα 5.40`, `Pt Lα 9.42`, `Ni Kα 7.50`, `F Kα 0.66 keV`) sin base de datos elemental.

Se distribuye bajo licencia Apache-2.0, sin dependencias GPL, y se valida en modo *zero-shot* frente al cubo hiperespectral NIST Platinum-Group Mineral (2018, 4-SDD, `512×512×2048`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: clasificador de fases ONNX + detector OOD ONNX (`ood_detector_klnmf_nb_v0.2.onnx`), este último basado en NMF de divergencia KL (`K = 24`) con modelo de varianza binomial negativa (Poisson sobredispersado) y cálculo de deviance IEEE-754 `float32` |
| Parametros totales | No disponible (el detector OOD ocupa 55,35 KiB en ONNX opset 15) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada espectral por píxel; el cubo de validación es `512×512×2048` canales) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX `float32`) |
| Idiomas soportados | No disponible (tarea no lingüística) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 15), JSON de pesos (`ood_v02_weights.json`), `config.json` y script `infer.py` |

## Arquitectura y entrenamiento

El detector OOD `ood_detector_klnmf_nb_v0.2.onnx` (55,35 KiB) modela cada espectro de píxel como una mezcla no negativa sobre una base física de `K = 24` componentes aprendida mediante NMF con divergencia KL sobre 255 espectros de alto recuento adquiridos con un JEOL (cero datos NIST en entrenamiento). El espectro esperado se reconstruye como μ̂ = N · q̂ con q̂ ∝ W B + q_floor. La varianza se modela como binomial negativa: Var(y_j) = μ_j + φ μ_j², con el parámetro de sobredispersión φ* = 0,00877 calibrado automáticamente por bisección sobre validación cruzada de 5 particiones agrupadas por campo en JEOL. Esto mantiene el score OOD mediano plano en ±2,6 % a lo largo de un rango de 3.410× en número de cuentas (`4,53` a 266 cts → `4,56` a 907.175 cts).

En el límite de bajo recuento (φμ_j ≪ 1, píxeles rápidos) el modelo reduce a deviance de Poisson exacta, inmune al salto `0 → 1` de un fotón; en el límite de alto recuento (φμ_j ≫ 1, estándares de >50M de cuentas) satura a error de forma espectral invariante a escala. El cálculo de deviance NB positivo en `float32` sin cancelaciones selecciona las 4 colas de exceso con presupuesto de 240 eV (≈ 2× FWHM de SDD) y devuelve `peak_energy_keV = argmax_j d_NB+` como energía de línea X sin explicar.

El clasificador de fases (`phase_classifier_eds_v0.1.onnx`) se mantiene de la versión anterior y clasifica en 10 familias `silver_geochem_class` derivadas de reglas. La validación cruzada de instrumento es estricta: entrenamiento solo con espectros puntuales JEOL `JSM-6510(LA)` de 2026, evaluación *zero-shot* sobre el cubo NIST PGM (2018, 4-SDD).

## Capacidades

- Clasificación de fases minerales en 10 familias geoquímicas (`silver_geochem_class`).
- Detección de valores atípicos (OOD) a nivel de píxel individual en mapas EDS, invariante al número de cuentas entre ~266 y >907k.
- Atribución automática de energía de pico X sin explicar (`Cr Kα 5.40`, `Pt Lα 9.42`, `Ni Kα 7.50`, `F Kα 0.66`, `Cl Kα 2.64 keV`) sin base de datos elemental.
- Separación de píxeles mezcla (fase + epoxi) frente a píxeles de fase pura.
- Generalización *zero-shot* entre instrumentos (entrenamiento JEOL, evaluación NIST 4-SDD).
- Distinción entre minerales de la misma familia (p. ej. pirita FeS₂ frente a pentlandita).
- Ejecución CPU pura (`onnxruntime` + `numpy`), sin dependencias GPL.
- Paridad verificada con implementación Rust (`semeds_core::ood_nb`): 7/7 exactos en tier OOD y 100 % de atribución de energía de pico.

## Casos de uso

- Cartografía mineral rápida en SEM: procesar mapas `512×512` (262.144 píxeles) con adquisiciones de bajo recuento (`~266–648` cts/píxel) y mantener puntuaciones OOD estables sin pooling espacial que difumine inclusiones de 1–3 µm.
- Localización de inclusiones de alto valor en menas de metales del grupo del platino: el detector flagea píxeles de Pt–S con score 17,06 > 13,91 (p99 de una estimación por píxel) y atribuye la línea `Pt Lα` a 9,420 keV.
- Control de calidad automático en flujos de microanálisis: rechazar píxeles o estándares fuera de dominio (15 kV, artefactos de falda de gas en bajo vacío) mediante alertas OOD antes de que entren en la estadística del estudio.
- Identificación de fases minoritarias con halógenos o azufre: píxeles de fluorita `CaF₂` detectados con percentil 100 % y atribución a `F Kα 0.660 keV`, y de pentlandita con `Ni Kα 7.500 keV`.
- Auditoría de estándares certificados NIST: discriminar entre estándares en dominio (FeS₂ → `IN_DISTRIBUTION`, score 6,89 < 17,30) y fuera de dominio (Pt → `OOD_HIGH`, score 667,48) para validar protocolos de calibración.
- Integración en pipelines de análisis de cubos hiperespectrales en CPU: usar latencia medida de 0,182 ms por batch=1 y 7,48 s para el cubo completo (28 µs/píxel) en un orquestador de procesado por lotes sin GPU.
- Despliegue embebido en herramientas de campo o laboratorio con requisitos de licencia: al ser ONNX + Apache-2.0 y sin C++/GPL, permite incluir el detector en aplicaciones propietarias y validar su salida contra la implementación Rust de referencia.
- Análisis de píxeles de borde y mezclas fase–epoxi: con AUROC 0,9822 en cromita + epoxi frente a píxeles de fase pura, útil en pulidos imperfectos o secciones finas con resina.

## Benchmarks y rendimiento

Datos *zero-shot* sobre NIST PGM, cubo 2018 4-SDD (`512×512×2048`, 262.144 píxeles brutos, mediana 648 cts/píxel) y 14 estándares certificados de 4096 canales (IC 95 % por bootstrap de 1.000 remuestreos):

| Métrica | v0.1 (`Log1p-PCA-20`) | v0.2 (`KL-NMF + NB-Deviance`) |
|---|---:|---:|
| Deriva por invariancia a cuentas (266 vs 907k cts, mediana OOF JEOL) | explosión 1.611× (0,016 → 26,27) | ±2,6 % plano (4,53–4,64) |
| Píxel bruto `1×1` (~648 cts) cromita vs 6.101 píxeles ID, AUROC | 0,3875 [0,3767; 0,3977] | 1,0000 [1,0000; 1,0000] |
| Píxel bruto `1×1` cromita + epoxi vs ID, AUROC | 0,7903 [0,7842; 0,7962] | 0,9822 [0,9806; 0,9838] |
| Píxel bruto `1×1` cromita, TPR @ p98 OOF / FPR ID @ p95 | 0,0 % / roto | 100,0 % TPR @ 0,00 % FPR |
| Estándar certificado NIST FeS₂ (55,9M cts, pirita ID) | `OOD_WARN` (0,0935) | `IN_DISTRIBUTION` (6,89 < 17,30) |
| Estándar certificado NIST Pt (77,4M cts, trampa Pt) | `OOD_HIGH` (0,5968) | `OOD_HIGH` (667,48; `Pt Lα` 9,420 keV) |
| 14 estándares certificados NIST (1 ID + 13 puros/sal unseen) | 13/14 | 14/14 exacto |
| Descubrimiento ciego `1×1` fluorita CaF₂ `(331,379)`, percentil vs ID | 24,6 % (fallado) | 100,0 % (135,97; `F Kα` 0,660 keV) |
| Píxel bruto `1×1` pentlandita `(29,273)`, percentil vs ID | 0,03 % (enterrado) | 100,0 % (72,64; `Ni Kα` 7,500 keV) |
| Píxel bruto `1×1` Pt–S PGM `(401,301)`, percentil vs ID | 1,75 % (enterrado) | 99,98 % (17,06 > 13,91 p99 de 1 píxel; `Pt Lα` 9,420 keV) |
| Latencia CPU (batch=1 / cubo 512×512, ORT) | 0,017 ms / 1,82 s | 0,182 ms / 7,48 s (28 µs/píxel) |

## Requisitos de hardware

- Ejecución CPU pura mediante `onnxruntime` + `numpy`; no requiere GPU.
- VRAM estimada: no aplica; el detector OOD ocupa 55,35 KiB de pesos ONNX y el clasificador de fases no reporta tamaño.
- Latencia medida en CPU: 0,182 ms por inferencia `batch=1`, 7,48 s para el cubo NIST `512×512` completo (262.144 píxeles), equivalente a 28 µs/píxel.
- GPU recomendada: no disponible (el modelo no emplea GPU en las pruebas reportadas).
- Despliegue: ONNX Runtime (`infer.py` con `numpy` + `onnxruntime`); paridad verificada con la implementación Rust `semeds_core::ood_nb` (Apache-2.0, sin C++).
- Integración de otros runtimes (vLLM, llama.cpp, Ollama, TGI): no aplica a un modelo ONNX no lingüístico; no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sem-eds-phase-classifier-v0.2` | ONNX SEM-EDS, NMF + NB deviance | Detector OOD 55,35 KiB; total no disponible | Espectro EDS por píxel | Cromita AUROC 1,0000; 14/14 NIST | Apache-2.0 | Hugging Face |
| `sem-eds-phase-classifier-v0.1` | ONNX SEM-EDS, `Log1p-PCA-20` | No disponible | Espectro EDS por píxel | Cromita AUROC 0,3875; 13/14 NIST; deriva 1.611× | Apache-2.0 | Hugging Face |
| Otros comparables de minería espectral EDS | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El clasificador de fases (`phase_classifier_eds_v0.1.onnx`) sigue basado en 10 familias `silver_geochem_class` derivadas de reglas, pendientes de revisión mineralógica experta para v1.0; no debe considerarse un clasificador mineralógico definitivo.
- El detector OOD exige cuentas de fotones binneadas sin normalizar y no negativas (`eds_binned_counts`); alimentarlo con porcentajes normalizados invalida el modelo de varianza binomial negativa.
- Dominio de entrenamiento fijado en 20 kV de alta tensión con detector SDD; desplazamientos a 15 kV o artefactos de falda de gas en bajo vacío dispararán alertas OOD legítimas y deben interpretarse como avisos, no como fallos del detector.
- Riesgo de alucinación: no aplica a término general, pero la atribución de pico asume un presupuesto de 240 eV y puede señalar una energía próxima a una línea real sin correspondencia química si el residuo proviene de artefactos instrumentales.
- Sesgos y cobertura: el entrenamiento se limita a 255 espectros JEOL de un único instrumento; el dominio mineral cubierto no está documentado.
- Restricciones de licencia: pesos, grafos ONNX, `ood_v02_weights.json`, `config.json` e `infer.py` bajo Apache-2.0 por la nota del autor; no se ha verificado compatibilidad de la licencia de la model card con el aviso truncado, revisar antes de su uso comercial.
- Cualquier producción debería validar con un conjunto local del instrumento de destino antes de confiar en los umbrales OOD (p95/p98/p99) por píxel.

## Enlaces

- Hugging Face: https://huggingface.co/geo-microanalysis/sem-eds-phase-classifier-v0.2
- Versión anterior: https://huggingface.co/geo-microanalysis/sem-eds-phase-classifier-v0.1
- Cubo de referencia NIST PGM: https://doi.org/10.18434/mds2-2471
- Dataset relacionado: https://huggingface.co/datasets/nikidimitrow/adaptive-gravity-survey
