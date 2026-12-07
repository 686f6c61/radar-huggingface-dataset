# DeepLearnPhysics/panda-v2-instance.tpcpp-10m_ft_wand-sk-like-1k

## Resumen

Panda V2 es un detector de segmentación de instancias diseñado específicamente para física de partículas, desarrollado por DeepLearnPhysics. Este checkpoint concreto (`panda-v2-instance.tpcpp-10m_ft_wand-sk-like-1k`) parte del encoder `panda-v2.tpcpp-10m`, preentrenado sobre el conjunto TPCpp-10M, y se adapta mediante LoRA (rango 16) junto con la cabeza de segmentación, afinado sobre 1.000 eventos etiquetados del conjunto WAND SK-like. El modelo opera sobre nubes de puntos (point clouds) que representan deposiciones de energía en detectores de tiempo de proyección (TPC), un formato habitual en experimentos de neutrinos y física de altas energías.

El modelo se distribuye con la librería `pimm` (particle imaging models), un framework específico del dominio que gestiona la carga, el preprocesado y el postprocesado de las predicciones. Con 60.122.830 parámetros totales y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a tareas de visión 3D especializada, no a generación de lenguaje. Su relevancia radica en la aplicación de técnicas de aprendizaje fundacional (preentrenamiento a gran escala seguido de transferencia con LoRA) al análisis de datos de detectores de partículas, un área tradicionalmente dominada por algoritmos heurísticos y redes entrenadas desde cero por experimento.

La ficha describe un artefacto de investigación con fecha de creación en noviembre de 2026, asociado al artículo "Panda Diplomacy: Sensor-level Representation Learning across High-Energy and Nuclear Physics" (arXiv:2609.00611). No es un modelo de propósito general: su ámbito es la segmentación de instancias en eventos de física de partículas, y su uso requiere familiaridad con el ecosistema `pimm` y con los formatos de datos de los detectores TPC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector Panda V2 (encoder `panda-v2.tpcpp-10m` + cabeza de segmentación de instancias); arquitectura interna no detallada en la información disponible |
| Parametros totales | 60.122.830 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo sobre nubes de puntos, no sobre secuencias de texto) |
| Tipos de cuantizacion | No disponible; pesos en safetensors (precisión original no especificada) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria | pimm |
| Adaptacion | LoRA rango 16 sobre el encoder, cabeza afinada |
| Dataset de preentrenamiento | DeepLearnPhysics/tpcpp-10m |
| Dataset de afinamiento | DeepLearnPhysics/wand-sk-like (1.000 eventos etiquetados) |
| Tamano del repositorio | 0,2 GB |
| Dominio | Física de partículas, nubes de puntos 3D |

## Arquitectura y entrenamiento

El modelo sigue un esquema de transferencia en dos fases. Primero, el encoder `panda-v2.tpcpp-10m` se preentrena sobre TPCpp-10M, un corpus de gran escala de eventos de detectores TPC. Después, sobre ese encoder congelado se insertan adaptadores LoRA de rango 16 y se afina conjuntamente con la cabeza de segmentación de instancias sobre 1.000 eventos etiquetados del conjunto WAND SK-like. El checkpoint publicado corresponde al mejor checkpoint de validación de la ejecución `panda-v2-wand-n1000-from-sphenix`, y es el que se evalúa sobre el split de test en el artículo asociado.

La arquitectura interna del detector Panda V2 (tipo de backbone, mecanismo de atención, tratamiento de la nube de puntos) no se detalla en la información disponible. La model card menciona explícitamente el uso de FlashAttention como backend de atención por defecto, con la posibilidad de pasar `attention_backend="torch"` en GPUs que no lo soportan, lo que confirma que el encoder emplea mecanismos de atención. El entrenamiento combina preentrenamiento a gran escala con ajuste fino supervisado de bajo rango, una estrategia que reduce el coste de adaptación a nuevos detectores o experimentos manteniendo el conocimiento adquirido en el corpus general.

## Capacidades

- Segmentación de instancias sobre nubes de puntos 3D procedentes de detectores TPC: asigna a cada punto un identificador de instancia, una clase y una confianza.
- Postprocesado integrado que devuelve identificadores de instancia por punto, clases y puntuaciones de confianza.
- Transferencia entre experimentos: el modelo parte de un preentrenamiento genérico (TPCpp-10M) y se adapta a un detector concreto (WAND SK-like) mediante LoRA.
- Inferencia en GPU con backend de atención FlashAttention, con fallback a `torch` en hardware no compatible.
- Integración con el ecosistema `pimm` para carga del modelo, transformadas de evaluación y ejecución.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión 3D especializado.

