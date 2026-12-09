# ItsnotAilabs/Sovereign-Corporate-Fiscal-Intelligence-v1

## Resumen

Sovereign-Corporate-Fiscal-Intelligence-v1 es un modelo de extraccion de caracteristicas publicado por ItsnotAilabs (ItsNotAI LABS, Dallas, Texas) bajo licencia Apache 2.0. Segun la model card, esta orientado a contabilidad empresarial, fiscalidad e ingenieria financiera, con aplicaciones declaradas en clasificacion de gastos de libro mayor, prevision de flujo de caja a 12 meses y calculos de creditos fiscales estadounidenses (IRC §41, §174, formularios 6765 y 8974). El repositorio declara 6.042.651 elementos de tensor en total, de los cuales 4.762.651 serian parametros entrenables y 1.280.000 corresponderian a un buffer constante de codificacion posicional.

El modelo es un transformer de auto-atencion multi-cabeza implementado en PyTorch, con un checkpoint de 23,08 MB y un tamano de repositorio de 0,7 GB. La model card reporta un entrenamiento de 10 epocas con el optimizador AdamW sobre "datasets de dominio", sin especificar su composicion, numero de tokens ni procedencia. No se documentan la longitud de contexto, los idiomas soportados ni los tipos de cuantizacion.

La relevancia practica es limitada por su escala: con aproximadamente 4,76 millones de parametros entrenables, el modelo es varios ordenes de magnitud menor que los LLM de uso general y no puede sostener generacion de texto abierta. Su interes reside en el nicho declarado (procesamiento de documentos fiscales y contables) y en la trazabilidad explicita del desglose de parametros, aunque las metricas de validacion publicadas (precision 1,0, perdida MSE 0,00171) no vienen acompanadas de descripcion del conjunto de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con auto-atencion multi-cabeza (PyTorch) |
| Parametros totales | 6.042.651 elementos de tensor (4.762.651 entrenables + 1.280.000 de buffer posicional) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de 23,08 MB), libreria pytorch |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de auto-atencion multi-cabeza, segun la model card y las etiquetas del repositorio (`transformer`, `multi-head-attention`, `sovereign-engine`). El pipeline declarado es `feature-extraction`, no `text-generation`, lo que es coherente con el tamano del modelo: produce representaciones vectoriales, no texto. El desglose de parametros es inusualmente explicito: 4.762.651 parametros entrenables y 1.280.000 elementos en el buffer `pos_encoder.pe`, que el autor clasifica como constantes no entrenables de codificacion posicional.

El entrenamiento se realizo con AdamW durante 10 epocas sobre "domain datasets" no especificados. No se documentan el numero de tokens, la composicion del corpus, el uso de RLHF/DPO ni tecnicas de decodificacion especulativa o atencion lineal. La model card incluye una formulacion matematica de dominio (`QRE = QRE_internal + 0.65 × Infra + 0.65 × Contractors`), que parece describir una regla de negocio incorporada al modelo o a su capa de agente, no un mecanismo de aprendizaje. No hay informacion sobre tokenizador, dimensiones de embedding, numero de capas ni cabezas de atencion.

## Capacidades

