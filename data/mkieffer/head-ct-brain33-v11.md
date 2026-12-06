# mkieffer/head-ct-brain33-v11

## Resumen

Head CT 33-Class Whole-Brain & Neurosurgical Segmentation Suite v11 es una familia de modelos de segmentación 3D de tomografía computarizada (CT) craneal desarrollada por UF PIG Lab (usuario `mkieffer`). El modelo resuelve la parcelación automática del cerebro y estructuras neuroquirúrgicas en 33 clases anatómicas (corteza, ganglios basales, ventrículos, tronco encefálico, cerebelo, sustancia blanca, LCR subaracnoideo y regiones corticales funcionales como Broca, Wernicke, M1, S1 o SMA) sobre una rejilla intracraneal anclada al cráneo de 128×160×96 vóxeles.

La suite no es un único modelo sino un conjunto de checkpoints independientes (sin ensembling ni model soup) con distintos tamaños (54,9 M, 123,5 M y 219,6 M parámetros) entrenados con el optimizador Muon3D (Newton-Schulz) y escalado exacto de anchura μP. Incluye también un binario WebAssembly de 18,3 MB en FP16 para inferencia en navegador y dos add-ons neuroquirúrgicos: segmentación de vasos CTA con seno sagital superior y polígono de Willis, y hemorragia intracraneal en 5 clases.

La relevancia actual reside en su gobernanza estricta de datos: todas las decisiones de arquitectura e hiperparámetros se tomaron sobre un split de validación inmutable, y el conjunto de test sellado (`LOCKED_TEST`, 142 CT reales pareados) se evaluó una única vez. El modelo se distribuye con licencia Apache 2.0 y pesos en formato PyTorch (`.pt`) más un binario WASM, orientado a despliegue clínico y de investigación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D con bloques ResEnc (resenc 1.5x, 2.0x) y MultiScaleResBlock3d; variante M1U3 v4 para WASM |
| Parametros totales | 54,9 M (W2-hr160-ms1x), 123,5 M (G-res15x), 219,6 M (G-res2x); add-ons: 55 M (CTA) y 13,7 M (ICH) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión 3D, no de lenguaje); rejilla de entrada 128×160×96 vóxeles y variante 160×192×128 (1,15 mm) |
| Tipos de cuantizacion | FP16 (binario WASM); pesos PyTorch en precisión nativa; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no aplica, modelo de imagen médica) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) y binario WebAssembly FP16 (`.bin`) |

## Arquitectura y entrenamiento

La arquitectura es una U-Net 3D con bloques residuales de codificador (ResEnc) en dos escalados de anchura (1,5x y 2,0x) y una variante con MultiScaleResBlock3d a resolución 160×192×128. El entrenamiento emplea el optimizador Muon3D basado en iteraciones de Newton-Schulz y escalado exacto de anchura μP, lo que permite transferir hiperparámetros entre anchuras sin reajuste. Los modelos se entrenaron sobre cohortes reales de CT y MRI pareados: ISLES'24, Sun Yat-sen 0,5 mm y SynthRAD2023, más CT sintéticos de tres estilos generados con MRI2CT-v2 a partir de Mindboggle-101, IXI y NKI Elderly.

La gobernanza de datos es un rasgo diferencial: toda selección de arquitectura, resolución e hiperparámetros se realizó exclusivamente sobre el split `VAL` (107 CT reales pareados, 29 BHSD, 4 TopBrain), mientras que el split `LOCKED_TEST` (142 CT reales pareados, 38 BHSD, 5 TopBrain) se evaluó una sola vez al final del paradigma v11. El binario WASM se obtuvo por destilación online desde el modelo W2-hr160-ms1x con un único profesor, verificándose paridad exacta PyTorch↔Rust con una diferencia absoluta media inferior a 5e-6. El repositorio incluye un manifiesto SHA-256 y un JSON de auditoría del test sellado.

## Capacidades

- Segmentación 3D de 33 clases anatómicas intracraneales en CT craneal: ganglios basales, M1 post/ant, S1, SMA, paracentral, cMFG, Broca, Wernicke, SPL, ínsula, corteza frontal y posterior, ganglios profundos, ventrículos laterales, sustancia blanca cerebral, LCR subaracnoideo y tronco encefálico/cerebelo.
- Parcelación cortical funcional con simetría izquierda/derecha y permutación de flip documentada en el ontología.
- Segmentación de vasos en CTA: polígono de Willis (ICA/BA, MCA izquierda y derecha, ACA/PCA izquierda y derecha), seno sagital superior y venas profundas, mediante add-on de dos etapas TopCoW24→TopBrain.
- Segmentación de hemorragia intracraneal en 5 clases (EDH, IPH, IVH, SAH, SDH) mediante add-on con BatchNorm a resolución completa.
- Inferencia en navegador vía WebAssembly (binario FP16 de 18,3 MB) con paridad numérica verificada frente a PyTorch.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de visión médica 3D.
- Capacidades multilingües: no aplica.

