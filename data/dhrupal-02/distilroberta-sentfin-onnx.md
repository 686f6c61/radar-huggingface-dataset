# Dhrupal-02/distilroberta-sentfin-onnx

## Resumen

DistilRoBERTa-sentfin-onnx es un modelo de clasificacion de texto en ingles especializado en analisis de sentimiento financiero, desarrollado por el usuario Dhrupal-02 a partir del checkpoint `distilbert/distilroberta-base`. Clasifica titulares de noticias financieras en tres categorias (negativo, neutro y positivo) y se distribuye exclusivamente en formato ONNX con cuantizacion int8, pensado para ejecutarse en el navegador mediante transformers.js.

El modelo resuelve un problema concreto: inferir el sentimiento asociado a una entidad financiera (empresa, indice, sector o materia prima) en titulares de prensa economica. Se ha afinado sobre el split de entrenamiento de los titulares "single" del conjunto de datos SEntFiN 1.0, compuesto por noticias del diario indio The Economic Times. Su relevancia actual radica en que ofrece una inferencia de ~85 MB que puede correr en el dispositivo del visitante sin servidor ni GPU, con una perdida de calidad minima respecto a los pesos PyTorch originales (macro-F1 de 0,8961 frente a 0,8968).

La arquitectura es DistilRoBERTa (transformer encoder con attention bidireccional), un modelo base de 82 millones de parametros aproximadamente, con una ventana de contexto de 512 tokens. La licencia es Apache-2.0 tanto para los pesos derivados como para el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilRoBERTa (transformer encoder) |
| Parametros totales | no disponible (modelo base distilroberta-base, ~82M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo base: 512 tokens) |
| Tipos de cuantizacion | int8 weight-only (simetrica, una escala por columna de salida en capas lineales y por fila en embeddings; cabeza de clasificacion y activaciones en float32) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_int8.onnx`, 85.463.627 bytes) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilroberta-base`, un transformer encoder de tipo RoBERTa destilado, y se afina para clasificacion de secuencias en tres clases. No se dispone de informacion detallada sobre hiperparametros de entrenamiento, numero de epocas, tasa de aprendizaje ni si se aplicaron tecnicas de regularizacion o ajuste fino con RLHF/DPO (en un modelo de clasificacion discriminativa, esta ultima no aplica). La innovacion tecnica destacable es la exportacion a ONNX con cuantizacion int8 weight-only y su verificacion numerica frente a los pesos PyTorch.

El entrenamiento usa el split de entrenamiento de los titulares "single" de SEntFiN 1.0 (Sinha et al., 2022), el cual se define en el repositorio del proyecto (ADR-046). En inferencia con onnxruntime-web, la cuantizacion mantiene practicamente el rendimiento del modelo original: macro-F1 de 0,8961 sobre las 1190 cabeceras del test single de SEntFiN, frente a 0,8968 de los pesos PyTorch; emite la misma etiqueta que el modelo PyTorch en 1185 de 1190 casos. Con onnxruntime nativo es necesario configurar `"session.disable_quant_qdq": "1"` en la sesion, ya que el kernel fusionado dequantize-matmul cuantiza activaciones a int8 y altera las puntuaciones.

## Capacidades

- Clasificacion de texto en tres clases: negativo, neutro y positivo.
- Analisis de sentimiento en titulares de noticias financieras en ingles.
- Inferencia en el navegador (client-side) mediante transformers.js y onnxruntime-web, sin backend ni GPU servidor.
- Modelo discriminativo compacto optimizado para latencia baja en CPU.
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni capacidades de agente.
- No tiene soporte multimodal (vision, audio) ni modo "thinking".

## Casos de uso

- Analisis de sentimiento de titulares financieros en tiempo real dentro de una extension de navegador o pagina web, usando transformers.js para ejecutar el modelo en el dispositivo del usuario sin enviar datos a un servidor.
- Clasificacion en lote de cabeceras de prensa economica para construir indices de sentimiento por empresa o sector, aprovechando la inferencia CPU y el reducido tamano del archivo ONNX.
- Monitorizacion de flujos RSS o feeds de noticias financieras en un pipeline edge: un script local puede cargar el ONNX con onnxruntime y etiquetar cada titular entrante sin depender de APIs externas.
- Enriquecimiento de datasets de trading algoritmico: etiquetar cabeceras historicas de The Economic Times u otras fuentes similares como senal auxiliar en backtests.
- Integracion en aplicaciones web sin backend propio: dado que el modelo se descarga (~85 MB) y ejecuta del lado cliente, reduce costes de infraestructura y facilita el despliegue de demos publicas.
- Sistema de alertas de sentimiento negativo para supervision humana en mesas de analisis financiero: el modelo filtra titulares con etiqueta negativa para que un analista los revise manualmente.

