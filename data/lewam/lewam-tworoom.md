# LeWAM/lewam-tworoom

## Resumen

LeWAM TwoRoom es un checkpoint de investigacion publicado por el autor LeWAM dentro del denominado formato LeWAM v1. Se trata de un modelo orientado a la consecucion de objetivos (goal-reaching) en un entorno de simulacion llamado TwoRoom, es decir, un modelo de aprendizaje de dinamica y prediccion de acciones condicionadas por un objetivo, no un modelo de lenguaje generativo al uso. El repositorio contiene unicamente dos ficheros: los pesos `lewam_best.pt` y la configuracion `lewam_config.json`, con un tamano total de aproximadamente 0,1 GB.

La relevancia del artefacto es acotada: se publica como checkpoint reproducible para la comunidad que trabaja con el codigo de LeWAM v1, con verificacion estricta de carga del modelo, mascaras de atencion, salida del codificador, prediccion de acciones condicionada por objetivo y prediccion de dinamica respecto al checkpoint de origen. La model card advierte de que la version v1 no incluye una configuracion de evaluacion especifica para este entorno, lo que limita su uso a experimentacion y no a un despliegue de produccion.

No se dispone de informacion sobre arquitectura concreta, numero de parametros, longitud de contexto ni idiomas soportados. La licencia es MIT, lo que permite uso comercial y modificacion, aunque el valor practico del checkpoint esta ligado al ecosistema de codigo LeWAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de aprendizaje de dinamica y prediccion de acciones condicionado por objetivo, formato LeWAM v1) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`lewam_best.pt`) + configuracion JSON (`lewam_config.json`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. La model card menciona componentes propios de un modelo de mundo o de aprendizaje de dinamica: un codificador (encoder) cuya salida se verifica, mascaras de atencion, prediccion de acciones condicionada por objetivo (goal-conditioned action prediction) y prediccion de dinamica (dynamics prediction). Esto es coherente con un sistema que, dado un estado y un objetivo, predice acciones y la evolucion del entorno, mas que con un transformer de lenguaje.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El dataset asociado se publica en el repositorio `LeWAM/lewam-tworoom` de Hugging Face. Los pesos se conservan exactamente y se verifico la carga estricta del modelo contra el checkpoint de origen; no se incluye estado del optimizador. Se proporciona el SHA256 de `lewam_best.pt` (`3370e82ce833d1ce2d3d483de8561c78d552cfc3d2f9738a86a9fde647d839b4`) para verificacion de integridad.

## Capacidades

- Prediccion de acciones condicionada por objetivo en el entorno TwoRoom.
- Prediccion de dinamica del entorno (evolucion del estado).
- Carga estricta verificada mediante la API `load_lewam` del paquete `lewam.eval.loaders`.
- Uso de mascaras de atencion y salida de codificador verificadas frente al checkpoint original.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.
- No se documentan capacidades multilingues.

## Casos de uso

- Reproduccion de experimentos: cargar el checkpoint con `load_lewam("<run_name>")` para replicar resultados de goal-reaching en TwoRoom dentro del ecosistema LeWAM v1.
- Investigacion en modelos de mundo: usar la prediccion de dinamica para estudiar como un agente modela transiciones de estado en un entorno de dos habitaciones.
- Desarrollo de planificadores basados en modelo: integrar la prediccion de acciones condicionada por objetivo como modulo de un planificador que evalue trayectorias simuladas.
- Verificacion de integridad de pesos: emplear el SHA256 publicado para validar la descarga en pipelines de investigacion reproducibles.
- Fine-tuning sobre el checkpoint: partir de estos pesos como inicializacion para nuevas tareas en entornos similares, dado que la licencia MIT lo permite.
- Docencia y prototipado: usar el reducido tamano del repositorio (0,1 GB) para montar entornos de practica sobre aprendizaje por refuerzo y modelos de mundo sin grandes requisitos de almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, lo que sugiere un modelo pequeno que probablemente cabe en GPU de consumo, pero no se confirma el numero de parametros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable por el tamano del artefacto, sin datos oficiales que lo confirmen.
- Opciones de despliegue: carga mediante el paquete `lewam` (funcion `load_lewam`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion fundamentada.

## Limitaciones y advertencias

- La version v1 no incluye configuracion de evaluacion especifica para el entorno TwoRoom, segun la propia model card.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- El checkpoint no incluye estado del optimizador, por lo que no es directamente reanudable para entrenamiento sin reinicializar el optimizador.
- Uso ligado al codigo LeWAM v1; fuera de ese ecosistema la carga y el uso no estan garantizados.
- Aunque la licencia MIT permite uso comercial, la ausencia de evaluacion especifica del entorno desaconseja su uso en produccion sin validacion propia.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeWAM/lewam-tworoom
- Dataset asociado: https://huggingface.co/datasets/LeWAM/lewam-tworoom
