# arena-education/monthly-algo-probs

## Resumen

`arena-education/monthly-algo-probs` es un repositorio de pesos de siete transformadores pequenos entrenados por ARENA (Alignment Research Engineer Accelerator) para tareas algoritmicas concretas, disenados especificamente para su uso en ejercicios de interpretabilidad mecanica. No es un modelo de proposito general: cada fichero contiene un modelo diminuto (entre 1 y 2 capas, con dimensiones de 24 a 96) entrenado de forma aislada sobre una unica tarea, como clasificar palindromos, calcular la suma de dos numeros de cuatro digitos o aplicar un cifrado Cesar.

El interes del repositorio es pedagogico y de investigacion: permite a estudiantes e investigadores abrir el modelo con TransformerLens, inspeccionar sus pesos y circuitos internos, y practicar tecnicas de reverse engineering de redes neuronales sobre problemas cuyo comportamiento es facil de caracterizar. Los modelos se distribuyen como `state_dict` de PyTorch compatibles con `HookedTransformer` (TransformerLens 2/3) y con `TransformerBridge` (TransformerLens 4) tras conversion de claves.

El repositorio no incluye licencia explicita, no declara idiomas y no tiene pipeline asignado. Su tamano es practicamente nulo (0.0 GB), coherente con la escala de los modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variantes attn-only con LayerNorm, o con capa MLP y sin LayerNorm segun la tarea) |
| Parametros totales | No disponible de forma agregada; por modelo es del orden de miles a decenas de miles (d_model entre 24 y 96, 1-2 capas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje natural; opera sobre secuencias simbolicas) |
| Licencia | No disponible |
| Formato de pesos | PyTorch `state_dict` (`.pt`) guardado desde `HookedTransformer` de TransformerLens 2/3 |

## Arquitectura y entrenamiento

Cada uno de los siete modelos es un transformador muy pequeno con configuracion especifica por tarea:

| Carpeta | Tarea | Configuracion |
|---|---|---|
| `july23_palindromes` | Detectar si una secuencia es palindromo | 2 capas, 2 cabezas, d_model 28, attn-only, LayerNorm |
| `august23_unique_char` | Primer caracter unico | 2 capas, 3 cabezas, d_model 42, attn-only, LayerNorm |
| `september23_sum` | Suma de dos numeros de 4 digitos | 2 capas, 3 cabezas, d_model 48, attn-only, LayerNorm |
| `october23_sorted_list` | Ordenar una lista | 1 capa, 2 cabezas, d_model 96, attn-only, LayerNorm |
| `november23_cumsum` | Signo de la suma acumulada | 1 capa, 1 cabeza, d_model 24, d_mlp 8, sin LayerNorm |
| `january24_caesar_cipher` | Rotacion de cifrado Cesar (variantes easy/medium/hard) | 2 capas, 2 cabezas, d_model 48, attn-only, LayerNorm |
| `november24_trigrams` | Siguiente token con trigramas plantados | 1 capa, 1 cabeza, d_head 16, d_model 32, d_mlp 20, sin LayerNorm |

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Los datos y el codigo de entrenamiento (`create_model`, `load_model`, datasets) viven en el repositorio de ARENA (`ARENA_materials`), en la carpeta `chapter1_transformer_interp/exercises/monthly_algorithmic_problems/`. Los pesos se copiaron byte a byte desde ese repositorio en el commit `6a34ff0d0` (2024-11-01).

Una particularidad tecnica documentada: `november23_cumsum/cumsum_model.pt` se entreno con ids de token negativos (valores de -5 a +5). TransformerLens 3 hacia wrap-around de ids negativos, de modo que el valor v usaba la fila `v % 11` de la matriz de embeddings. El dataset actual `CumsumDataset` usa `v + 5`, por lo que `load_model()` aplica `W_E = t.roll(W_E, 5, dims=0)`; quien cargue el fichero a mano debe replicar ese desplazamiento.

## Capacidades

- Clasificacion de palindromos sobre secuencias simbolicas (`july23_palindromes`).
- Localizacion del primer caracter unico en una secuencia (`august23_unique_char`).
- Aritmetica: suma de dos numeros de cuatro digitos (`september23_sum`).
- Ordenacion de listas (`october23_sorted_list`).
- Calculo del signo de una suma acumulada (`november23_cumsum`).
- Aplicacion de cifrado Cesar con distintos niveles de dificultad (`january24_caesar_cipher`).
- Prediccion del siguiente token en secuencias con trigramas plantados (`november24_trigrams`).
- Inspeccion de pesos y activaciones mediante TransformerLens (`HookedTransformer`, `TransformerBridge`), incluyendo acceso a matrices `W_Q`, `W_K`, `W_V`, `W_O`, `W_E` y `W_U` por cabeza.
- No soporta tool calling, agentes, razonamiento multilingue ni generacion de texto abierto: cada modelo esta especializado en una unica tarea algoritmica.