## Casos de uso

- Planificación neuroquirúrgica preoperatoria: el modelo parcela en una sola pasada las regiones elocuentes (Broca, Wernicke, M1, S1, SMA) y las estructuras profundas, permitiendo al cirujano visualizar la relación entre la lesión y las áreas funcionales antes de la resección.
- Neuroravegación intraoperatoria asistida: la variante de 160×192×128 (1,15 mm) ofrece resolución sub-sulcal adecuada para integrar la segmentación en sistemas de neuronavegación que requieren delimitación fina de surcos y giros.
- Detección y cuantificación de hemorragia intracraneal: el add-on de 13,7 M parámetros clasifica EDH, IPH, IVH, SAH y SDH, útil en triaje de urgencias para priorizar estudios con hallazgos hemorrágicos.
- Análisis vascular en CTA: el add-on de 55 M segmenta polígono de Willis y seno sagital superior, aplicable a evaluación de aneurismas, estenosis o trombosis venosa cerebral.
- Despliegue en visor web o PACS ligero: el binario WASM de 18,3 MB permite ejecutar la segmentación íntegramente en el navegador del clínico sin enviar datos de imagen a un servidor, lo que facilita el cumplimiento de requisitos de privacidad.
- Investigación en neuroimagen poblacional: la rejilla canónica de 128×160×96 y la ontología de 33 clases permiten armonizar cohortes heterogéneas (ISLES'24, Sun Yat-sen, SynthRAD2023) para estudios de morfometría y atrofia.
- Generación de CT sintéticos y aumento de datos: la pipeline documentada con MRI2CT-v2 y las cohortes Mindboggle-101, IXI y NKI Elderly sirven de base para entrenar y validar modelos en dominios con escasez de CT reales pareados.

## Benchmarks y rendimiento

Resultados de Dice 3D exacto sobre la rejilla canónica 128×160×96 en el split `LOCKED_TEST` sellado (142 CT reales pareados):

| Modelo standalone | Parametros | M1 Bal | M1 p10 | BA4 | S1 | Broca | Wernicke | LatVent | Macro-32 | ISLES'24 | Sun Yat-sen | SynthRAD23 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| G-res15x (resenc 1.5x, Muon3D) | 123,5 M | 0,8697 | 0,8092 | 0,8265 | 0,8170 | 0,7768 | 0,7936 | 0,8760 | 0,8015 | 0,8327 | 0,8875 | 0,8889 |
| G-res2x (resenc 2.0x, Muon3D) | 219,6 M | 0,8683 | 0,8109 | 0,8249 | 0,8170 | 0,7768 | 0,7933 | 0,8743 | 0,8006 | 0,8329 | 0,8849 | 0,8871 |
| W2-hr160-ms1x (resenc_ms 1.0x @ 160³, Muon3D) | 54,9 M | 0,8679 | 0,8101 | 0,8237 | 0,8168 | 0,7754 | 0,7923 | 0,8723 | 0,7993 | 0,8309 | 0,8853 | 0,8877 |
| v11 Browser WASM (M1U3 v4) | 18,3 MB | 0,8560 | 0,8017 | 0,8072 | 0,7921 | 0,7332 | 0,7545 | 0,8510 | 0,7677 | 0,8249 | 0,8700 | 0,8731 |

Comparativa del runtime Rust/WASM desplegado (`m1-seg` sobre volúmenes NIfTI nativos completos) frente al `v8` previo:

| Cohorte (`LOCKED_TEST`) | Escaneos | v8 M1 | v11 WASM M1 | Δ M1 | Victorias v11 | Wilcoxon pareado p |
|---|---:|---:|---:|---:|---:|---:|
| all | 142 | 0,8310 | 0,8504 | +0,0194 | 91/142 | 7,361e-09 |
| isles24 | 60 | 0,8339 | 0,8202 | -0,0137 | 11/60 | 1,213e-08 |
| sunyatsen | 48 | 0,8291 | 0,8700 | +0,0409 | 47/48 | 1,421e-14 |
| synthrad2023 | 34 | 0,8286 | 0,8760 | +0,0474 | 33/34 | 3,492e-10 |

Add-ons neuroquirúrgicos sobre `LOCKED_TEST`:

| Add-on | Cohorte | Macro Dice por caso | Macro Dice global | Union de foreground | Desglose por clase |
|---|---|---:|---:|---:|---|
| CTA vasos + SSS + CoW (55 M, 2 etapas TopCoW24→TopBrain) | TopBrain CTA (n=5) | 0,7803 | 0,7840 | 0,8340 | CoW_ICA_BA=0,831; MCA_L=0,797; MCA_R=0,778; ACA_PCA_L=0,756; ACA_PCA_R=0,702; SSS=0,872; DeepVeins=0,725 |
| ICH/SDH 5 clases (13,7 M, BatchNorm full-res) | BHSD (n=38) | 0,4105 | 0,5693 | 0,6284 | EDH=0,179; IPH=0,649; IVH=0,620; SAH=0,232; SDH=0,373 |

## Requisitos de hardware

- VRAM estimada: el modelo de 54,9 M parámetros cabe holgadamente en 4-6 GB de VRAM para lotes pequeños; el de 123,5 M requiere aproximadamente 8-12 GB; el de 219,6 M, en torno a 12-16 GB, dependiendo del tamaño de lote y de la resolución 3D de entrada (128×160×96 o 160×192×128).
- GPU recomendadas: A100 o H100 para entrenamiento y evaluación a gran escala; RTX 4090 o RTX A6000 para inferencia clínica con latencia baja; RTX 3060/4060 son suficientes para el modelo de 54,9 M.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs consumer con al menos 8 GB de VRAM; el binario WASM no requiere GPU y se ejecuta en el navegador.
- Opciones de despliegue: PyTorch nativo (`.pt`), runtime Rust/WASM (`m1-seg`) para navegador, y exportación a ONNX o TensorRT no documentada en la model card.
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo documenta la paridad numérica PyTorch↔Rust (diferencia media absoluta < 5e-6).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Head CT 33-class v11 (este) | 54,9-219,6 M | 128×160×96 y 160×192×128 | Macro-32 = 0,7993-0,8015; M1 Bal = 0,8679-0,8697 | Apache 2.0 | Hugging Face, pesos PyTorch y WASM |
| SynthSeg / FreeSurfer | no disponible | rejilla 1 mm estándar | no disponible en esta información | FreeSurfer (no comercial en algunas versiones) | Ampliamente usado en neuroimagen |
| TotalSegmentator (CT) | no disponible | 1,5 mm típico | no disponible en esta información | Apache 2.0 (versiones recientes) | Hugging Face y repositorio propio |
| MONAI Generative / seg ResNet | no disponible | variable | no disponible en esta información | Apache 2.0 | MONAI Model Zoo |

La comparación directa con alternativas no puede establecerse con rigor porque la model card no reporta resultados de terceros bajo el mismo split `LOCKED_TEST` ni la misma ontología de 33 clases. Los datos de SynthSeg, TotalSegmentator y MONAI no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El add-on de hemorragia intracraneal muestra un rendimiento bajo en clases minoritarias: EDH = 0,179 y SAH = 0,232 de Dice, lo que desaconseja su uso como único criterio diagnóstico en esas categorías.
- El modelo WASM pierde entre 1,4 y 3,4 puntos de Dice frente a los modelos completos (Macro-32 = 0,7677 frente a 0,8015), por lo que no debe sustituir a la variante PyTorch en contextos clínicos de alta exigencia.
- En la cohorte ISLES'24 el modelo WASM v11 empeora respecto al v8 previo (Δ M1 = -0,0137, p = 1,213e-08), lo que sugiere sensibilidad al dominio de adquisición; conviene validar localmente antes de desplegar en nuevos escáneres.
- Segmentación sobre CT sintéticos: parte del entrenamiento usa CT generados con MRI2CT-v2, lo que puede introducir un sesgo hacia las distribuciones de las cohortes Mindboggle-101, IXI y NKI Elderly.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; cualquier uso conversacional queda fuera de su alcance.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de falsos positivos o negativos en estructuras pequeñas (vasos distales, venas profundas, EDH/SAH), que requieren revisión por un especialista.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está certificado como dispositivo médico; su uso en diagnóstico o decisión clínica exige validación regulatoria adicional y supervisión facultativa.
- La ontología de 33 clases y la rejilla canónica de 128×160×96 condicionan la integración: volúmenes con orientación, resolución o campo de visión distintos requieren un paso de preprocesado y registro no documentado en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mkieffer/head-ct-brain33-v11
- Repositorio del autor (UF PIG Lab): https://huggingface.co/mkieffer
- Paper, blog, demo o repositorio adicional: no disponibles en la información proporcionada.
