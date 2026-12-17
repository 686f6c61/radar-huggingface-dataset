# emir-mutlu/pneumonia-cxr-convnext

## Resumen

`pneumonia-cxr-convnext` es un clasificador binario de radiografías de tórax frontales (neumonía frente a no neumonía) desarrollado por emir-mutlu. Se trata de un fine-tuning de ConvNeXt-Tiny (preentrenado en ImageNet-22k) exportado a ONNX, con un grafo que integra la normalización de entrada, el escalado de temperatura y un Grad-CAM de forma cerrada, de modo que una única pasada hacia delante devuelve tanto la probabilidad calibrada como el mapa de explicabilidad.

El modelo se entrenó sobre 24.928 imágenes procedentes de dos fuentes públicas (Kermany et al. y el reto RSNA 2018), con particiones a nivel de paciente, y se evaluó en cinco conjuntos externos nunca vistos (VinDr-PCXR, CheXpert, PadChest y dos cohortes de FORA). Su relevancia radica en que combina un tamaño reducido (repo de 0,1 GB, pesos en float16), ejecución en navegador mediante ONNX Runtime y explicabilidad integrada, lo que facilita la evaluación y la recalibración local en entornos de investigación.

No es un dispositivo médico: la licencia es exclusivamente de investigación y educación, y el propio autor advierte de que no debe usarse para diagnóstico, triaje ni tratamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (CNN, fine-tuning de ImageNet-22k) |
| Parametros totales | no disponible (arquitectura ConvNeXt-Tiny; el repo ocupa 0,1 GB con pesos en float16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imagen; entrada 224 × 224 en escala de grises) |
| Tipos de cuantizacion | pesos almacenados en float16 y convertidos a float32 al crear la sesión; toda la computación en float32 |
| Idiomas soportados | no aplica (modelo de visión; sin capacidades lingüísticas) |
| Licencia | research-and-education-only (licencia "other", enlace en el repositorio de GitHub) |
| Formato de pesos | ONNX (`model_browser.onnx`) + `model_meta.json` |

## Arquitectura y entrenamiento

El modelo es una red convolucional ConvNeXt-Tiny adaptada a clasificación binaria sobre imágenes de un solo canal. La entrada esperada es un tensor float32 de forma (N, 1, 224, 224) en el rango [0, 1]; el grafo ONNX incluye la normalización, el escalado de temperatura para calibrar las probabilidades y un Grad-CAM de forma cerrada que produce un mapa de 224 × 224 en [0, 1]. El umbral de decisión almacenado en `model_meta.json` es 0,576.

El entrenamiento se realizó sobre 24.928 imágenes combinando dos fuentes: las radiografías pediátricas de Kermany et al. (Guangzhou, CC BY 4.0) y las radiografías de adultos del RSNA Pneumonia Detection Challenge 2018 (NIH Clinical Center), con particiones a nivel de paciente (para RSNA se usó el identificador real de paciente del NIH, que reduce el conjunto a 12.233 pacientes). El preprocesado consiste en conversión a escala de grises de 8 bits, redimensionado completo sin recorte a 256 × 256 y luego a 224 × 224 con interpolación bilineal antialias (Pillow `BILINEAR`) y escalado a [0, 1]. No se mencionan datos de RLHF ni DPO, al tratarse de un clasificador supervisado.

## Capacidades

- Clasificación binaria de radiografías de tórax frontales (neumonía frente a no neumonía) con probabilidad calibrada mediante escalado de temperatura.
- Generación de mapas de explicabilidad Grad-CAM en la misma pasada que la predicción.
- Ejecución en ONNX Runtime, tanto en servidor como en navegador (demo en Hugging Face Spaces).
- Preprocesado integrado en el grafo ONNX (normalización incluida).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de entrada multimodal más allá de la imagen radiográfica en escala de grises.

## Casos de uso

- Investigación en imagen médica: evaluación de clasificadores de neumonía en conjuntos públicos (CheXpert, PadChest, VinDr-PCXR) con métricas reproducibles de AUROC, sensibilidad, especificidad y ECE.
- Educación y formación radiológica: uso del Grad-CAM integrado para señalar las regiones de la radiografía que motivan la predicción, con picos dentro de las cajas de radiólogos en el 76,5 % de las imágenes positivas del test de RSNA.
- Demostración interactiva en navegador: la demo del Space ejecuta el modelo ONNX en el cliente, lo que permite probar el flujo completo (preprocesado, inferencia y mapa de calor) sin infraestructura de servidor.
- Recalibración local en hospitales de investigación: el repositorio de GitHub incluye la herramienta `pneumo calibrate` y la opción "Your hospital" de la demo; según el autor, 500 radiografías locales simuladas recuperan una sensibilidad de en torno al 90 % en los cuatro hospitales externos evaluados.
- Estudio de generalización entre dominios: comparación de rendimiento entre cohortes pediátricas y adultas de distintos países (Vietnam, EE. UU., España, Turquía) para analizar el impacto del cambio de dominio.
- Línea base para modelos más grandes: el propio autor compara este modelo con RAD-DINO 448 entrenado con los mismos datos públicos, que obtiene AUROC superior (0,905 en niños y 0,967 en adultos de FORA) a costa de ser unas 18 veces más lento en el navegador.
- Integración en pipelines de investigación con ONNX Runtime: el formato ONNX y el tamaño reducido (0,1 GB) permiten desplegar el modelo en entornos con recursos limitados para experimentación reproducible.

## Benchmarks y rendimiento

