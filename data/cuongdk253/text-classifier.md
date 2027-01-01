# cuongdk253/text-classifier

## Resumen

`cuongdk253/text-classifier` es un clasificador de tipo de documento entrenado para textos OCR en vietnamita del ambito sanitario y de seguros. Lo publica el usuario cuongdk253 en Hugging Face como un adaptador PEFT (LoRA) mas una cabeza de clasificacion lineal, no como un modelo completo: los pesos base se descargan en tiempo de ejecucion de `Qwen/Qwen3-Embedding-0.6B`.

El modelo resuelve una tarea concreta de enrutado documental: dada la transcripcion OCR en bruto de una pagina (hasta 2048 tokens), asigna una de nueve etiquetas como `don_thuoc`, `hoa_don_dien_tu`, `ket_qua_xet_nghiem` o `tai_lieu_khac`. Es relevante porque demuestra un patron de bajo coste (LoRA r=16 sobre un backbone congelado de 0.6B) para clasificacion documental multilingue en produccion, con metricas declaradas de accuracy 0.9905 y macro F1 0.9919 en un conjunto de test propio de 2740 documentos.

El repositorio ocupa 0.4 GB y contiene unicamente el adaptador, la cabeza y utilidades de carga. No se especifica licencia ni lista de idiomas soportados en la metadata de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (backbone de embeddings Qwen3) con adaptador LoRA y cabeza lineal de clasificacion |
| Parametros totales | No disponible (el repo solo contiene el adaptador; el backbone Qwen3-Embedding-0.6B tiene ~0.6B parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens de entrada (max_length declarado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Vietnamita (datos de entrenamiento y etiquetas); lista oficial de idiomas no disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT en `adapter/`, cabeza en `head.safetensors`), mas `meta.json` e `inference.py` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-Embedding-0.6B` con la base congelada y aplica LoRA con rango 16, alpha 32 y dropout 0.1. Sobre la representacion del ultimo token no padding se coloca una cabeza lineal de dimension oculta a 9 clases. La entrada es texto OCR sin procesar, truncado a 2048 tokens; la libreria declarada es PEFT y el pipeline_tag de Hugging Face es `fill-mask`, aunque funcionalmente es un clasificador secuencial.

El entrenamiento se realizo el 2026-12-28 (version `lora_500hs_v10`, 2 epocas, mejor epoca la 2) sobre 18503 textos revisados de 9 clases mas 13305 copias con el marcado en negrita de Markdown eliminado, lo que sugiere una estrategia de aumento de datos para robustecer el modelo frente a variaciones de formato del OCR. Los splits declarados son 22263 de entrenamiento, 2739 de validacion y 2740 de test (semilla 42). No se documenta uso de RLHF, DPO ni un esquema de decodificacion especulativa.

## Capacidades

- Clasificacion de texto OCR en 9 clases del dominio sanitario y de seguros en vietnamita.
- Salida con etiqueta, confianza y vector de probabilidades (`predict` devuelve `label, conf, probs`).
- Robustez parcial frente a ruido de formato: se entreno con copias sin negritas Markdown.
- Manejo de entradas de hasta 2048 tokens, suficiente para paginas de facturas, recetas o resultados de laboratorio.
- No dispone de generacion de texto libre, razonamiento multi-paso, tool calling, capacidades de vision ni modo de pensamiento.
- No es un modelo de embeddings de proposito general: el adaptador y la cabeza estan especializados en la tarea de 9 clases.

## Casos de uso

- Enrutado de expedientes clinicos digitalizados: tras el OCR de cada pagina, el clasificador asigna la etiqueta y permite separar automaticamente recetas, informes de laboratorio y justificantes de facturacion en carpetas o colas distintas, con 2048 tokens de contexto por pagina.
- Clasificacion de siniestros y reclamaciones de seguros: los documentos de `ban_tuong_trinh_tai_nan` y `bang_ke_phieu_thu` se pueden derivar a los flujos de tramitacion correspondientes sin revision manual inicial, apoyandose en la accuracy de 0.9905 declarada en test.
- Clasificacion previa en pipelines de extraccion de datos: usar la etiqueta como primer filtro para decidir que plantilla de extraccion (receta, factura, resultado analitico) aplicar despues, reduciendo el numero de extractores a ejecutar por pagina.
- Control de calidad de digitalizacion: detectar paginas clasificadas como `tai_lieu_khac` para revision humana, ya que esa clase agrupa hojas de consulta, documentos desconocidos y otros materiales heterogeneos.
- Procesamiento por lotes en backend Python: el adaptador es ligero (repo de 0.4 GB) y se carga con `transformers` y `peft`, por lo que puede desplegarse como microservicio de clasificacion en CPU o en una GPU de gama media.
- Filtrado de documentos en sistemas de gestion documental hospitalaria: preetiquetar lotes antes del archivado definitivo y auditar la confianza devuelta para marcar casos ambiguos.
- Evaluacion comparativa de versiones del clasificador: el repositorio incluye evaluacion externa `eval361` (361 documentos, 9 clases) con resultados por documento y por expediente completo, util para validar cambios de version antes de desplegar.

## Benchmarks y rendimiento

Metricas declaradas por el autor en el test interno (semilla 42):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9905 |
| Macro F1 | 0.9919 |
| Weighted F1 | 0.9905 |
| Splits | train 22263 / val 2739 / test 2740 |

Evaluacion externa `eval361` (361 documentos, 9 clases):

| Gold | Modelo | Por documento | FULL HS | CORE HS |
|---|---|---|---|---|
| DB gold | v10 | 97.05% | 293 | 306 |
| DB gold | v4 (anterior) | 97.77% | 308 | 322 |
| Gold corregido, paginas multiclase excluidas | v10 | 97.93% | 314 | 322 |
| Gold corregido, paginas multiclase excluidas | v4 (anterior) | 97.24% | 297 | 323 |

El propio autor advierte de que parte de las correcciones del gold se seleccionaron a partir de errores de la version v10, lo que favorece a v10 frente a v4. La version v4 esta en el commit `1b1e3fa`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone Qwen3-Embedding-0.6B en precision completa ronda 1.2-1.5 GB de pesos, por lo que con el adaptador y activaciones es previsible que quepa en torno a 2-3 GB en FP16; en cuantizacion de 8 o 4 bits bajaria de forma proporcional (valores no declarados por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100, H100 o L4 quedan sobredimensionadas para un modelo de este tamano.
- Cabe en GPU consumer: si, con holgura en tarjetas de 4-8 GB; tambien es viable en CPU para lotes moderados.
- Opciones de despliegue: el autor proporciona `inference.py` como cargador minimo con `transformers`, `peft`, `safetensors` y `accelerate`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y el formato PEFT con cabeza personalizada no es directamente soportado por esos servidores sin un wrapper propio.
- Latencia y throughput estimados: no disponibles.
- Nota de despliegue: `meta.json` recoge clases, `base model_id`, pooling y metricas, y el modelo base se descarga de Hugging Face en el primer uso, lo que anade una dependencia de red en el arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cuongdk253/text-classifier (este) | Adaptador LoRA sobre backbone de 0.6B | 2048 tokens | Clasificacion documental vietnamita, 9 clases | No disponible | Publico en Hugging Face, sin descargas registradas |
| Qwen/Qwen3-Embedding-0.6B | ~0.6B | No disponible en la informacion proporcionada | Embeddings generales | No disponible en la informacion proporcionada | Publico en Hugging Face |
| Clasificadores multilingues tipo XLM-R fine-tuned | ~270M-560M | Habitualmente 512 tokens | Clasificacion de texto general | Variable segun checkpoint | Multiples checkpoints publicos |

La comparativa cuantitativa con alternativas no esta disponible en la informacion proporcionada: no hay datos de benchmarks comparativos publicados por el autor frente a otros clasificadores.

## Limitaciones y advertencias

- Licencia no declarada: sin una licencia explicita no se puede asumir permiso de uso comercial ni de redistribucion del adaptador.
- Dominio y idioma cerrados: el modelo esta entrenado sobre textos OCR en vietnamita de ambito sanitario y de seguros; su comportamiento fuera de ese dominio o en otros idiomas no esta evaluado.
- Clase `tai_lieu_khac` heterogenea: agrupa hojas de consulta, documentos desconocidos y otros materiales, lo que reduce la granularidad real de la clasificacion.
- Riesgo de sobreajuste a las metricas internas: el test interno procede del mismo corpus revisado que el entrenamiento, y la evaluacion externa muestra una caida de mas de dos puntos respecto al accuracy interno.
- Sesgo de evaluacion: parte del gold corregido de `eval361` se selecciono a partir de errores de la version v10, por lo que la comparativa v10 frente a v4 no es neutral.
- Dependencia del backbone: el repositorio no contiene los pesos base; sin acceso a `Qwen/Qwen3-Embedding-0.6B` el modelo no es funcional.
- Entrada limitada a 2048 tokens: paginas OCR muy extensas se truncan y pueden perder la evidencia necesaria para clasificar correctamente.
- Sin informacion sobre sesgos sociales o culturales especificos; no hay analisis de subgrupos ni de calibracion de confianza.
- El `pipeline_tag` declarado (`fill-mask`) no se corresponde con la interfaz real de clasificacion secuencial, lo que puede confundir el enrutado automatico de herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cuongdk253/text-classifier
- Backbone: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Version anterior (v4), commit `1b1e3fa` del repositorio del modelo: https://huggingface.co/cuongdk253/text-classifier/tree/1b1e3fa
- Repositorios, papers o demos adicionales: no disponibles en la informacion proporcionada.
