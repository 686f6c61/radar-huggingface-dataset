# HCedric/IMPACTSeg

## Resumen
IMPACT-Seg es un modelo de segmentacion anatomica 3D para imagen medica desarrollado por HCedric (grupo HEMONCedric), disenado para radioterapia. Segmenta 126 estructuras anatomicas con los mismos pesos sobre CT de planificacion, cone-beam CT (CBCT) y resonancia magnetica (MRI), sin flag de modalidad ni ajuste fino por modalidad.

El problema que resuelve es la heterogeneidad modal en el flujo de radioterapia: el mismo paciente se imagen con CT de planificacion, CBCT diarios y MRI. IMPACT-Seg unifica las tres modalidades en una sola red, con especial robustez en CBCT real (Dice 0.842 frente a 0.671 del mejor comparador). Se distribuye en tres variantes: una red 2.5D (U-Net con encoder residual, 206 MB por fold), una red 3D (U-Net con encoder residual, 608 MB por fold) y una red 3D ligera de 7 M de parametros para segmentacion gruesa de 11 regiones corporales.

Es relevante por su rendimiento en CBCT real, su velocidad (CT de cuerpo completo en 8,0 s en 2.5D o 14,8 s en 3D con menos de 6 GB de memoria en una GPU RTX A6000) y porque las caracteristicas de su ultima capa de decoder, usadas como similitud para registro multimodal, lideran los leaderboards Learn2Reg AbdomenMRCT y ThoraxCBCT. El repositorio ocupa 16,5 GB e incluye pesos en formato konfai y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder residual (2.5D y 3D); red 3D ligera para la variante coarse |
| Parametros totales | No disponible de forma agregada; la variante coarse-3d tiene 7 M de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); parche de entrada 128 x 128 x 128 en 3D; 5 cortes axiales adyacentes en 2.5D (al menos 288 x 288) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de segmentacion de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | konfai y ONNX (libreria konfai) |

## Arquitectura y entrenamiento
Las variantes `fine-2.5d` y `fine-3d` son U-Net con encoder residual. La 2.5D procesa 5 cortes axiales adyacentes con normalizacion BatchNorm y la 3D procesa volumenes de 128 x 128 x 128 con InstanceNorm. Ambas predicen 126 de las 131 etiquetas de `mask_fine`; las cinco restantes (cochleae, quiasma optico y nervios opticos, de pocas decenas de voxeles a la resolucion de entrenamiento) no se aprendieron y nunca se emiten, marcadas como `not_output_by_the_models` en `labels.json`.

El entrenamiento se realizo durante 2 M de iteraciones sobre CT, CBCT real y simulado, y MRI, en cinco folds sobre particiones distintas de pacientes. Cada fold es un modelo completo y el ensamblado de cinco folds es la opcion mas precisa sobre datos nuevos. La red 3D es la mas precisa gracias a su contexto mas amplio (niveles de vertebra y costilla); la 2.5D es la mas rapida. La variante `coarse-3d` (7 M de parametros) predice 11 clases de region corporal y tejido de `mask_coarse` y se entreno sobre una sola particion (2661 volumenes de entrenamiento, 100 de validacion y 64 de test), alcanzando Dice a nivel de caso de 0,888 en CT, 0,859 en CBCT y 0,812 en MRI; 0,768 en los 100 MRI de validacion (indicativo, ya que parte de las referencias coarse son pseudo-etiquetas auditadas). No se menciona RLHF/DPO ni innovaciones como decodificacion especulativa o attention linear.