## Casos de uso

- Reconstrucción de eventos en experimentos de neutrinos: el modelo segmenta las deposiciones de energía en instancias (trazas, cascadas) para su posterior análisis cinemático, aprovechando el preentrenamiento sobre TPCpp-10M para generalizar con pocos eventos etiquetados.
- Análisis de datos del detector WAND SK-like: al estar afinado específicamente sobre 1.000 eventos de este detector, es adecuado para pipelines de producción que procesen datos de ese experimento con la configuración de evaluación del artículo.
- Prototipado rápido de segmentación en nuevos detectores: el esquema encoder preentrenado + LoRA permite adaptar el modelo a un nuevo TPC con un conjunto de etiquetas reducido, siguiendo la receta de transferencia documentada.
- Control de calidad y monitorización de detectores: la segmentación por instancias con confianza por punto permite detectar patrones anómalos en eventos y comparar con simulaciones.
- Investigación en aprendizaje fundacional para física: sirve como referencia reproducible para estudiar la transferencia entre experimentos de altas energías y física nuclear, dado que el checkpoint coincide con el evaluado en el artículo.
- Integración en pipelines de análisis offline: con 60 millones de parámetros y 0,2 GB de pesos, puede desplegarse en nodos de análisis con GPU para procesar lotes de eventos de forma automatizada.
- Docencia y divulgación: ejemplo compacto de aplicación de LoRA y preentrenamiento a dominios científicos no textuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el checkpoint es el mejor de validación y el evaluado en el split de test del artículo arXiv:2609.00611, pero no reproduce las métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 60,1 millones de parámetros en safetensors, los pesos ocupan del orden de 0,12 GB en FP16 y 0,24 GB en FP32; el consumo real depende del tamaño de lote y del número de puntos por evento, no especificado.
- GPU recomendadas: cualquier GPU con soporte de FlashAttention (por ejemplo, A100, H100, RTX 4090) para el backend por defecto; en GPUs sin FlashAttention debe usarse `attention_backend="torch"`.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; la viabilidad depende de la memoria necesaria para las nubes de puntos y los lotes, dato no disponible.
- Opciones de despliegue: librería `pimm` mediante `pimm.from_pretrained`; no se documentan exportaciones a vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| panda-v2-instance.tpcpp-10m_ft_wand-sk-like-1k | 60,1 M | Segmentación de instancias en TPC | No aplica | No disponible | Hugging Face (pimm) |
| panda-v2.tpcpp-10m (encoder base) | No disponible | Representación de nubes de puntos TPC | No aplica | No disponible | Hugging Face |
| Alternativas de segmentación de partículas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de dominio muy específico: no es un modelo de lenguaje ni de propósito general; solo produce segmentación de instancias sobre nubes de puntos de detectores TPC.
- Afinado sobre únicamente 1.000 eventos de WAND SK-like: el rendimiento fuera de la distribución de ese detector o con condiciones distintas puede degradarse.
- Requiere el ecosistema `pimm` y las transformadas de evaluación del archivo `configs/panda/v2/wand-sk-like/instance-panda-v2m1-1a-transfer-lora.py`; un preprocesado distinto puede invalidar las predicciones.
- Licencia no especificada: no puede asumirse su uso comercial sin consultar al autor.
- Sesgos y riesgo de alucinación: no documentados; en este contexto, el riesgo se traduce en instancias mal segmentadas o confianzas sobreestimadas, que deben validarse contra datos reales.
- Sin métricas de benchmarks publicadas en la información disponible: la idoneidad para producción debe verificarse empíricamente.
- Dependencia de FlashAttention para el backend por defecto; en hardware sin soporte hay que cambiar a `attention_backend="torch"`, con posible impacto en rendimiento.
- Fecha de creación y actualización en 2026 y referencia a arXiv:2609.00611: verificar la vigencia y disponibilidad del artículo antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2-instance.tpcpp-10m_ft_wand-sk-like-1k
- Encoder base: https://huggingface.co/DeepLearnPhysics/panda-v2.tpcpp-10m
- Dataset de preentrenamiento: https://huggingface.co/datasets/DeepLearnPhysics/tpcpp-10m
- Dataset de afinamiento: https://huggingface.co/datasets/DeepLearnPhysics/wand-sk-like
- Repositorio pimm: https://github.com/DeepLearnPhysics/particle-imaging-models
- Artículo: https://arxiv.org/abs/2609.00611
