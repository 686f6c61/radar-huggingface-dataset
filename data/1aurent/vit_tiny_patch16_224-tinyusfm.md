# 1aurent/vit_tiny_patch16_224.tinyusfm

## Resumen

TinyUSFM es un modelo fundacional compacto de Vision Transformer (ViT) especializado en imagen de ultrasonido médico. Lo desarrollan Chen Ma, Jing Jiao, Shuyu Liang, Junhu Fu, Qin Wang, Zeju Li, Yuanyuan Wang e Yi Guo, de la Universidad de Fudan, y se publica en IEEE Journal of Biomedical and Health Informatics (2026). El modelo es un encoder ViT de solo 5,52 millones de parametros y 2,16 GFLOPs, destilado del modelo de mayor tamano USFM, y conserva capacidad de representacion de nivel fundacional con un coste computacional muy reducido.

La relevancia del modelo radica en su proposito: ofrecer una alternativa ligera para extraccion de caracteristicas en ecografia, un dominio donde los modelos fundacionales suelen ser pesados y dificiles de desplegar en entornos clinicos con recursos limitados. Se ha evaluado en UniUS-Bench, un conjunto de 8 tareas de clasificacion y 10 de segmentacion que cubren 15 organos, lo que permite valorar su transferibilidad a multiples tareas de imagen medica.

La ficha corresponde a un port a `timm` del checkpoint oficial del encoder TinyUSFM publicado por los autores. No incluye cabeza de clasificacion: es exclusivamente un backbone de extraccion de caracteristicas. La licencia declarada es Apache-2.0, aunque el repositorio original no incluye el fichero LICENSE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) encoder-only, patch 16, sin cabeza de clasificacion |
| Parametros totales | 5.524.416 (5,52 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224 x 224 x 3) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (via timm / Hugging Face Hub) |
| Dimension de embedding | 192 |
| Profundidad | 12 bloques |
| Cabezas de atencion | 12 (dimension por cabeza 16) |
| MLP ratio | 4 |
| QKV bias | si |
| LayerNorm eps | 1e-6 |
| Tamano de imagen | 224 x 224 x 3 |
| Tamano de patch | 16 x 16 x 3 |
| GFLOPs | 2,16 |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

TinyUSFM es un Vision Transformer estandar de tipo encoder-only con patch embedding de 16 x 16, 12 bloques, dimension de embedding 192 y 12 cabezas de atencion de dimension 16. No incorpora cabeza de clasificacion; la salida es un vector de caracteristicas por imagen, pensado para alimentar clasificadores o decodificadores de segmentacion aguas abajo. El modelo se ha destilado del USFM de mayor tamano (profesor) sobre aproximadamente 200.000 imagenes de ecografia curadas mediante seleccion de coreset guiada por gradiente de caracteristicas. El entrenamiento combina masked image modeling con separacion de dominio y destilacion dinamica guiada por consistencia.

La innovacion principal es conseguir representaciones de nivel fundacional con un coste de 2,16 GFLOPs por imagen, lo que permite inferencia en hardware modesto. El modelo se evalua en UniUS-Bench, que agrupa 8 conjuntos de clasificacion y 10 de segmentacion sobre 15 organos, lo que da una idea de su cobertura de dominio. No se documentan en la informacion disponible detalles sobre el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF/DPO (no aplicable en un modelo de vision).

## Capacidades