## Capacidades
- Segmentacion anatomica 3D de 126 estructuras en CT, CBCT y MRI con los mismos pesos y sin flag de modalidad.
- Estructuras cubiertas: organos abdominales y toracicos, los cinco lobulos pulmonares, camaras cardiacas y grandes vasos, todas las vertebras y costillas por nivel, huesos pelvicos y de extremidades, musculatura de tronco y organos de riesgo de cabeza y cuello.
- Segmentacion gruesa de 11 clases de region corporal y tejido (tejido subcutaneo, musculo, cavidades abdominal y toracica, huesos, estructura glandular, pericardio, implante mamario, mediastino, medula espinal, cerebro).
- Robustez especifica en CBCT real y simulado.
- Caracteristicas de la ultima capa del decoder 3D utilizables como similitud para registro multimodal (liderazgo en Learn2Reg AbdomenMRCT y ThoraxCBCT).
- Soporte de lectura de volumenes en formato NIfTI.
- No dispone de tool calling, agentes ni capacidades multilingues (no aplica a un modelo de imagen).

## Casos de uso
- Segmentacion automatica de organos de riesgo en CT de planificacion de radioterapia: la red 3D predice los 126 estructuras en 14,8 s con menos de 6 GB de VRAM, lo que permite integrarla en el flujo de planificacion diario.
- Contorneo en CBCT diarios de verificacion: el modelo mantiene Dice de 0,842 en CBCT real, frente a 0,671 del mejor comparador, adecuado para comprobar posicionamiento y cambios anatomicos sin reentrenar por modalidad.
- Segmentacion en MRI para radioterapia guiada por resonancia: con los mismos pesos, logra Dice de 0,822 en MRI (SynthRAD), evitando mantener modelos separados por modalidad.
- Registro multimodal CT-CBCT y CT-MRI: usar las caracteristicas de la ultima capa del decoder 3D como similitud permite alinear imagenes del mismo paciente, con concordancia de prediccion de 0,881 en pares CT-CBCT registrados y 0,790 en pares CT-MRI.
- Segmentacion gruesa rapida para triage o preprocesado: la red `coarse-3d` de 7 M de parametros segmenta 11 regiones en menos de 3 s y menos de 1 GB de memoria, util como paso previo a pipeline de mayor coste.
- Segmentacion gastrointestinal en radioterapia pancreatica: Dice de 0,735 en CBCT de radioterapia pancreatica independiente frente a 0,634 de TotalSegmentator.
- Investigacion en imagen medica y benchmarks: el codigo, dataset y pesos estan disponibles para reproducir los resultados del paper y para experimentar con las caracteristicas como representacion.
- Analisis volumetrico retrospectivo en cohortes heterogeneas (CT, CBCT, MRI) sin necesidad de modelos por modalidad.

## Benchmarks y rendimiento
Dice medio sobre las estructuras compartidas con los metodos comparados, con predicciones out-of-fold para benchmarks internos y ensamblados de cinco folds para benchmarks externos, con los mismos casos y etiquetas para todos los metodos.

| Benchmark | 2.5D | 3D | Mejor otro metodo |
|---|---:|---:|---:|
| CBCT real (SynthRAD, 139 casos) | 0,819 | **0,842** | 0,671 (NV-Segment-CTMR) |
| CBCT simulado (497 casos) | 0,833 | **0,855** | 0,741 (TotalSegmentator) |
| CT (VISCERAL, 58 casos) | 0,833 | 0,850 | **0,853** (TotalSegmentator) |
| MRI (SynthRAD, 52 casos) | 0,817 | **0,822** | 0,820 (TotalSegmentator) |
| CT externo, TotalSegmentator v3 (247 casos, ensamblado 5 folds) | 0,816 | 0,846 | **0,932** (TotalSegmentator) |
| MRI externo, TotalSegmentator v3 (253 casos, ensamblado 5 folds) | 0,780 | 0,795 | **0,843** (TotalSegmentator) |

Red coarse-3d (Dice a nivel de caso en volumenes de test): 0,888 en CT, 0,859 en CBCT y 0,812 en MRI; 0,768 en los 100 MRI de validacion. Concordancia de prediccion: 0,881 en pares CT-CBCT registrados y 0,790 en pares CT-MRI. El modelo 3D lidera los leaderboards Learn2Reg AbdomenMRCT y ThoraxCBCT usando sus caracteristicas como similitud de registro. Tiempos de inferencia en una RTX A6000: 8,0 s y 5,7 GB en 2.5D; 14,8 s y 4,4 GB en 3D; menos de 3 s y menos de 1 GB en coarse-3d, para un CT de cuerpo completo.

