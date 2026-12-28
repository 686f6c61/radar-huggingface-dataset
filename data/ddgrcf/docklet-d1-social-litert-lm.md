# DDGRCF/Docklet-D1-Social-LiteRT-LM

## Resumen

Docklet D1 Social LiteRT-LM es una adaptacion del modelo LiquidAI/d1-2B realizada por el usuario DDGRCF para el proyecto Docklet. El modelo original, de aproximadamente 2.000 millones de parametros, se ha modificado para eliminar su modulo de vision y especializarlo en una tarea concreta: decidir acciones sociales en conversaciones individuales y grupales con "companeros de pixel". No genera respuestas de chat, sino que devuelve una unica letra mayuscula que codifica una intencion o una expresion.

El modelo se ha afinado con datos sinteticos mediante LoRA sobre el tronco de texto y se ha convertido a LiteRT-LM con una receta de cuantizacion mixta: INT4 por grupos de 32 pesos en las matrices w1 y w3 de las 24 capas, INT8 en las matrices grandes restantes y FP32 en la lectura de opciones. El resultado es un unico archivo `social.litertlm` de 1.413.431.321 bytes, pensado para ejecutarse en dispositivos moviles.

Su relevancia es limitada fuera del contexto para el que fue creado: es un modelo de clasificacion muy especializado, solo en chino, con cero descargas y cero likes en el momento de redactar esta ficha. Interesa como ejemplo de destilacion de un modelo base a un clasificador compacto y desplegable en terminal gracias a LiteRT-LM y a la cuantizacion mixta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con modulo de vision eliminado, derivado de LiquidAI/d1-2B; sin datos especificos de atencion en la informacion disponible |
| Parametros totales | No disponible (modelo base de ~2B; el archivo final pesa 1,4 GB con cuantizacion mixta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens en la interfaz documentada por el autor |
| Tipos de cuantizacion | INT4 por grupos de 32 pesos en w1/w3 de 24 capas, INT8 en w2 y matrices de atencion, FP32 en la lectura de opciones |
| Idiomas soportados | Chino (zh) |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`, 1.413.431.321 bytes) |

## Arquitectura y entrenamiento

El punto de partida es LiquidAI/d1-2B, del que se ha retirado el modulo de vision para conservar unicamente el tronco de texto. Sobre ese tronco se ha realizado un ajuste LoRA con datos sinteticos, denominado por el autor "Social Focus LoRA", y el resultado se ha fusionado en los pesos base. Posteriormente, los pesos se reconstruyeron matriz a matriz desde un GGUF intermedio y se convirtieron a LiteRT-LM.

La cuantizacion sigue una receta de precision mixta inspirada en el ejemplo `lfm3_1_7b` de los muestras de Google AI Edge: INT4 agrupado de 32 en 32 para las proyecciones w1 y w3 de las 24 capas, INT8 para w2 y las matrices grandes de atencion, y FP32 para la lectura final de opciones. La tarjeta del modelo no detalla el numero de tokens de entrenamiento ni la composicion del dataset sintetico, ni si se uso RLHF o DPO; en la informacion proporcionada no hay datos al respecto.

## Capacidades

- Clasificacion de intencion social: devuelve una letra entre A y X (24 opciones) en respuesta a una pregunta de intencion; A implica silencio.
- Clasificacion de expresion: tras la intencion, se lanza una segunda pregunta con opciones A-M (13 opciones), donde A es "sin objetivo" y el resto se reparte por rol (user, self, peer1, peer2) y intensidad (leve, media, fuerte).
- Decision independiente por personaje: cada "companero de pixel" evalua sus opciones desde su propia perspectiva sin generar texto conversacional.
- Consistencia de orden entre preguntas: el orden de los miembros se mantiene entre la pregunta de intencion y la de expresion.
- No soporta tool calling, agentes, vision, audio ni generacion de texto libre (el modulo de vision fue eliminado y el uso previsto se limita a eleccion de una letra).
- Capacidades multilingues no disponibles: solo chino.

## Casos de uso

- Decisiones de comportamiento de personajes en un chat: el modelo recibe el prompt de estado y opciones generado por Docklet y devuelve una letra que determina si el personaje interviene o queda en silencio; su contexto reducido (1.024 tokens) obliga a resumir el estado de la conversacion.
- Juegos sociales con "companeros de pixel": cada personaje usa una sesion independiente para decidir su intencion (A-X) y, si procede, su expresion (A-M), lo que permite escalar comportamientos reactivos sin coste de generacion de texto.
- Evaluacion de diseno de sistemas de decision discreta: el par de preguntas intencion/expresion sirve como plantilla para tareas de accion social en agentes conversacionales.
- Ejecucion en movil sin conexion: al empaquetarse como un unico archivo LiteRT-LM de 1,4 GB, permite desplegar el clasificador en dispositivos Android con LiteRT-LM 0.21.0 y sin dependencias externas.
- Prototipado de politicas de moderacion/asistencia grupal: las estadisticas del autor (p. ej. 92/212 aciertos en escenarios sociales de grupo) muestran el modelo como candidato a experimentos de investigacion, no como componente de produccion.
- Referencia de cuantizacion mixta: el pipeline GGUF -> reconstruccion por matrices -> INT4/INT8/FP32 -> LiteRT-LM puede reutilizarse como receta para portar otros modelos de 2B a moviles.

## Benchmarks y rendimiento

La tarjeta del modelo publica dos tipos de resultados propios: evaluacion de 803 muestras sinteticas en GPU de escritorio y pruebas de proceso en un dispositivo V2419A con LiteRT-LM 0.21.0.

Evaluacion en GPU de escritorio (803 muestras sinteticas):

| Dataset | Muestras | Aciertos de intencion GGUF | Aciertos de intencion LiteRT-LM | Aciertos jugables | Consistencia de intencion |
|---|---:|---:|---:|---:|---:|
| daily_test.tsv | 105 | 93 | 96 | 83 | 98 |
| hard | 72 | 66 | 65 | 54 | 66 |
| social | 212 | 140 | 148 | 135 | 192 |
| test | 144 | 111 | 114 | 97 | 132 |
| validation | 144 | 140 | 138 | 127 | 140 |
| daily_dev.tsv | 126 | 112 | 110 | 100 | 119 |

Agregados: 662/803 aciertos de intencion con GGUF y 671/803 con LiteRT-LM; 747/803 de consistencia de intencion con el modelo original; 607/803 de consistencia en ambas preguntas. En el conjunto de test diario, la variante INT8 obtiene 92/105 aciertos de intencion y 89/105 aciertos jugables, frente a los 96 y 83 del modelo mixto INT4; el autor senala que 13 de las muestras del mixto carecen de objetivo valido. En escenarios sociales de grupo, la combinacion de intencion y expresion acierta 92/212, frente a 94/212 del modelo original.

Tiempos en dispositivo V2419A (18 preguntas sinteticas, LiteRT-LM 0.21.0):

| Backend | Carga inicial | Una pregunta | Dos preguntas | Consistencia |
|---|---:|---:|---:|---:|
| GPU | 53,94 s | 5,73 s | 12,34 s | 17/18 |
| CPU | 28,69 s | 5,03 s | 10,00 s | 18/18 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 1,4 GB para el archivo `social.litertlm`.
- VRAM/RAM: no se indica en la tarjeta; con cuantizacion mixta INT4/INT8 y 1,4 GB de pesos, cabe en smartphones y en GPU de consumo, pero no se han publicado cifras de memoria.
- GPU recomendadas: el autor solo documenta pruebas en una GPU de escritorio sin modelo especificado y en el dispositivo V2419A (Android) con backend GPU y CPU.
- Cabe en consumer GPU: si, segun el tamano del archivo (1,4 GB); no hay verificacion publicada en RTX 4090, A100 ni H100.
- Despliegue: LiteRT-LM 0.21.0 con Session nativa, contexto de 1.024 tokens, top-k 1, BOS automatico y maximo de 3 tokens de salida. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: en V2419A, 5,73 s por pregunta con GPU y 5,03 s con CPU; 12,34 s y 10,00 s respectivamente para dos preguntas; la primera carga tarda 53,94 s (GPU) y 28,69 s (CPU). No hay datos de throughput en escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Docklet D1 Social LiteRT-LM | No disponible (~2B base) | 1.024 tokens | LFM Open License v1.0 | LiteRT-LM | Hugging Face, 0 descargas |
| LiquidAI/d1-2B | 2B (base, no verificado en la informacion) | No disponible | No disponible | No disponible | Hugging Face |
| Clasificadores de intencion tipo BERT (p. ej. tamano base) | 100-340M | 512 tokens | Variable (Apache 2.0, MIT) | safetensors, ONNX | Amplia |

No se dispone de comparaciones publicadas con modelos alternativos de la misma tarea; los datos del modelo base y de las alternativas no estan en la informacion proporcionada.

## Limitaciones y advertencias

- Es un clasificador de opciones fijas: solo devuelve letras A-X o A-M, no genera texto conversacional.
- Contexto muy limitado: 1.024 tokens, lo que restringe la longitud del estado de la conversacion que puede considerarse.
- Solo chino: no se garantiza el comportamiento en castellano ni en otros idiomas.
- La cuantizacion mixta INT4 provoca 13 casos sin objetivo valido en el test diario y reduce los aciertos jugables (83/105) respecto a INT8 (89/105).
- En escenarios de grupo, las intenciones de escucha, mencion y orientacion siguen siendo propensas a error (140/212 de aciertos de intencion en `social`, 92/212 combinados).
- Latencia elevada en movil: entre 5 y 12 s por decision segun backend; la primera carga supera los 28 s.
- La licencia LFM Open License v1.0 es "other" y condiciona el uso; hay que revisar el archivo LICENSE antes de cualquier despliegue comercial, ya que la tarjeta no detalla terminos concretos.
- Riesgo de alucinacion bajo en terminos de generacion (solo se emiten etiquetas), pero existen errores de clasificacion y de seleccion de objetivo.
- No se ha publicado el dataset de entrenamiento sintetico ni los hiperparametros del LoRA, lo que dificulta auditar sesgos.
- El modelo tiene 0 descargas y 0 likes y se creo y actualizo el 27 de diciembre de 2026; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/DDGRCF/Docklet-D1-Social-LiteRT-LM
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Receta de cuantizacion de referencia (Google AI Edge LiteRT samples, LFM3 1.7B): https://github.com/google-ai-edge/litert-samples/tree/a5f46457fc76935da821374f6aaedcc8cf579d97/models/lfm/lfm3_1_7b/converted
- Licencia del modelo: archivo LICENSE del repositorio
- Sumas de verificacion: archivo SHA256SUMS del repositorio
- Hash SHA-256 de los pesos fusionados originales: e813a0ee538c0d98a2cc00a49fb8162511a671528cbb6a4d57c2f4aa98bd47eb