- Extraccion de caracteristicas (feature extraction) sobre texto financiero y contable, segun el pipeline declarado.
- Clasificacion de gastos de libro mayor y asignacion automatizada de cuentas contables (chart of accounts) en ERP, segun la model card.
- Calculo de creditos fiscales de I+D (IRC §41, formulario 6765) y compensaciones de nomina (formulario 8974), segun la model card.
- Prevision de flujo de caja a 12 meses, declarada como caso de uso.
- Interfaz de agente mediante la clase `SovereignCorporateFiscalIntelligenceAgent` y el metodo `query_knowledge_base`, segun el ejemplo de codigo de la model card.
- Soporte de tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes autonomos: no disponible.
- Capacidades multilingues: no disponibles.
- Vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Clasificacion de asientos contables: el modelo puede generar embeddings de descripciones de gastos y alimentar un clasificador ligero que asigne cuentas del plan contable; su tamano reducido permite ejecutarlo en el mismo proceso que el ERP sin GPU dedicada.
- Prevision de flujo de caja a 12 meses: segun la model card, el modelo incorpora logica de dominio para proyectar flujos; se usaria como componente de un pipeline de tesoreria que consuma series historicas y metadatos de contratos.
- Calculo asistido de creditos fiscales de I+D: para empresas que documentan gastos de investigacion bajo IRC §41, el modelo puede extraer representaciones de las descripciones de proyectos y apoyar la clasificacion de partidas elegibles antes de la revision humana.
- Preprocesamiento en pipelines de auditoria: como extractor de caracteristicas de bajo coste (6,366 ms de latencia declarada) para indexar y agrupar documentos fiscales antes de pasarlos a un LLM mayor.
- Prototipado rapido en entornos con restricciones de hardware: con 23,08 MB de checkpoint, cabe en CPU y en cualquier GPU consumer, lo que facilita pruebas de concepto en equipos de finanzas sin infraestructura de inferencia.
- Filtrado y enrutamiento de consultas internas: el agente `query_knowledge_base` puede usarse como capa de recuperacion sobre una base de conocimiento fiscal propietaria, derivando las consultas complejas a un modelo de mayor capacidad.

## Benchmarks y rendimiento

La model card reporta las siguientes metricas, sin detallar el conjunto de evaluacion ni la metodologia:

| Metrica | Valor declarado |
|---|---|
| Perdida de validacion (MSE) | 0,00171 |
| Precision empirica | 1,0 |
| Latencia de inferencia | 6,366 ms |
| Coincidencia estricta del state dict | 100% PASS |
| Parametros ficticios (dummy) | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los valores de precision 1,0 y MSE 0,00171 deben tratarse con cautela: sin descripcion del dataset de validacion, no son comparables con metricas publicas de otros modelos.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (23,08 MB de pesos mas overhead de activaciones y contexto); en la practica cabe en CPU.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM; el modelo no requiere A100 ni H100. Una RTX 4090 o una T4 son sobredimensionadas para este checkpoint.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna e incluso en GPUs integradas.
- Opciones de despliegue: PyTorch nativo (formato safetensors); vLLM, llama.cpp, Ollama y TGI no estan confirmados como compatibles, dado que el pipeline es feature-extraction y no text-generation.
- Latencia y throughput: 6,366 ms de latencia de inferencia declarada por el autor, sin especificar hardware ni tamano de lote.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de extraccion de caracteristicas especializados en dominio fiscal y contable con este perfil de parametros. Como referencia de escala, los encoders tipo BERT-base (110 M de parametros) o MiniLM (22 M) son ordenes de magnitud mayores; este modelo, con 4,76 M de parametros entrenables, se situa por debajo de los encoders ligeros habituales para NLP.

## Limitaciones y advertencias

- Escala muy reducida: 4,76 M de parametros entrenables limitan severamente la capacidad de representacion; no es un modelo generativo y no debe usarse para producir texto libre.
- Metricas no verificables: la precision declarada de 1,0 y el MSE de 0,00171 carecen de descripcion del conjunto de validacion, por lo que no pueden reproducirse ni compararse.
- Idiomas no documentados: no se especifica si el modelo funciona en castellano; el dominio declarado es la fiscalidad estadounidense (IRS, IRC), lo que sugiere un sesgo hacia normativa y terminologia de EE. UU.
- Riesgo de alucinacion en el agente: la clase `SovereignCorporateFiscalIntelligenceAgent` y el metodo `query_knowledge_base` se documentan sin detallar el mecanismo de recuperacion; en un contexto fiscal, una salida incorrecta puede tener consecuencias legales y economicas.
- Ambito regulatorio limitado: los calculos de formularios 6765 y 8974 y las referencias a IRC §41 y §174 son especificos de la legislacion estadounidense y no son trasladables a la normativa espanola o europea sin reentrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, sin restricciones adicionales declaradas.
- Sin informacion sobre sesgos: no se documentan evaluaciones de sesgo, composicion del dataset de entrenamiento ni procedencia de los datos.
- Repositorio con muy poca traccion: 34 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ItsnotAilabs/Sovereign-Corporate-Fiscal-Intelligence-v1
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
