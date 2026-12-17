# abhimannyu22/ecg-triage

## Resumen

ECG Triage es un modelo de clasificación de electrocardiogramas (ECG) desarrollado por el usuario abhimannyu22, publicado en Hugging Face bajo licencia CC BY 4.0. Se trata de una red residual unidimensional (1D ResNet) que procesa señales de ECG de 10 segundos a 100 Hz y estima la probabilidad de cinco clases de anormalidad cardíaca: NORM (normal), MI (infarto de miocardio), STTC (cambios en el segmento ST/T), CD (trastorno de conducción) y HYP (hipertrofia). El modelo se distribuye como archivo ONNX cuantizado a int8 con un tamaño de 1,36 MB, lo que facilita su despliegue en entornos con recursos limitados.

El modelo admite dos modos de entrada: 12 derivaciones (el estándar hospitalario) o únicamente la derivación I, simulando un dispositivo portátil de una sola derivación. Fue entrenado sobre el conjunto de datos PTB-XL 1.0.3 (21.388 ECG etiquetados de una institución alemana) y alcanza un AUROC macro de 0,926 en modo 12 derivaciones y 0,836 en modo derivación I sobre el pliegue de test. Es relevante como ejemplo de modelo médico ligero y reproducible, aunque el propio autor advierte explícitamente que es solo para investigación y educación, no un dispositivo médico ni validado para diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 1D ResNet (red residual unidimensional) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada fija: 10 s a 100 Hz, 1000 muestras por derivación) |
| Tipos de cuantizacion | int8 estática (archivo ONNX cuantizado) |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`ecg_int8.onnx`, 1,36 MB) |

## Arquitectura y entrenamiento

El modelo es una red residual unidimensional (1D ResNet) diseñada para clasificación multi-etiqueta de señales de ECG. La entrada es un tensor float32 de forma `(1, 12, 1000)`: 12 derivaciones (I, II, III, aVR, aVL, aVF, V1–V6) con 10 segundos de señal a 100 Hz. El preprocesamiento consiste en restar la media de cada derivación y dividir todo por 0,224. Para el modo de derivación única, las derivaciones 2 a 12 se ponen a cero tras el preprocesamiento. La salida es un tensor `(1, 5)` con sigmoides independientes para las cinco clases (NORM, MI, STTC, CD, HYP).

El entrenamiento se realizó sobre PTB-XL 1.0.3 (Wagner et al., Scientific Data, 2020), con 21.388 ECG de 10 segundos y 12 derivaciones procedentes de una institución alemana. Se usaron los pliegues 1–8 para entrenamiento, el 9 para selección de modelo y el 10 para test. El autor menciona entrenamiento con "lead-dropout" (apagado aleatorio de derivaciones) para robustecer el modo de derivación única, y una cuantización estática int8 para el despliegue. No se dispone de más detalles sobre hiperparámetros, número de épocas, función de pérdida ni si hubo técnicas de regularización adicionales.

## Capacidades

- Clasificación multi-etiqueta de ECG en cinco clases: NORM, MI, STTC, CD y HYP, con probabilidades independientes por sigmoide.
- Procesamiento de señales de 10 segundos a 100 Hz en formato de 12 derivaciones.
- Modo de derivación única (Lead I) que simula un dispositivo portátil, mediante apagado de derivaciones durante el entrenamiento.
- Inferencia ligera en ONNX cuantizado a int8 (1,36 MB), apta para CPU y entornos embebidos.
- Verificación de calidad de señal (rechazo de grabaciones saturadas, desconectadas o ruidosas) implementada en el paquete Python `ecg_triage/quality.py`, no en el archivo ONNX.
- No es un modelo de texto: no tiene capacidades de generación, tool calling, agentes ni multilingüismo.

## Casos de uso

