# eteitelbaum/satp-conflibert-target-type

## Resumen

El modelo `satp-conflibert-target-type` es un clasificador de texto en inglés desarrollado por Emmanuel Teitelbaum (George Washington University) para la codificación automática de eventos de conflicto armado. Se trata de un ajuste fino del modelo base ConfliBERT (`snowood1/ConfliBERT-scr-cased`), un BERT especializado en lenguaje político y de conflicto, que clasifica de forma multi-etiqueta a quién o qué se dirigió un incidente violento: civiles, maoístas, cargos gubernamentales, fuerzas de seguridad, propiedad privada, empresas mineras, infraestructura gubernamental, grupos armados no maoístas o ningún objetivo.

El modelo forma parte de la cadena de producción del proyecto Maoist Conflict Monitor y se ha entrenado sobre resúmenes de incidentes codificados manualmente del South Asia Terrorism Portal (SATP) relativos a la insurgencia maoísta en India. Resuelve un problema concreto de la investigación en ciencias sociales: la codificación manual de eventos de violencia política es costosa y lenta, y este clasificador permite escalar el etiquetado manteniendo una calidad verificable contra un conjunto de test fijo.

Con 109 millones de parámetros, una ventana de contexto de 512 tokens y un tamaño de repositorio de 0,4 GB, es un modelo compacto orientado a producción que cabe en hardware modesto y puede ejecutarse en pipelines de clasificación por lotes. Su relevancia actual radica en su carácter de herramienta de investigación reproducible: el código de entrenamiento, la configuración de inferencia calibrada y el conjunto de evaluación están publicados de forma abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (ConfliBERT-scr-cased) |
| Parametros totales | 109.088.265 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización no documentada por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto multi-etiqueta |
| Etiquetas | 9 (civiles, maoístas, cargos gubernamentales, fuerzas de seguridad, propiedad privada, empresa minera, infraestructura gubernamental, grupo armado no maoísta, sin objetivo) |
| Modelo base | snowood1/ConfliBERT-scr-cased |
| Calibración | Temperatura T = 1.151, umbral global 0.40 (micro F1) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer BERT en su variante ConfliBERT-scr-cased, un modelo preentrenado sobre corpus de texto político y de conflicto. Sobre esta base se añade una cabeza de clasificación multi-etiqueta con activación sigmoide, de modo que cada etiqueta se predice de forma independiente y un mismo incidente puede recibir varias etiquetas simultáneamente (por ejemplo, un ataque a civiles y a infraestructura gubernamental).

El ajuste fino se realizó con 2 épocas, semilla 42 y longitud máxima de 512 tokens, sobre un conjunto de 7.943 incidentes de entrenamiento, 996 de validación y 982 de test, todos ellos resúmenes del SATP codificados a mano. El entrenamiento empleó muestreo ponderado para sobremuestrear incidentes con etiquetas raras y posteriormente se calibró sobre el conjunto de validación: se ajustó una temperatura de 1.151 y se eligió un umbral global de 0.40 optimizando micro F1. La mejor época se seleccionó según `pr_auc_macro` en validación. La regla de decisión publicada es `sigmoid(logit / T) >= threshold` por etiqueta, con los valores en `inference_config.json`.

## Capacidades

- Clasificación multi-etiqueta de eventos de violencia política según el tipo de objetivo del incidente.
- Identificación simultánea de múltiples objetivos en un mismo texto (civiles, fuerzas de seguridad, infraestructura, etc.).
- Procesamiento de resúmenes de incidentes en inglés de hasta 512 tokens.
- Salida calibrada con probabilidades por etiqueta y umbral documentado, apta para umbralización ajustable según el coste de falsos positivos y negativos.
- Integración con la librería `transformers` mediante `pipeline("text-classification")`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés; no se documenta soporte de otras lenguas.

## Casos de uso