## Benchmarks y rendimiento

| Metrica | ONNX int8 | PyTorch (referencia) | Diferencia |
|---|---|---|---|
| Macro-F1 (SEntFiN single test, 1190 cabeceras) | 0,8961 | 0,8968 | -0,0007 |
| Coincidencia de etiqueta con PyTorch | 1185 / 1190 | — | 99,58 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El modelo solo reporta la metrica de clasificacion especifica del proyecto.

## Requisitos de hardware

- Inferencia en navegador: funciona con transformers.js en el equipo del usuario; el archivo ONNX int8 ocupa 85.463.627 bytes, por lo que cabe en memoria incluso en dispositivos modestos.
- CPU: es el modo de ejecucion recomendado y viable; no requiere GPU.
- GPU: no disponible informacion especifica; al ser un encoder de ~82M de parametros en int8, cabe sobradamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), pero el proyecto esta orientado a ejecucion CPU/browser.
- Opciones de despliegue: transformers.js (flujo principal), onnxruntime-web en navegador, onnxruntime nativo en Python/C++ (con la configuracion `session.disable_quant_qdq` para reproducir las cifras del informe), y any tool compatible con ONNX estandar.
- Latencia y throughput: no se han publicado mediciones concretas en la informacion disponible; se espera latencia muy baja (clasificacion de una frase de menos de 512 tokens) segun el tamano del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dhrupal-02/distilroberta-sentfin-onnx | ~82M (base transferida a int8) | no disponible (base 512 tokens) | Sentimiento financiero 3 clases | Apache-2.0 | ONNX (transformers.js) en HF |
| distilbert/distilroberta-base | ~82M | 512 tokens | Modelo base de proposito general | Apache-2.0 | PyTorch/ONNX en HF |
| FinBERT (ProsusAI/finBERT) | ~110M | 512 tokens | Sentimiento financiero 3 clases | Apache-2.0 | PyTorch en HF |
| FinBERT-base (otros) | ~110M | 512 tokens | Sentimiento financiero | variable | HF |

Comparativa de contexto: no se dispone de los resultados de FinBERT sobre exactamente este split de SEntFiN en la informacion proporcionada, por lo que no se puede ofrecer una comparacion cuantitativa defensible.

## Limitaciones y advertencias

- Riesgo de alucinacion: no aplica en sentido generativo (modelo discriminativo), pero las puntuaciones softmax pueden ser sobreconfiadas en textos fuera de dominio.
- Sesgos: entrenado sobre titulares de The Economic Times (prensa economica india); el rendimiento fuera de ese dominio y estilo periodistico es incierto.
- Idioma: solo ingles. No debe emplearse con textos en castellano u otros idiomas.
- Contexto limitado: la ventana real es la del modelo base (512 tokens), aunque no se especifica explicitamente en la model card; titulares largos o varios titulares concatenados requieren truncado.
- Licencia: tanto los pesos como el base son Apache-2.0 para uso comercial; los datos de entrenamiento se publicaron bajo MIT por los autores de SEntFiN.
- Caveat de reproducibilidad: onnxruntime nativo altera los scores respecto a onnxruntime-web si no se aplica `"session.disable_quant_qdq": "1"`.
- Es un proyecto personal con 0 descargas registradas en el momento de la ficha; no existe evidencia publica de validacion fuera del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Dhrupal-02/distilroberta-sentfin-onnx
- Repositorio del proyecto: https://github.com/Dhrupal-01/Sentiment-Analyzer
- Informe de verificacion ONNX: `reports/demo/onnx_check.json` en el repositorio del proyecto
- Paper de SEntFiN 1.0: https://doi.org/10.1002/asi.24634
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
- Documentacion de transformers.js: https://github.com/huggingface/transformers.js
