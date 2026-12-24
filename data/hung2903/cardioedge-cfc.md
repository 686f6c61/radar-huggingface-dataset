# hung2903/cardioedge-cfc

## Resumen

CardioEdge-CfC es un clasificador compacto de electrocardiogramas (ECG) de 12 derivaciones desarrollado por el usuario hung2903. El modelo recibe una señal de 10 segundos muestreada a 100 Hz (tensor de entrada `[1, 12, 1000]` en milivoltios) y devuelve cinco logits correspondientes a las superclases diagnósticas de PTB-XL: NORM, MI, STTC, CD y HYP. Con 57.189 parámetros, su interés principal es arquitectónico: combina convoluciones, capas S4D y una celda continua de tiempo cerrada (CfC) en un diseño pensado para ejecución en dispositivos Edge.

El autor lo publica explícitamente como material de investigación, no como dispositivo médico. La ficha del repositorio incluye exportaciones en ONNX y ExecuTorch (`.pte`) en FP32, INT8 por cuantización post-entrenamiento y INT8 por cuantización consciente del entrenamiento, incluida una variante dirigida a Cortex-M7 con un arena planificado de 80.000 bytes. Los pesos ocupan menos de 0,3 MB en el formato más grande.

Es relevante ahora porque demuestra que es posible mantener calibración (ECE de 0,014–0,015) tras cuantización INT8 en un modelo de series temporales de menos de 60.000 parámetros, aunque el propio autor advierte de que una red convolucional simple con la mitad de parámetros obtiene mejor AUROC en los mismos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: convoluciones + capas S4D + celda continua de tiempo cerrada (CfC) |
| Parametros totales | 57.189 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana fija de entrada de 10 s a 100 Hz, 1.000 muestras por derivación) |
| Tipos de cuantizacion | FP32, INT8 (PTQ), INT8 (QAT) |
| Idiomas soportados | en (etiquetas de datos; el modelo procesa señal, no texto) |
| Licencia | cc-by-4.0 (repositorio); etiqueta adicional "research-only" en la model card |
| Formato de pesos | safetensors, ONNX, ExecuTorch `.pte` (XNNPACK y Cortex-M7) |

## Arquitectura y entrenamiento

La red integra tres componentes: capas convolucionales para extraer características locales de la señal, capas S4D (versiones diagonales de los modelos de espacio de estados estructurados) para modelar dependencias temporales largas y una celda CfC (closed-form continuous-time) que aporta dinámica continua en el tiempo. El modelo se entrenó sobre PTB-XL 1.0.3 con la partición estándar: entrenamiento en los folds 1 a 7, selección en el fold 8 y escalado de probabilidades en el fold 9. Los pacientes nunca cruzan entre folds, lo que evita fuga de datos a nivel de paciente. El fold 10 se emplea como conjunto de evaluación (2.158 registros, 1.877 pacientes) y los pesos publicados corresponden a la semilla 2, elegida en el fold 8.

Para obtener probabilidades calibradas se aplica una transformación `sigmoid(slope * logit + offset)` con parámetros guardados en `calibration_params.json`. El archivo también contiene los umbrales de una compuerta de calidad de señal ajustada sobre registros limpios de entrenamiento. No se reporta el número de tokens ni el volumen exacto de datos de preentrenamiento (se trata de series temporales, no de texto), ni el uso de RLHF o DPO. La cuantización INT8 se validó tanto por vía post-entrenamiento como por QAT, y ambas mantienen la calibración sin degradación apreciable.

## Capacidades

- Clasificación multi-etiqueta de ECG de 12 derivaciones en las cinco superclases de PTB-XL (NORM, MI, STTC, CD, HYP) con sigmoid independiente por clase.
- Procesamiento de ventanas fijas de 10 segundos a 100 Hz, con cada derivación normalizada respecto a su propia media.
- Inferencia en dispositivos Edge: exportaciones XNNPACK para CPU y un programa Cortex-M7 con arena de 80.000 bytes.
- Compuerta de calidad de señal que rechaza registros con derivaciones muertas, ruido intenso o deriva.
- Calibración de probabilidades mediante parámetros externos refittables sobre datos locales.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades de agente ni multimodalidad de visión o audio.

