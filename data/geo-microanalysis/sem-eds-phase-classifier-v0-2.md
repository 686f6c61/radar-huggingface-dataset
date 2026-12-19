# geo-microanalysis/sem-eds-phase-classifier-v0.2

## Resumen

`geo-microanalysis/sem-eds-phase-classifier-v0.2` es un paquete de modelos ONNX para microanálisis por espectroscopia SEM-EDS (microscopía electrónica de barrido con espectroscopia de dispersión de energía de rayos X), orientado a clasificación de familias de fases minerales y detección de valores fuera de distribución (OOD) a nivel de píxel individual. Lo desarrolla el usuario `geo-microanalysis` y se publica bajo licencia Apache-2.0.

La versión 0.2 sustituye la cabeza OOD basada en PCA sobre `log1p` de la v0.1 por un detector de divergencia KL con NMF no negativa y modelo de varianza de Poisson sobredispersada (binomial negativa), con el objetivo de resolver el fallo de ruido de disparo de Poisson en píxeles únicos de baja cuenta (aproximadamente 266-648 cuentas por píxel) detectado en validación cruzada con instrumentos externos sobre el cubo hiperespectral de minerales del grupo del platino del NIST.

El modelo no es un modelo de lenguaje: es un par de grafos ONNX de tamaño muy reducido (el detector OOD ocupa 55,35 KiB) que se ejecutan en CPU y están pensados para integrarse en flujos de análisis de mapas EDS. La relevancia actual radica en que permite detectar fases minerales raras o inclusiones de 1-3 µm sin agrupación espacial, manteniendo invariancia al número de cuentas en un rango de 3.410×.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NMF con divergencia KL (K = 24 componentes) para el detector OOD; clasificador de fases basado en reglas y familias `silver_geochem_class` (10 familias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada es un espectro EDS de 4096 canales) |
| Tipos de cuantizacion | no aplica (grafos ONNX en float32; pesos en `ood_v02_weights.json`) |
| Idiomas soportados | no disponible (modelo numérico, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 15) y JSON (`ood_v02_weights.json`, `config.json`) |

## Arquitectura y entrenamiento

El detector OOD `ood_detector_klnmf_nb_v0.2.onnx` modela cada espectro como una mezcla no negativa de K = 24 componentes espectrales aprendidos mediante NMF con divergencia KL sobre 255 espectros de alta cuenta de un JEOL JSM-6510(LA), sin usar datos del NIST en el entrenamiento. La media esperada se expresa como μ = N · q̂ con q̂ proporcional a W B + q_floor, donde N es el total de fotones del píxel. La varianza sigue un modelo de Poisson sobredispersada (binomial negativa) Var(y_j) = μ_j + φ μ_j², con φ* = 0,00877 calibrado por bisección sobre validación cruzada agrupada por campo (5 folds) de modo que la mediana de la puntuación in-distribution permanezca plana dentro de ±2,6 % en un rango de 3.410× en cuentas.

El cálculo de la desviación se realiza en float32 IEEE-754 sin cancelación, presupuestando las 4 mayores contribuciones positivas de desviación NB en ventanas de 240 eV (aproximadamente 2× el FWHM de un detector SDD) y devolviendo `peak_energy_keV` como el argmax de la desviación positiva, lo que atribuye directamente la línea de rayos X no explicada (por ejemplo Cr Kα 5,40 keV, Pt Lα 9,42 keV, Ni Kα 7,50 keV, F Kα 0,66 keV, Cl Kα 2,64 keV) sin base de datos de elementos. En el límite de baja cuenta (φμ_j ≪ 1) el modelo se reduce a la desviación de Poisson exacta; en el límite de alta cuenta (φμ_j ≫ 1) satura a un error de forma espectral invariante a escala.

El clasificador de fases `phase_classifier_eds_v0.1.onnx` sigue empleando 10 familias derivadas de reglas (`silver_geochem_class`), pendiente de revisión mineralógica experta para la versión 1.0. No se especifica el número de tokens ni si hubo RLHF/DPO, por tratarse de un modelo numérico no lingüístico.

## Capacidades

