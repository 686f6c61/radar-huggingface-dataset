# marcioklepacz/rosetta-cars

## Resumen

Rosetta Cars es un clasificador de vehiculos que mapea atributos procedentes de feeds del sector automotriz brasileno a clases del catalogo KBB en su instantanea de diciembre de 2026. Lo desarrolla marcioklepacz (proyecto Comparacar) y combina caracteristicas TF-IDF de caracteres y palabras con un perceptron multicapa implementado en PyTorch. Cada prediccion devuelve un class ID resoluble a vehiculo, version (trim) y version de catalogo por ano modelo.

El modelo resuelve un problema de normalizacion de datos: unir descripciones heterogeneas de vehiculos de distintos feeds con entradas canonicas de catalogo. Segun la model card, la version publicada (artefacto de W&B `comparacar/rosetta-cars/model-n62j6sif:v0`) alcanza un 94,86 % de precision top-1 sobre una particion de validacion aleatoria de ejemplos sinteticos, si bien el rendimiento en anuncios reales y formatos de feed no vistos no esta establecido.

Es relevante por su enfoque ligero y reproducible: no es un LLM, sino un pipeline clasico (TF-IDF + MLP) empaquetado con vectorizador joblib, pesos PyTorch, un catalogo JSONL y un playground en Streamlit. El repositorio ocupa 0,8 GB y no declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) en PyTorch sobre caracteristicas TF-IDF de caracteres y palabras |
| Parametros totales | No disponible (depende del tamano del vocabulario y del numero de clases del catalogo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de clasificacion, no generativo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el ejemplo de la model card usa atributos en portugues/ingles: marca, modelo, ano) |
| Licencia | No disponible |
| Formato de pesos | `checkpoint.pt` (PyTorch `state_dict`), `vectorizer.joblib` (scikit-learn/joblib) y `kbb_classes.jsonl` (catalogo de clases) |

## Arquitectura y entrenamiento

La arquitectura es un MLP de PyTorch que recibe como entrada un vector disperso TF-IDF (convertido a denso con `features.toarray()` y a `float32`) generado por un vectorizador de scikit-learn con caracteristicas de caracteres y palabras. El numero de clases de salida se infiere del tensor `net.5.weight`, es decir, la ultima capa del MLP. La salida se pasa por softmax y se devuelven los k mejores class IDs, que se resuelven contra el catalogo `kbb_classes.jsonl`.

El entrenamiento se realizo sobre ejemplos sinteticos de feeds, segun la model card. El catalogo incluye una clase `AMBIGUOUS` para entradas que no permiten identificar de forma fiable una unica clase de vehiculo. La configuracion completa de entrenamiento y el codigo fuente estan en el repositorio de GitHub del proyecto. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador). Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, al no ser un modelo de lenguaje.

## Capacidades

- Clasificacion de vehiculos a partir de atributos de feed (marca, modelo, ano modelo y campos equivalentes) hacia class IDs de catalogo KBB.
- Resolucion de cada prediccion a vehiculo, version (trim) y version de catalogo por ano modelo mediante `kbb_classes.jsonl`.
- Salida top-k con puntuaciones de probabilidad (softmax) para permitir umbrales de confianza.
- Clase especial `AMBIGUOUS` para entradas que no identifican una unica clase.
- Extraccion de caracteristicas TF-IDF de caracteres y palabras, robusta a variaciones tipograficas en los nombres de vehiculos.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.
- Multilingue: no disponible como capacidad declarada; los ejemplos de la model card usan atributos del sector automotriz brasileno.

## Casos de uso

