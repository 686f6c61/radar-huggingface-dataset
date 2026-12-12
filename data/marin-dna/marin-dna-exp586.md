# marin-dna/marin-dna-exp586

## Resumen

MarinDNA exp586 es un archivo de puntos de control (checkpoints) de un modelo de lenguaje especializado en genómica y ADN, desarrollado por el equipo marin-dna dentro del proyecto Marin. El repositorio no contiene un unico modelo final, sino un conjunto de exportaciones en BF16 de un mismo experimento (exp586) que varia en la inicializacion (pesos preentrenados en lenguaje frente a aleatorios), la tasa de aprendizaje relativa (0,5x, 1x y 2x) y el volumen de tokens de ADN consumidos (216.000 millones frente a 1 billon). La arquitectura es de tipo mezcla de expertos (MoE), segun las etiquetas del repositorio, y el entrenamiento se ha realizado con Levanter, el framework de entrenamiento del proyecto Marin.

El modelo resuelve una pregunta de investigacion concreta: hasta que punto el preentrenamiento en lenguaje natural ayuda a un modelo de ADN y como influye la tasa de aprendizaje en ese proceso. Para ello se comparan cinco configuraciones con el mismo numero de tokens de ADN, mas tres checkpoints intermedios de la ejecucion de 1 billon de tokens que sirven como punto de partida para experimentos posteriores (exp593). Es relevante ahora porque expone de forma abierta y reproducible los estados intermedios y la procedencia de los datos de un experimento de entrenamiento a gran escala, algo poco habitual en modelos de genómica.

La ficha se centra en lo que el repositorio documenta. No hay informacion publicada sobre el numero de parametros exacto, la longitud de contexto, los idiomas soportados ni resultados de benchmarks dentro de la informacion disponible. El enlace al modelo independiente de 216.000 millones de tokens de ADN apunta a un repositorio separado (plantcad/marin-dna-exp586-1.5B-60M-216B), cuyo nombre sugiere 1.500 millones de parametros totales y 60 millones de parametros activos, aunque ese dato no se confirma en la model card de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), entrenada con Levanter |
| Parametros totales | no disponible (el nombre del modelo independiente sugiere 1,5B, sin confirmar) |
| Parametros activos | no disponible (el nombre del modelo independiente sugiere 60M, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportaciones en BF16) |
| Idiomas soportados | no disponible (modelo de secuencias de ADN, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportaciones BF16); checkpoints nativos con estado del optimizador |
| Tamano del repositorio | 63,4 GB |
| Tokens de ADN de entrenamiento | 216.158.699.520 (10 epocas) y 1.000.000.192.512 (aprox. 46,3 epocas) |
| Estado del optimizador | Incluido en los checkpoints intermedios de la ejecucion de 1T |

## Arquitectura y entrenamiento

La model card identifica el modelo como MoE y lo vincula a Levanter, el framework de entrenamiento del proyecto Marin. El experimento compara cinco configuraciones con el mismo presupuesto de 216.158.699.520 tokens de ADN y el mismo checkpoint (step-412290): inicializacion desde pesos preentrenados en lenguaje con tasa de aprendizaje 0,5x, 1x y 2x, e inicializacion aleatoria con tasa 1x. Ademas, una ejecucion con inicializacion preentrenada y tasa 1x se extendio hasta 1.000.000.192.512 tokens de ADN (step-1907349), lo que corresponde a aproximadamente 46,3 epocas sobre el corpus de ADN.

De la ejecucion de 1 billon de tokens se conservan tres estados intermedios (182B, 364B y 545B) que incluyen el modelo nativo completo, el estado del optimizador, la configuracion de entrenamiento original, los recuentos exactos de tokens y las sumas de comprobacion de los ficheros. La model card distingue entre "tokens leidos" (todas las entradas no de relleno, incluidas las bases usadas como contexto) y "tokens usados como objetivos de prediccion" (posiciones incluidas en la perdida). No se detalla la composicion del corpus de ADN, el esquema de objetivos (por ejemplo, prediccion de la siguiente base) ni si hubo etapas de ajuste fino con RLHF o DPO, algo esperable en un modelo genomico pero no documentado aqui.

## Capacidades

