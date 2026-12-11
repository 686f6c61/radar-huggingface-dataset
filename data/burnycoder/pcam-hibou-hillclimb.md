# BurnyCoder/pcam-hibou-hillclimb

## Resumen

`BurnyCoder/pcam-hibou-hillclimb` no es un modelo fundacional, sino una coleccion de artefactos derivados (cabezas de clasificacion y adaptadores LoRA) construidos sobre el modelo de patologia Hibou-L de HistAI. El objetivo es la deteccion de metastasis en parches histopatologicos del dataset PatchCamelyon (PCam), un problema de clasificacion binaria de imagenes de 96x96 pixeles extraidas de secciones de ganglios linfaticos. El autor, BurnyCoder, publica estos artefactos como material reproducible de un estudio pre-registrado disponible en GitHub.

El repositorio incluye multiples "brazos" experimentales que comparan distintas estrategias de extraccion de caracteristicas y clasificacion sobre Hibou-L congelado, ademas de un adaptador LoRA entrenado con ajuste fino parcial (LP-FT). Los resultados reportados por el autor muestran una balanced accuracy (BA) de validacion de 0,9444 para el mejor brazo LoRA, frente a 0,9367 de la sonda lineal simple y 0,8098 de un control basado en histograma de color. Estos numeros son relevantes para investigadores que evaluan la calidad de los embeddings de modelos de patologia en tareas downstream concretas.