- Clasificación de familias de fases minerales a partir de espectros EDS binned.
- Detección OOD a nivel de píxel único (1×1) con invariancia al número de cuentas (rango verificado de 266 a 907.175 cuentas).
- Modelado de ruido de disparo de Poisson mediante varianza binomial negativa con parámetro de sobredispersión calibrado.
- Atribución automática de energía de pico no explicada (`peak_energy_keV`) en keV, sin base de datos de elementos.
- Cálculo de desviación NB positiva top-4 sobre presupuesto de 240 eV.
- Ejecución en CPU con `onnxruntime` y paridad verificada con implementación en Rust puro (`semeds_core::ood_nb`, 7/7 coincidencias exactas de nivel OOD y 100 % de atribución de pico, diferencia relativa float64↔float32 < 0,05 %).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento (`thinking mode`), visión ni audio.

## Casos de uso

- Cartografía mineralógica automatizada en mapas EDS de 512×512: el detector OOD procesa los 262.144 píxeles individuales en 7,48 s en CPU con `onnxruntime`, permitiendo señalar píxeles anómalos sin agrupación espacial que difumine inclusiones de 1-3 µm.
- Control de calidad de estándares certificados: los 14 estándares NIST certificados (1 in-distribution y 13 no vistos) se clasifican con exactitud 14/14, por lo que el modelo sirve para validar la calibración de un microscopio antes de una campaña.
- Descubrimiento de fases raras en prospección: el detector identificó fluorita CaF₂ en el píxel (331,379) con percentil 100,0 frente a in-distribution y atribución F Kα a 0,660 keV, útil para localizar minerales de interés económico en mapas rápidos.
- Detección de contaminación o artefactos instrumentales: al estar entrenado en dominio JEOL a 20 kV, los artefactos de falda gaseosa en bajo vacío (LV) o desplazamientos a 15 kV disparan alertas OOD legítimas, lo que permite separar señal mineral real de artefacto.
- Análisis de minerales del grupo del platino (PGM): el detector marca el estándar NIST Pt (77,4 M cuentas) como OOD_HIGH con puntuación 667,48 y atribución Pt Lα a 9,420 keV, y detecta el píxel Pt-S PGM (401,301) en percentil 99,98.
- Integración en pipelines de microanálisis con dependencias libres de GPL: el paquete ONNX y la implementación en Rust puro (`Apache-2.0`) permiten desplegar el detector en entornos comerciales sin dependencias C++ ni licencias GPL.
- Validación cruzada entre instrumentos: el modelo se entrenó solo con datos JEOL 2026 y generaliza zero-shot al cubo NIST 2018 de 4 detectores SDD, por lo que puede usarse para auditar datos históricos de otro instrumento.

## Benchmarks y rendimiento

Resultados publicados en la model card para validación zero-shot sobre el cubo NIST PGM (`doi:10.18434/mds2-2471`, 2018, 4 SDD, 512×512×2048, mediana 648 cuentas/píxel) y 14 estándares certificados de 4096 canales (IC 95 % por bootstrap de 1.000 remuestreos):