- Triaje preliminar en investigación clínica: el modelo puede priorizar ECG con alta probabilidad de MI o STTC para revisión por un cardiólogo, usando el modo 12 derivaciones con AUROC macro de 0,926. Adecuado por su ligereza y su salida probabilística calibrada (con intervalos de confianza bootstrap publicados).
- Evaluación de dispositivos portátiles de una derivación: el modo Lead I permite estimar el rendimiento esperado de un wearable que solo captura la derivación I, con AUROC macro de 0,836, útil para estudios de viabilidad antes de desarrollar hardware.
- Docencia y formación en electrocardiografía: el modelo puede servir como ejemplo reproducible de clasificación de ECG con código abierto, tests y model card completa, para que estudiantes comprendan el pipeline de preprocesamiento, inferencia y evaluación.
- Prototipado de pipelines de salud digital: al ser un ONNX de 1,36 MB, se puede integrar en aplicaciones web (el autor ofrece una demo en navegador) o en servicios backend sin GPU, para validar flujos de ingesta, preprocesamiento y presentación de resultados.
- Investigación sobre sesgos y calibración: el modelo publica resultados por subgrupos (sexo, edad) y modos de fallo, lo que lo hace útil como caso de estudio para analizar disparidades (mujeres y pacientes mayores de 75 años obtienen peores resultados).
- Benchmarking de cuantización: al distribuirse en int8 con SHA-256 verificado, sirve para comparar el impacto de la cuantización estática en tareas de series temporales médicas frente a versiones en float32.
- Filtrado previo en conjuntos de datos: puede usarse para etiquetar automáticamente grandes volúmenes de ECG de investigación (por ejemplo, subconjuntos de PTB-XL) y detectar grabaciones con alta probabilidad de anormalidad antes de un análisis más costoso.

## Benchmarks y rendimiento

Resultados sobre el pliegue de test de PTB-XL (2.158 ECG), AUROC macro con intervalos de confianza bootstrap al 95 %:

| Entrada | Macro AUROC | NORM | MI | STTC | CD | HYP |
|---|---|---|---|---|---|---|
| 12 derivaciones | 0,926 (0,919–0,933) | 0,945 | 0,928 | 0,935 | 0,922 | 0,901 |
| Solo derivación I | 0,836 (0,824–0,847) | 0,889 | 0,785 | 0,875 | 0,816 | 0,814 |

No se han publicado resultados de benchmarks adicionales (como F1, precisión/recall por clase o comparación con otros modelos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; el archivo ONNX pesa 1,36 MB y la entrada es un tensor de 12 × 1000 float32 (aproximadamente 48 KB por muestra).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (incluso integradas) es suficiente si se desea aceleración.
- Cabe en cualquier GPU consumer y en dispositivos embebidos (Raspberry Pi, móviles) gracias al formato ONNX int8.
- Opciones de despliegue: ONNX Runtime (Python, C++, JavaScript/Web), paquete Python `ecg_triage` (instalable desde GitHub), y la demo web del autor en el navegador.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo y la naturaleza de la entrada, se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El autor no incluye comparativas con otras arquitecturas de clasificación de ECG (por ejemplo, modelos basados en transformers o CNN sobre PTB-XL). Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Aviso explícito del autor: solo para investigación y educación; no es un dispositivo médico, no está validado para diagnóstico y no debe usarse para decisiones clínicas.
- Sesgos conocidos: mujeres y pacientes mayores de 75 años obtienen puntuaciones más bajas, según la model card completa.
- El modo "solo derivación I" se simula a partir de grabaciones hospitalarias de 12 derivaciones, no se ha grabado en un dispositivo portátil real; el rendimiento en hardware real puede diferir.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación; la salida son probabilidades independientes por sigmoide, sin garantía de calibración perfecta.
- Limitaciones de contexto o idioma: no aplica (modelo de series temporales); la entrada debe ser exactamente 10 s a 100 Hz con el preprocesamiento especificado, y no se admiten otras longitudes o frecuencias sin reentrenamiento.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución, pero el aviso del autor restringe el uso a investigación y educación; en producción clínica habría que evaluar requisitos regulatorios (marcado CE, FDA) que este modelo no cumple.
- Caveat importante para producción: la verificación de calidad de señal no está dentro del archivo ONNX, sino en el paquete Python; si se usa el ONNX directamente, hay que implementar el rechazo de grabaciones saturadas, desconectadas o ruidosas por cuenta propia.
- El modelo se entrenó con datos de una sola institución alemana (PTB-XL), lo que limita la generalización a otras poblaciones y equipos de adquisición.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que el archivo puede no estar disponible o el repositorio es muy reciente.

## Enlaces

- Hugging Face: https://huggingface.co/abhimannyu22/ecg-triage
- Demo en navegador: https://abhimannyu22.github.io/ecg-triage/
- Código, tests y model card completa: https://github.com/abhimannyu22/ecg-triage
- Model card completa (MODEL_CARD.md): https://github.com/abhimannyu22/ecg-triage/blob/main/MODEL_CARD.md
- Conjunto de datos PTB-XL 1.0.3: https://physionet.org/content/ptb-xl/1.0.3/
- Referencia de PTB-XL (Wagner et al., Scientific Data, 2020): no disponible como enlace directo en la información proporcionada.