## Requisitos de hardware
- VRAM estimada: 5,7 GB para la red 2.5D y 4,4 GB para la red 3D en un CT de cuerpo completo; menos de 1 GB para coarse-3d (medidas en RTX A6000).
- GPU recomendadas: RTX A6000 (medicion oficial); por el reducido consumo de memoria, tarjetas consumer de 8 GB o mas como RTX 3070, RTX 4060 Ti 16 GB o RTX 4090 deberian ser suficientes para inferencia, aunque no hay mediciones oficiales fuera de la A6000.
- Cabe en GPU consumer: si, cualquier GPU con al menos 6 GB de VRAM para el modelo 3D y 1 GB para coarse-3d.
- Opciones de despliegue: libreria konfai (entrenamiento e inferencia), exportacion ONNX para despliegue en otros runtimes; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentacion.
- Latencia y throughput: 8,0 s por CT de cuerpo completo (2.5D) y 14,8 s (3D) en RTX A6000; menos de 3 s en coarse-3d. No hay datos de throughput por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IMPACT-Seg (3D) | No disponible (coarse 7 M) | Parche 128 x 128 x 128; CT, CBCT, MRI | Dice 0,842 CBCT real; 0,850 VISCERAL; 0,846 CT externo | Apache 2.0 | Hugging Face, GitHub |
| TotalSegmentator v3 | No disponible | CT/MRI; sin soporte CBCT destacado | Dice 0,932 CT externo; 0,843 MRI externo | No disponible | No disponible en la informacion |
| NV-Segment-CTMR | No disponible | CT/MRI | Dice 0,671 CBCT real (asegurar: comparador mas debil en CBCT) | No disponible | No disponible |

IMPACT-Seg destaca en CBCT (real y simulado) y en registro multimodal, mientras TotalSegmentator v3 obtiene mejor Dice en CT y MRI externos. Los datos de parametros y licencia de los comparadores no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Uso exclusivamente de investigacion: el autor indica explicitamente que no es un dispositivo validado clinicamente.
- No emite las cinco etiquetas de `mask_fine` relacionadas con estructuras muy pequenas (cochleae, quiasma optico y nervios opticos), por lo que no deben esperarse predicciones de esas estructuras.
- Rendimiento inferior a TotalSegmentator v3 en CT y MRI externos (0,846 frente a 0,932 en CT; 0,795 frente a 0,843 en MRI), por lo que en esos dominios puede ser preferible otro modelo.
- Los resultados de coarse-3d se basan parcialmente en pseudo-etiquetas auditadas, lo que limita su fiabilidad.
- No se dispone de informacion sobre sesgos, composicion demografica de los datos de entrenamiento ni evaluacion por subgrupos.
- Riesgo de alucinacion: no aplica como en modelos de lenguaje, pero si existe riesgo de segmentaciones erroneas en volumenes fuera de distribucion (patologias graves, artefactos, campos de vision reducidos).
- No se dispone de datos sobre cuantizacion ni sobre rendimiento fuera de la RTX A6000.
- Licencia Apache 2.0 permisiva para uso comercial, pero el caveat de "uso de investigacion" del autor debe respetarse y valorarse en entornos regulatorios.

## Enlaces
- Hugging Face: https://huggingface.co/HCedric/IMPACTSeg
- Paper (arXiv): https://arxiv.org/abs/2611.32903
- Codigo en GitHub: https://github.com/HEMONCedric/IMPACTSeg
- Dataset: https://huggingface.co/datasets/HCedric/IMPACTSeg
- Leaderboard Learn2Reg AbdomenMRCT: https://learn2reg.grand-challenge.org/evaluation/test/leaderboard/
- Leaderboard Learn2Reg ThoraxCBCT: https://learn2reg.grand-challenge.org/evaluation/thoraxcbct/leaderboard/
- Video demo: https://huggingface.co/HCedric/IMPACTSeg/resolve/main/impactseg.mp4