| Metrica (zero-shot NIST PGM, 2018 4-SDD) | v0.1 (Log1p-PCA-20) | v0.2 (KL-NMF + NB-Deviance) |
|---|---:|---:|
| Deriva por invariancia de cuentas (266 vs 907k cts, mediana OOF JEOL) | Explosión 1.611× (0,016 → 26,27) | ±2,6 % plano (4,53–4,64) |
| AUROC píxel 1×1 crudo (~648 cts) Chromite vs 6.101 píxeles ID | 0,3875 [0,3767; 0,3977] | 1,0000 [1,0000; 1,0000] |
| AUROC píxel 1×1 crudo Chromite + Epoxy vs píxeles ID | 0,7903 [0,7842; 0,7962] | 0,9822 [0,9806; 0,9838] |
| TPR píxel 1×1 Chromite @ p98 OOF / FPR ID @ p95 OOF | 0,0 % / roto | 100,0 % TPR @ 0,00 % FPR |
| Estándar certificado NIST FeS₂ (55,9 M cts, pirita ID) | OOD_WARN (0,0935) | IN_DISTRIBUTION (6,89 < 17,30) |
| Estándar certificado NIST Pt (77,4 M cts, trampa de platino) | OOD_HIGH (0,5968) | OOD_HIGH (667,48, Pt Lα 9,420 keV) |
| 14 estándares certificados NIST (1 ID + 13 no vistos) | 13/14 | 14/14 exacto |
| Descubrimiento ciego 1×1 — Fluorita CaF₂ (331,379) (percentil vs ID) | 24,6 % (fallado) | 100,0 % (135,97, F Kα 0,660 keV) |
| Píxel 1×1 crudo Pentlandita (29,273) (percentil vs ID) | 0,03 % (enterrado) | 100,0 % (72,64, Ni Kα 7,500 keV) |
| Píxel 1×1 crudo Pt-S PGM (401,301) (percentil vs ID) | 1,75 % (enterrado) | 99,98 % (17,06 > 13,91 p99 1px, Pt Lα 9,420 keV) |
| Latencia CPU (batch=1 / 512×512 completo 262k píxeles, ORT) | 0,017 ms / 1,82 s | 0,182 ms / 7,48 s (28 µs/px) |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es CPU-only con `onnxruntime` (el detector OOD pesa 55,35 KiB).
- GPU recomendadas: no requeridas; no se documenta soporte GPU.
- Cabe en cualquier CPU consumer: latencia de 0,182 ms para batch=1 y 7,48 s para un cubo completo de 512×512 píxeles (28 µs/píxel) con ORT.
- Opciones de despliegue: `onnxruntime` con Python (`numpy` + `onnxruntime`, sin dependencias GPL) y biblioteca Rust pura `semeds_core::ood_nb` con paridad verificada.
- Latencia y throughput estimados: 0,182 ms por espectro individual; 7,48 s por mapa de 262.144 píxeles en CPU; la v0.1 era más rápida (0,017 ms / 1,82 s) pero fallaba en invariancia de cuentas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OOD 1×1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `geo-microanalysis/sem-eds-phase-classifier-v0.2` | no disponible (ONNX 55,35 KiB en el detector OOD) | no aplica | AUROC 1,0000 en Chromite 1×1; 14/14 estándares NIST | Apache-2.0 | Hugging Face, 0 descargas |
| `geo-microanalysis/sem-eds-phase-classifier-v0.1` | no disponible | no aplica | AUROC 0,3875 en Chromite 1×1; deriva 1.611× en cuentas | Apache-2.0 | Hugging Face |
| Implementación Rust `semeds_core::ood_nb` | no disponible | no aplica | Paridad 7/7 y 100 % de atribución de pico con la v0.2 | Apache-2.0 | Repositorio Rust del autor |
| Otras soluciones de clasificación EDS | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- El clasificador de fases (`phase_classifier_eds_v0.1.onnx`) sigue usando 10 familias `silver_geochem_class` derivadas de reglas, pendiente de revisión mineralógica experta para la versión 1.0.
- El detector OOD exige cuentas de fotones crudas no negativas y binned (`eds_binned_counts`), no porcentajes normalizados; alimentarlo con porcentajes invalida la varianza de Poisson.
- Dominio de entrenamiento restringido a 20 kV con detector SDD; artefactos de falda gaseosa en bajo vacío (LV) o desplazamientos a 15 kV disparan alertas OOD legítimas, lo que puede generar falsos positivos en configuraciones no cubiertas.
- Riesgo de alucinación no aplica en sentido lingüístico, pero sí existe riesgo de atribución errónea de pico cuando el espectro contiene líneas solapadas dentro del presupuesto de 240 eV.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin obligaciones copyleft; no se documentan dependencias GPL.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin validación comunitaria independiente más allá de la publicada por el autor.
- El repositorio ocupa 0,0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que el tamaño es inferior a la resolución de la métrica; conviene verificar la integridad de los artefactos antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geo-microanalysis/sem-eds-phase-classifier-v0.2
- Versión anterior v0.1: https://huggingface.co/geo-microanalysis/sem-eds-phase-classifier-v0.1
- Cubo hiperespectral NIST Platinum-Group Mineral: https://doi.org/10.18434/mds2-2471