- Normalizacion de inventario de concesionarios: clasificar filas de feeds de anuncios a class IDs canonicos del catalogo KBB para unificar inventarios entre fuentes, usando el top-k con umbral de confianza y la clase `AMBIGUOUS` para revision manual.
- Integracion en pipelines ETL de comparadores de precios: el modelo resuelve version y trim por ano modelo, lo que permite agrupar ofertas comparables antes de calcular precios de referencia.
- Enriquecimiento de bases de datos de vehiculos usados: mapear descripciones libres de anuncios a entradas de catalogo para completar campos faltantes de vehiculo y version.
- Validacion de calidad de feeds: detectar filas que no encajan en ninguna clase conocida (`AMBIGUOUS`) y enviarlas a revision antes de publicarlas.
- Clasificacion por lotes en CPU: al ser un MLP sobre TF-IDF, el coste de inferencia es bajo y permite procesar catalogos completos sin GPU, por ejemplo en tareas nocturnas.
- Demo interactiva para equipos de producto: el playground de Streamlit permite probar entradas concretas y visualizar los class IDs resultantes antes de integrar el modelo en produccion.
- Versionado de catalogo: al fijar la instantanea de diciembre de 2026 y el vectorizador junto al checkpoint, se pueden comparar clasificaciones entre versiones de catalogo para auditoria.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Precision top-1 | 94,86 % | Particion de validacion aleatoria de ejemplos sinteticos de feed (artefacto W&B `comparacar/rosetta-cars/model-n62j6sif:v0`) |
| Rendimiento en anuncios reales | No establecido | La model card indica que no se ha evaluado |
| Rendimiento en formatos de feed no vistos | No establecido | La model card indica que no se ha evaluado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es un clasificador especifico de dominio.

## Requisitos de hardware

- Al ser un MLP sobre TF-IDF, la inferencia puede ejecutarse en CPU; la model card muestra un ejemplo con `map_location="cpu"`.
- VRAM estimada: no disponible. El checkpoint y el vectorizador deben cargarse en memoria; el repositorio completo ocupa 0,8 GB, pero no se detalla el tamano de cada artefacto por separado.
- GPU recomendadas: no disponibles. No se requiere GPU para el ejemplo oficial.
- Cabe en GPU de consumo: previsiblemente si, dado el caracter ligero del MLP, aunque no hay datos publicados de memoria.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=True`) y joblib; playground en Hugging Face Spaces con Streamlit. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se citan modelos comparables de clasificacion de vehiculos ni alternativas del mismo proyecto. Como referencia estructural, el propio proyecto Comparacar y el playground Streamlit son los unicos artefactos relacionados mencionados.

## Limitaciones y advertencias

- La precision del 94,86 % se midio sobre ejemplos sinteticos; el rendimiento en anuncios reales y formatos de feed no vistos no esta establecido.
- Los class IDs y el vectorizador deben usarse junto al checkpoint original: si se sustituye el catalogo o el vectorizador, las salidas pierden su significado.
- La carga de `vectorizer.joblib` mediante joblib ejecuta deserializacion de codigo; la model card advierte explicitamente de cargarlo solo desde una fuente de confianza.
- Requiere versiones concretas para reproducir el ejemplo: Python 3.12, PyTorch 2.15.0, scikit-learn 1.9.1 y joblib 1.6.0.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Sesgos conocidos: no disponibles. Al entrenarse sobre feeds brasilenos y un catalogo KBB concreto, es esperable una cobertura limitada fuera de ese ambito, aunque no hay datos publicados que lo cuantifiquen.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero existe riesgo de clasificacion incorrecta con alta confianza en entradas fuera de distribucion; la clase `AMBIGUOUS` mitiga parcialmente este caso.
- Idiomas: no declarados; la aplicabilidad a feeds en otros idiomas no esta verificada.
- El modelo no es un LLM: no ofrece generacion de texto, razonamiento ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/marcioklepacz/rosetta-cars
- Playground Streamlit: https://huggingface.co/spaces/marcioklepacz/rosetta-cars-streamlit
- Repositorio del proyecto: https://github.com/comparacar/rosetta-cars
- Logo del modelo: https://huggingface.co/marcioklepacz/rosetta-cars/resolve/main/logo.png
