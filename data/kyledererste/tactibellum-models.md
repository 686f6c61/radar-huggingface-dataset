# KyleDerErste/tactibellum-models

## Resumen

Tactibellum fight model es un pequeno modelo ONNX publicado por KyleDerErste que estima el resultado de un combate concreto en el videojuego Mechabellum: predice quien gana y cuanto dano de reactor recibe el perdedor. Forma parte de Tactibellum, un analizador de repeticiones de codigo abierto, y se distribuye como artefacto auxiliar del proyecto, no como pieza central del producto (en escritorio, la aplicacion usa el simulador Mechcore, mas preciso).

El modelo trabaja sobre una representacion estructurada de la partida (escuadrones, efectos de tablero, mejoras de torre y hechizos globales) y devuelve dos salidas escalares: un logit de victoria para el bando azul y un delta de puntos de vida en miles. Está etiquetado para la build 2409 del juego y solo es valido junto al fichero `vocab.json` que acompania al modelo, cuya huella SHA-256 queda fijada en el propio ONNX.

Su relevancia es acotada pero clara: es un ejemplo de surrogate model ligero para analisis de repeticiones y para simulacion aproximada cuando no se quiere pagar el coste de un simulador completo. No hay informacion publicada sobre arquitectura interna, numero de parametros ni contexto, y el repositorio ocupa 0.0 GB, lo que sugiere un modelo muy pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX, ABI version 2, opset 17; entradas tensoriales `units`, `token_mask` y `side_tokens`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (entrada fija `[B, U, 48]` para unidades y `[B, S, 4]` para efectos por lado; U y S no se detallan) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en float32 segun los tipos de entrada) |
| Idiomas soportados | no disponibles (modelo numerico, no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`b2409/surrogate.onnx`) mas `b2409/vocab.json` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Lo unico verificable es la interfaz: recibe lotes de escuadrones y efectos de tablero (`units` de forma `[B, U, 48]`, con `token_mask` booleana para padding), mas tokens por lado (`side_tokens` de forma `[B, S, 4]`) que codifican mejoras de torre y hechizos globales. Devuelve `win_logit` (probabilidad de victoria del bando azul tras aplicar sigmoide) y `hp_delta` (diferencia de puntos de vida con signo, en miles).

El entrenamiento combino tableros de torneo con resultados simulados bajo las reglas de la build 2409 y partidas antiguas con resultados registrados. No se indica numero de ejemplos, numero de tokens, composicion del dataset ni si hubo ajuste fino por refuerzo o preferencias. La model card advierte explicitamente de que el modelo no cubre builds posteriores del juego y de que solo es valido con el `vocab.json` suministrado, cuya SHA-256 esta grabada dentro del ONNX como `vocab_sha256`.

## Capacidades

- Prediccion binaria de ganador de un combate en Mechabellum (build 2409) mediante `win_logit`.
- Estimacion de dano de reactor para el perdedor mediante `hp_delta`, en miles de HP con signo.
- Procesamiento por lotes (`B`) con mascara de padding para escuadrones reales y relleno.
- Integracion con el analizador de repeticiones Tactibellum y con el vocabulario de identificadores del juego.
- Ejecucion via ONNX Runtime en CPU o GPU, sin dependencias de framework pesado.
- No dispone de generacion de texto, razonamiento simbolico, codigo, vision, audio, tool calling ni capacidades multilingues.

## Casos de uso

