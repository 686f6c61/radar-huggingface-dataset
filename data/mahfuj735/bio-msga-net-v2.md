# mahfuj735/Bio-MSGA-Net-v2

## Resumen

Bio-MSGA-Net v2 es una red neuronal convolucional ligera (4,92 M de parámetros, 19,19 MB en FP32, 0,75 GFLOPs) desarrollada por Md. Mahfujul Karim Sheikh y Anupam Kumar Bairagi para clasificación de histopatología de cáncer colorrectal en 9 clases del microentorno tumoral (TME). Resuelve dos problemas críticos en imagen médica: la sensibilidad al teñido H&E y la falta de cuantificación de incertidumbre calibrada.

La arquitectura combina una rama biofísica de desmezcla espectral Beer–Lambert de rango completo (3×3 aprendible) con normalización dual BatchNorm + InstanceNorm para invariancia al teñido, fusionada mediante Bi-CSGF con una rama morfológica EfficientNet-B0 de 9 etapas. La cabeza evidencial Dirichlet acotada aporta calibración (ECE 0,0094) y detección de errores (AUROC 0,9379), permitiendo derivar parches al patólogo cuando la incertidumbre supera un umbral.

Es relevante en 2026 porque ofrece rendimiento de validación externa sin reentrenamiento (96,72 % de precisión media en 5 semillas sobre CRC-VAL-HE-7K, 50 pacientes no vistos) en un modelo de 19 MB ejecutable en GPU de consumo (3,00 ms/parche en Tesla T4 con batch 64).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN dual-pathway: rama biofísica Beer–Lambert (0,28M) + EfficientNet-B0 de 9 etapas + fusión Bi-CSGF + atención MSGA-v2 7×7 + cabeza evidencial Dirichlet |
| Parametros totales | 4,92 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; entrada 224×224×3 normalizada ImageNet) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32, 19,19 MB) |
| Idiomas soportados | No disponible (modelo de clasificación de imagen; la documentación no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint `.pth` (`best_bio_msga_net_v2.pth`), estado en `model_state_dict` |

## Arquitectura y entrenamiento

Bio-MSGA-Net v2 seguirá una arquitectura de dos vías paralelas con fusión gated. La primera vía (biofísica, ~0,28M parámetros) descompone la densidad óptica H&E mediante desmezcla Beer–Lambert residual de rango completo aprendible (matriz 3×3, `det(S₀) = 0,6316`), separando hematoxilina (`C_H`), eosina (`C_E`) y cromógeno residual ortogonal (`C_R = H × E`) con regularización física acotada (`ΔS`). Sobre estas representaciones aplica una condición dual de BatchNorm y InstanceNorm acotada (ε = 0,05) por rama nuclear (`C_H`) y estromal/residual (`C_E, C_R`), lo que proporciona invariancia al desplazamiento afín de tinción (similitud coseno 0,9983).

La segunda vía emplea un backbone EfficientNet-B0 de 9 etapas pretreinado, íntegro, con activaciones de 1280 dimensiones que sirven como objetivo Grad-CAM. Ambas vías se fusionan con Bidirectional Cross-Stream Gated Fusion (Bi-CSGF), y la salida pasa por una atención dilatada MSGA-v2 con ventana 7×7 emparejada a la resolución (`d ∈ {1, 2, 3}` más componente global). La cabeza clasificadora es evidencial Dirichlet de exponencial acotada suave `e = exp(6,5·tanh(z/6,5))`, que numéricamente no produce NaN y proporciona evidencia por clase.

El entrenamiento usó el cohorte `NCT-CRC-HE-100K` (85.000 parches de entrenamiento, 15.000 de validación interna, `SPLIT_SEED = 42`). No se documenta postentrenamiento RLHF/DPO (no aplica a clasificación de imagen) ni detalles adicionales sobre composición del preentrenamiento del backbone más allá de EfficientNet-B0 pretreinado. La validación externa se realizó sin reentrenamiento sobre `CRC-VAL-HE-7K` (7.180 parches, 50 pacientes DACHS independientes, Kather et al., *PLoS Med.* 2019, DOI `10.5281/zenodo.1214456`).

## Capacidades

- Clasificación de imagen histopatológica H&E en 9 clases de microentorno tumoral de cáncer colorrectal (TME), en parches de 224×224.
- Cuantificación de incertidumbre evidencial por clase (cabeza Dirichlet); el usuario puede derivar a revisión cuando la incertidumbre `u = 9/S` supera un umbral `τ` (por ejemplo 0,20).
- Invariancia a variaciones de teñido afín H&E y robustez frente a compresión JPEG (Q = 30) y desplazamientos extremos de tinción.
- Explicabilidad espacial mediante Grad-CAM sobre las activaciones de 1280 dimensiones de la rama EfficientNet-B0.
- Separación de biomarcador TSR con ROC-AUC 0,9988 según la model card.
- Inferencia en PyTorch sobre CPU/GPU con API directa (`logits, evidence, uncertainty = model(x)`).
- No soporta tool calling, agentes, generación de texto, visión general ni capacidades multilingües; es un clasificador.

## Casos de uso

- Triaje automatizado en laboratorio de anatomía patológica: desplegar el modelo para analizar parches de biopsias colorrectales teñidas con H&E y ordenar por incertidumbre evidencial, de forma que los casos con `u > τ` pasen primero al patólogo. La calibración ECE 0,0094 y la selectividad (99,63 % de precisión al 80 % de cobertura) lo hacen apto para este flujo.
- Preselección de regiones de interés sobre portaobjetos completos (WSI): segmentar WSI en parches de 224×224 y clasificar por clase de TME para generar mapas de densidad tisular que orienten la revisión microscópica.
- Control de calidad de tinción en pipelines de patología digital: comparar predicciones en condiciones de teñido variables (las métricas de stain-shift de la model card, 91,08 % en desplazamiento extremo, indican robustez). Útil para alertar de lotes con deriva cromática.
- Herramienta de investigación replicable: modelo de 4,92M parámetros y 19,19 MB con licencia MIT y código en GitHub. Sirve como baseline reproducible en estudios de clasificación de TME colorrectal con validación externa publicada.
- Inferencia en hardware modesto o periférico: 3,00 ms/parche en Tesla T4 (B=64) y huella de 19,19 MB habilitan ejecución en equipos de laboratorio o portátiles con GPU de consumo, sin servidores de gran tamaño.
- Demo clínica interactiva y docencia: el HF Space `mahfuj735/bio-msga-net-v2-crc` permite cargar parches y observar probabilidades calibradas, evidencia e incertidumbre, útil para formación y revisión por pares.
- Auditoría de modelos por incertidumbre: emplear AUROC 0,9379 de detección de errores para evaluar la fiabilidad de un sistema antes de su validación clínica prospectiva.

## Benchmarks y rendimiento

Métricas publicadas en la model card sobre `CRC-VAL-HE-7K` (7.180 parches, 50 pacientes no vistos, sin reentrenamiento):

| Metrica | Seed 42 | Media 5 semillas ± SD |
|---|---|---|
| Precisión externa limpia | 96,99 % [96,60; 97,40] | 96,72 ± 0,41 % (ensemble 97,27 %) |
| Macro F1 limpio | 95,92 % | 95,45 ± 0,56 % |
| Precisión con desplazamiento fuerte de tinción | 94,23 % | 93,61 ± 0,87 % (ensemble 94,71 %) |
| Precisión con desplazamiento extremo de tinción | 91,64 % | 91,08 ± 1,00 % |
| Precisión con compresión JPEG (Q=30) | 95,33 % | 95,03 ± 0,62 % |
| ECE limpio (menor es mejor) | 0,0107 | 0,0094 ± 0,0023 |
| AURC selectivo (×10⁻³, menor es mejor) | 2,814 | 2,927 ± 0,604 |
| Precisión selectiva @ cobertura 80 % | 99,63 % | 99,64 ± 0,17 % |
| AUROC de detección de errores | 0,9379 | 0,9373 ± 0,0098 |
| ROC-AUC de separación de biomarcador TSR | 0,9988 | — |

La model card indica que Bio-MSGA-Net v2 ocupa el primer puesto de 18 en ECE, AURC y compresión JPEG, y el primer puesto en AURC selectivo (2,814 × 10⁻³). No se detallan los modelos comparados de ese ranking en la información disponible.

## Requisitos de hardware

- Huella de pesos: 19,19 MB en FP32; el modelo completo ocupa pocos cientos de MB de VRAM con batch moderado, aunque no se publica una medición explícita de VRAM.
- GPU de referencia medida: Tesla T4, 3,00 ms/parche con batch 64 (según la model card). No se reportan cifras para otras GPU.
- Ejecutable en GPU de consumo: por tamaño (4,92M parámetros), cabe en tarjetas como RTX 3060, RTX 4060 o superiores; no se publican latencias específicas para estos modelos.
- CPU: el Quickstart indica carga con `map_location="cpu"` y el modelo puede inferirse en CPU, aunque no se reporta latencia.
- Opciones de despliegue: PyTorch (código en GitHub, `BioMSGANetV2` + `CRC_CLASSES`); no se documentan exportaciones a ONNX, TensorRT, TorchScript ni integración con vLLM/TGI (no aplican a clasificación de imagen).
- Ajuste de umbral de derivación: seleccionar `τ` para la incertidumbre `u = 9/S` según la cobertura objetivo (la model card cita 20 % de cobertura con precisión 99,63 %).

## Comparativa con modelos similares

No hay una comparativa detallada publicada en la información disponible. La model card menciones que el modelo ocupa el puesto 1 de 18 en ECE, AURC y compresión JPEG, pero no nombra los otros 17 modelos ni sus métricas.

| Modelo | Parametros | Contexto/Entrada | Rendimiento (CRC-VAL-HE-7K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bio-MSGA-Net v2 | 4,92 M | Parche 224×224×3 | 96,72 % (media 5 semillas) | MIT | Hugging Face + GitHub + HF Space |
| Otros modelos de la comparativa (puesto 2–18) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso previsto estrictamente de investigación, reproducibilidad y demostración para revisión por pares; no está autorizado como diagnóstico clínico primario según el disclaimer de la model card.
- Rendimiento medido solo en parches de 224×224 y en el dominio del dataset NCT-CRC-HE-100K / CRC-VAL-HE-7K; su comportamiento en otros escáneres, patólogos, poblaciones o tinciones fuera del rango evaluado no está acreditado.
- La precisión decae con el desplazamiento extremo de tinción (91,08 % de media) y con compresión JPEG agresiva (95,03 %); conviene monitorizar deriva de color en producción.
- Explicabilidad basada en Grad-CAM de una rama backbone; no se documenta validación con patólogos ni análisis de sesgos por subgrupo demográfico.
- No se publican métricas de sesgo, ni rendimiento por clase ni matrices de confusión completas en la información disponible.
- Licencia MIT permite uso comercial del código y los pesos, pero el disclaimer de uso clínico sigue vigente como advertencia ética y regulatoria.
- Detalles de entrenamiento (número total de tokens/parches vistos, número de épocas, aumentos, optimizador) no están documentados en la model card.
- Los pesos se distribuyen desde un enlace raw.githubusercontent.com, no como archivo adjunto en el repo de Hugging Face; requiere descarga y verificación de integridad por parte del usuario.
- El repositorio tiene 0 descargas y 1 like en el momento de la ficha; madurez del ecosistema y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/mahfuj735/Bio-MSGA-Net-v2
- Repositorio GitHub (código, notebooks y resultados): https://github.com/mahfuj735/Bio-MSGA-Net-v2
- Demo interactiva (HF Space): https://huggingface.co/spaces/mahfuj735/bio-msga-net-v2-crc
- Pesos (checkpoint): https://raw.githubusercontent.com/mahfuj735/Bio-MSGA-Net-v2/main/weights/best_bio_msga_net_v2.pth
- Dataset CRC-VAL-HE-7K / NCT-CRC-HE-100K (Zenodo, Kather et al., PLoS Med. 2019): DOI 10.5281/zenodo.1214456
