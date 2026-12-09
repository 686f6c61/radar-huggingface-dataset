# junnpoet/turnitout-es-v3-onnx-int8

## Resumen

turnitout-es-v3-onnx-int8 es un clasificador binario de texto en castellano disenado para detectar escritura generada por inteligencia artificial en prosa academica. Lo desarrolla el autor independiente junnpoet como parte del proyecto turnitout, una herramienta de codigo abierto para la deteccion local de texto sintetico. El modelo parte de bertin-project/bertin-roberta-base-spanish, un RoBERTa entrenado especificamente para castellano, y se distribuye en formato ONNX cuantizado a INT8, lo que reduce el peso del repositorio a unos 0,1 GB y permite inferencia en CPU sin dependencias de GPU.

El problema que aborda es la verificacion de autoria en entornos academicos: abstracts de SciELO, resumenes de tesis universitarias y otros textos de registro formal donde la deteccion generica de IA falla por el estilo formulaico del genero. El modelo se entrena con abstracts humanos anteriores a 2022 (para evitar contaminacion con texto generado) y con prosa academica sintetica producida por Gemma-2-2B-IT y Llama-3.2-3B-Instruct, lo que le permite calibrar la frontera entre ambos dominios.

Con 0,1 GB de pesos INT8 y una licencia MIT, esta pensado para ejecutarse de forma autonoma o en ensemble con junnpoet/turnitout-es-v4-onnx-int8 dentro de la aplicacion turnitout. Su relevancia actual reside en ofrecer una alternativa local, reproducible y sin coste por inferencia a los detectores comerciales, con metricas de validacion publicadas (ROC-AUC 0,9888 en el conjunto completo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa), exportado a ONNX y cuantizado a INT8 |
| Parametros totales | no disponible (modelo base bertin-roberta-base-spanish; el autor no publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base RoBERTa admite 512 tokens; el autor no lo especifica) |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Castellano (es) |
| Licencia | MIT |
| Formato de pesos | ONNX cuantizado a INT8 |
| Tarea | Clasificacion de texto binaria (humano / IA) |
| Modelo base | bertin-project/bertin-roberta-base-spanish |
| Tamano del repositorio | 0,1 GB |
| Calibracion | Temperatura T = 2,2877 |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base: un encoder RoBERTa adaptado al castellano por el proyecto bertin, con tokenizacion BPE entrenada sobre corpus en espanol. Sobre esa base, el autor aplica un ajuste fino para clasificacion binaria y posteriormente exporta el grafo a ONNX con cuantizacion INT8, lo que reduce el peso y acelera la inferencia en CPU a costa de una perdida de precision que el autor no cuantifica en la model card.

El entrenamiento combina cuatro fuentes de datos: abstracts de SciELO en espanol con pub_year <= 2021 (texto humano, previo a la generalizacion de los LLM), abstracts de tesis universitarias espanolas de Flaglab/academic-knowledge-abstracts-es, el corpus Genaios/iberautextification y danibor/human-vs-ai-spanish-65k. La clase sintetica se genera con Gemma-2-2B-IT y Llama-3.2-3B-Instruct para producir prosa academica en espanol con multiples generadores, lo que busca evitar que el detector se sobreajuste a un unico estilo de LLM. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador de este tipo). La calibracion de probabilidades se realiza con temperature scaling a T = 2,2877.

## Capacidades

- Clasificacion binaria de texto: devuelve una probabilidad calibrada de que un fragmento en castellano haya sido generado por IA.
- Deteccion especializada en registro academico: abstracts, resumenes de tesis y prosa cientifica formal.
- Robustez multi-generador: entrenado contra salidas de Gemma-2 y Llama-3.2, no solo de un unico modelo.
- Inferencia en CPU: el formato ONNX INT8 permite ejecucion sin GPU.
- Integracion en ensemble: disenado para combinarse con turnitout-es-v4-onnx-int8 dentro de la herramienta turnitout.
- Salida calibrada: las probabilidades se ajustan por temperatura, lo que facilita fijar umbrales operativos (por ejemplo, th = 0,90).
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es exclusivamente un clasificador.

## Casos de uso

- Revision de integridad academica en revistas: el modelo puntua abstracts recibidos y marca aquellos con probabilidad alta de generacion sintetica para revision humana, aprovechando su entrenamiento especifico sobre prosa SciELO.
- Filtrado previo en repositorios de tesis: integrado en el flujo de deposito de resumenes de tesis, permite priorizar la revision manual de los casos con P(AI) superior a 0,90, umbral en el que el autor reporta TPR 0,901 y FPR 0,020.
- Ensembles de deteccion: combinado con turnitout-es-v4-onnx-int8 dentro de la aplicacion turnitout, reduce la dependencia de un unico clasificador y mejora la robustez frente a generadores no vistos.
- Despliegue local sin GPU: al pesar 0,1 GB en INT8, puede ejecutarse en portatiles y servidores modestos para clasificar lotes de documentos sin enviar texto a servicios externos, lo que ayuda a cumplir requisitos de privacidad.
- Investigacion sobre deteccion de IA en espanol: sirve como linea base reproducible (licencia MIT, pesos ONNX) para comparar tecnicas de deteccion en dominios academicos hispanohablantes.
- Moderacion de contenidos en plataformas editoriales: clasificacion por lotes de resumenes y articulos enviados, usando la probabilidad calibrada para enrutar casos dudosos a editores humanos.
- Auditoria de corpus: verificacion de que un dataset academico en castellano no contiene texto sintetico antes de usarlo para entrenar otros modelos.

