# jpg0005/isom5160-hw3-web-attack-codebert

## Resumen

El modelo `jpg0005/isom5160-hw3-web-attack-codebert` es un clasificador de texto obtenido por ajuste fino (fine-tuning) de `microsoft/codebert-base` para la deteccion binaria de ataques web a partir de peticiones HTTP o texto con formato de log. Distingue entre trafico benigno (etiqueta `0`) y payload malicioso (etiqueta `1`), cubriendo categorias como inyeccion SQL, XSS, inyeccion de comandos y LFI. Lo desarrolla el usuario jpg0005 en el marco de la asignatura ISOM5160 (Python Programming for Business Applications, otono de 2026) y se publica como prototipo docente, no como control de seguridad de produccion.

Tecnicamente es un transformer encoder de tipo RoBERTa con 124.647.170 parametros, inicializado desde CodeBERT, un modelo preentrenado sobre codigo fuente y lenguaje natural. El ajuste fino emplea el dataset `YangYang-Research/web-attack-detection` con 40.000 filas estratificadas y deduplicadas para entrenamiento y 10.000 filas disjuntas para validacion, con una longitud maxima de secuencia de 512 tokens.

Su relevancia es acotada: no aporta innovaciones arquitectonicas ni un conjunto de datos nuevo, pero sirve como referencia practica de como adaptar un encoder preentrenado en codigo a tareas de seguridad aplicada. La licencia MIT y el formato safetensors facilitan su inspeccion y reutilizacion con fines educativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa (base de CodeBERT) |
| Parametros totales | 124.647.170 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors sin variantes cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto binaria (text-classification) |
| Etiquetas | 0 = benign, 1 = payload |
| Modelo base | microsoft/codebert-base |
| Dataset de entrenamiento | YangYang-Research/web-attack-detection |
| Tamano del repositorio | 0.5 GB |

## Arquitectura y entrenamiento

La arquitectura es la de `microsoft/codebert-base`: un transformer encoder con la misma estructura que RoBERTa-base, preentrenado de forma conjunta sobre pares de lenguaje natural y codigo de programacion. Sobre esa base se anade una cabeza de clasificacion para dos clases y se ajusta de extremo a extremo con el dataset `YangYang-Research/web-attack-detection`.

El procedimiento de entrenamiento descrito en la model card usa una particion estratificada y deduplicada de 40.000 filas (20.000 benign y 20.000 payload, semilla 42) y una validacion estrictamente disjunta de 10.000 filas (5.000 y 5.000, semilla 42), con truncado a 512 tokens. El mejor resultado reportado corresponde a la epoca 4, con 99,72 % de exactitud. No se documentan detalles sobre hiperparametros de optimizacion, numero de epocas totales, estrategia de RLHF/DPO (no aplicable a un clasificador), ni tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion binaria de texto: determina si una cadena de entrada (peticion HTTP, linea de log, fragmento de URL) corresponde a trafico benigno o a un payload de ataque.
- Deteccion de patrones de ataque web: inyeccion SQL, XSS, inyeccion de comandos y LFI, segun la descripcion del autor.
- Procesamiento de texto con sintaxis similar a codigo, aprovechando el preentrenamiento de CodeBERT sobre lenguaje natural y codigo.
- Entrada de hasta 512 tokens por muestra.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de razonamiento explicito (thinking mode), vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Filtrado previo de peticiones en un laboratorio de seguridad: el modelo clasifica lineas de log o peticiones HTTP crudas y marca las que presentan patrones de inyeccion, util como capa de triaje en un entorno de pruebas controlado.
- Etiquetado asistido de conjuntos de datos de seguridad: dado su rendimiento reportado en validacion, puede usarse para preanotar muestras antes de una revision humana en la construccion de corpus de ataques web.
- Docencia y practicas de machine learning aplicado: sirve como ejemplo completo de ajuste fino de un encoder sobre un dataset de ciberseguridad, con particiones documentadas y metricas reproducibles.
- Analisis de trafico historico en entornos de investigacion: procesamiento por lotes de logs almacenados para identificar payloads conocidos y estudiar su distribucion.
- Deteccion de payloads en APIs internas de bajo riesgo: como componente auxiliar en pipelines de observabilidad que generan alertas para revision, nunca como unico mecanismo de bloqueo.
- Evaluacion comparativa de encoders en tareas de seguridad: permite contrastar CodeBERT frente a otros encoders preentrenados en la misma tarea y dataset.

