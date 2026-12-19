# naklitechie/Kumo-Tabular-Small-128x8-ONNX

## Resumen

Kumo-Tabular-Small-128x8-ONNX es una exportación a ONNX de los checkpoints Small del modelo tabular Kumo-Tabular, desarrollado originalmente por NVIDIA y convertido por el usuario naklitechie para su uso en NakliData. El modelo aborda dos tareas de aprendizaje supervisado sobre datos tabulares: clasificación (de 2 a 10 clases) y regresión, mediante un enfoque de aprendizaje en contexto (in-context learning) en el que se introducen 128 ejemplos etiquetados y se consultan hasta 50 consultas por llamada.

La relevancia de esta versión concreta está en su despliegue en navegador: los dos grafos ONNX de forma fija se ejecutan de forma independiente en ONNX Runtime Web con backend WebGPU, sin necesidad de servidor. El repositorio ocupa aproximadamente 0,1 GB y los parámetros con al menos 128 elementos se redondearon a 16 bits antes de la exportación, manteniendo la aritmética en float32.

No se dispone de información sobre la arquitectura interna, el número de parámetros totales ni el proceso de entrenamiento del modelo base en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: nvidia/Kumo-Tabular; exportado como dos grafos ONNX de forma fija) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (entrada fija: 128 ejemplos etiquetados + 50 consultas; tensor x de forma [1, 178, 8]) |
| Tipos de cuantizacion | redondeo de parametros con al menos 128 elementos a 16 bits; aritmetica en float32 |
| Idiomas soportados | no disponible (modelo tabular, sin procesamiento de lenguaje natural) |
| Licencia | openmdw-1.1 |
| Formato de pesos | ONNX (dos grafos: classifier-wide.onnx y regressor-wide.onnx) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base nvidia/Kumo-Tabular ni su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas). Lo que sí se documenta es el proceso de conversión: los checkpoints Small de NVIDIA Kumo-Tabular se exportaron a dos grafos ONNX de forma fija, uno para clasificación y otro para regresión, con el mismo tamaño de red en ambos.

La innovación técnica destacable de esta exportación es el esquema de entrada fija diseñado para inferencia en navegador: el tensor de entrada x tiene forma [1, 178, 8], donde las primeras 128 filas son ejemplos etiquetados y las 50 últimas son consultas, con 8 columnas numéricas. El clasificador recibe y como int64 [1, 128] con clases codificadas de 0 a K-1 y devuelve logits de forma [1, 50, 10]; el regresor recibe y como float32 [1, 128] normalizado y devuelve 999 valores por consulta en [1, 50, 999], de los que se toma la mediana. El preprocesado requerido (sustraer la media por columna, dividir por la desviación estándar poblacional más 0,000001, recortar a [-100, 100] y poner a cero las características constantes) no está incluido en los grafos.

## Capacidades

- Clasificación tabular supervisada de 2 a 10 clases mediante aprendizaje en contexto con 128 ejemplos etiquetados.
- Regresión tabular supervisada con salida de 999 valores por consulta, agregados por mediana.
- Inferencia en navegador mediante ONNX Runtime Web con backend WebGPU, sin servidor.
- Ejecución independiente de los dos grafos (clasificador y regresor).
- Procesamiento de 8 columnas numéricas por ejemplo y hasta 50 consultas por llamada.
- No se documentan capacidades de generación de texto, código, visión, tool calling, agentes ni multilingüismo; el modelo es exclusivamente tabular.

## Casos de uso

