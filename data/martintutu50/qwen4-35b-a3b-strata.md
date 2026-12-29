# martintutu50/Qwen4-35B-A3B-Strata

## Resumen

Qwen4-35B-A3B-Strata es un paquete de cuantizacion creado por el usuario martintutu50 que empaqueta el modelo MoE Qwen4-35B-A3B (desarrollado por el equipo Qwen de Alibaba) en el formato propietario de Strata, un runtime de inferencia local con gestion de memoria por capas entre GPU, RAM y disco. El objetivo es permitir ejecutar un modelo de 35.000 millones de parametros (unos 3.000 millones activos por token) en equipos de consumo, desde tarjetas graficas de 6 GB de VRAM o Macs con 16 GB de memoria unificada.

El repositorio distribuye tres "packs" de distintos tamanos (Compact, Balanced y Ultra) mas una tabla de busqueda (PLE, *ple memory / lookup table*) en GGUF que todos ellos requieren para funcionar. La model card reporta una fidelidad respecto al modelo original BF16 del 97,6% (Ultra), 96,8% (Balanced) y 89,3% (Compact) en una prueba de continuacion de 36 prompts.

Su relevancia actual reside en que demuestra una via practica para ejecutar arquitecturas MoE grandes en hardware modesto mediante offloading selectivo, sin depender de un proveedor en la nube y bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo Transformer; modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (segun la model card); 20.480.395.008 segun los metadatos del Hub |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Packs propietarios Strata (Compact, Balanced, Ultra) y tabla PLE en GGUF (Q4 y Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (formato propietario de Strata) y `.gguf` (tabla PLE y fichero de borrador MTP) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un Mixture of Experts de 35.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos por token. Al tratarse de una derivacion cuantizada del modelo original, este repositorio no aporta informacion sobre los datos de entrenamiento, el numero de tokens procesados ni si el modelo base paso por etapas de RLHF, DPO u otro alineamiento. Tampoco aporta detalles sobre la innovacion tecnica concreta del base mas alla de la mencion a MTP (multi-token prediction) en los tags y en el fichero opcional de borrador.

La innovacion propia del repositorio es el formato Strata: un empaquetado que separa las partes del modelo que deben permanecer en la GPU de las que se pueden mantener en RAM o disco, y las trae dinamicamente segun el deskernel de expertos que active cada token. El repositorio incluye una tabla PLE (lookup table) de 11,52 GB en cuantizacion Q4 o 21,76 GB en Q8_0, que el runtime carga fuera de la VRAM. Ademas, el paquete soporta decodificacion especulativa mediante un fichero MTP opcional, y proporciona los ajustes recomendados de muestreo diferenciados con y sin modo de razonamiento (etiquetas think).

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento (*thinking mode*) activado por defecto y desactivable.
- Decodificacion especulativa mediante el fichero MTP opcional.
- Seleccion de solo una fraccion de los expertos por token (~3B de 35B), lo que reduce coste computacional por token.
- Inferencia local en GPU de consumo, con offloading automatico a RAM y disco.
- Tres niveles de calidad/tamano para ajustarse al hardware disponible.
- Ajustes de muestreo recomendados documentados para ambos modos (con y sin razonamiento).
- El modelo base Qwen4-35B-A3B declarado con `pipeline_tag: text-generation`, pero las capacidades adicionales del base (tool calling, vision, multilingue) no estan detalladas en la informacion disponible.

## Casos de uso

- Asistente de programacion local en un portatil: el pack Compact (11,49 GB) cabe en una GPU de 12 GB y permite autocompletado y generacion de codigo sin enviar datos a terceros.
- Prototipado de agentes con razonamiento multi-paso: el modo thinking y los ajustes recomendados (temperature 1.0, top_p 0.95) permiten experimentar con cadenas de razonamiento en local antes de pasar a un proveedor externo.
- Investigacion academica reproducible: el modelo se distribuye con licencia Apache 2.0 y pesos descargables, lo que permite reproducir experimentos sobre un modelo MoE de 35B en un laboratorio con GPUs de 24 GB o inferiores mediante offloading.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas detalladas (fidelidad por token, KL divergente, cambios en palabras seguras) que permiten comparar metodologias de compresion de MoE.
- Despliegue en escritorio para uso personal: el runtime Strata se instala sin cuenta y funciona en Windows, Linux y macOS, lo que lo hace adecuado para aplicaciones de chat locales con privacidad de datos.
- Procesamiento de texto por lotes en estaciones de trabajo economicas: el pack Balanced (22,64 GB) aprovecha una GPU de 24 GB manteniendo una fidelidad del 96,8% respecto al original, suficiente para resumen y generacion de informes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). La unica evaluacion reportada en la model card es la fidelidad de cada pack respecto al modelo original BF16 en continuacion de 36 prompts (160 tokens por prompt, 5.760 tokens en total):

