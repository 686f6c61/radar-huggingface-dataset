# FinText/Synthetic_FinText_Small_Overconfidence

## Resumen

FinTextSmallsyn-Overconfidence es un clasificador de texto financiero desarrollado por FinText que detecta sobreconfianza directiva (managerial overconfidence) en frases del ambito financiero. Se construye sobre FinText-Small-2023, un modelo de lenguaje financiero compacto basado en RoBERTa y preentrenado con texto financiero, y se afina sobre una muestra equilibrada de frases sinteticas etiquetadas por consenso que cubren las clases Non-overconfidence y Overconfidence.

La supervision sintetica se genera mediante el marco generate-tag-consensus presentado en el articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis* (Rahimikia, Zhang y Poon, 2026). El modelo recibe una frase financiera y devuelve una etiqueta binaria que indica si refleja sobreconfianza de la direccion.

Su relevancia radica en que aborda un problema tipico de la NLP financiera: la escasez de etiquetas supervisadas para constructos psicologicos o conductuales como la sobreconfianza. La designacion 2023 del backbone permite mitigar el sesgo de anticipacion (look-ahead bias) en estudios academicos, ya que FinText publica modelos preentrenados especificos por ano entre 2007 y 2023.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via herramientas estandar de transformers) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,6 GB, libreria transformers) |
| Tarea | Clasificacion de texto binaria (LABEL_0: Non-overconfidence, LABEL_1: Overconfidence) |
| Modelo base | FinText/FinText-Small-2023 |
| Dataset de afinado | FinText/Synthetic_Overconfidence |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo RoBERTa, inicializado a partir de FinText-Small-2023, un modelo de lenguaje financiero compacto preentrenado sobre texto del dominio financiero. Sobre ese backbone se realiza un ajuste fino supervisado para una tarea de clasificacion binaria de secuencias.

Los datos de afinado provienen de un conjunto sintetico equilibrado de frases financieras etiquetadas mediante consenso, generadas con el marco generate-tag-consensus descrito en el articulo de Rahimikia, Zhang y Poon (2026). El proceso consiste en generar frases sinteticas, etiquetarlas con modelos y agregar las etiquetas por consenso para obtener supervision de alta calidad sin anotacion humana directa. El ano 2023 hace referencia al backbone preentrenado, no a los datos sinteticos de afinado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (en un encoder de clasificacion no serian el mecanismo habitual).

## Capacidades

- Clasificacion binaria de frases financieras en las clases Non-overconfidence y Overconfidence.
- Deteccion de indicios de sobreconfianza directiva en texto financiero en ingles.
- Integracion directa con la libreria transformers mediante pipeline de text-classification.
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un clasificador de secuencias.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de transcripciones de llamadas de resultados: el modelo clasifica frases de la direccion para cuantificar el grado de sobreconfianza en el discurso y construir indicadores conductuales por empresa y trimestre.
- Investigacion academica en finanzas conductuales: permite medir sobreconfianza directiva de forma reproducible sobre grandes volumenes de informes y comunicados, con la ventaja de usar un backbone de 2023 que reduce el look-ahead bias.
- Senal alternativa para estrategias cuantitativas: las puntuaciones de sobreconfianza por empresa pueden agregarse en series temporales y combinarse con datos de mercado como factor explicativo.
- Analisis de riesgo crediticio y gobierno corporativo: detectar tono de sobreconfianza en informes anuales como indicador temprano de decisiones de inversion excesivamente optimistas.
- Filtrado y priorizacion de documentos en pipelines de analisis: clasificar rapidamente miles de frases financieras para seleccionar las que requieren revision humana.
- Monitorizacion de comunicacion corporativa: comparar la evolucion de la sobreconfianza en el discurso de una misma compania a lo largo del tiempo.
- Etiquetado asistido para construir datasets propios: usar el modelo como preetiquetador en un flujo de anotacion activa en el dominio financiero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,6 GB, por lo que la inferencia en precision completa o fp16 cabe holgadamente en GPUs consumer; el numero exacto de parametros no esta disponible.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque para un modelo de este tamano las consumer son mas que suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers (pipeline text-classification), text-embeddings-inference (segun tags), endpoints compatibles; para despliegue en produccion puede exportarse a ONNX o cuantizarse dinamicamente.
- Latencia y throughput estimados: no disponibles; por el tamano del checkpoint se espera baja latencia en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la familia FinText-Small (backbones financieros por ano 2007-2023) y es comparable en categoria a clasificadores financieros basados en encoders como FinBERT, pero no hay datos de benchmarks que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinText/Synthetic_FinText_Small_Overconfidence | no disponible | no disponible | Clasificacion de sobreconfianza | no disponible | Hugging Face |
| FinText/FinText-Small-2023 | no disponible | no disponible | Backbone financiero | no disponible | Hugging Face |
| FinBERT (referencia de categoria) | no disponible en la informacion | no disponible | Clasificacion financiera | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza su comportamiento en otros idiomas.
- La supervision proviene de datos sinteticos etiquetados por consenso, lo que puede introducir sesgos de los modelos generadores y etiquetadores.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion de frases ambiguas.
- La licencia no esta disponible en la informacion proporcionada; conviene verificar las condiciones de uso comercial antes de desplegarlo en produccion.
- El modelo clasifica frases individuales; la sobreconfianza a nivel de documento requiere agregacion posterior.
- Solo se han registrado 21 descargas y 0 likes, por lo que hay poca validacion externa de la comunidad.
- La designacion 2023 del backbone implica que el modelo puede no reflejar vocabulario o practicas posteriores a ese ano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinText/Synthetic_FinText_Small_Overconfidence
- Articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
- Articulo *Re(Visiting) Large Language Models in Finance*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4963618
- Sitio de FinText: https://fintext.ai/
