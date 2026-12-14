# MudraForge/law2code-tax-t1-encoder-3.3m

## Resumen

MudraForge Tax T1 Encoder es un codificador de representaciones (encoder) de dominio especifico para lenguaje estatutario fiscal de India y Estados Unidos, desarrollado por MudraForge. No es un modelo generativo: su funcion es producir representaciones contextualizadas de 256 dimensiones por token, que actuan como backbone de la etapa 0 (Stage 0) del sistema law2code, un pipeline que traduce disposiciones legales a codigo. Con 3,41 millones de parametros en el backbone y 4,43 millones en total, es un modelo extremadamente compacto, pensado para ejecutarse en CPU y encadenarse con etapas posteriores mas costosas.

La arquitectura combina cuatro componentes: una CNN sobre bytes UTF-8 (Char-CNN), un hash de subwords de 4 gramos con 8192 cubos, un vector de geometria discursiva de 36 dimensiones por token y un transformer que fusiona todo ello. El entrenamiento se hizo con enmascaramiento saliente (salient MLM) sobre 15.904 documentos estatutarios fiscales, priorizando numeros, porcentajes, referencias cruzadas y operadores deonticos.

Su relevancia practica esta en el nicho: el parsing de texto legal tributario exige sensibilidad a cifras y remisiones normativas que un tokenizador BPE generico diluye. Este encoder se publica con pesos en PyTorch y ONNX (opset 17), licencia Apache 2.0 y un checkpoint de apenas 18,1 MB, lo que facilita su integracion en pipelines de extraccion de obligaciones fiscales sin infraestructura GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder hibrido: Char-CNN + hash de subwords + geometria discursiva (36D) + transformer |
| Parametros totales | 4.433.456 (4,43 M): 3.414.064 de backbone + 1.019.392 de tabla de palabras MLM |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (corpus declarado: disposiciones fiscales de India y EE. UU.) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) y ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo es un encoder no generativo que recibe cinco tensores de entrada: identificadores de vocabulario (`w_ids`), matriz de bytes UTF-8 por token con longitud maxima 30 (`c_mat`), cuatro IDs de hash de subword de 4 gramos sobre 8192 cubos (`sw_ids`), 36 caracteristicas de geometria discursiva y de puntuacion (`g_feat`) y un indice de clausula por token (`c_idx`). La salida son estados ocultos de 256 dimensiones por token. La combinacion de Char-CNN y hash de subwords evita depender de un vocabulario cerrado, algo util en texto legal con variantes ortograficas, cifras y abreviaturas.

El entrenamiento uso el corpus no etiquetado `corpus_2_5m.jsonl` (subconjunto fiscal), con 15.904 documentos estatutarios y 64,7 MB, durante 8.000 pasos de MLM saliente. La innovacion declarada es la ponderacion del enmascaramiento hacia numeros, porcentajes, referencias cruzadas y operadores deonticos, que son precisamente los elementos que determinan la semantica de una obligacion fiscal. No se mencionan fases de RLHF ni DPO, coherente con un objetivo puramente de representacion. No se especifica el numero total de tokens procesados ni la composicion detallada del dataset.

## Capacidades

- Generacion de representaciones contextualizadas de 256 dimensiones por token para texto legal fiscal.
- Parsing de disposiciones estatutarias con atencion preferente a cifras, porcentajes y referencias cruzadas.
- Deteccion implicita de operadores deonticos (obligacion, permiso, prohibicion) gracias al enmascaramiento saliente.
- Codificacion robusta a variaciones ortograficas mediante Char-CNN sobre bytes UTF-8 y hash de subwords.
- Segmentacion por clausulas a traves de la entrada `c_idx`.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso por si mismo.
- No dispone de capacidades de vision ni audio.
- Capacidades multilingues: no disponibles; el corpus declarado cubre India y EE. UU.

## Casos de uso