- Modelado de secuencias de ADN: el modelo se entrena sobre bases de ADN y predice posiciones objetivo dentro de la secuencia, segun la definicion de "tokens usados como objetivos de prediccion" de la model card.
- Preentrenamiento en lenguaje como inicializacion: varias configuraciones parten de pesos preentrenados en lenguaje natural y se adaptan despues al dominio genomico.
- Ajuste de la tasa de aprendizaje: el experimento permite estudiar el efecto de multiplicar por 0,5, 1 o 2 la tasa de aprendizaje durante el entrenamiento en ADN.
- Reanudacion de entrenamiento: los checkpoints intermedios incluyen estado del optimizador y configuracion, lo que permite continuar el entrenamiento desde 182B, 364B o 545B tokens.
- Reproducibilidad: cada carpeta de checkpoint incluye procedencia de los datos, recuentos exactos y sumas de comprobacion de ficheros.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Investigacion sobre transferencia lenguaje-ADN: comparar las cinco configuraciones de exp586 permite medir cuanto aporta el preentrenamiento en lenguaje frente a la inicializacion aleatoria en un modelo genomico, usando el mismo presupuesto de tokens.
- Ajuste de hiperparametros en entrenamiento genomico: las variantes con tasa 0,5x, 1x y 2x sirven para estudiar la sensibilidad a la tasa de aprendizaje al adaptar un modelo de lenguaje al dominio del ADN.
- Continuacion de entrenamiento a gran escala: los checkpoints de 182B, 364B y 545B tokens, con estado del optimizador incluido, permiten reanudar la ejecucion de 1T sin recalcular el historial previo, como hace el experimento exp593.
- Analisis de escalado de tokens: la comparacion entre el punto final de 216B tokens (10 epocas) y el de 1T tokens (46,3 epocas) permite estudiar la curva de rendimiento frente a tokens de ADN vistos.
- Auditoria y replicacion de experimentos: la inclusion de configuraciones originales, recuentos y sumas de comprobacion facilita verificar y reproducir los resultados en un entorno de investigacion.
- Base para modelos de genómica downstream: los pesos en BF16 pueden servir como punto de partida para tareas especificas de genómica, aunque la model card no documenta tareas concretas ni metricas de evaluacion.
- Publicacion de artefactos intermedios: util para equipos que quieran estudiar la dinamica interna del entrenamiento (estados intermedios con optimizador) sin entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a una pull request de evaluacion (plantcad/plantcad2#22), pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 63,4 GB e incluye pesos BF16 y checkpoints con estado del optimizador, por lo que el peso de un unico modelo es una fraccion del total, pero no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El formato safetensors y el framework Levanter son los unicos datos tecnicos confirmados; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de genómica con parametros, contexto o resultados de benchmarks que permitan una comparacion rigurosa. El propio repositorio enlaza a un modelo independiente derivado del mismo experimento (plantcad/marin-dna-exp586-1.5B-60M-216B y plantcad/marin-dna-exp586-1.5B-60M), que son variantes de este mismo trabajo y no alternativas externas.

## Limitaciones y advertencias

- El repositorio es un archivo de experimentos, no un modelo listo para produccion: contiene multiples configuraciones y checkpoints intermedios con estado del optimizador.
- No hay informacion publicada sobre sesgos, alucinacion o comportamiento en dominios fuera del ADN; no debe tratarse como un modelo de lenguaje general.
- La longitud de contexto no esta documentada, lo que impide planificar su uso con secuencias genomicas largas.
- No se documentan los idiomas ni el vocabulario de tokens de ADN, por lo que se desconoce que tipo de secuencias (genomas completos, fragmentos, especies concretas) cubre el entrenamiento.
- Los recuentos de tokens no equivalen a bases genomicas unicas; la model card advierte que no deben interpretarse como tal.
- La licencia Apache 2.0 permite uso comercial, pero al ser un artefacto de investigacion sin evaluacion publicada, su uso en produccion requiere validacion propia.
- El modelo independiente de 216B tokens se publica en un repositorio separado; este repositorio solo contiene la exportacion de referencia y los checkpoints intermedios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/marin-dna/marin-dna-exp586
- Modelo independiente de 216B tokens de ADN: https://huggingface.co/plantcad/marin-dna-exp586-1.5B-60M-216B
- Modelo independiente de 1T tokens de ADN: https://huggingface.co/plantcad/marin-dna-exp586-1.5B-60M
- Issue del experimento: https://github.com/Open-Athena/marin-dna/issues/586
- Resultados de evaluacion: https://github.com/plantcad/plantcad2/pull/22
