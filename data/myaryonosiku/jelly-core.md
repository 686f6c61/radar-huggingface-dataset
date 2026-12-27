# myaRyonosiku/Jelly-Core

## Resumen

Jelly-Core es un repositorio de codigo fuente en Python publicado por el usuario myaRyonosiku en Hugging Face, orientado a la investigacion de inferencia, verificacion y entrenamiento de un sistema denominado Jelly. No se trata de un modelo con pesos publicados: el autor distribuye unicamente el codigo fuente, sin modelos entrenados, datasets ni interfaz de usuario. El tamano del repositorio es de 0,0 GB, lo que confirma que no contiene artefactos de pesos.

El nucleo tecnico del proyecto es un probador de teoremas de logica de primer orden (`folio/b_prover.py`) que analiza formulas, las traduce a Lean 4 y realiza verificacion de pruebas, con una logica de tres estados en la que la afirmacion y su negacion se intentan demostrar y, si ninguna es demostrable, la decision queda en suspenso. El resto del codigo cubre seleccion y exploracion de rutas de razonamiento (`d_controller.py`, `turn_rl.py`, `common_reasoning.py`), integracion de conversacion con demostracion (`conversation_flow.py`, `daily_proof.py`) y utilidades de entrenamiento y evaluacion (`joint16_train.py`, `joint16_protocol.py`, `public_benchmark16.py`).

La relevancia es limitada y experimental: puede interesar a grupos que investiguen la integracion de LLM con verificacion formal mediante Lean 4, pero no existe evidencia publicada de rendimiento, no hay pesos descargables, no consta licencia y el repositorio no registra descargas ni interacciones. Cualquier evaluacion practica requiere obtener por cuenta propia datos, modelos base y entorno GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene codigo de control de razonamiento y verificacion; la card menciona PyTorch, Transformers, PEFT y bitsandbytes para el entrenamiento) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no publica pesos; solo codigo fuente Python, distribuido como Jelly-Core.zip) |

## Arquitectura y entrenamiento

La informacion disponible no describe una arquitectura de red neuronal concreta. Lo que documenta la card es un conjunto de modulos para razonamiento y verificacion: `folio/b_prover.py` realiza el analisis de logica de primer orden, la conversion a Lean 4 y la comprobacion de pruebas con semantica de tres valores (demostrable, refutable o indeterminado); `folio/d_controller.py`, `turn_rl.py` y `common_reasoning.py` gestionan la seleccion y exploracion de caminos de razonamiento; y `conversation_flow.py` y `daily_proof.py` conectan el flujo conversacional con el motor de demostracion.

En cuanto a entrenamiento, el repositorio incluye `joint16_train.py`, `joint16_protocol.py` y `public_benchmark16.py`, que implementan el entrenamiento, el protocolo de pruebas y la evaluacion. La card indica que para reproducir experimentos es necesario aportar datos de entrada, modelo base, configuracion y entorno GPU, y que ciertos scripts dependen de rutas y hashes del entorno de desarrollo original. No se indican el numero de tokens de entrenamiento, la composicion del dataset, ni el uso de RLHF o DPO. Los componentes implicados en el apilado GPU (PyTorch, Transformers, PEFT, bitsandbytes) sugieren ajuste fino con PEFT y cuantizacion en 8 o 4 bits, aunque no se detalla la configuracion.

## Capacidades

- Generacion y verificacion de teoremas de logica de primer orden traducidos a Lean 4 a partir de premissas y conclusiones en lenguaje natural formalizado.
- Comprobacion de pruebas con actitud prudente: si ni la afirmacion ni su negacion pueden demostrarse, la decision se marca como indefinida.
- Gestion de rutas de razonamiento y exploracion de multiples caminos (`d_controller.py`, `turn_rl.py`, `common_reasoning.py`).
- Integracion de conversacion multi-turno con un sistema de demostracion (`conversation_flow.py`, `daily_proof.py`).
- Exposicion de funciones de backend mediante `folio_local_api.py`.
- Generacion de problemas sinteticos a partir de logica de resolucion incluida en el codigo.
- Entrenamiento y evaluacion propios (`joint16_train.py`, `public_benchmark16.py`).
- No consta soporte de tool calling, function calling, capacidades multimodales (vision, audio), ni modo de pensamiento explicito.

