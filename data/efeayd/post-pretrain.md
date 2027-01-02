# EfeAyd/post-pretrain

## Resumen

DocumentParser v2 · Post Pretrain es un modelo de extraccion de caracteristicas y comprension de documentos tabulares (hojas de calculo) publicado por el usuario EfeAyd en Hugging Face. Combina un codificador de texto con etiquetado de entidades en formato BIO, un Transformer de hojas de calculo y una red neuronal de grafos GATv2 sobre las celdas. El modelo consume tensores de hojas de calculo previamente preparados y se distribuye junto con codigo nativo personalizado para analizar ficheros y adaptar el modelo.

Se trata de una instantanea congelada previa al post-entrenamiento, correspondiente a la ejecucion `pretrain-03`, pensada como punto de partida para nuevos experimentos de ajuste. Los pesos suman 3.095.396 parametros y el repositorio ocupa unos 0,1 GB. Su relevancia radica en que expone un pipeline completo de comprension documental (texto, entidades y grafo de celdas) con metricas de evaluacion detalladas y un fallo documentado en la extraccion de entidades PRODUCT que debe corregirse en fases posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: codificador de texto con etiquetado BIO, Transformer de hojas de calculo y GATv2 sobre celdas |
| Parametros totales | 3.095.396 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors y checkpoints nativos PyTorch) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (prefijo `parser.`), checkpoint nativo `.pt` |

## Arquitectura y entrenamiento

El modelo combina tres ramas: un codificador de texto con una cabeza de etiquetado de entidades BIO, un Transformer que procesa hojas de calculo y una red GATv2 que modela las relaciones entre celdas como grafo. Ambas etapas se entrenaron durante 20 epocas; el codificador de texto seleccionado por validacion proviene de la epoca 15 y el modelo de documento seleccionado, de la epoca 18. El snapshot se publica sin modificar como linea base congelada.

El entrenamiento uso 32.000 documentos de entrenamiento, 4.000 de validacion y 4.000 de prueba, todos con etiquetas automaticas. Todos los nombres de producto de validacion y prueba aparecian en entrenamiento, los pedidos y etiquetas de entidades novedosos son sinteticos, los candidatos de relacion usan roles de referencia y los resultados de prueba fueron visibles durante el entrenamiento. No se documenta uso de RLHF, DPO ni datos privados de clientes (excluidos expresamente del repositorio).

## Capacidades

- Comprension de hojas de calculo y documentos tabulares a partir de tensores preparados.
- Etiquetado de entidades en formato BIO sobre texto (entidades sinteticas evaluadas con macro F1).
- Clasificacion de celdas mediante el Transformer de hojas de calculo (macro F1 de celdas).
- Modelado de relaciones entre celdas mediante GATv2 sobre grafo.
- Recuperacion de alias (alias retrieval top 1).
- Extraccion de caracteristicas (`feature-extraction`) para pipelines posteriores.
- Codigo nativo incluido para analizar ficheros y adaptar el modelo.
- Soporte declarado de turco e ingles.

## Casos de uso

- Extraccion de entidades de documentos comerciales: usar la rama BIO para etiquetar campos como producto, cliente o referencia en texto extraido, con la salvedad de que la extraccion de PRODUCT debe corregirse antes de produccion.
- Analisis de catalogos de empresa: el codigo nativo `fine_tune.py` permite procesar catalogos y perfiles de cliente como base para ajuste; util como punto de partida para pipelines ERP.
- Clasificacion de celdas en hojas de calculo: aplicar el Transformer de hojas para etiquetar el tipo o rol de cada celda, tarea donde la macro F1 reportada en prueba es practicamente 1.
- Modelado de relaciones entre celdas: usar GATv2 para vincular celdas relacionadas (por ejemplo, productos y precios) en grafos de documento.
- Investigacion sobre pipelines de documentos tabulares: el snapshot congelado sirve como linea base reproducible para comparar nuevas estrategias de post-entrenamiento.
- Fase previa a post-entrenamiento: cargar el checkpoint seleccionado (epoca 15 para texto, 18 para documento) como inicializacion de nuevos experimentos manteniendo este snapshot sin cambios.
- Recuperacion de alias: emplear la métrica de alias retrieval (top 1 del 85,42 % en prueba) para resolver nombres alternativos de productos.