## Benchmarks y rendimiento

Los unicos datos publicados son los de validacion del autor en la epoca 4, sobre la particion de 10.000 filas:

| Metrica | Valor |
|---|---|
| Exactitud (accuracy) | 99,72 % |
| Precision | 99,82 % |
| Recall | 99,62 % |
| F1 | 99,72 % |
| Falsos positivos | 9 |
| Falsos negativos | 19 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones con otros modelos sobre el mismo conjunto de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos, mas memoria de activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- VRAM estimada en fp16: alrededor de 0,25 GB de pesos, con margen adicional para el lote y las activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para volumenes moderados.
- Cabe en GPU consumer y en GPUs integradas con suficiente memoria compartida; el cuello de botella es el throughput, no la memoria.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, TorchServe, ONNX Runtime o TGI. No hay variantes GGUF publicadas, aunque la conversion a llama.cpp seria posible al ser un encoder estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para un encoder de 125 M de parametros se espera un throughput alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jpg0005/isom5160-hw3-web-attack-codebert | 124,6 M | 512 tokens | Clasificacion binaria de ataques web | MIT | Hugging Face |
| microsoft/codebert-base | 124,6 M | 512 tokens | Modelo base (MLM/embeddings de codigo) | MIT | Hugging Face |
| microsoft/graphcodebert-base | 124,6 M | 512 tokens | Modelo base con estructura de grafo de codigo | MIT | Hugging Face |

La comparacion se limita al modelo base y a su variante GraphCodeBERT, ya que no se dispone de informacion sobre otros clasificadores especificos de ataques web en la documentacion proporcionada. El modelo ajustado no aporta cambios arquitectonicos respecto a CodeBERT; la diferencia esta en la cabeza de clasificacion y en el ajuste sobre el dataset de seguridad.

## Limitaciones y advertencias

- El propio autor lo declara un prototipo docente para la tarea ISOM5160 y advierte explicitamente de que no es un cortafuegos de aplicaciones web ni un control de seguridad de produccion.
- Riesgo de sobreajuste al dataset `YangYang-Research/web-attack-detection`: el 99,72 % de exactitud en validacion no garantiza generalizacion a trafico real, que presenta mayor diversidad y ruido.
- No hay evaluacion en conjuntos externos ni pruebas de robustez frente a ofuscacion, codificacion o variantes de payloads no vistas en entrenamiento.
- Sesgos conocidos: no documentados por el autor; al entrenarse solo con datos en ingles, el rendimiento en peticiones con contenido en otros idiomas o con codificaciones locales es incierto.
- Limitacion de contexto a 512 tokens: payloads largos o logs con mucho contexto circundante se truncan.
- Riesgo de alucinacion no aplicable en sentido estricto (es un clasificador), pero si de falsos negativos y falsos positivos; el autor reporta 19 falsos negativos y 9 falsos positivos en validacion.
- Uso comercial permitido por la licencia MIT, pero sin garantias de idoneidad para entornos de produccion.
- No se documentan hiperparametros completos ni el proceso de seleccion de la epoca 4, lo que dificulta la reproduccion exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jpg0005/isom5160-hw3-web-attack-codebert
- Modelo base CodeBERT: https://huggingface.co/microsoft/codebert-base
- Dataset de entrenamiento: https://huggingface.co/datasets/YangYang-Research/web-attack-detection
