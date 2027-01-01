# ExclusiveMovies/MR-EX-trained-mrex-sovereign-arabic-6m-dialect-retrained-20261227

## Resumen

MR-EX-trained-mrex-sovereign-arabic-6m-dialect-retrained-20261227 es un checkpoint de un modelo de clasificacion de dialectos del arabe, con cabecera especifica de dialecto, derivado del modelo MR-EX y reentrenado el 27 de diciembre de 2026 por ExclusiveMovies sobre los datos de entrenamiento de arsarcasm-v2. Su objetivo concreto es predecir etiquetas de dialecto en cinco clases (msa, egiptio, golfo, levantino y magrebi) a partir de texto, sustituyendo el comportamiento previo del modelo en esa tarea. El checkpoint corresponde a la variante de funcion de perdida ponderada por clase ("weighted"), que sacrifica exactitud global en favor de recall por dialecto.

El autor lo enmarca explicitamente como un experimento comparativo interno: tres variantes de perdida entrenadas con los mismos datos, mismo numero de epocas y misma particion de evaluacion, cada una como checkpoint independiente en el repositorio. La relevancia practica es limitada para el publico general: no hay pesos publicados en el repositorio (tamano 0.0 GB), la licencia es propietaria con todos los derechos reservados y el propio autor advierte de que la barra de comparacion frente a modelos competidores no se ha medido.

No se dispone de informacion sobre arquitectura, numero de parametros, longitud de contexto ni idiomas declarados en la metadata de Hugging Face, por lo que la ficha refleja unicamente lo documentado en la model card y las limitaciones derivadas de ello.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor indica que se carga con su propio builder y tokenizer, sin detallar la red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles en metadata; la tarea se evalua sobre arabe (dialectos y msa) |
| Licencia | proprietary-exclusive-movies-ltd (propietaria, todos los derechos reservados) |
| Formato de pesos | no disponible (repositorio de 0.0 GB; no hay pesos visibles) |
| Tarea | clasificacion de dialecto del arabe en 5 clases |
| Dataset de evaluacion | primeras 1216 filas de arsarcasm-v2 test con dialecto mapeable a las 5 clases |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo. Lo unico documentado es el procedimiento de reentrenamiento: se parte de los pesos ya publicados ("shipped weights") y se recargan con el builder y el tokenizer propios del modelo, conservando unicamente los pesos cuyas formas coinciden. Sobre los datos de entrenamiento de arsarcasm-v2 se realiza una epoca por variante, con perdida ponderada por clase o sin ponderar segun la variante. La evaluacion se hace con argmax voraz sobre la cabecera de dialecto, sin calibracion y sin ensamblado.

La variante "weighted" usa pesos de clase [0.293, 0.938, 3.897, 4.022, 10.0], lo que revela un desequilibrio fuerte hacia las clases minoritarias: la clase mas rara recibe un peso 34 veces mayor que la dominante. El autor menciona que hay tres variantes de perdida en el repositorio (cada una como checkpoint separado), pero en la informacion proporcionada solo se detallan resultados de la variante "weighted". No se indica si hubo RLHF, DPO ni tecnicas de decodificacion especulativa; la tarea es discriminativa, no generativa.

## Capacidades

- Clasificacion de texto en cinco etiquetas de dialecto arabe: msa, egiptio, golfo, levantino y magrebi.
- Emision de indices de clase (4 indices emitidos distintos en la evaluacion de la variante ponderada) mediante argmax voraz.
- Asignacion preferente de etiquetas minoritarias, efecto directo del ponderado por clase.
- No se documenta generacion de texto, razonamiento, codigo ni matematicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multietapa.
- No se documenta capacidad multilingue mas alla del arabe.
- No se documenta modo de pensamiento, vision ni audio.
- No se documenta una interfaz de inferencia en la metadata (pipeline: no disponible).

## Casos de uso

- Enrutamiento de soporte al cliente por dialecto: clasificar mensajes entrantes para derivar consultas a agentes o plantillas especificas por variante dialectal. Es el uso natural de la cabecera de dialecto, aunque su actual revival de dialecto no mayoritario (0.0 en levantino y magrebi) limita la cobertura y obliga a medir antes de producción.
- Analisis de sentimiento y sarcasmo por variante: el modelo se entrena sobre arsarcasm-v2, un corpus etiquetado de sarcasmo en arabe, por lo que puede usarse como etapa previa de clasificacion dialectal en pipelines de analisis social; estos pipelines normalmente segmentan por dialecto antes de aplicar un clasificador de sarcasmo.
- Moderacion de contenido regional: asignar un dialecto de referencia a comentarios para aplicar politicas o escalados por region, siempre que se acepte que la clase mayoritaria (msa) concentra el 77.7% de la evaluacion.
- Etiquetado asistido de corpus: preetiquetar datos no anotados con una de las cinco clases para revisión humana posterior, aprovechando la emision de indices de clase y la ausencia de calibracion para filtrar por confianza bruta.
- Investigación sobre desequilibrio de clases: sirve como caso documentado de compensación de sesgo hacia la clase mayoritaria, donde una perdida ponderada mejora el recall de clases minoritarias a costa de la exactitud global; util para comparar estrategias de perdida en corpus desbalanceados.
- Selección de modelos por dialecto en un ensemble: usar la salida del modelo como router para decidir si una consulta debe ir a un sistema especializado en msa o a uno especializado en dialecto, aceptando que en este checkpoint hay dos clases con recall nulo en la particion medida.
- Evaluación de reentrenamiento incremental: el propio repositorio sirve como referencia metodologica para comparar checkpoints de reentrenamiento sobre la misma partición con una línea base constante de 0.7771.

