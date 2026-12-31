# aurmind/PACAN-2-106M

## Resumen

PACAN-2-106M es un modelo de lenguaje conversacional en ruso desarrollado desde cero por Dima Firsov en el laboratorio Aurmind AI Lab. Cuenta con 106.355.840 parametros en precision FP32 (425,4 MB de pesos) y esta especializado en generar replicas cortas con tono humoristico dentro de un juego de chat por turnos en el que el modelo interpreta al personaje "Zheka «Kipish» Mukhin".

El modelo se entrena integramente con datos en ruso —Wikipedia, Pikabu, corpus de Tolstoi, transcripciones, RuHeritage y Wikinews— seguido de un ajuste fino ligado a una tarea concreta de respuestas juego. No dispone de modo de razonamiento extendido ni capacidades de herramienta: es un decodificador autorregresivo entrenado para continuar el dialogo con un estilo limitado y reconocible.

Su interes radica en ser un ejemplo reprodicible de entrenamiento completo (preentrenamiento, instruccion, DPO y ajuste final) con un presupuesto minimo (alrededor de 401 rublos de alquiler de GPU) y con documentacion transparente sobre costes, calidad y evaluacion. Es relevante para quienes buscan modelos pequenos, entrenados desde cero y auditables para experimentos educativos o de investigacion en lenguas de menor representacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (18 bloques, dimension 640, atencion causal con RoPE, 10 cabezas de 64, SwiGLU 1920, RMSNorm) |
| Parametros totales | 106.355.840 (FP32, SafeTensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (historia + pregunta + respuesta) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos FP32); tokenizer.json |
| Vocabulario | 16.384 (BPE propio, byte-level) |
| Empesamiento de embeddings | Si (input embedding y proyeccion de salida comparten matriz) |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only de 18 bloques con dimension 640, 10 cabezas de atencion de 64 dimensiones cada una, mascara causal estricta, embeddings rotatorios (RoPE) y bloque FFN SwiGLU de dimension 1920 normalizado con RMSNorm. El tokenizador es un BPE a nivel de byte entrenado desde cero con vocabulario de 16.384 tokens. La ventana de contexto maxima es de 4.096 tokens, aplicada sobre historial, pregunta y respuesta concatenados.

El entrenamiento se realizo en cuatro fases documentadas: preentrenamiento de 78.544 pasos consuming 1.286.854.471 tokens de vocabulario propio sobre 2.622.753 fragmentos, con mezcla de Russian Wikipedia, Pikabu, Tolstoy Digital, transcripciones, RuHeritage y Wikinews (tambien con gradient clipping, no especificado); una fase intermedia de dos eipocas sobre 9.666 ejemplos de `ru_instruct_gpt4` (paso 80.962), que solo obtiene 4 respuestas correctas de 120 pruebas; un ajuste con respuestas juego y, finalmente, una fase de DPO con 72 situaciones y cinco formulaciones cada una, culminando en el paso 81.692. El ajuste persigue el dialogo turnos cortos, con fuentes de datos especificadas en el repositorio.

## Capacidades

- Generacion de texto en ruso con registros reducidos y estilo humoristico.
- Respuestas cortas y directas en un juego de chat por turnos dentro del personaje "Zheka".
- Coherencia local en contextos breves (varias replicas), con degradacion al ampliar el dialogo.
- Corte y reconexion mediante token de fin de turno generado por el modelo.
- No dispone de tool calling, function calling ni agentes multi-paso.
- No dispone de modo razonamiento, vision, audio ni capacidades multimodales.
- Multilingue limitado al ruso; cualquier capacidad en otras lenguas no esta documentada.

## Casos de uso

- Prototipos de personajes conversacionales: la model card y el repositorio permiten ejecutar un personaje con respuestas predecibles y costes bajos, adecuado para demo en navegador y pruebas de interfaz.
- Experimentos academicos de entrenamiento desde cero: el articulo detalla el coste (401 rublos), el hardware (Apple M5, Colab, RTX 4090) y los pasos exactos, util como referencia de pipeline completo preentrenamiento + instruccion + DPO.
- Pruebas de juegos de chat por turnos (adivinanza, trivia) para evaluar robustez en dominios cerrados: las pruebas de conocidos por categoria muestran 16–17 aciertos sobre 20 en escenarios conocidos y 18 sobre 20 en nuevos, frente a 0 sobre 20 en temas fuera del calibrado.
- Benchmark de memorizacion: la model card publica 7.765 generaciones analizadas (por ejemplo, 188 repeticiones exactas de 512 respuestas de entrenamiento), una referencia para estudios sobre fuga de datos.
- Laboratorio docente de tokenizacion BPE y embeddings compartidos: el vocabulario propio de 16.384 tokens y la arquitectura de 18 capas/dimension 640 hacen viable inspeccionar activaciones y curvas de NLL en un portatil.
- Evaluacion de seguridad de modelos pequenos: funciona como caso controlado para medir adherencia a instrucciones fuera de dominio (0 aciertos de 20) y deriva de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta evaluaciones internas sobre dialogos juego:

| Prueba (20 preguntas, temperatura 0,4) | Aciertos utiles | Con humor |
|---|---:|---:|
| Situaciones conocidas con reformulaciones nuevas | 16–17 | 15–16 |
| Otros 20 escenarios conocidos con nuevas formulaciones | 18 | 17 |
| Desafios fuera del conjunto de calibracion | 0 | 0 |

En 512 preguntas conocidas de juego, el modelo repitio literalmente la respuesta de instruccion en 188 casos (36,7%). De 4.975 generaciones, dos contenian secuencias de al menos 16 tokens provenientes del preentrenamiento (una con 29 repeticiones de un token sin letras ni numeros y otra con una palabra de 28 letras); en 320 muestras nuevas en chat no aparecieron coincidencias de al menos 8 tokens con corpus externos verificados.

## Requisitos de hardware

- Inferencia en FP32: 425,4 MB de pesos mas estado de KV para 4.096 tokens; el modelo cabe en cualquier GPU consumer con 2 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090, Apple Silicon).
- Entrenamiento y ajuste: el autor uso Apple M5, Google Colab y una RTX 4090; la model card documenta la fase completa por unos 401 rublos de alquiler.
- No se publican pesos cuantizados; no se ha probado GGUF, GPTQ o AWQ.
- Opciones de despliegue documentadas: script `run.py` con Python 3.12 y `uv`, con `model.safetensors` y `tokenizer.json` descargados manualmente; el campo `inference: false` indica que no hay inferencia intermediada por el Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Observaciones |
|---|---:|---:|---:|---|---|
| PACAN-2-106M | 106,4 M | 4.096 | 16.384 | MIT | Modelo juego ruso, SafeTensors, entrenado desde cero |
| PACAN-1-10M ("Sidorych") | 10,6 M | 256 | 8.192 | MIT (modelo de la misma serie) | Version previa del mismo autor, 10 veces menor y con ventana reducida |
| Modelos rusos habituales (por ejemplo, RuGPT de SberDevices) | >1 B en versiones base | no disponible en esta ficha | no disponible en esta ficha | Mixta | Comparativa no documentada en la informacion disponible |

No hay comparativas de rendimiento con modelos del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: el dataset incluye Pikabu y otros foros rusos, con riesgo de reproducir lenguaje coloquial, humor y sesgos de esas fuentes.
- Alucinacion: el modelo no es instructivo general; fuera de las situaciones de calibracion obtiene 0/20 aciertos y tiende a repetir respuestas aprendidas (36,7% en repeticion literal en pruebas conocidas).
- Contexto: ventana efectiva de 4.096 tokens; la model card advierte que pierde el hilo en conversaciones largas.
- Idioma: solo entrenado en ruso; sin documentacion de uso en castellano ni en ingles.
- Restricciones de licencia: MIT, sin restricciones de uso comercial, pero el contenido de los datos de entrenamiento (Wikipedia, Pikabu, RuHeritage, Wikinews) conlleva obligaciones propias de esas fuentes.
- Produccion: no recomendado para asistencia general; es un modelo juego con comportamiento de memorizacion demostrado, tal como reconoce el autor en el analisis de fuga de datos (188 repeticiones y secuencias de 16 tokens del preentrenamiento en 4.975 generaciones).
- No dispone de modo de razonamiento ni de herramientas; la etiqueta `inference: false` indica que no hay endpoint gestionado del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aurmind/PACAN-2-106M
- Version anterior (10,6 M): https://huggingface.co/aurmind/PACAN-1-10M
- Demostracion web: https://aurmind.ru/pacan/
- Chat con ambas versiones: https://aurmind.ru/pacan/#chat
- Historico de entrenamiento: https://aurmind.ru/pacan/training/
- Coste de GPU: https://aurmind.ru/pacan/cost/
- Explicacion tecnica: https://aurmind.ru/pacan/engineering/
- Fuentes y autores: https://huggingface.co/aurmind/PACAN-2-106M/blob/main/DATA_SOURCES.md
- Datos de entrenamiento citados: https://huggingface.co/datasets/wikimedia/wikipedia , https://huggingface.co/datasets/aiplatforms/Pikabushnik-RuDataset , https://huggingface.co/datasets/lksy/ru_instruct_gpt4