- Codificación asistida de eventos para investigación en ciencias políticas: el modelo preetiqueta resúmenes de incidentes del SATP y los codificadores humanos revisan y corrigen, reduciendo el tiempo de codificación manual manteniendo un micro F1 de 0.853 en el conjunto de test.
- Monitorización de la insurgencia maoísta en India: integrado en el pipeline del Maoist Conflict Monitor, clasifica de forma continua los nuevos incidentes publicados y permite construir series temporales de violencia dirigida contra civiles, fuerzas de seguridad o infraestructura.
- Construcción de bases de datos de violencia política para análisis cuantitativo: genera variables de tipo de objetivo que alimentan modelos estadísticos sobre dinámicas de conflicto, con umbral ajustable según la tolerancia al error del estudio.
- Filtrado y priorización de alertas: al devolver probabilidades calibradas por etiqueta, permite enrutar a revisión humana solo los incidentes con alta incertidumbre o con etiquetas raras, optimizando el esfuerzo del equipo.
- Evaluación comparativa de metodologías de event coding: sirve como referencia reproducible (código, datos y configuración publicados) para comparar enfoques de codificación automática frente a la codificación manual.
- Análisis de patrones de victimización: la distinción entre objetivos civiles, gubernamentales, empresariales y de grupos armados permite estudiar la selectividad de la violencia y su evolución temporal en la insurgencia maoísta.
- Docencia y formación en métodos computacionales: el modelo y su pipeline de calibración constituyen un ejemplo completo y documentado de ajuste fino de BERT para clasificación multi-etiqueta en dominios especializados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (982 incidentes), comparados con los del artículo de referencia:

| Metrica | Este modelo | Articulo |
|---|---|---|
| Micro F1 | 0.853 | 0.859 |
| Macro F1 | 0.787 | 0.786 |
| Subset accuracy | 0.790 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un clasificador de dominio específico.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 para los 109 millones de parámetros, más el overhead de activaciones según el tamaño de lote; en fp16 se reduce a unos 0,25-0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para GPUs de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes con latencia aceptable.
- Opciones de despliegue: `transformers` con `pipeline`, Text Generation Inference no aplica (no es generativo), vLLM no aplica de forma estándar para clasificación BERT, llama.cpp/Ollama no soportan este formato de forma nativa; las opciones realistas son `transformers`, ONNX Runtime o TorchServe para servir el clasificador.
- Latencia y throughput estimados: no disponible en la información proporcionada; en CPU se espera del orden de decenas de milisegundos por muestra y en GPU de pocos milisegundos, pero no hay cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eteitelbaum/satp-conflibert-target-type | 109 M | 512 | Clasificación multi-etiqueta de tipo de objetivo | GPL-3.0 | Hugging Face |
| snowood1/ConfliBERT-scr-cased (base) | ~110 M | 512 | Modelo de lenguaje preentrenado en dominio de conflicto | no disponible en la información | Hugging Face |
| BERT-base (google-bert/bert-base-cased) | 108 M | 512 | Modelo de lenguaje general | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros clasificadores específicos de tipo de objetivo en eventos de conflicto con los que comparar directamente; la comparación más relevante es frente a su modelo base ConfliBERT, del que hereda la arquitectura y el preentrenamiento de dominio, y frente a BERT-base como alternativa genérica de menor especialización pero licencia más permisiva.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre resúmenes en inglés del SATP relativos a una única insurgencia (la maoísta en India); se espera una precisión notablemente inferior en otras fuentes, regiones o conflictos.
- Las categorías raras son las menos fiables, según advierte el propio autor; el muestreo ponderado mitiga pero no elimina este problema.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente en textos ambiguos o con objetivos múltiples.
- El modelo está pensado para asistir a codificadores humanos, no para sustituirlos; su uso en producción sin revisión humana puede introducir sesgos sistemáticos en las bases de datos resultantes.
- Licencia GPL-3.0 heredada del modelo base: impone obligaciones de copyleft que pueden ser incompatibles con el uso comercial propietario; conviene revisar las implicaciones antes de integrarlo en productos cerrados.
- Limitación de contexto de 512 tokens: resúmenes más largos deben truncarse o dividirse, con posible pérdida de información sobre el objetivo.
- Solo inglés: no se documenta soporte de otras lenguas, lo que limita su aplicación a fuentes no anglófonas.
- Sin datos publicados sobre latencia, throughput ni comportamiento en dominios fuera de distribución distintos del advertido por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eteitelbaum/satp-conflibert-target-type
- Modelo base ConfliBERT: https://huggingface.co/snowood1/ConfliBERT-scr-cased
- Repositorio del proyecto Maoist Conflict Monitor: https://github.com/eteitelbaum/maoist-conflict-monitor
- Código de entrenamiento (train_production.py): https://github.com/eteitelbaum/code-satp/blob/production-models/models/classification-models/train_production.py
- Repositorio de código y datos del artículo: https://github.com/eteitelbaum/code-satp