## Benchmarks y rendimiento

| Metrica | Train | Validation | Test |
|---|---|---|---|
| Cell macro F1 | 100% | 100% | 99,999963% |
| Synthetic entity macro F1 | 99,39% | 81,00% | 82,62% |
| PRODUCT exact-span F1 | 99,76% | 10,03% | 0% |
| Alias retrieval top 1 | 72,79% | 85,83% | 85,42% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores son propias del autor y presentan problemas de generalizacion destacados: la extraccion exacta de PRODUCT es nula en prueba (0 de 552 spans correctos) pese a la alta puntuacion en validacion, y el macro F1 de entidades cae del 99,39 % en train al 81-82,6 % en validacion y prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 3.095.396 parametros, el peso en punto flotante es de aproximadamente 12 MB en FP32, por lo que cabe en practicamente cualquier GPU y tambien en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (e.g. RTX 4090, RTX 3060) es sobrada. El codigo nativo requiere Python 3.12+ y una build compatible de PyTorch.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True`; tambien distribucion como paquete nativo (`PretrainedModels/DocumentParser-v2`) y checkpoint `.pt`. No se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DocumentParser v2 · Post Pretrain | 3.095.396 | Document parsing / hojas de calculo | no disponible | no disponible | Hub (EfeAyd/post-pretrain) |
| DocumentParser v1 (DocumentParser-Base-v1) | no disponible | Document parsing | no disponible | no disponible | Release anterior en Hub (tag v1.0.0) |
| Otros modelos de document understanding | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de parámetros, contexto, rendimiento o licencia de las alternativas para realizar una comparación cuantitativa; solo se referencia el release previo v1 enlazado por el autor.

## Limitaciones y advertencias

- Fallo documentado en extraccion de entidades PRODUCT: 0 de 552 spans correctos en el conjunto de prueba sintetico (10,03 % de F1 en validacion), frente a 99,76 % en entrenamiento. Requiere investigar fronteras de span, cobertura de etiquetas y calibracion de confianza.
- Objetivos distintos entre el clasificador de celdas y el etiquetador de entidades: puntuaciones altas de celda no garantizan extraccion correcta de entidades.
- Fuga de datos y evaluacion contaminada: todos los nombres de producto de validacion y prueba aparecian en entrenamiento y los resultados de prueba fueron visibles durante entrenamiento; la aceptacion independiente por cliente sigue siendo necesaria.
- Etiquetas automaticas y datos sinteticos: pedidos y etiquetas de entidades novedosos son sinteticos; los candidatos de relacion usan roles de referencia, lo que limita la confianza en entornos reales.
- Generalizacion limitada: caida clara del macro F1 de entidades entre train (99,39 %) y validacion/prueba (~81-82,6 %).
- Carga de codigo personalizado: requiere `trust_remote_code=True`; se recomienda revisar el codigo y fijar un commit revisado al cargar en remoto.
- Entrada restringida: el modelo consume tensores de hojas de calculo ya preparados; se necesita el codigo nativo o un pipeline propio para parsear ficheros.
- Idiomas limitados a turco e ingles; sin datos sobre cobertura en castellano.
- Licencia no declarada: debe confirmarse antes de cualquier uso comercial.
- Documentos privados, catalogos de clientes, credenciales y caches de tensores quedan excluidos del repositorio, por lo que no se puede reproducir el entrenamiento completo.

## Enlaces

- Hugging Face: https://huggingface.co/EfeAyd/post-pretrain
- Release anterior DocumentParser v1: https://huggingface.co/EfeAyd/DocumentParser-Base-v1/tree/v1.0.0
