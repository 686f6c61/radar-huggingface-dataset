# elajeff/greek-pii-redactor-ner-onnx

## Resumen

greek-pii-redactor-ner-onnx es la version cuantizada y exportada a ONNX del modelo de reconocimiento de entidades nombradas (NER) elajeff/greek-pii-redactor-ner, desarrollado por elajeff. Su funcion es detectar y etiquetar datos de identidad personal (PII) en texto en griego moderno, de modo que puedan redactarse antes de almacenar, publicar o procesar documentos. El modelo base es un transformer de la familia XLM-RoBERTa afinado para token classification; esta variante lo empaqueta en un unico fichero ONNX de 561 MB que se ejecuta en CPU sin necesidad de PyTorch.

La relevancia de esta version reside en el despliegue: al eliminar la dependencia de PyTorch y reducir el peso de 2,1 GB a 561 MB, permite integrar la redaccion de PII en entornos sin GPU, contenedores ligeros o pipelines de procesamiento por lotes. La cuantizacion usa cuantizacion dinamica de ONNX Runtime con `reduce_range=True` (pesos de 7 bits) para evitar la saturacion de los pesos de 8 bits en CPUs x86 sin extensiones VNNI.

El modelo esta especializado exclusivamente en griego (`el`) y se distribuye bajo licencia MIT. No es un modelo generativo: solo realiza etiquetado de tokens sobre entidades como nombres de persona, y su evaluacion publicada se centra en la deteccion exacta de nombres propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa) para token classification, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion dinamica de ONNX Runtime con pesos de 7 bits (`reduce_range=True`) |
| Idiomas soportados | Griego moderno (`el`) |
| Licencia | MIT |
| Formato de pesos | ONNX (fichero unico de 561 MB) |

## Arquitectura y entrenamiento

El modelo base es un XLM-RoBERTa afinado para token classification con la tarea NER orientada a PII en griego. Esta variante ONNX se genera mediante el script `eval/onnx_tagger.py` del repositorio del proyecto, que exporta los pesos de PyTorch a ONNX y aplica cuantizacion dinamica con ONNX Runtime. El autor indica que uso `reduce_range=True` para limitar los pesos a 7 bits, ya que los pesos de 8 bits pueden saturarse en CPUs x86 sin VNNI y perder precision.

Los detalles de composicion del dataset de entrenamiento, numero de tokens y posible uso de RLHF o DPO no se recogen en la informacion disponible; el autor remite a la pagina del modelo PyTorch original para los datos de entrenamiento, limites y nota de licencia. La evaluacion publicada se limita a la deteccion de nombres de persona con coincidencia exacta de span.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en texto griego, orientado a la identificacion de datos de identidad personal.
- Deteccion y etiquetado de nombres de persona con metricas de precision y recall publicadas.
- Redaccion de PII en documentos de texto mediante la herramienta `greek-pii-redactor` (version 0.3.0 o posterior).
- Ejecucion en CPU sin PyTorch, gracias al formato ONNX.
- Procesamiento por lotes en pipelines de redaccion automatizada.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo discriminativo de etiquetado de tokens.
- Capacidad multilingue limitada al griego; no se documentan otros idiomas.

## Casos de uso

- Redaccion de documentos legales en griego: el modelo detecta nombres de persona en contratos, expedientes o resoluciones antes de su publicacion o archivo, reduciendo el riesgo de exposicion de PII.
- Anonimizacion de historiales clinicos: se puede aplicar sobre notas medicas en griego para eliminar identificadores de pacientes antes de compartir datos con investigadores.
- Cumplimiento del RGPD en administraciones publicas griegas: integrado en flujos de tratamiento documental para localizar y enmascarar datos personales en comunicaciones y formularios.
- Preprocesamiento de corpus para investigacion en PLN: permite limpiar conjuntos de datos griegos de nombres propios antes de entrenar otros modelos o de liberar datasets.
- Despliegue en contenedores ligeros sin GPU: al ejecutarse en CPU con un unico fichero ONNX, encaja en servicios serverless o entornos con recursos limitados donde no es viable cargar PyTorch.
- Moderacion y publicacion de contenido en foros o plataformas griegas: deteccion de nombres en textos enviados por usuarios para su redaccion automatica antes de mostrarlos publicamente.
- Pipeline de ingestion documental por lotes: procesamiento de grandes volumenes de texto griego con la CLI `greek-pii-redactor` en servidores sin aceleracion hardware.