| Pack | Mismo siguiente token | Top 5 del original en top 5 del pack | Deriva (KL) | Cambia una palabra segura | Peor prompt |
|---|---:|---:|---:|---:|---:|
| Ultra (28,08 GB) | 97,622% | 100,000% | 0,013379 | 0,04% | 91,87% |
| Balanced (22,64 GB) | 96,788% | 99,983% | 0,026649 | 0,13% | 90,62% |
| Compact (11,49 GB) | 89,288% | 99,514% | 0,213052 | 3,69% | 75,62% |

## Requisitos de hardware

- VRAM minima: 6 GB de VRAM en GPU o 16 GB en Mac (todos los packs arrancan con esa configuracion).
- VRAM recomendada (Segun la model card, GPU donde cada pack rinde mejor): Compact en 12 GB, Balanced en 24 GB, Ultra en 32 GB.
- Tamanos de descarga: Compact 11,49 GB, Balanced 22,64 GB, Ultra 28,08 GB, mas la tabla PLE obligatoria (11,52 GB en Q4; 21,76 GB en Q8_0, que no consume VRAM).
- Almacenamiento: el repo completo ocupa 137,4 GB, aunque solo se descarga el pack elegido y la tabla PLE.
- Cabe en GPUs de consumo: RTX 3060 12 GB con Compact; RTX 4090 24 GB con Balanced; GPUs de 32 GB con Ultra. Con menos VRAM, Strata hace offloading a RAM o disco y funciona mas lento.
- Opciones de despliegue: runtime Strata 0.2.26 o superior (Windows, Linux y macOS) mediante instalador o comandos de terminal. Los formatos GGUF solo se usan para la tabla PLE y el borrador MTP; no se documenta uso con llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput: no disponible numericamente; la model card solo indica cualitativamente que con menos memoria "las respuestas son mas lentas pero identicas en las pruebas realizadas".

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el comparativo natural seria el propio Qwen4-35B-A3B en BF16 (mismo modelo sin cuantizar, fidelidad 100%, ~70 GB de peso) y otros MoE cuantizados similares (p. ej. derivaciones GGUF de Qwen-MoE), pero no hay cifras de rendimiento de esos rivales en la informacion suministrada para realizar una comparacion rigurosa.

## Limitaciones y advertencias

- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto muy reciente (creado el 2026-12-29) sin validacion comunitaria.
- La evaluacion reportada se limita a 36 prompts y 5.760 tokens; la propia model card advierte de que "un conjunto de prueba no muestra como se comportan los packs en todo tipo de tareas".
- Compact pierde calidad de forma notable (cambia un 3,69% de palabras consideradas seguras, frente al 0,04% de Ultra), por lo que no debe usarse cuando se priorice fidelidad.
- La cuantizacion es propietaria (formato `.strata`), lo que ata el despliegue al runtime Strata del proyecto Niko1221 y reduce la portabilidad frente a GGUF estandar.
- El modelo base Qwen4-35B-A3B declarado en los metadatos no esta verificado en este repositorio; los metadatos del Hub reportan 20,48B parametros de pesos frente a los 35B descritos en la model card, una discrepancia que conviene tener en cuenta.
- Requiere disponer de una tabla PLE adicional (11,52 GB o 21,76 GB) para poder ejecutar; sin ella los packs no son operativos.
- No hay informacion sobre sesgos, idiomas soportados ni alucinacion especifica del base.
- Licencia Apache 2.0: uso comercial permitido, siempre que se conserve el aviso de licencia y atribucion, lo que tambien debe extenderse al base Qwen4-35B-A3B.
- Prestaciones dependientes del hardware: con menos memoria que la recomendada el rendimiento se degrada a nivel de disco.

## Enlaces

- Hugging Face: https://huggingface.co/martintutu50/Qwen4-35B-A3B-Strata
- Repositorio del runtime Strata: https://github.com/Niko1221/Strata
- Releases de Strata: https://github.com/Niko1221/Strata/releases/latest
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (referencia declarada en los metadatos)