## Casos de uso

- Investigación arquitectónica sobre modelos de espacio de estados: el caso de uso recomendado por el autor, comparando el papel de S4D y CfC frente a convoluciones puras en clasificación de ECG.
- Experimentación con cuantización Edge: validación de técnicas PTQ y QAT sobre modelos de menos de 60.000 parámetros midiendo el impacto en AUROC y ECE.
- Prototipos de inferencia embebida: uso de `cardioedge_qat_int8_cortex_m7.pte` para simular despliegue en microcontroladores Cortex-M7 con 80 KB de arena, evaluando coste, precisión y latencia antes de portar a hardware real.
- Estudio de calibración y sesgo por subgrupos: los datos de AUROC y ECE por tramo de edad y por código de sexo permiten analizar el comportamiento en poblaciones mayores de 80 años.
- Docencia y formación en series temporales híbridas: la red sirve como ejemplo autocontenido de combinación de convoluciones, S4D y células continuas de tiempo.
- Evaluación de compuertas de calidad de señal: experimentar con los umbrales de `calibration_params.json` frente a datos sintéticos con ruido blanco, deriva o derivaciones muertas.
- Benchmarking de alternativas: comparar el rendimiento del modelo frente a redes convolucionales más simples en el mismo pipeline de PTB-XL para calibrar coste-beneficio en entornos restringidos.

## Benchmarks y rendimiento

Resultados sobre PTB-XL fold 10 (2.158 registros, 1.877 pacientes), con intervalos bootstrap del 95 % a nivel de paciente:

| Métrica (media de 5 clases) | Valor |
|---|---|
| AUROC | 0,919 (0,911 a 0,926) |
| Average precision | 0,809 (0,790 a 0,826) |
| Brier score | 0,085 (0,081 a 0,089) |
| ECE | 0,014 (intervalo no adjunto por el efecto del remuestreo: 0,019 a 0,027) |

Rendimiento por clase:

| Clase | Prevalencia | AUROC | Pendiente de calibración | Calibración en grande |
|---|---|---|---|---|
| NORM | 0,446 | 0,941 | 1,042 | -0,042 |
| MI | 0,255 | 0,910 | 0,947 | 0,010 |
| STTC | 0,241 | 0,932 | 1,006 | -0,002 |
| CD | 0,230 | 0,924 | 1,011 | 0,108 |
| HYP | 0,121 | 0,887 | 0,984 | -0,072 |

Subgrupos:

| Subgrupo | Registros | AUROC | ECE |
|---|---|---|---|
| Edad menor de 50 | 521 | 0,914 | 0,026 |
| Edad 50 a 64 | 623 | 0,907 | 0,031 |
| Edad 65 a 79 | 693 | 0,915 | 0,030 |
| Edad 80 o más | 321 | 0,868 | 0,063 |
| Código de sexo PTB-XL 0 | 1.110 | 0,928 | 0,022 |
| Código de sexo PTB-XL 1 | 1.048 | 0,909 | 0,025 |

Comparación con redes más simples (media de 3 semillas, desviación típica entre paréntesis):

| Red | Parámetros | AUROC |
|---|---|---|
| Este modelo | 57.189 | 0,918 (0,001) |
| S4D con mean pooling | 35.253 | 0,918 (0,002) |
| Convoluciones + celda cerrada | 51.141 | 0,924 (0,001) |
| Convoluciones + mean pooling | 29.205 | 0,923 (0,002) |

Como referencia, `xresnet1d101` alcanza 0,928 en el benchmark de PTB-XL (arXiv:2004.13701, tabla II), entrenado sobre los folds 1 a 8.

Exportaciones:

