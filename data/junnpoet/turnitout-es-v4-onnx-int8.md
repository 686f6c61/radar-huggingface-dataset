# junnpoet/turnitout-es-v4-onnx-int8

## Resumen

turnitout-es-v4-onnx-int8 es un clasificador binario de texto en espanol disenado para detectar prosa academica generada por modelos de lenguaje. Lo desarrolla el autor independiente junnpoet como componente del proyecto turnitout, una herramienta de analisis documental. El modelo parte de FacebookAI/xlm-roberta-base (arquitectura transformer encoder con ~278 millones de parametros) y se ha afinado sobre el corpus paralelo HAP-ES, que empareja continuaciones humanas reales con continuaciones generadas por Claude, GPT-5 mini, GPT-6 y Qwen3-14B Instruct.

La relevancia practica del modelo esta en su formato: se distribuye como ONNX cuantizado a INT8, lo que permite inferencia local en CPU sin GPU, con un repositorio de solo 0,3 GB. Esto lo hace util para integrarse en flujos de revision academica o editorial donde no se quiere enviar documentos a servicios en la nube.

El modelo reporta metricas muy altas en su conjunto de validacion (ROC-AUC 0,9976), aunque conviene interpretarlas con cautela dado que el conjunto de evaluacion comparte dominio y fuentes con el de entrenamiento. La licencia MIT facilita su uso comercial y su modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | ~278 millones (heredados de xlm-roberta-base; no se especifica en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (xlm-roberta-base soporta 512 tokens) |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | espanol (es) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8) |
| Tarea | Clasificacion de texto binaria (humano / IA) |
| Tamano del repositorio | 0,3 GB |
| Modelo base | FacebookAI/xlm-roberta-base |
| Dataset de entrenamiento | browndw/human-ai-parallel-corpus-spanish (HAP-ES) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de xlm-roberta-base, un transformer encoder multilingue con atencion bidireccional, adaptado aqui a una cabeza de clasificacion binaria. La salida es una probabilidad calibrada P(AI) que indica la probabilidad de que un fragmento de texto haya sido generado por un modelo de lenguaje. La calibracion se realizo con temperatura T = 2,5493 sobre una particion de validacion agrupada por doc_id para evitar fugas de datos.

El entrenamiento se hizo sobre el corpus HAP-ES (PUCV y Carnegie Mellon University), que empareja continuaciones humanas (chunk_2) con continuaciones generadas por cuatro sistemas: Claude Haiku, GPT-5 mini, GPT-6 y Qwen3-14B Instruct. El enfasis esta en prosa academica de 60 a 160 palabras (categorias acad_*). No se detalla en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de una tarea de clasificacion supervisada, lo habitual seria entrenamiento con perdida de entropia cruzada, pero no se confirma en la informacion disponible.

La innovacion principal no esta en la arquitectura sino en el empaquetado: la exportacion a ONNX con cuantizacion INT8 permite ejecutar el modelo en CPU con latencia baja y sin dependencias de GPU, algo poco frecuente en detectores de texto IA de este tamano.

## Capacidades

- Clasificacion binaria de texto: distingue prosa humana de prosa generada por IA en espanol.
- Deteccion especifica de salidas de Claude, GPT-5 mini, GPT-6 y Qwen3-14B Instruct, segun las fuentes del corpus de entrenamiento.
- Enfasis en registro academico: parrafos de 60 a 160 palabras, tipico de abstracts, introducciones y secciones de articulos.
- Salida de probabilidad calibrada P(AI), apta para umbralizacion configurable (la model card ejemplifica con th = 0,90).
- Inferencia 100% local en CPU, sin llamadas a API.
- Integracion con la CLI turnitout para analisis de documentos PDF por frase.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es exclusivamente un clasificador.

## Casos de uso