- Analisis de repeticiones en Tactibellum: dar una estimacion rapida de "quien deberia haber ganado" cada combate de una repeticion, comparandola con el resultado real para detectar jugadas clave. Encaja porque la salida es directamente probabilidad de victoria y delta de HP.
- Deteccion de sorpresas en revision de partidas: ordenar los combates de una sesion por baja probabilidad de victoria del bando que finalmente gano, para que el jugador revise solo los giros inesperados.
- Simulacion aproximada en servidor o web: cuando ejecutar el simulador Mechcore no es viable por coste o tiempo, el ONNX ofrece una prediccion en milisegundos sobre tableros ya codificados.
- Filtrado previo de tableros en pipelines de datos: puntuar rapidamente miles de tableros de torneo para priorizar los mas informativos antes de pasarlos por el simulador exacto.
- Prototipado de herramientas de terceros para la comunidad: al ser MIT y ONNX, cualquier desarrollador puede incorporar el modelo a un cliente web o a un script de analisis sin atarse al stack del proyecto.
- Evaluacion de cambios de balance sobre builds antiguas: comparar resultados registrados con la prediccion del modelo para medir cuanto se desvia el meta de la build 2409 respecto a builds previas.
- Generacion de caracteristicas para modelos mayores: usar `win_logit` y `hp_delta` como features adicionales junto a estadisticas de escuadrones en analisis posteriores.

## Benchmarks y rendimiento

| Prueba | Combates | Acierto de ganador | Brier score |
|---|---:|---:|---:|
| Partidas reales en la build 2409 | 102 | 66.7% | 0.206 |
| Tableros de torneo simulados con reglas de la build 2409 | 1,501 | 70.6% | 0.199 |

El modelo no vio ninguna de esas partidas durante el entrenamiento. La propia model card senala que la primera prueba es pequena: 102 combates procedentes de 15 partidas. No se han publicado otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con el repositorio en 0.0 GB el modelo es lo bastante pequeno para ejecutarse en CPU.
- GPU recomendadas: no disponibles; al ser un ONNX de un solo fichero, cualquiera de las GPU compatibles con ONNX Runtime (CUDA o TensorRT) es suficiente.
- Cabe en GPU de consumo: previsiblemente si, en cualquier GPU moderna, dado el tamano del artefacto; no hay datos de consumo concreto.
- Despliegue: ONNX Runtime (CPU o GPU) es la via natural; no hay checkpoints de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; el batching (`B`) sugiere inferencia muy rapida, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Acierto reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tactibellum fight model (build 2409) | Surrogate ONNX para Mechabellum | no disponible | no aplica | 66.7% reales / 70.6% simulados | MIT | Hugging Face y repositorio Tactibellum |
| Mechcore simulator | Simulador exacto de reglas del mismo juego | no aplica | no aplica | no disponible | no disponible | Integrado en Tactibellum (escritorio) |
| Otros modelos de Mechabellum | no disponible | no disponible | no disponible | no disponible | no disponible | no disponibles |

No se conocen otros modelos publicos equivalentes para Mechabellum; la alternativa real es el simulador Mechcore, que la model card describe como mucho mas preciso.

## Limitaciones y advertencias

- El modelo solo cubre la build 2409 de Mechabellum; no es valido para builds posteriores.
- Depende obligatoriamente de `vocab.json`; usar otro fichero o una version distinta de identificadores invalida las predicciones.
- Precision moderada: 66.7% de acierto en 102 partidas reales, con un Brier score de 0.206, lejos de un oraculo.
- La muestra de evaluacion real es pequena (102 combates de 15 partidas); los porcentajes tienen mucha incertidumbre.
- El propio proyecto no lo usa en escritorio: quien necesite precision debe recurrir al simulador Mechcore.
- Sesgos no documentados; al entrenarse con tableros de torneo y partidas antiguas, puede sobrerrepresentar estrategias de esas fuentes.
- No procesa texto ni tiene capacidades generativas, por lo que no debe evaluarse como un LLM.
- Licencia MIT: permite uso comercial, redistribucion y modificacion, pero conviene conservar el texto de la licencia y la mencion de autoria.
- No hay informacion sobre calibracion del `hp_delta`, por lo que debe tratarse como estimacion orientativa, no como valor exacto.

## Enlaces

- Hugging Face: https://huggingface.co/KyleDerErste/tactibellum-models
- Repositorio Tactibellum: https://github.com/KyleDerZweite/tactibellum