## Benchmarks y rendimiento

Datos de validacion publicados por el autor (calibracion T = 2,2877):

| Conjunto | n | ROC-AUC | TPR a th = 0,90 | FPR a th = 0,90 |
|---|---|---|---|---|
| Validacion completa | 3.337 | 0,9888 | 0,901 | 0,020 |
| Solo espanol academico | 239 | 0,9814 | 0,933 | 0,042 |

Probabilidad media calibrada P(AI) por generador:

| Generador | P(AI) media |
|---|---|
| gemma | 0,952 |
| llama | 0,907 |
| human_thesis_es | 0,089 |
| human_scielo_pre2022 | 0,110 |

No se han publicado resultados comparativos frente a otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo corre en CPU gracias a la exportacion ONNX INT8.
- Memoria RAM estimada: en torno a 0,1-0,3 GB para los pesos y el runtime de ONNX Runtime, segun el lote.
- GPU recomendadas: no necesarias; cualquier GPU compatible con ONNX Runtime (por ejemplo, RTX 4090 o A100) aceleraria el procesamiento por lotes, pero el autor no publica cifras.
- Cabe en cualquier equipo consumer: portatiles, mini-PC y contenedores con poca memoria.
- Opciones de despliegue: ONNX Runtime (Python, C++, etc.) y la propia herramienta turnitout (`uv run turnitout download-models`, `uv run turnitout ui`). No se distribuye en GGUF ni en formato nativo de transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos publicados de otros detectores de texto IA en espanol con los que comparar directamente en la informacion disponible. La unica comparacion documentada por el autor es interna: el modelo esta disenado para funcionar en ensemble con junnpoet/turnitout-es-v4-onnx-int8, del mismo proyecto y autor, sin que se publiquen metricas del ensemble.

| Modelo | Parametros | Contexto | ROC-AUC | Licencia | Formato |
|---|---|---|---|---|---|
| turnitout-es-v3-onnx-int8 | no disponible | no disponible | 0,9888 (val. completa) | MIT | ONNX INT8 |
| turnitout-es-v4-onnx-int8 | no disponible | no disponible | no disponible | no disponible | ONNX INT8 |
| Detectores comerciales | no disponible | no disponible | no disponible | propietaria | API |

## Limitaciones y advertencias

- La deteccion es probabilistica: el propio autor advierte de falsos positivos y falsos negativos, especialmente en prosa academica muy editada o formulaica.
- El modelo esta entrenado solo para castellano y para registro academico; su rendimiento fuera de ese dominio (redes sociales, prensa, texto conversacional) no esta documentado y probablemente sea inferior.
- Los generadores de entrenamiento son Gemma-2-2B-IT y Llama-3.2-3B-Instruct; textos producidos por modelos mas recientes o con estilos muy distintos pueden evadir la deteccion.
- La cuantizacion INT8 puede degradar ligeramente la precision respecto al modelo en punto flotante; el autor no publica la comparacion.
- No se documentan sesgos especificos, pero al entrenarse sobre abstracts SciELO y tesis universitarias puede heredar sesgos de ese corpus (sobrerrepresentacion de determinadas disciplinas, instituciones o estilos de escritura).
- No debe usarse como prueba definitiva de mala conducta academica: el autor indica explicitamente que las puntuaciones son una ayuda a la revision junto con el juicio humano.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin restricciones adicionales documentadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un modelo muy reciente y poco validado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junnpoet/turnitout-es-v3-onnx-int8
- Modelo base: https://huggingface.co/bertin-project/bertin-roberta-base-spanish
- Repositorio del proyecto turnitout: https://github.com/junnpoet/turnitout
- Modelo complementario para ensemble: https://huggingface.co/junnpoet/turnitout-es-v4-onnx-int8
- Dataset SciELO abstracts: https://huggingface.co/datasets/eduagarcia/scielo_abstracts
- Dataset academic-knowledge-abstracts-es: https://huggingface.co/datasets/Flaglab/academic-knowledge-abstracts-es
- Dataset iberautextification: https://huggingface.co/datasets/Genaios/iberautextification
- Dataset human-vs-ai-spanish-65k: https://huggingface.co/datasets/danibor/human-vs-ai-spanish-65k