- Puntuación de riesgo en el navegador: el modelo puede clasificar solicitudes de crédito o seguros directamente en el cliente con WebGPU, usando 128 casos etiquetados como referencia y hasta 50 consultas por llamada, lo que evita enviar datos sensibles a un servidor.
- Predicción de precios o demanda en aplicaciones web: el regresor devuelve 999 valores por consulta y la mediana restaura la escala original, adecuado para estimaciones robustas de precio de vivienda o demanda de producto en paneles de análisis locales.
- Detección de anomalías en formularios: con clasificación binaria (2 clases) y normalización por columna, el modelo puede marcar registros atípicos en tiempo real mientras el usuario rellena un formulario.
- Triaje de clientes en herramientas de CRM: clasificación de hasta 10 segmentos con 128 ejemplos etiquetados de la propia cartera, ejecutada en el navegador del comercial sin infraestructura backend.
- Prototipado rápido de modelos tabulares: al no requerir entrenamiento, un analista puede cargar 128 filas etiquetadas y obtener predicciones inmediatas para validar hipótesis antes de entrenar un modelo dedicado.
- Clasificación de imágenes médicas o industriales tabuladas: con 8 características numéricas extraídas de sensores o estudios, el clasificador puede asignar hasta 10 categorías en dispositivos con WebGPU, útil en entornos con conectividad limitada.
- Evaluación educativa de modelos: el formato de entrada fijo y la ejecución local facilitan demostraciones reproducibles de aprendizaje en contexto sobre datos tabulares en cursos y talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una comprobación de conversión: en una comparación con semilla en CPU por grafo, la diferencia absoluta máxima frente a la red PyTorch redondeada fue de 0,000102 o menos para clasificación y de 0,000005 o menos para regresión. El autor advierte explícitamente de que esta comprobación valida únicamente la conversión, no la calidad predictiva.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,1 GB y los pesos están redondeados a 16 bits, por lo que la huella de memoria es reducida y compatible con GPUs integradas y discretas de gama baja.
- GPU recomendadas: cualquier GPU con soporte WebGPU (Chrome, Edge u otros navegadores compatibles); no se especifican modelos concretos como A100, H100 o RTX 4090 en la documentación.
- Compatibilidad con GPU de consumo: sí, el diseño está orientado a ejecución en navegador con WebGPU, lo que incluye GPUs integradas y discretas de consumo.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU; los grafos ONNX también pueden ejecutarse con ONNX Runtime en otros entornos, aunque la documentación solo describe el despliegue web.
- Latencia y throughput: no disponibles. El esquema fijo de 128 ejemplos y 50 consultas por llamada sugiere un coste de inferencia constante por lote.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base nvidia/Kumo-Tabular existe en otros tamaños (la exportación corresponde al checkpoint Small), pero no se detallan sus especificaciones ni resultados. Tampoco se documentan alternativas de modelos tabulares con aprendizaje en contexto comparables en parámetros, contexto o licencia.

## Limitaciones y advertencias

- Los grafos ONNX omiten el preprocesado, la selección de características y el ensamblado (ensemble) del modelo original; el usuario debe implementar la normalización por columna (media, desviación estándar poblacional + 0,000001, recorte a [-100, 100], características constantes a cero) y no debe ajustar las escalas sobre las consultas.
- Todas las características deben ser finitas; el modelo no gestiona valores nulos ni categóricos.
- El clasificador solo admite de 2 a 10 clases codificadas como enteros consecutivos desde cero; para K clases se toman los K primeros logits de los 10 disponibles.
- El regresor requiere normalizar el objetivo (restar media, dividir por desviación estándar poblacional) y deshacer la transformación tras tomar la mediana de los 999 valores devueltos.
- Si el lote de consultas es menor de 50, hay que repetir la primera consulta para rellenar y descartar las salidas sobrantes.
- La comprobación numérica reportada valida solo la conversión; el autor recomienda contrastar las predicciones con etiquetas reservadas y líneas base simples en los datos propios, y revisar clase por clase los eventos no detectados.
- Riesgo de alucinación y sesgos: no documentados específicamente, pero al ser un modelo entrenado sobre datos tabulares del modelo base, hereda los sesgos de dichos datos; no se dispone de información sobre su composición.
- Licencia openmdw-1.1: no se detallan en la información disponible las restricciones concretas para uso comercial; la card indica que la licencia y el aviso de copyright original están en el archivo LICENSE del repositorio.
- El modelo no procesa texto ni imágenes: solo tensores numéricos de 8 columnas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/naklitechie/Kumo-Tabular-Small-128x8-ONNX
- Modelo base nvidia/Kumo-Tabular: https://huggingface.co/nvidia/Kumo-Tabular
- Checkpoints Small del modelo base (referenciados en la card): https://huggingface.co/nvidia/Kumo-Tabular/tree/42d43f72723557a6efef7c52318a3833a8c99452