## Benchmarks y rendimiento

La model card publica resultados sobre una particion fija de 1216 filas (corte de la parte test de arsarcasm-v2, con 945 filas de msa, el 77.7%). Resultados de la variante "weighted":

| Metrica | Antes | Despues | Delta vs linea base |
|---|---|---|---|
| Exactitud (accuracy) | 0.134 | 0.3931 | -0.384 |
| Indices de clase emitidos | no disponible | 4 | no disponible |
| Recall msa | no disponible | 0.401 | no disponible |
| Recall egiptio | no disponible | 0.646 | no disponible |
| Recall golfo | no disponible | 0.124 | no disponible |
| Recall levantino | no disponible | 0.0 | no disponible |
| Recall magrebi | no disponible | 0.0 | no disponible |

Linea base de referencia del propio autor: un predictor constante que responde "msa" para todas las filas obtiene 0.7771 de exactitud. El autor insiste en que esta cifra es un suelo, no un competidor, y que la exactitud sobre esta particion es fundamentalmente una metrica de msa. No se publican resultados de MMLU, HumanEval, GSM8K ni de competición frente a modelos similares; el propio autor declara que ningun modelo competidor se ha ejecutado sobre estas 1216 filas, de modo que no existe una comparacion medida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No hay datos publicados de parametros ni de tamano de pesos; el repositorio ocupa 0.0 GB, por lo que ni siquiera puede determinarse si los pesos estan alojados.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no determinable con la información disponible.
- Opciones de despliegue: no se documentan; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El autor solo indica que el modelo se carga con su propio builder y tokenizer, no publicados en la card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Aspecto | Este modelo (weighted) | Predictor constante "msa" | Modelos competidores |
|---|---|---|---|
| Tipo | Clasificador de dialecto | Linea base | Competición declarada no medida |
| Parametros | no disponible | no aplica | no disponible |
| Contexto | no disponible | no aplica | no disponible |
| Exactitud en particion 1216 filas | 0.3931 | 0.7771 | no medido |
| Recall egiptio / golfo | 0.646 / 0.124 | 0.0 / 0.0 | no medido |
| Recall levantino / magrebi | 0.0 / 0.0 | 0.0 / 0.0 | no medido |
| Licencia | Propietaria, todos los derechos reservados | no aplica | no aplica |
| Disponibilidad | Solo referencia en Hugging Face, sin pesos visibles | no aplica | no aplica |

El autor indica explicitamente que no hay una competición medida y que cualquier afirmación de superioridad frente a otros sistemas carece de respaldo hasta que ambos lados se evalúen sobre las mismas filas.

## Limitaciones y advertencias

- Sesgo de clase severo en la partición de evaluación: 945 de 1216 filas son msa (77.7%), por lo que la exactitud informada mide casi exclusivamente el rendimiento en la clase mayoritaria.
- Recall nulo en dos clases: levantino y magrebi obtienen 0.0; golfo apenas 0.124. El ponderado por clase no resuelve la cobertura de las clases minoritarias.
- Exactitud inferior a un predictor trivial: 0.3931 frente a 0.7771 de un convencional constante que responde "msa". En un sistema con umbral de exactitud, este checkpoint empeora la linea base.
- Obligación de licencia propietaria: la licencia prohibe copiar, reproducir, modificar, distribuir o usar cualquier parte del repositorio sin permiso previo por escrito de EXCLUSIVE MOVIES LTD. No se concede licencia implicita.
- Jurisdiccion: la licencia se rige por las leyes de Egipto, con competencia exclusiva de los tribunales de El Cairo.
- Metodología opaca: no se describen arquitectura, tokenizador, longitud de contexto, datos de entrenamiento (numero de filas o tokens) ni composicion del dataset. El modelo se enmarca como un reentrenamiento sobre pesos previos no necesariamente reproducibles.
- Sin pesos visibles: el repositorio ocupa 0.0 GB y las descargas registradas son 0, por lo que no hay evidencia de que el contenido sea utilizable.
- Evaluación sin calibración ni ensamblado: los resultados provienen de un unico argmax voraz, sin intervalos de confianza ni análisis de sensibilidad.
- Ausencia de comparación con competidores: no se ha ejecutado ningun modelo de referencia sobre las mismas 1216 filas.
- Riesgo de dependencias de terceros: la licencia lista PyTorch, Redis, Neo4j, facebook/m2m100_418M, microsoft/Phi-3-mini-128k-instruct y Habibi-TTS, cada uno con sus propios términos; Habibi-TTS es CC BY-NC-SA 4.0, lo que restringe el uso comercial de cualquier componente que lo integre.
- Datos de terceros: arsarcasm-v2 mantiene sus propios términos y no queda cubierto por la licencia del repositorio.
- Uso no recomendado en producción sin validación independiente: el propio autor no reclama ventaja frente a competidores y la única métrica disponible es desfavorable frente a la linea base convencional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMovies/MR-EX-trained-mrex-sovereign-arabic-6m-dialect-retrained-20261227
- Licencia (fichero LICENSE referenciado en la model card): https://huggingface.co/ExclusiveMovies/MR-EX-trained-mrex-sovereign-arabic-6m-dialect-retrained-20261227/blob/main/LICENSE
- Contacto para permisos: info@exclusivemoviess.com
- Dataset arsarcasm-v2: no disponible (no se aporta URL en la información proporcionada)
- Paper, blog, demo u otros repositorios: no disponibles en la información proporcionada