- Extraccion de caracteristicas de imagen de ecografia: genera un vector de embedding por imagen de 224 x 224 x 3.
- Transferencia a clasificacion: sirve como backbone congelado o ajustado fino para tareas de clasificacion en imagen de ultrasonido.
- Transferencia a segmentacion: puede usarse como encoder en arquitecturas con decodificador para segmentacion de organos y lesiones.
- Procesamiento por lotes: entrada tensorial (batch_size, 3, 224, 224) y salida (batch_size, num_features).
- Integracion con ecosistema timm: carga mediante `timm.create_model`, transformaciones automaticas de normalizacion y resize.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo de vision.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Clasificacion de imagenes ecograficas en produccion: usar el encoder como extractor de caracteristicas congelado y entrenar una cabeza lineal o MLP ligera sobre las caracteristicas de 192 dimensiones; su bajo coste (2,16 GFLOPs) permite desplegarlo en estaciones de trabajo clinicas sin GPU de gama alta.
- Segmentacion de organos y lesiones: integrar el encoder como backbone de una red tipo U-Net o similar para tareas de segmentacion en 15 organos, aprovechando las representaciones preentrenadas en dominio ecografico.
- Triaje y cribado asistido: preprocesar lotes de imagenes de ecografia para detectar patrones anomalos y priorizar revision medica, con inferencia rapida en CPU o GPU modesta.
- Investigacion en imagen medica: servir como baseline ligero y reproducible para comparar metodos de aprendizaje autosupervisado y destilacion en ecografia.
- Despliegue en dispositivos con recursos limitados: al tener 5,52 M de parametros y 2,16 GFLOPs, es viable en entornos de borde o en equipos de ecografia con capacidad de computo reducida.
- Extraccion de embeddings para recuperacion y agrupamiento: generar vectores de caracteristicas para busqueda por similitud, clustering de estudios o deduplicacion de datasets ecograficos.
- Preentrenamiento y ajuste fino en dominios especificos: usar el checkpoint como inicializacion para tareas de ecografia cardíaca, abdominal, obstétrica o musculoesqueletica con pocos datos etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,52 M de parametros en fp32 el modelo ocupa del orden de 22 MB de pesos, y en fp16 alrededor de 11 MB. La VRAM adicional depende del tamano de lote y de las activaciones, pero es minima para lotes pequenos.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3090, RTX 2080 o incluso una GTX 1650 pueden ejecutar inferencia por lotes sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo con al menos 2 GB de VRAM, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: timm (carga nativa desde el Hub), PyTorch, ONNX Runtime tras exportacion, TorchScript; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con 2,16 GFLOPs por imagen se espera un throughput alto en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyUSFM (este modelo) | 5,52 M | 224 x 224 x 3 | Extraccion de caracteristicas en ecografia | Apache-2.0 | Hugging Face (timm) |
| USFM (profesor) | no disponible | no disponible | Modelo fundacional de ecografia | no disponible | GitHub (openmedlab/USFM) |
| ViT-Tiny estandar (ImageNet) | ~5,7 M | 224 x 224 x 3 | Extraccion de caracteristicas generales | segun variante | timm / Hugging Face |

La comparativa con USFM se limita a la relacion profesor-alumno: TinyUSFM se destila de USFM y busca conservar capacidad de representacion con un coste mucho menor. No se dispone de datos de rendimiento comparativo entre ambos en la informacion proporcionada. Frente a un ViT-Tiny generico preentrenado en ImageNet, la diferencia es el dominio de preentrenamiento (ecografia frente a imagenes naturales), lo que deberia traducirse en mejores representaciones para tareas de ultrasonido, aunque no se aportan numeros que lo cuantifiquen.

## Limitaciones y advertencias

- Modelo de vision sin capacidades de lenguaje: no genera texto, no responde preguntas y no soporta tool calling ni agentes.
- Dominio restringido a ecografia: su uso fuera de imagen de ultrasonido no esta validado y probablemente rinda por debajo de modelos genericos.
- Sin cabeza de clasificacion: requiere entrenar una cabeza aguas abajo; no es un clasificador listo para usar.
- Riesgo de sesgo: el dataset de preentrenamiento (unas 200.000 imagenes curadas) puede no representar toda la variabilidad de equipos, poblaciones y protocolos clinicos; no se documenta analisis de sesgo.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos o negativos en tareas aguas abajo, con implicaciones clinicas.
- Licencia Apache-2.0 declarada, pero el repositorio original no incluye el fichero LICENSE; conviene verificar antes de uso comercial en produccion.
- No apto para uso clinico directo sin validacion regulatoria y supervision medica.
- Idiomas no aplicables; no hay limitaciones de contexto en el sentido de texto.
- El modelo es un port a timm del checkpoint oficial; pueden existir diferencias menores de implementacion respecto al repositorio original.

## Enlaces

- Hugging Face: https://huggingface.co/1aurent/vit_tiny_patch16_224.tinyusfm
- Repositorio original TinyUSFM: https://github.com/MacDunno/TinyUSFM
- Repositorio USFM: https://github.com/openmedlab/USFM
- Paper: https://arxiv.org/abs/2510.19239
- DOI: 10.1109/JBHI.2026.3678309