| Archivo | Tamaño (bytes) | AUROC | ECE tras escalado |
|---|---|---|---|
| `edge_exports/cardioedge_fp32_xnnpack.pte` | 287.764 | 0,919 | 0,014 |
| `edge_exports/cardioedge_ptq_int8_xnnpack.pte` | 151.188 | 0,919 | 0,015 |
| `edge_exports/cardioedge_qat_int8_xnnpack.pte` | 158.484 | 0,920 | 0,015 |
| `edge_exports/cardioedge_qat_int8_cortex_m7.pte` | 171.300 | 0,919 | 0,014 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de los artefactos (0,15–0,29 MB) indica que cabe con holgura en cualquier CPU o microcontrolador moderno, sin necesidad de GPU.
- GPU recomendadas: no aplicable; el modelo no requiere GPU, aunque puede ejecutarse en ella sin ventaja significativa dada su escala.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU, incluidos microcontroladores Cortex-M7 (arena planificada de 80.000 bytes).
- Opciones de despliegue: ExecuTorch (`.pte`, XNNPACK y Cortex-M7), ONNX Runtime, PyTorch con `model.safetensors` (requiere el código del repositorio, no publicado), y conversión a GGUF o llama.cpp solo si se dispone de un backend de series temporales compatible (no disponible en el repositorio).
- Latencia y throughput estimados: los archivos XNNPACK procesan un registro en aproximadamente 11–13 ms en una CPU de portátil con otras tareas en marcha; el programa Cortex-M7 no ha sido medido en placa real (se puntuó con kernels de referencia en PC).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | AUROC (fold 10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CardioEdge-CfC | 57.189 | 10 s, 12 derivaciones a 100 Hz | 0,919 | CC BY 4.0 (research-only) | Hugging Face |
| S4D con mean pooling | 35.253 | misma entrada | 0,918 | no disponible | interno al autor |
| Convoluciones + celda cerrada | 51.141 | misma entrada | 0,924 | no disponible | interno al autor |
| Convoluciones + mean pooling | 29.205 | misma entrada | 0,923 | no disponible | interno al autor |
| xresnet1d101 | no disponible | PTB-XL | 0,928 | no disponible | benchmark público (arXiv:2004.13701) |

## Limitaciones y advertencias

- El autor declara explícitamente su uso solo para investigación: no es un dispositivo médico, no está validado clínicamente y no debe emplearse para diagnóstico ni triaje.
- Una red convolucional simple con la mitad de parámetros (29.205) obtiene un AUROC ligeramente superior (0,923 frente a 0,918–0,919); el valor del modelo es estudiar la arquitectura, no maximizar precisión.
- Sin validación externa: todas las métricas proceden de un único conjunto público (PTB-XL), y el AUROC de 0,919 corresponde al fold 10, no a los folds de entrenamiento.
- El programa Cortex-M7 nunca se ha ejecutado en una placa real; las cifras se obtuvieron con kernels de referencia en PC.
- Sesgo de edad: el modelo rinde peor y está peor calibrado en pacientes de 80 años o más (AUROC 0,868, ECE 0,063 frente a 0,026–0,031 en el resto).
- La compuerta de calidad de señal rechaza el 96 % de registros con ruido blanco leve (100 microvoltios en todas las derivaciones) aunque el modelo clasifica bien esos registros (AUROC 0,917); además concuerda mal con las anotaciones de ruido de PTB-XL.
- Riesgo de alucinación: no aplica en sentido generativo, pero las probabilidades deben recalibrarse sobre datos locales antes de usarse en cualquier análisis; los parámetros en `calibration_params.json` corresponden a la distribución de PTB-XL.
- Licencia CC BY 4.0 con etiqueta "research-only" en la model card; se recomienda revisar la compatibilidad si se pretende uso clínico o comercial.
- `model.safetensors` no puede cargarse desde el repositorio por sí solo porque el código PyTorch no está publicado; las exportaciones ONNX y `.pte` sí son ejecutables.
- Contexto y entrada fijos: no admite ventanas de duración distinta a 10 s ni derivaciones distintas a las 12 especificadas en el orden I, II, III, aVR, aVL, aVF, V1–V6.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hung2903/cardioedge-cfc
- Paper de referencia del benchmark PTB-XL (xresnet1d101): https://arxiv.org/abs/2004.13701
- PTB-XL en PhysioNet (doi 10.13026/kfzx-aw45): https://doi.org/10.13026/kfzx-aw45
- PhysioNet (doi 10.1038/s44360-026-00096-z): https://doi.org/10.1038/s44360-026-00096-z