## Casos de uso

- Docencia en interpretabilidad mecanica: usar los modelos como banco de ejercicios en cursos o bootcamps (por ejemplo, ARENA) para que los estudiantes localicen circuitos responsables de una tarea concreta antes de pasar a modelos mayores.
- Investigacion de circuitos en tareas controladas: analizar como un transformador de 1-2 capas implementa un algoritmo (palindromos, ordenacion, suma) y publicar diagramas de circuito reproducibles.
- Validacion de tecnicas de atribucion: probar metodos como path patching, activation patching o ablacion de cabezas sobre modelos cuyo comportamiento es completamente conocido, antes de aplicarlos a LLMs de gran escala.
- Desarrollo de herramientas de TransformerLens: disponer de checkpoints pequenos y rapidos de cargar para testear nuevas utilidades de conversion (`convert_tl_checkpoint`), hooks o visualizaciones sin depender de modelos de gigabytes.
- Reproducibilidad de resultados docentes: al estar los pesos fijados en un repositorio con commit concreto, los ejercicios de un curso pueden reproducirse exactamente entre ediciones.
- Estudio de fenomenos de tokenizacion y embeddings: el caso `november23_cumsum` con ids negativos y el roll de `W_E` sirve como ejemplo practico de como un detalle de tokenizacion afecta a la interpretacion de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los modelos estan entrenados para tareas sinteticas y el repositorio no reporta metricas de exactitud, perdida ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB por modelo; los `state_dict` son del orden de kilobytes a pocos megabytes, y el repositorio completo ocupa 0.0 GB.
- GPU recomendadas: cualquier GPU moderna es sobrada; el cuello de botella no es el modelo sino el entorno de PyTorch y TransformerLens.
- Cabe en GPU consumer: si, en cualquier GPU consumer (incluso integradas) y tambien en CPU.
- Opciones de despliegue: no aplican servidores de inferencia tipo vLLM, TGI, llama.cpp u Ollama. La carga se hace con `transformers`/PyTorch y TransformerLens (`HookedTransformer.load_state_dict` en TL 3, o `TransformerBridge` en TL 4 tras `convert_tl_checkpoint`).
- Latencia y throughput: no disponibles en la informacion proporcionada, pero por el tamano (1-2 capas, d_model <= 96) la inferencia es practicamente instantanea en cualquier dispositivo.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada modelos comparables de interpretabilidad mecanica con esta misma estructura de siete tareas y estas dimensiones; los modelos habituales de interpretabilidad (por ejemplo, los del proyecto Transformer Circuits o los del propio ARENA) no se han detallado en la fuente.

## Limitaciones y advertencias

- No son modelos de proposito general: cada fichero resuelve una unica tarea algoritmica y no genera lenguaje natural ni responde a instrucciones.
- No hay licencia declarada en el repositorio; antes de reutilizar los pesos en un producto o publicacion conviene consultar la licencia del repositorio `ARENA_materials` de origen.
- Los modelos se entrenaron con datos sinteticos y vocabularios especificos de cada tarea; no hay garantia de generalizacion fuera de la distribucion de entrenamiento.
- La carga manual requiere convertir las claves con `convert_tl_checkpoint` en TransformerLens 4, y aplicar el roll de 5 filas en `W_E` para `november23_cumsum`; omitir cualquiera de los dos pasos produce resultados incorrectos.
- Los pesos se copiaron byte a byte del repositorio ARENA en el commit `6a34ff0d0`; si el codigo de ARENA evoluciona, puede haber divergencias entre `create_model` actual y la configuracion con la que se entreno cada fichero.
- No hay informacion sobre sesgos, alucinacion o comportamiento multilingue porque el modelo no opera sobre texto libre.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arena-education/monthly-algo-probs
- Repositorio ARENA con codigo y ejercicios: https://github.com/ARENA-education/ARENA_materials
- Carpeta de ejercicios de interpretabilidad (chapter 1): https://github.com/ARENA-education/ARENA_materials/tree/main/chapter1_transformer_interp/exercises/monthly_algorithmic_problems
- Pull request sobre el roll de embeddings en `november23_cumsum`: https://github.com/ARENA-education/ARENA_materials/pull/966