## Benchmarks y rendimiento

Precision y recall de coincidencia exacta de span para nombres de persona, en CPU, comparando esta version ONNX con el modelo PyTorch original (2,1 GB):

| Conjunto de prueba | Este modelo (precision / recall) | Modelo PyTorch (precision / recall) |
|---|---|---|
| WikiANN `el` test, 2000 frases, 894 nombres | 0,920 / 0,941 | 0,922 / 0,941 |
| elNER4 test, 2000 frases, 1012 nombres | 0,960 / 0,971 | 0,957 / 0,970 |
| Universal NER Greek, 2521 frases, 509 nombres | 0,913 / 0,910 | 0,916 / 0,916 |
| Universal NER, mismas frases en minusculas | 0,898 / 0,898 | 0,900 / 0,916 |

Las puntuaciones son practicamente equivalentes en texto con mayusculas y minusculas originales. En texto convertido a minusculas, la version ONNX pierde mas nombres que el modelo PyTorch (recall 0,898 frente a 0,916). El autor senala que el modelo no se entreno con Universal NER y que solo lo evaluo en una CPU con VNNI.

## Requisitos de hardware

- Inferencia en CPU sin necesidad de GPU; el fichero ONNX ocupa 561 MB en disco y se carga en memoria para ejecucion.
- No requiere PyTorch instalado; basta con ONNX Runtime y la herramienta `greek-pii-redactor[onnx]` 0.3.0 o posterior.
- VRAM estimada: no aplica (ejecucion en CPU). El consumo de RAM no se documenta en la informacion disponible.
- GPUs recomendadas: no aplica para esta variante; el modelo esta pensado para CPU.
- Cabe en cualquier maquina de consumo, incluidos portatiles y contenedores, al no necesitar acelerador.
- Opciones de despliegue: ONNX Runtime y la CLI `greek-pii-redactor` con el flag `--model-dir`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo indica que evaluo el modelo en una CPU con VNNI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (recall en WikiANN el) | Licencia | Formato |
|---|---|---|---|---|---|
| greek-pii-redactor-ner-onnx (este modelo) | no disponible | no disponible | 0,941 | MIT | ONNX (561 MB) |
| greek-pii-redactor-ner (modelo base PyTorch) | no disponible | no disponible | 0,941 | MIT | PyTorch (2,1 GB) |

No se dispone de informacion sobre otros modelos comparables de NER para PII en griego en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo soporta griego moderno; no se ha validado para otros idiomas.
- La evaluacion publicada se limita a nombres de persona con coincidencia exacta de span; no se documentan metricas para otras categorias de PII (direcciones, telefonos, identificadores fiscales, etc.).
- Perdida de recall en texto convertido a minusculas: 0,898 frente a 0,916 del modelo PyTorch en Universal NER.
- La cuantizacion a 7 bits puede introducir diferencias de precision frente al modelo original en dominios no evaluados.
- Riesgo de falsos negativos y falsos positivos inherente a cualquier sistema NER; no debe usarse como unico mecanismo de cumplimiento normativo sin revision humana.
- No se documentan sesgos especificos del modelo en la informacion disponible.
- Licencia MIT, que permite uso comercial y modificacion, pero el autor remite a la pagina del modelo PyTorch para una nota de licencia adicional que no se detalla aqui.
- Al ser un modelo discriminativo, no genera texto ni justifica sus decisiones; la trazabilidad de la redaccion depende de la herramienta que lo envuelve.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elajeff/greek-pii-redactor-ner-onnx
- Modelo base PyTorch: https://huggingface.co/elajeff/greek-pii-redactor-ner
- Repositorio del proyecto: https://github.com/elajeff/greek-pii-redactor
