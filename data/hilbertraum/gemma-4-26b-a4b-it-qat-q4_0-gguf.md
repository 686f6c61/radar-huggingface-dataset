# HilbertRaum/gemma-4-26B-A4B-it-qat-q4_0-GGUF

## Resumen

Gemma 4 26B-A4B-it es un modelo de lenguaje conversacional desarrollado por Google, distribuido originalmente bajo licencia Apache 2.0. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 25.233.142.046 parametros totales y aproximadamente 4.000 millones de parametros activos por token, lo que le permite mantener una velocidad de inferencia propia de un modelo de 4B pese a su tamano total. El sufijo "it" indica que ha sido ajustado para instrucciones y uso conversacional.

El repositorio que nos ocupa, `HilbertRaum/gemma-4-26B-A4B-it-qat-q4_0-GGUF`, no es un modelo original sino una copia sin modificar del fichero GGUF publicado por Google (`google/gemma-4-26B-A4B-it-qat-q4_0-gguf`, revision `d1c082be9c`). HilbertRaum es una aplicacion de escritorio de codigo abierto que ejecuta modelos de IA de forma totalmente offline en el ordenador del usuario, y mantiene esta copia como respaldo para garantizar que el fichero exacto que la aplicacion ha probado siga disponible. La cuantizacion es QAT (quantization-aware training) en formato Q4_0, con un peso de 14,4 GB.

Su relevancia practica radica en que ofrece calidad conversacional de un modelo de 26B en un fichero que cabe en 20 GB de RAM (24 GB recomendados) y que puede ejecutarse integramente en una GPU con 17 GB de VRAM, o en CPU cuando no hay grafica utilizable. El SHA-256 publicado permite verificar la integridad del fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 25.233.142.046 (dato de safetensors del modelo base) |
| Parametros activos | ~4B por token (segun model card del autor de la copia) |
| Longitud de contexto | no disponible (el ejemplo de uso de llama.cpp emplea `-c 8192`) |
| Tipos de cuantizacion | Q4_0 con QAT (quantization-aware training) |
| Idiomas soportados | no disponible (el benchmark del autor evalua aleman e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `gemma-4-26B_q4_0-it.gguf`, 14,4 GB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de Google con 25.233 millones de parametros totales y aproximadamente 4.000 millones activos por token. La model card de la copia no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados ni si hubo fases de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. La innovacion tecnica mas relevante documentada es el uso de QAT (quantization-aware training): el modelo fue entrenado teniendo en cuenta la cuantizacion a Q4_0, de modo que la perdida de calidad respecto al modelo en precision completa es menor que la de una cuantizacion post-entrenamiento equivalente.

La cuantizacion Q4_0 reduce el peso a 14,4 GB, lo que hace viable su ejecucion en equipos de consumo. El repositorio es una copia byte a byte del fichero original de Google; el autor declara explicitamente que no ha creado ni modificado el fichero, y publica el SHA-256 (`3eca3b8f6d7baf218a7dd6bba5fb59a56ee25fe2d567b6f5f589b4f697eca51d`) para verificarlo.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Ajuste para instrucciones (variante `it`), orientado a seguir indicaciones del usuario.
- Razonamiento y respuesta en aleman e ingles segun el benchmark del autor de la copia (91,5 en ingles, 90,6 en aleman sobre 100).
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp mediante plantillas Jinja (`--jinja`).
- Ejecucion totalmente offline en el escritorio del usuario a traves de la aplicacion HilbertRaum.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional offline en escritorio: la aplicacion HilbertRaum descarga y verifica el fichero y lo ejecuta localmente, de modo que ninguna conversacion sale del equipo; adecuado para usuarios que manejan datos sensibles o trabajan sin conexion.
- Equipos sin GPU dedicada: con 20 GB de RAM minimos y 24 GB recomendados, el modelo puede ejecutarse en CPU en estaciones de trabajo convencionales, cubriendo tareas de redaccion, resumen y preguntas y respuestas.
- Estaciones con GPU de 17 GB o mas: el modelo cabe integramente en la tarjeta con los ajustes de arranque de la aplicacion, lo que reduce la latencia frente a la ejecucion en CPU.
- Generacion de texto en aleman e ingles: el benchmark del autor muestra puntuaciones superiores a 90 sobre 100 en ambos idiomas, por lo que es adecuado para redaccion y traduccion asistida en esos idiomas.
- Integracion en pipelines propios con llama.cpp: mediante `llama-server -m gemma-4-26B_q4_0-it.gguf --jinja -c 8192` se puede exponer el modelo como servidor local compatible con la API de OpenAI para prototipos y herramientas internas.
- Verificacion de integridad en despliegues: el SHA-256 publicado permite comprobar que el fichero desplegado es identico al probado por la aplicacion, util en entornos donde se exige trazabilidad del artefacto.
- Prototipado de bajo coste: al ser una copia de un fichero Apache 2.0, sirve como banco de pruebas para evaluar la calidad de un MoE de 26B antes de invertir en hardware mayor.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del benchmark propio de HilbertRaum, que evalua calidad de respuesta (no velocidad) con siete tareas en aleman e ingles, 5.700 peticiones por modelo, ejecutadas localmente con llama.cpp. El autor advierte que hay una sola ejecucion por modelo y que diferencias de uno o dos puntos no constituyen un ranking.

| Metrica | Resultado |
|---|---|
| Calidad global (0 a 100) | 90,5 |
| Aleman | 90,6 |
| Ingles | 91,5 |
| Posicion entre 29 ficheros de modelo | 5 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- RAM minima: 20 GB; RAM recomendada: 24 GB.
- VRAM para ejecucion completa en GPU: 17 GB con los ajustes de arranque de la aplicacion.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con 17 GB o mas de VRAM (por ejemplo, gama profesional de 24 GB en adelante) deberia cubrir el requisito, aunque la informacion no confirma modelos exactos.
- Cabe en GPU de consumo: si, en aquellas con al menos 17 GB de VRAM; las tarjetas de 8, 12 o 16 GB no cumplen el requisito de ejecucion completa en GPU y requeririan ejecucion parcial o en CPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), aplicacion HilbertRaum (descarga y verificacion automaticas), y cualquier runtime compatible con GGUF y endpoints.
- Latencia y throughput: no disponibles; el autor indica que la puntuacion mide calidad, no velocidad, y no publica cifras de rendimiento.