Es importante subrayar que se trata de material de investigacion: el autor declara explicitamente que no es un dispositivo medico ni debe usarse para decisiones clinicas. El modelo base Hibou-L no se redistribuye; los pesos deben descargarse por separado aceptando su licencia. El repositorio ocupa 0,0 GB segun Hugging Face, lo que sugiere que los artefactos son ligeros (cabezas y matrices LoRA), no los pesos completos del backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ViT (Hibou-L) congelado + cabeza de clasificacion lineal o adaptadores LoRA sobre proyecciones de atencion; brazos de control con DINOv2-registros-L y ViT-L aleatorio |
| Parametros totales | No disponible (los artefactos son cabezas y adaptadores LoRA; el backbone Hibou-L no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision sobre parches de 96x96 pixeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (state dict de PyTorch para cabezas) y `.safetensors` (adaptadores LoRA y cabeza LP-FT) |

## Arquitectura y entrenamiento

El trabajo se organiza como una "escalera" de experimentos sobre el backbone Hibou-L (ViT-L de patologia, Nechaev et al. 2024) mantenido congelado en la mayoria de brazos. Las cabezas de clasificacion van desde una regresion logistica sobre el token CLS hasta variantes que combinan multiples tokens (CLS + media de 24 tokens, ultimas 4 capas, dispersion de capas 6/12/18/24, tokens centrales), pasando por un MLP y un esquema de test-time augmentation D4. Tambien se incluye limpieza de etiquetas out-of-fold y un brazo de control con etiquetas barajadas para verificar que el modelo no aprende senal espuria.

El brazo adoptado es un adaptador LoRA de rango 16, learning rate 0,0001, aplicado a los 24 bloques del transformer sobre las proyecciones de atencion, mas una cabeza lineal. El entrenamiento usa LP-FT (linear probe seguido de fine-tuning), aumentacion D4 + HED, drop-path 0,1 y EMA. Los datos son los splits oficiales de PCam (Zenodo record 2546921, licencia CC0/MIT segun la fuente). El autor documenta en la model card problemas conocidos detectados por revision de codigo posteriores al entrenamiento: la mascara de limpieza del conjunto de entrenamiento uso predicciones que vieron etiquetas del fold 0, la aumentacion de tincion es mas agresiva de lo que sugiere "HED-light", y la eleccion de learning rate y rango es cercana a arbitraria. El resultado de validacion no se ve afectado por el primer problema.

## Capacidades

- Clasificacion binaria de parches histopatologicos de 96x96 pixeles (metastasis presente / ausente) sobre el dataset PCam.
- Extraccion de caracteristicas de patologia mediante el backbone Hibou-L (no incluido en el repo; debe descargarse aparte).
- Multiples variantes de sonda y agregacion de tokens evaluadas y comparadas con intervalos de confianza a nivel de slide.
- Adaptacion eficiente mediante LoRA (r=16) sobre las proyecciones de atencion de los 24 bloques.
- Brazos de control con backbone aleatorio y con etiquetas barajadas para validar la metodologia.
- No soporta tool calling, agentes, generacion de texto, vision general ni capacidades multilingues: es un clasificador de vision de dominio especifico.

## Casos de uso

- Investigacion en modelos fundacionales de patologia: comparar la calidad de los embeddings de Hibou-L frente a DINOv2-registros-L y ViT-L aleatorio en una tarea downstream estandar (PCam), usando los brazos ya entrenados como linea base reproducible.
- Reproduccion de estudios: el repositorio GitHub asociado incluye la pre-registracion, el codigo para reconstruir cada artefacto y los resultados con intervalos de confianza a nivel de slide, lo que permite replicar el pipeline completo.
- Evaluacion de estrategias de agregacion de tokens: los brazos S1 (CLS+media, ultimas capas, dispersion, tokens centrales) permiten estudiar que pooling funciona mejor sobre un ViT de patologia sin reentrenar el backbone.
- Analisis de adaptacion eficiente: el adaptador LoRA S5 sirve como referencia para estudiar el impacto de LP-FT, aumentacion D4+HED y EMA en tareas de clasificacion histopatologica con pocos datos.
- Docencia y formacion: como ejemplo didactico de diseno experimental riguroso (controles con etiquetas barajadas, backbone aleatorio, histograma de color) en aplicaciones de IA medica.
- Auditoria metodologica: los "known issues" documentados por el autor permiten estudiar como detectar y mitigar fugas de informacion en pipelines de validacion cruzada en patologia computacional.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (balanced accuracy, BA):

| Brazo | Backbone | BA validacion (media de semillas) | BA OOF entrenamiento |
|---|---|---|---|
| `control_color_histogram` | — | 0,8098 | 0,7870 (todo train) |
| `control_shuffled_labels` | hibou_l | 0,4731 | 0,5204 (todo train) |
| `H4_aug_control` | hibou_l | 0,9344 | 0,9731 (fold0) |
| `S0_eva_exact_hibou_l` | hibou_l | 0,9396 | — |
| `S0_hibou_l_cls_linear` | hibou_l | 0,9367 | 0,9498 (todo train) |
| `S0_scan_dinov2_reg_l` | dinov2_reg_l | 0,8682 | 0,8797 (todo train) |
| `S0_scan_random_vitl_reg4` | random_vitl_reg4 | 0,7902 | 0,7973 (todo train) |
| `S1_b_cls24_mean24` | hibou_l | 0,9353 | 0,9491 (todo train) |
| `S1_c_dinov2_last4` | hibou_l | 0,9316 | 0,9457 (todo train) |
| `S1_d_spread_6_12_18_24` | hibou_l | 0,9326 | 0,9469 (todo train) |
| `S1_e_best_plus_centre_tokens` | hibou_l | 0,9352 | 0,9496 (todo train) |
| `S1_f_best_plus_centre_view` | hibou_l | 0,9354 | 0,9497 (todo train) |
| `S2_logreg` | hibou_l | 0,9365 | 0,9510 (todo train) |
| `S2_mlp` | hibou_l | 0,9054 | 0,9312 (todo train) |
| `S3_d4_tta` | hibou_l | 0,9343 | 0,9522 (train64k) |
| `S3b_oof_label_cleaning` | hibou_l | 0,9368 | 0,9525 (todo train) |
| `S5_lora` | hibou_l | 0,9444 | 0,9798 (fold0) |

No se han publicado en la informacion disponible resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K, que no aplican a este modelo de vision.

## Requisitos de hardware

- Los artefactos del repo son ligeros (cabezas `.pt` y matrices LoRA `.safetensors`); el coste real de inferencia lo determina el backbone Hibou-L, que debe descargarse por separado.
- VRAM estimada: no disponible en la informacion proporcionada. Depende del tamano de Hibou-L (ViT-L) y del lote; un ViT-L en fp16 requiere del orden de varios GB de VRAM, pero no se confirma en la model card.
- GPU recomendadas: no disponible. Por el tamano del backbone, se espera que quepa en GPUs de consumo modernas (RTX 3090/4090) en fp16, pero no se aporta medicion concreta.
- Opciones de despliegue: no se documentan en la model card. El codigo de reconstruccion usa PyTorch y PEFT (`load_state_dict(..., strict=False)`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un clasificador de vision.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento en PCam (BA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `BurnyCoder/pcam-hibou-hillclimb` (S5 LoRA) | Cabezas + LoRA sobre Hibou-L | No disponible (backbone aparte) | Parches 96x96 | 0,9444 (validacion) | Apache-2.0 | Hugging Face + GitHub |
| `S0_hibou_l_cls_linear` (mismo repo) | Sonda lineal sobre Hibou-L | No disponible | Parches 96x96 | 0,9367 (validacion) | Apache-2.0 | Hugging Face |
| `S0_scan_dinov2_reg_l` (mismo repo) | Sonda lineal sobre DINOv2-registros-L | No disponible | Parches 96x96 | 0,8682 (validacion) | Apache-2.0 | Hugging Face |
| Control histograma de color | Baseline clasico | — | Parches 96x96 | 0,8098 (validacion) | — | Incluido en el repo |

No se dispone de comparacion con otros adaptadores publicos sobre Hibou-L para PCam en la informacion proporcionada.

## Limitaciones y advertencias

- Material de investigacion: el autor declara explicitamente "Research use only. Not a medical device. Not for clinical decision-making." No debe usarse en produccion clinica.
- El backbone Hibou-L no se redistribuye; es necesario aceptar su licencia en Hugging Face y descargarlo por separado antes de poder usar los adaptadores.
- Problemas conocidos del run LoRA documentados por el autor: la mascara de limpieza del conjunto de entrenamiento uso predicciones que vieron etiquetas del fold 0 (no afecta a la validacion), la aumentacion de tincion es mas fuerte de lo que sugiere "HED-light", y la eleccion de learning rate y rango es cercana a arbitraria.
- Dominio muy estrecho: solo clasificacion binaria de metastasis en parches PCam; no generaliza a otras tareas de patologia sin reentrenamiento.
- Riesgo de sobreajuste a las particularidades del dataset PCam (tinciones, escaneres, poblacion de slides); los intervalos de confianza a nivel de slide estan en el repositorio GitHub, no en la model card.
- No hay informacion sobre sesgos demograficos, de tejido o de adquisicion; al ser un dataset de investigacion, estos sesgos no estan caracterizados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados.
- No aplica soporte multilingue, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/pcam-hibou-hillclimb
- Repositorio del estudio (pre-registracion, codigo y resultados): https://github.com/BurnyCoder/better-cancer-classification-with-machine-learning
- Modelo base Hibou-L: https://huggingface.co/histai/hibou-L
- Paper de Hibou (Nechaev et al. 2024): https://arxiv.org/abs/2406.05074
- Dataset PCam en Zenodo: https://zenodo.org/records/2546921
- README de PCam: https://github.com/basveeling/pcam
- DINOv2 con registros (backbone de control): https://huggingface.co/facebook/dinov2-with-registers-large
