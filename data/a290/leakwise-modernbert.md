# a290/leakwise-modernbert

## Resumen

leakwise-modernbert es un modelo de clasificacion de texto para deteccion de credenciales y secretos en codigo, desarrollado por el usuario a290 como componente del proyecto open source leakwise. Su tarea concreta es decidir si una linea de codigo candidata contiene una credencial real (clave API, token, contrasena, etc.) o es un falso positivo, actuando como segunda etapa de un pipeline que primero preselecciona lineas sospechosas.

El repositorio incluye dos variantes: una version "accurate" basada en un fine-tune de ModernBERT-base (149,6 millones de parametros, en formato PyTorch) y una version "fast" derivada de las primeras 6 capas de Ettin-32M (27 millones de parametros, exportada a ONNX int8 para CPU), acompanada de un prefiltro lineal. El modelo se entrena con el dataset Samsung/CredData y un conjunto de issue reports, y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que aborda un problema practico de seguridad en repositorios: los escaneres basados en reglas generan muchos falsos positivos y los basados en ML entrenados en un dominio concreto generalizan mal a otros. leakwise propone un enfoque hibrido ligero que corre en CPU en decenas de segundos sobre repositorios completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base en la variante accurate; 6 capas de Ettin-32M en la variante fast) |
| Parametros totales | 149.606.402 (metadatos del Hub para el modelo raiz); 27M en la variante fast |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (accurate), 64 tokens (fast) |
| Tipos de cuantizacion | int8 ONNX en la variante fast; pesos PyTorch en la variante accurate |
| Idiomas soportados | No disponible (el modelo opera sobre lineas de codigo y texto tecnico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y PyTorch (raiz); ONNX int8 (fast) |

## Arquitectura y entrenamiento

La variante "accurate" es un fine-tune de answerdotai/ModernBERT-base, un encoder transformer con atencion rotatoria y soporte nativo de secuencias largas, aunque en este caso se entrena con una ventana de solo 128 tokens porque la tarea es clasificar lineas individuales de codigo. Se entrena durante 1 epoca con batch 16 y learning rate 3e-5.

La variante "fast" parte de las primeras 6 capas de jhu-clsp/ettin-encoder-32m (un encoder de 10 capas y 32M de parametros), se entrena 3 epocas sobre 500.000 lineas con ventana de 64 tokens y un objetivo de destilacion mixto: 30% etiqueta dura y 70% la puntuacion del modelo accurate. Se acompana de un prefiltro basado en regresion logistica sobre n-gramas de caracteres y palabras con hashing, que descarta la mayoria de lineas antes de invocar la red. El archivo `leakwise.json` define umbrales separados para codigo y para ficheros de prosa (Markdown, texto).

Los datos de entrenamiento provienen de Samsung/CredData (Apache 2.0, particionado por repositorio 70/10/20) y del split de entrenamiento de un dataset de issue reports alojado en Zenodo (CC BY 4.0). Los splits de validacion y test no se usaron en entrenamiento, y los umbrales se eligieron exclusivamente sobre validacion.

## Capacidades

- Clasificacion binaria de lineas de codigo como credencial real o falso positivo.
- Deteccion de secretos en codigo fuente, ficheros de configuracion y prosa tecnica.
- Prefiltrado rapido de candidatos mediante regresion logistica sobre n-gramas.
- Inferencia en CPU con la variante fast (ONNX int8) y en GPU/CPU con la variante accurate (PyTorch).
- Umbrales diferenciados por tipo de fichero (codigo frente a prosa).
- Integracion con el escaner leakwise, que gestiona la seleccion de lineas candidatas y la descarga versionada de los ficheros del modelo.
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales: es un clasificador puro.

## Casos de uso

- Escaneo de secretos en repositorios Git en CI/CD: leakwise combina un prefiltro y el modelo fast para revisar repositorios completos en decenas de segundos sobre 8 nucleos de CPU, integrándose como paso previo al merge.
- Revision de pull requests: la variante accurate puede clasificar las lineas anadidas en un diff para bloquear credenciales antes de que lleguen a la rama principal.
- Analisis de issue reports y tickets: el modelo se evaluo especificamente sobre un dataset de issue reports (F1 0.871 en el split estandar), por lo que es adecuado para detectar secretos filtrados en descripciones de bugs.
- Auditoria de ficheros Markdown y documentacion: los umbrales separados para prosa permiten revisar READMEs y guias donde aparecen ejemplos de claves que deben distinguirse de credenciales reales.
- Triaje de alertas de escaneres basados en reglas: el modelo puede actuar como segunda etapa para reducir falsos positivos (UUIDs, hashes) que generan gitleaks o detect-secrets.
- Deteccion en pipelines de datos de terceros: al ser un encoder ligero con licencia Apache 2.0, puede desplegarse en entornos con restricciones de CPU y sin GPU para preprocesar grandes volumenes de texto tecnico.
- Complemento a la proteccion del lado del proveedor: el propio autor recomienda usarlo junto con el escaneo de secretos del proveedor cloud, no como sustituto.

## Benchmarks y rendimiento

Resultados publicados en la model card para la variante fast 0.4.0 (F1 con intervalos bootstrap al 95%, escaneos completos sobre 8 nucleos de CPU):

| Escaner | CredData | Issue reports | Issue reports, wild |
|---|---|---|---|
| leakwise 0.4.0 fast | 0.778 (0.73-0.83), 105 s | 0.871 (0.85-0.89), 38 s | 0.657 (0.51-0.77), 8 s |
| CredSweeper 1.20.2 (ML reentrenado en CredData) | 0.965, 169 s | 0.503, 86 s | 0.077, 16 s |
| Betterleaks 1.10.1 | 0.615, 3 s | 0.692, 7 s | 0.630, 2 s |
| gitleaks 8.30.1 | 0.409, 7 s | 0.741, 8 s | 0.604, 3 s |
| detect-secrets 1.5.0 | 0.435, 77 s | 0.368, 27 s | 0.167, 6 s |

Los conjuntos de test son 108 repositorios de CredData (3.035 secretos), el split de test de issue reports (4.791 issues, 656 secretos) y el split wild (1.334 issues, 25 secretos) del dataset en Zenodo. El conjunto wild solo contiene 25 secretos reales, por lo que leakwise, Betterleaks y gitleaks empatan en esa metrica. No se han publicado resultados de benchmarks para la variante accurate en la informacion disponible.

## Requisitos de hardware

- Variante fast: pensada para CPU, con ONNX int8 y 27M de parametros; cabe holgadamente en cualquier maquina moderna sin GPU.
- Variante accurate: ModernBERT-base con 149,6M de parametros; requiere aproximadamente 0,6 GB en fp32 o 0,3 GB en fp16 para los pesos, mas overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer (RTX 3060 o superior) es suficiente para la variante accurate; para la fast no es necesaria GPU.
- Cabe en GPU consumer: si, ambas variantes.
- Opciones de despliegue: transformers (PyTorch) para la variante accurate; ONNX Runtime para la fast; el repo incluye el tag `text-embeddings-inference` y `endpoints_compatible`, lo que sugiere compatibilidad con TEI y endpoints gestionados.
- Latencia y throughput: en los benchmarks, leakwise 0.4.0 fast tarda 105 s en CredData, 38 s en issue reports y 8 s en wild sobre 8 nucleos de CPU; no se publican cifras de throughput por linea ni latencia de la variante accurate.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| leakwise-modernbert (fast) | 27M | 64 tokens | Clasificador ML + prefiltro | Apache 2.0 |
| leakwise-modernbert (accurate) | 149,6M | 128 tokens | Fine-tune de ModernBERT-base | Apache 2.0 |
| CredSweeper 1.20.2 | No disponible | No disponible | Reglas + ML | No disponible en la informacion |
| Betterleaks 1.10.1 | No disponible | No disponible | Reglas/heuristicas | No disponible en la informacion |
| gitleaks 8.30.1 | No disponible | No disponible | Reglas/regex | No disponible en la informacion |
| detect-secrets 1.5.0 | No disponible | No disponible | Reglas/heuristicas | No disponible en la informacion |

La comparativa de rendimiento entre estos escaneres aparece en la seccion de benchmarks. No se dispone de datos de parametros ni contexto de los escaneres alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor indica que el modelo pierde entre un 15% y un 25% de los secretos reales.
- En textos con muy pocos secretos reales, mas de la mitad de los hallazgos pueden ser falsos positivos, frecuentemente UUIDs y hashes.
- El conjunto de evaluacion wild solo tiene 25 secretos reales, por lo que las metricas en ese dominio tienen alta incertidumbre (intervalo 0.51-0.77).
- La ventana de contexto es muy corta (64 o 128 tokens), adecuada para lineas individuales pero no para clasificar fragmentos mas largos.
- No se especifican los idiomas soportados; el modelo esta orientado a codigo y texto tecnico, no a texto general multilingue.
- Se recomienda usarlo junto con el escaneo de secretos del proveedor cloud y no como unica defensa.
- La variante accurate no tiene resultados de benchmarks publicados en la informacion disponible.
- El modelo tiene muy poca traccion en el Hub (50 descargas, 1 like) y fue creado en diciembre de 2026, por lo que su madurez en produccion es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/a290/leakwise-modernbert
- Repositorio leakwise: https://github.com/Eh290/leakwise
- Dataset de issue reports en Zenodo: https://zenodo.org/records/17430336
- Dataset Samsung/CredData: https://huggingface.co/datasets/Samsung/CredData
- Modelo base ModernBERT: https://huggingface.co/answerdotai/ModernBERT-base
- Modelo base Ettin-32M: https://huggingface.co/jhu-clsp/ettin-encoder-32m