- Revision editorial de articulos academicos: el modelo puede puntuar cada parrafo de un manuscrito y marcar los que superen un umbral de P(AI), ayudando al editor a priorizar la revision manual en secciones sospechosas.
- Deteccion de ensayos generados por IA en entornos educativos: integrado en un pipeline que procese entregas en espanol, permite obtener una senal cuantitativa por parrafo sin enviar el texto a terceros, lo que ayuda a cumplir requisitos de privacidad.
- Analisis forense de documentos en espanol: en peritajes o auditorias de contenido, el modelo sirve como una senal mas entre varias, con la ventaja de que la calibracion permite fijar umbrales de sensibilidad segun el coste de falsos positivos.
- Moderacion de contenido en plataformas editoriales: filtrar articulos de opinion o columnas sospechosas de generacion automatica antes de su publicacion, usando la probabilidad calibrada como criterio de derivacion a revision humana.
- Investigacion sobre deteccion de texto IA: al ser un modelo pequeno, MIT y en ONNX, es una linea base reproducible para comparar con otros detectores en espanol o para estudiar sesgos de deteccion por fuente (Claude, GPT, Qwen).
- Integracion en herramientas de escritura: un editor de texto podria mostrar al usuario una estimacion de "cuanto suena a IA" su parrafo, como ayuda de estilo, ejecutando el modelo localmente en el portatil sin GPU.
- Procesamiento por lotes de corpus: al correr en CPU y pesar 0,3 GB, permite clasificar miles de documentos en un servidor sin GPU, por ejemplo para construir un indice de sospecha de generacion IA en un repositorio institucional.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre validacion con particion agrupada por doc_id (libre de fugas) y calibracion con T = 2,5493:

| Conjunto | n | ROC-AUC | TPR (th=0,90) | FPR (th=0,90) |
|---|---|---|---|---|
| Validacion completa | 1.990 | 0,9976 | 0,994 | 0,040 |
| Solo espanol academico | 1.722 | 0,9973 | 0,994 | 0,050 |

Probabilidad calibrada media P(AI) por fuente:

| Fuente | P(AI) media |
|---|---|
| claude_haiku | 0,984 |
| gpt5_mini | 0,983 |
| gpt6_luna | 0,980 |
| qwen3_14b_inst | 0,969 |
| human_chunk2 | 0,069 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es un clasificador y no un generador.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para inferencia en CPU.
- Memoria RAM estimada: en torno a 0,3-0,5 GB para cargar el modelo ONNX INT8 y procesar lotes pequenos.
- GPU recomendadas: no aplica; opcionalmente puede ejecutarse en GPU con runtime ONNX, pero no es el objetivo del empaquetado.
- Cabe en cualquier equipo de consumo: portatiles, mini-PC y servidores sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU), integracion con la CLI turnitout (`uv run turnitout analyze ...`). No se distribuyen pesos en formato GGUF ni safetensors en este repositorio; para llama.cpp u Ollama habria que convertir desde el modelo base, lo cual no esta documentado.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un encoder base de ~278M parametros en INT8, se espera una latencia por parrafo del orden de decenas de milisegundos en CPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| turnitout-es-v4-onnx-int8 | ~278M (xlm-roberta-base) | no disponible (base: 512) | Deteccion IA en espanol academico | MIT | ONNX INT8 |
| Detectores genericos multilingues basados en XLM-R | ~278M | 512 | Deteccion IA multilingue | variable | safetensors / ONNX |
| Clasificadores basados en RoBERTa-large | ~355M | 512 | Deteccion IA en ingles | variable | safetensors |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. La ventaja diferencial de este modelo es su especializacion en espanol academico, su licencia MIT y su empaquetado ONNX INT8 listo para CPU.

## Limitaciones y advertencias

- La deteccion es probabilistica: puede producir falsos positivos y falsos negativos, especialmente en prosa academica muy editada o formulistica, segun advierte el propio autor.
- Las metricas reportadas (ROC-AUC ~0,998) proceden de una validacion sobre el mismo corpus y dominio del entrenamiento; el rendimiento en dominios distintos (prensa, redes sociales, textos legales) no esta documentado.
- El modelo esta entrenado contra cuatro sistemas concretos (Claude, GPT-5 mini, GPT-6, Qwen3-14B Instruct); su capacidad para detectar salidas de otros modelos no se ha evaluado.
- Solo soporta espanol; no hay evidencia de comportamiento en otras lenguas.
- La ventana de contexto efectiva no se declara en la model card; al derivar de xlm-roberta-base, el limite arquitectonico es de 512 tokens, por lo que parrafos mas largos requeriran troceado.
- No debe usarse como prueba definitiva de autoria: la propia model card lo presenta como ayuda a la revision junto al juicio humano.
- Licencia MIT: permite uso comercial y modificacion, pero conviene conservar el aviso de copyright y no hay garantias implicitas de idoneidad.
- Riesgo de sesgo: al entrenarse sobre un corpus academico concreto, puede penalizar estilos de escritura muy estructurados o no nativos que se parezcan a la prosa de los modelos generadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junnpoet/turnitout-es-v4-onnx-int8
- Repositorio del proyecto turnitout: https://github.com/junnpoet/turnitout
- Dataset HAP-ES: https://huggingface.co/datasets/browndw/human-ai-parallel-corpus-spanish
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