## Casos de uso

- Verificacion formal en flujos pedagogicos: el modulo `b_prover.py` permite comprobar formalizaciones de argumentos logicos sencillos en Lean 4, por ejemplo axiomas del tipo `∀x (Cat(x) → Animal(x))` junto con hechos como `Cat(mia)`, para comprobar si `Animal(mia)` es demostrable.
- Investigacion en neurosimbolico: equipos que integren un LLM con un verificador Lean 4 pueden usar el codigo como punto de partida para medir cuanto de la salida del LLM pasa la comprobacion formal y cuanto queda en estado indeterminado.
- Ajuste fino basado en PEFT: los scripts de entrenamiento (`joint16_train.py`) y las dependencias declaradas (Transformers, PEFT, bitsandbytes) sirven para reproducir experimentos de ajuste con cuantizacion en modelos base de tamano moderado, siempre que se aporten los datos y el modelo.
- Exploracion de rutas de razonamiento: `d_controller.py` y `turn_rl.py` pueden emplearse como banco de pruebas para comparar politicas de exploracion en tareas de demostracion, registrando cuantas rutas conducen a una prueba verificada.
- Generacion de problemas sinteticos para evaluacion: la logica de generacion incluida permite crear conjuntos de formulas de logica de primer orden para pruebas controladas de solidez y completitud del prover.
- Integracion conversacional con verificacion: `conversation_flow.py` y `daily_proof.py` permiten construir asistentes que presenten una conclusion solo despues de haberla pasado por el prover, reduciendo el riesgo de afirmaciones no comprobadas en dominios formales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible. El repositorio no publica pesos, por lo que no hay base para estimar memoria de inferencia.
- GPU recomendadas: no disponible. La card menciona entorno GPU como requisito para entrenamiento, sin especificar modelos.
- Ejecucion en GPU de consumo: los scripts de entrenamiento usan PyTorch, Transformers, PEFT y bitsandbytes, combinacion compatible con GPU de consumo con cuantizacion, pero no se indican minimos concretos.
- Despliegue: no disponible. No se documentan opciones de servido como vLLM, llama.cpp, Ollama o TGI; la ejecucion minima documentada es un comando de Python 3.11 o superior que carga `folio/b_prover.py` en el directorio de trabajo.
- Dependencias software: Python 3.11 o superior, Lean 4 y, para verificacion matematica, Mathlib.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jelly-Core (myaRyonosiku) | no disponible | no disponible | no disponible | no disponible | Solo codigo fuente, sin pesos |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar Jelly-Core con otros sistemas, puesto que no hay especificaciones de tamanos ni publicacion de resultados. La categoria mas cercana seria la de proyectos de demostracion asistida con LLM y verificador formal externo, sin referencias concretas que aportar en esta ficha.

## Limitaciones y advertencias

- No hay pesos publicados: el repositorio contiene unicamente codigo fuente; cualquier uso como modelo requiere un modelo base externo y datos propios.
- Licencia no declarada: sin licencia explicita no se confirman derechos de uso comercial, redistribucion ni modificacion.
- Idiomas e idioma de la documentacion: la card esta en japones y no se declaran idiomas soportados por el sistema.
- Reproducibilidad: la card advierte de que ciertos scripts referencian rutas y hashes del entorno de desarrollo, lo que puede impedir la ejecucion directa y exige adaptaciones.
- Dependencia de terceros: la verificacion requiere Lean 4 y, para matematica, Mathlib; el entrenamiento requiere PyTorch, Transformers, PEFT y bitsandbytes.
- Alcance formal limitado: el prover trabaja sobre logica de primer orden y puede devolver resultados indeterminados cuando no se logra demostrar ni la afirmacion ni su negacion.
- Sin evidencia empirica: no hay descargas, ascensos ni benchmarks publicados que respalden el rendimiento en tareas reales.
- Riesgo de alucinacion: inherente a cualquier componente LLM que se acople al prover; el autor no documenta controles adicionales para la parte generativa.

## Enlaces

- Hugging Face: https://huggingface.co/myaRyonosiku/Jelly-Core
- Repositorio GitHub: no disponible
- Paper: no disponible
- Blog o demo: no disponible