## Comparativa con modelos similares

No se dispone de datos de otros modelos en la informacion proporcionada para construir una comparativa fiable de parametros, contexto, rendimiento y licencia. El benchmark del autor situa a este fichero en la posicion 5 de 29 ficheros evaluados, pero no se detallan los modelos comparados.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 4 26B-A4B-it QAT Q4_0 (esta copia) | 25,2B totales / ~4B activos | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio es una copia sin modificar de un fichero de Google; el autor no ofrece soporte ni garantias sobre el modelo, solo sobre la integridad del fichero.
- La cuantizacion Q4_0, aunque sea QAT, implica cierta perdida de calidad frente al modelo en precision completa; no se publican mediciones de esa diferencia.
- El benchmark del autor se limita a aleman e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base en la documentacion disponible.
- La longitud de contexto no esta especificada; el ejemplo de uso fija 8192 tokens, por lo que contextos mayores no estan garantizados.
- No se documentan capacidades de tool calling, agentes, vision o audio; no deben asumirse en produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de Google por si imponen requisitos adicionales de atribucion o uso aceptable.
- El SHA-256 debe verificarse antes del despliegue para asegurar que el fichero es el esperado.

## Enlaces

- Repositorio de esta copia: https://huggingface.co/HilbertRaum/gemma-4-26B-A4B-it-qat-q4_0-GGUF
- Fichero original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Aplicacion HilbertRaum: https://hilbertraum.ai
- Metodologia y resultados del benchmark: https://hilbertraum.ai/en/benchmark/