| Conjunto de test | Imagenes (pacientes) | AUROC (IC 95 %) | Sensibilidad | Especificidad | ECE |
|---|---:|---|---:|---:|---:|
| Kermany, pediatrico | 624 (427) | 0,990 (0,982–0,995) | 0,995 | 0,838 | 0,068 |
| RSNA, adulto | 6.133 (2.446) | 0,890 (0,877–0,903) | 0,691 | 0,878 | 0,068 |
| VinDr-PCXR, pediatrico, Vietnam (no visto) | 1.397 (n/a) | 0,746 (0,702–0,789) | 0,071 | 0,993 | 0,083 |
| CheXpert, adulto, Stanford (no visto) | 1.615 (1.615) | 0,763 (0,738–0,784) | 0,404 | 0,893 | 0,095 |
| PadChest, adulto, Espana (no visto; pre-registrado, testado una vez) | 12.976 (12.976) | 0,779 (0,755–0,801) | 0,179 | 0,977 | 0,041 |
| FORA, pediatrico, Turquia (no visto; pre-registrado, testado una vez) | 4.458 (4.458) | 0,829 (0,810–0,848) | 0,341 | 0,944 | 0,051 |
| FORA, adulto, Turquia (no visto; pre-registrado, testado una vez) | 4.339 (4.339) | 0,941 (0,927–0,954) | 0,496 | 0,983 | 0,012 |

Los intervalos de confianza provienen de un bootstrap agrupado por paciente (a nivel de imagen en VinDr-PCXR, que no tiene identificadores de paciente). El test de CheXpert está enriquecido al 38 % de neumonía; el de PadChest tiene un 3,1 % de neumonía; los de FORA tienen un 10 % (pediátrico) y un 8 % (adulto). Como referencia de explicabilidad, los picos de Grad-CAM caen dentro de las cajas de radiólogos en el 76,5 % de las imágenes positivas del test de RSNA (un punto aleatorio: 12,4 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB con pesos en float16 y la inferencia se ejecuta en float32, por lo que el modelo es muy ligero y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; por el tamaño de ConvNeXt-Tiny, cualquier GPU moderna (incluidas RTX de gama media) es suficiente, y también puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, sin datos concretos de modelo mínimo publicados.
- Opciones de despliegue: ONNX Runtime (servidor o navegador); el autor no menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible; el autor indica únicamente que una alternativa (RAD-DINO 448) es unas 18 veces más lenta en el navegador.

## Comparativa con modelos similares

| Modelo | Datos de entrenamiento | AUROC en conjuntos externos | Licencia / disponibilidad |
|---|---|---|---|
| pneumonia-cxr-convnext (este modelo) | Datos públicos (Kermany + RSNA) | VinDr-PCXR 0,746; CheXpert 0,763; PadChest 0,779; FORA 0,829 / 0,941 | research-and-education-only; pesos ONNX públicos |
| Variante de investigación con datos de dos hospitales externos | Datos públicos + datos de dos hospitales externos | VinDr-PCXR 0,817; CheXpert 0,842; PadChest 0,779; FORA 0,829 / 0,941 | No publicada (pesos no liberados por datos restringidos) |
| RAD-DINO 448 entrenado con los mismos datos públicos | Datos públicos | FORA 0,905 (niños) / 0,967 (adultos); superior en ambos grupos (+0,076 y +0,026, IC 95 % por encima de cero) | No disponible en la información proporcionada; unas 18 veces más lento en navegador |
| RAD-DINO 448 entrenado con cuatro hospitales | Datos públicos + cuatro hospitales | VinDr-PCXR 0,844; CheXpert 0,875; PadChest 0,833; FORA 0,909 / 0,968 | Pesos no liberados por datos restringidos |

No se dispone de comparativas con otros clasificadores públicos de neumonía en la información proporcionada.

## Limitaciones y advertencias

- Solo dos hospitales en entrenamiento: en los cuatro hospitales externos el AUROC cae a 0,746 (niños de Vietnam), 0,763 (adultos de Stanford), 0,779 (adultos de España) y 0,829 / 0,941 (niños / adultos de Turquía), y el umbral almacenado detecta solo el 7 %, 40 %, 18 % y 34 % / 50 % de los casos de neumonía, respectivamente.
- Es necesario validar y recalibrar con datos locales antes de cualquier uso; el autor indica que 500 radiografías locales simuladas recuperan una sensibilidad de en torno al 90 % en los cuatro hospitales externos.
- Umbral global único: la sensibilidad es mucho menor en adultos (0,69) que en niños (0,995), y aún menor en pacientes de 60 años o más (la model card se corta en este punto).
- No es un dispositivo médico: uso exclusivamente de investigación y educación; no debe emplearse para diagnóstico, triaje ni tratamiento.
- Licencia restrictiva: research-and-education-only, lo que impide el uso comercial sin autorización expresa.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos: la especificidad alta en algunos conjuntos externos (0,993 en VinDr-PCXR) va acompañada de una sensibilidad muy baja (0,071), lo que refleja un desequilibrio severo de umbral en dominios no vistos.
- El modelo no procesa texto ni otros idiomas; es exclusivamente un clasificador de imagen en escala de grises.
- Los conjuntos PadChest y FORA se testaron una sola vez con protocolo pre-registrado; los resultados no deben reinterpretarse como validación iterativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emir-mutlu/pneumonia-cxr-convnext
- Demo en navegador (Hugging Face Spaces): https://huggingface.co/spaces/emir-mutlu/pneumonia-cxr-detection
- Código, entrenamiento y evaluación (GitHub): https://github.com/emir-mutlu/pneumonia-cxr-detection
- Licencia: https://github.com/emir-mutlu/pneumonia-cxr-detection/blob/main/LICENSE
- Dataset citado: hf-vision/chest-xray-pneumonia
- Referencia arXiv indicada en los tags: arxiv:2611.32823