- Extraccion de obligaciones fiscales: el encoder produce representaciones por token que alimentan un clasificador posterior para etiquetar sujetos, hechos imponibles y plazos en articulos tributarios, aprovechando la ponderacion de numeros y referencias cruzadas.
- Normalizacion de citas normativas: al resaltar referencias cruzadas en el entrenamiento, sirve como etapa previa para resolver remisiones entre articulos de un mismo cuerpo legal.
- Preprocesamiento en pipelines law2code: actua como Stage 0 de bajo coste antes de etapas generativas mas caras, reduciendo el volumen de texto que llega al modelo grande.
- Indexacion semantica de corpus legales: sus embeddings de 256 dimensiones permiten construir busquedas por similitud sobre bases de normativa fiscal sin GPU.
- Deteccion de cifras y tipos impositivos: util para validar que un porcentaje o umbral extraido de un documento coincide con el texto original.
- Despliegue en entornos con recursos limitados: con 18,1 MB en PyTorch y 13,73 MB en ONNX, cabe en dispositivos edge o en contenedores sin acelerador, por ejemplo para preprocesar documentos en un servicio de cumplimiento normativo.
- Filtrado y deduplicacion de corpus legales: las representaciones permiten agrupar fragmentos estatutarios casi identicos antes de un entrenamiento mayor.

## Benchmarks y rendimiento

Solo se han publicado metricas internas de entrenamiento, no evaluaciones comparativas estandar.

| Metrica | Valor |
|---|---|
| Pasos de entrenamiento | 8.000 |
| Perdida MLM final | 0,7644 |
| Perplejidad (PPL) | 2,15 |
| Precision top-1 de token | 80,27 % |
| Precision top-5 de token | 94,03 % |
| Diferencia maxima CPU en ONNX Runtime | 2,62e-06 |

No se han publicado resultados en MMLU, HumanEval, GSM8K ni en tareas de evaluacion legal estandar.

## Requisitos de hardware

- VRAM: no aplica en la practica; el checkpoint completo ocupa 18,1 MB en PyTorch y 13,73 MB en ONNX, por lo que la inferencia cabe en memoria de sistema.
- GPU recomendadas: ninguna especifica; el modelo esta pensado para CPU. Cualquier GPU consumer (por ejemplo, una RTX 3060 o superior) lo ejecutaria con holgura, pero no aporta ventaja significativa.
- Cabe en cualquier GPU consumer y en CPU de un solo nucleo para lotes pequenos.
- Opciones de despliegue: PyTorch nativo y ONNX Runtime (opset 17, verificado en CPU). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, coherente con un encoder no generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formatos |
|---|---|---|---|---|---|
| MudraForge Tax T1 Encoder | 4,43 M | no disponible | Fiscal India/EE. UU. | Apache 2.0 | PyTorch, ONNX |
| Legal-BERT | no disponible en la informacion | no disponible | Legal general | no disponible | no disponible |
| Modelos encoder legales genericos | no disponible | no disponible | Legal general | no disponible | no disponible |

No se dispone de datos verificados de benchmarks ni de especificaciones de los modelos alternativos en la informacion proporcionada; la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Modelo de representacion, no generativo: no puede responder preguntas ni producir texto por si solo.
- Entrenado exclusivamente en un subconjunto fiscal de India y EE. UU.; su comportamiento fuera de ese dominio no esta documentado.
- Las metricas publicadas son de entrenamiento interno (perdida MLM, precision de token), no de tareas downstream, por lo que no garantizan calidad en extraccion o clasificacion reales.
- Riesgo de sobreajuste al estilo de redaccion del corpus de 15.904 documentos; la generalizacion a otras jurisdicciones o reformas posteriores es desconocida.
- No se documentan sesgos; al tratar normativa fiscal, puede heredar sesgos de representacion de jurisdicciones o sectores sobrerrepresentados en el corpus.
- La longitud de contexto no esta publicada, lo que impide planificar el troceado de documentos largos con precision.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre exactitud legal; no debe usarse como asesoramiento fiscal sin validacion humana.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MudraForge/law2code-tax-t1-encoder-3.3m
- Demo law2code (Space): https://huggingface.co/spaces/yamero999/law2code
- Dataset del corpus: https://huggingface.co/datasets/MudraForge/law2code-corporate-f1-corpus
