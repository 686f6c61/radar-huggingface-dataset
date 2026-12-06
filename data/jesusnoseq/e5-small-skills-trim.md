# jesusnoseq/e5-small-skills-trim

## Resumen

E5 Small Skills Trim es una variante cuantizada y recortada del modelo de embeddings jesusnoseq/e5-small-skills, desarrollado por el usuario independiente jesusnoseq. Se trata de un modelo de similitud semántica especializado en el emparejamiento de competencias profesionales (skill matching) en inglés y español, construido sobre Multilingual E5 Small de Microsoft. La versión Trim reduce el vocabulario de aproximadamente 250.000 a 99.923 tokens, lo que permite comprimir el fichero ONNX INT8 de 118,3 MB a 60,7 MB, pensado para inferencia en CPU.

El modelo genera embeddings de 384 dimensiones y trunca las entradas a 64 tokens, incluyendo prefijos y tokens especiales. Su propósito es servir como motor de recuperación semántica en aplicaciones de recursos humanos y clasificación de competencias basadas en la taxonomía ESCO de la Comisión Europea, no como un modelo generativo. Es relevante por su reducido coste computacional y su licencia MIT, que facilita su integración en pipelines de producción sin dependencia de GPU.

La arquitectura subyacente es un transformer BERT pequeño (heredero de E5 Small), exportado únicamente en formato ONNX con cuantización INT8 optimizada para instrucciones AVX-512 VNNI en procesadores x86. El recorte de vocabulario renumera los IDs de token, por lo que es obligatorio usar el tokenizador de este repositorio y no el del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (E5 Small), exportado a ONNX |
| Parametros totales | no disponible (modelo base E5 Small, ~33M habituales, no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (incluyendo prefijos y tokens especiales) |
| Tipos de cuantizacion | INT8 (ONNX, objetivo AVX-512 VNNI) |
| Idiomas soportados | ingles, espanol |
| Licencia | MIT (el modelo; los datos ESCO tienen sus propias condiciones) |
| Formato de pesos | ONNX (model_qint8_avx512_vnni.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia E5 Small, afinado originalmente por jesusnoseq a partir de intfloat/multilingual-e5-small usando ejemplos derivados en parte de la taxonomia ESCO v1.2.1 en ingles y espanol. Esta version Trim aplica dos transformaciones sobre el modelo base: una reduccion del vocabulario (de ~250.000 a 99.923 tokens, con renumeracion de IDs) y una exportacion a ONNX con cuantizacion INT8 orientada a CPU x86 con AVX-512 VNNI. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO, ya que se trata de un modelo de embeddings y no generativo.

La innovacion principal es el recorte de vocabulario guiado por los textos ESCO, que reduce el tamano del artefacto sin degradar las metricas reportadas en los conjuntos evaluados. El modelo produce embeddings normalizables de 384 dimensiones y emplea el prefijo "query: " en ambas entradas para puntuacion simetrica. La exportacion ONNX esta pensada para ejecutarse con el proveedor CPUExecutionProvider de ONNX Runtime.

## Capacidades

- Generacion de embeddings de similitud semantica entre textos (sentence-similarity), con salida de 384 dimensiones.
- Emparejamiento de competencias profesionales en ingles y espanol (skill matching) sobre la taxonomia ESCO.
- Deteccion de alias y variantes lexicas (por ejemplo, "k8s" frente a "Kubernetes") y de terminos visualmente parecidos pero distintos (por ejemplo, "Java" frente a "JavaScript").
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Soporte de cuantizacion INT8 con instrucciones AVX-512 VNNI.
- No soporta generacion de texto, tool calling, agentes, vision ni audio; es exclusivamente un modelo de representacion.
- Capacidades multilingues limitadas a ingles y espanol.

## Casos de uso

- Emparejamiento de candidatos y ofertas por competencias: el modelo permite calcular similitud entre la descripcion de una vacante y las competencias de un curriculum, usando embeddings de 384 dimensiones y contexto de 64 tokens por fragmento para procesar listas de skills.
- Normalizacion de taxonomias de competencias: mapear terminos libres de ofertas de empleo a entradas ESCO mediante similitud coseno, aprovechando la deteccion de alias ("k8s" frente a "Kubernetes").
- Busqueda semantica en portales de empleo: indexar competencias y consultas en un motor vectorial y recuperar las mas cercanas, con inferencia en CPU que abarata el coste por consulta.
- Deduplicacion de listados de skills: detectar entradas redundantes o variantes ortograficas en bases de datos de competencias antes de consolidarlas.
- Clasificacion de curriculos en categorias profesionales: generar embeddings de los apartados de experiencia y compararlos con prototipos de cada categoria ESCO para etiquetado asistido.
- Sistemas de recomendacion de formacion: sugerir cursos o certificaciones cuya descripcion de competencias sea semanticamente proxima al perfil del usuario.
- Filtrado previo en pipelines de RRHH con revisión humana: el modelo esta pensado para "surface possible skill evidence for human review", no para cribar o clasificar candidatos de forma automatica.

## Benchmarks y rendimiento

La model card reporta que las versiones Trim y de vocabulario completo coinciden en las metricas simetricas de los cinco conjuntos evaluados en la model card original. El dato concreto disponible es:

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| Test de vocabulario no visto (25 pares, no usado para ajuste) | ROC AUC | 0,907 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generativos, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para CPU.
- Tamano en disco: fichero ONNX INT8 de 60,7 MB mas tokenizador de 6,8 MB (repositorio de ~0,1 GB).
- GPU recomendadas: no aplica; opcionalmente cualquier GPU compatible con ONNX Runtime, pero el objetivo declarado es CPU x86 con AVX-512 VNNI.
- Cabe en cualquier consumer GPU y en practicamente cualquier CPU moderna; el rendimiento optimo requiere AVX-512 VNNI.
- Opciones de despliegue: sentence-transformers con backend ONNX (version >= 5.7), ONNX Runtime con CPUExecutionProvider; compatible con text-embeddings-inference y endpoints segun los tags.
- Latencia y throughput: no disponibles en la informacion proporcionada; se recomienda batch_size=1 para evitar puntuaciones INT8 dependientes del lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| jesusnoseq/e5-small-skills-trim | no disponible (~E5 Small) | 64 tokens | en, es | MIT | ONNX INT8 |
| jesusnoseq/e5-small-skills (base) | no disponible (~E5 Small) | no disponible | en, es | MIT | safetensors/ONNX (no confirmado) |
| intfloat/multilingual-e5-small | no disponible (~E5 Small) | 512 tokens (tipico E5, no confirmado en la informacion) | multilingue | MIT | safetensors, ONNX |
| Modelos de embeddings multilingues genericos (p. ej. familia E5) | variable | variable | multilingue | variable | variable |

La ventaja del modelo Trim frente a su base es el menor tamano (60,7 MB frente a 118,3 MB en INT8) y la orientacion a CPU; su limitacion frente a alternativas multilingues es la cobertura restringida a ingles y espanol y el truncado a 64 tokens.

## Limitaciones y advertencias

- El truncado a 64 tokens limita la cantidad de texto procesable por entrada; textos largos deben fragmentarse.
- El recorte de vocabulario puede tokenizar de forma distinta textos en otros alfabetos o con caracteres poco comunes; para cobertura fuera de ingles y espanol debe usarse el modelo de vocabulario completo.
- Es obligatorio emplear el tokenizador de este repositorio, ya que el recorte renumera los IDs de token.
- Las puntuaciones pueden variar segun el batch; se recomienda batch_size=1 para resultados INT8 estables.
- Riesgo de falsos positivos en terminos visualmente parecidos (por ejemplo, "Java" y "JavaScript"); conviene revisar los umbrales de similitud.
- El modelo no debe usarse para cribar o clasificar candidatos de forma automatica; sus puntuaciones estan pensadas para revision humana.
- La licencia MIT cubre el modelo, no los datos fuente ESCO, que tienen sus propias condiciones de reutilizacion.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Sesgos conocidos: no documentados en la informacion disponible; al derivarse de datos ESCO, puede heredar sesgos de esa taxonomia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jesusnoseq/e5-small-skills-trim
- Modelo base (E5 Small Skills): https://huggingface.co/jesusnoseq/e5-small-skills
- Modelo original Multilingual E5 Small: https://huggingface.co/intfloat/multilingual-e5-small
- Taxonomia ESCO de la Comision Europea: https://esco.ec.europa.eu/en
- Condiciones de reutilizacion de ESCO: https://esco.ec.europa.eu/en/about-esco/faq
