# jasonfieldkit/commit-type-classifier

## Resumen

`jasonfieldkit/commit-type-classifier` es una herramienta experimental de clasificacion de mensajes de commit de Git, publicada en Hugging Face por el usuario `jasonfieldkit`. Recibe la linea de asunto de un commit y estima si corresponde a un cambio de tipo `fix`, `feature` o `docs`, devolviendo tambien una probabilidad asociada. No es una red neuronal ni un transformer: se trata de un clasificador Naive Bayes multinomial sobre bolsa de palabras, lo bastante pequeno como para abrirse en un editor de texto y ejecutarse con Python estandar sin dependencias externas.

El interes practico del modelo es acotado pero claro: repositorios que nunca adoptaron una convencion de mensajes de commit necesitan generar notas de version y clasificar cientos de lineas de asunto a mano resulta tedioso. Este clasificador ofrece un borrador inicial que despues se corrige manualmente. Ademas, sirve como ejemplo didactico compacto de como se construye un clasificador de texto, ya que todos sus parametros (priors y pesos de palabras) estan visibles en un unico fichero `model.json`.

El repositorio incluye `predict.py` (predictor por linea de comandos), `model.json` (priors y pesos) y `train_data.tsv` (conjunto de datos sintetico completo con su particion train/test). No se dispone de informacion sobre arquitectura de red, numero de parametros en el sentido habitual de un modelo de lenguaje, ni contexto, porque no aplica a este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Naive Bayes multinomial sobre bolsa de palabras (bag of words) |
| Parametros totales | No disponible en terminos de peso de red; el modelo almacena priors y pesos de palabra en `model.json` (vocabulario de 94 palabras tras suavizado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa la linea de asunto del commit como una secuencia de tokens de letras en minusculas |
| Tipos de cuantizacion | No disponible; no se emplea cuantizacion (pesos en JSON de texto plano) |
| Idiomas soportados | No disponible; el entrenamiento es sintetico y en ingles |
| Licencia | No disponible |
| Formato de pesos | JSON (`model.json`); el repositorio incluye ademas `predict.py` y `train_data.tsv` |

## Arquitectura y entrenamiento

El modelo es un clasificador Naive Bayes multinomial clasico sobre bolsa de palabras. Los tokens se obtienen como secuencias en minusculas de letras. El suavizado aplicado es add-one sobre un vocabulario de 94 palabras. No hay capas, atencion, embeddings aprendidos ni fases de preentrenamiento o ajuste fino: los unicos parametros son las probabilidades a priori de cada clase y los pesos de cada palabra por clase, almacenados en `model.json`.

El entrenamiento utiliza exclusivamente texto sintetico. Se escribieron nueve plantillas para cada una de las tres clases (`fix`, `feature`, `docs`) y se rellenaron con un area de una aplicacion imaginaria (por ejemplo, busqueda o facturacion) y un objeto (por ejemplo, un formulario o un endpoint). Tras eliminar duplicados quedaron 526 mensajes unicos, de los cuales 420 se asignaron aleatoriamente a entrenamiento y 106 a test. No se empleo historial real de ningun repositorio. No hubo RLHF, DPO ni ninguna tecnica de ajuste por preferencias.

La evaluacion reportada por el autor es la siguiente: 97 % de acierto en la particion de test aleatoria, pero el propio autor advierte que esas lineas comparten plantillas con el entrenamiento. En una prueba mas dura, excluyendo dos plantillas completas de cada clase del entrenamiento, el acierto sobre 102 mensajes no familiares cayo al 37 %, apenas por encima del 33 % esperable por azar. Sobre diez mensajes escritos a mano por la misma persona que redacto las plantillas, acerto ocho.

## Capacidades

- Clasificacion de lineas de asunto de commit en tres etiquetas: `fix`, `feature` y `docs`.
- Devolucion de una probabilidad asociada a cada prediccion, aunque el autor advierte que las probabilidades tienden a los extremos y no estan calibradas.
- Etiqueta `unknown` cuando ninguna palabra del mensaje pertenece al vocabulario conocido.
- Ejecucion por linea de comandos mediante `predict.py`, con salida en formato separado por tabuladores (tipo, probabilidad, mensaje).
- Uso programatico desde Python mediante `from predict import predict`, tal como muestra el ejemplo de la model card para clasificar el historial de un repositorio con `git log`.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni capacidades multilingues, ni vision, ni audio, ni modo de pensamiento.

## Casos de uso

- Borrador de notas de version: el modelo clasifica las lineas de asunto de los ultimos N commits de un repositorio y las agrupa en tres pilas (`fix`, `feature`, `docs`) para que el mantenedor corrija y publique un changelog inicial, tal como propone el ejemplo de la model card con `git log -100 --format=%s`.
- Clasificacion rapida de historial heredado: en repositorios que nunca adoptaron convenciones, permite ordenar cientos de asuntos de commit en segundos usando el script de Python incluido, reduciendo el trabajo manual a una revision posterior.
- Ejemplo didactico de clasificador de texto: al estar todos los parametros en `model.json` y el codigo en un unico `predict.py`, sirve para explicar en clase o en documentacion interna como funciona un Naive Bayes multinomial, el suavizado add-one y la extraccion de tokens.
- Filtrado previo en pipelines de analisis de repositorios: como paso barato antes de un analisis mas costoso, se pueden separar asuntos que probablemente sean `docs` de los que probablemente sean cambios funcionales, marcando los dudosos para revision humana.
- Prototipado de herramientas de mineria de codigo: investigadores que necesitan una linea base trivial para comparar clasificadores de mensajes de commit pueden usar este modelo como referencia.
- Deteccion de commits sin convencion: al devolver `unknown` cuando no reconoce ninguna palabra, el script puede senalar asuntos que no encajan en ninguna de las tres categorias y que probablemente requieran atencion manual o una etiqueta adicional.

## Benchmarks y rendimiento

| Prueba | Tamano | Acierto |
|---|---|---|
| Test aleatorio (mismas plantillas que entrenamiento) | 106 mensajes | 97 % |
| Test con dos plantillas por clase excluidas del entrenamiento | 102 mensajes | 37 % |
| Mensajes escritos a mano por el autor de las plantillas | 10 mensajes | 8 de 10 (80 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo. Los datos anteriores son los unicos reportados en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo no usa GPU ni aceleracion por hardware.
- GPU recomendadas: ninguna; se ejecuta en CPU con Python 3 estandar.
- Cabe en cualquier maquina, incluidos portatiles modestos y entornos sin GPU, porque el unico coste es cargar un JSON pequeno en memoria.
- Opciones de despliegue: ejecucion directa con `python3 predict.py "mensaje"` o importacion como modulo (`from predict import predict`). No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles de forma explicita; por la naturaleza del modelo (bolsa de palabras y multiplicacion de pesos sobre un vocabulario de 94 palabras), la inferencia por mensaje es del orden de microsegundos a milisegundos en CPU, aunque el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jasonfieldkit/commit-type-classifier | Naive Bayes multinomial (bolsa de palabras) | No disponible (vocabulario de 94 palabras) | No aplica | 97 % en test aleatorio; 37 % fuera de plantilla | No disponible | Hugging Face |
| Modelos de lenguaje pequenos ajustados para clasificacion de commits | Transformer | No disponible | No disponible | No disponible | No disponible | No disponible |
| Clasificadores basados en reglas o coincidencia de prefijos (`feat:`, `fix:`) | Reglas | No aplica | No aplica | No disponible | No aplica | Implementacion propia |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa con otros modelos queda como no disponible. El propio autor senala que, si el proyecto ya usa prefijos convencionales como `feat:`, una simple coincidencia de cadenas superara a este modelo.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintetico: no se uso historial real de ningun repositorio, por lo que la distribucion de mensajes puede diferir mucho de la de un proyecto real.
- Riesgo alto de sobreajuste a plantillas: el 97 % en test aleatorio cae al 37 % cuando se excluyen plantillas del entrenamiento, apenas por encima del azar (33 %).
- Los asuntos de commit son cortos, por lo que una sola palabra enganosa puede decidir la prediccion; por ejemplo, `fix` suele arrastrar el mensaje hacia la clase `fix` aunque solo haya cambiado documentacion.
- No existe clase para refactorizacion, tests, builds ni actualizaciones de dependencias; esos commits se fuerzan a una de las tres categorias disponibles.
- Los prefijos convencionales como `feat:` no se tratan de forma especial.
- Las probabilidades devueltas tienden a los extremos y no estan calibradas; deben usarse para priorizar revisiones, no como medida de certeza.
- El idioma de entrenamiento es el ingles; no hay informacion sobre soporte de otros idiomas.
- Licencia no disponible: no se puede confirmar si su uso comercial esta permitido.
- Estado experimental, proporcionado tal cual y posiblemente de vida corta, segun el propio autor.
- Para mejorar el modelo, el autor recomienda etiquetar unos cientos de asuntos del repositorio propio y reentrenar con ellos, ya que cada equipo escribe commits con habitos propios.

## Enlaces

- Hugging Face: https://huggingface.co/jasonfieldkit/commit-type-classifier
- Repositorio de ficheros incluidos en el modelo: `predict.py`, `model.json`, `train_data.tsv` (accesibles desde la pagina de Hugging Face)
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos distintos de la propia pagina del modelo.
