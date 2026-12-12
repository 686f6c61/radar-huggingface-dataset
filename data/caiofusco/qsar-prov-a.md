# caiofusco/qsar-prov-a

## Resumen

qsar-prov-a es un modelo predictivo de QSAR (Quantitative Structure-Activity Relationship) publicado en Hugging Face por el investigador Caio dos Santos Fusco (ORCID 0009-0003-6416-9788) mediante la plataforma de codigo abierto QSAR IA. El modelo esta disenado para flujos de trabajo de quimioinformatica y descubrimiento de farmacos, y su objetivo es predecir propiedades o actividades quimicas a partir de representaciones moleculares, facilitando la reproducibilidad cientifica y la reutilizacion por parte de la comunidad investigadora.

El repositorio no incluye informacion sobre la arquitectura interna del modelo, el numero de parametros, la longitud de contexto ni el volumen de datos de entrenamiento. El unico artefacto descrito en la model card es un fichero `model.pt` ubicado en `projects/trains/<n>/model.pt`, acompanado de un sello de autoria firmado (`autoria.json`) que contiene el SHA-256 del modelo, el ORCID del autor y una firma Ed25519. Este mecanismo de trazabilidad permite registrar cadenas de autoria cuando un modelo se reentrena o se deriva de otro.

El modelo es relevante ahora por su caracter abierto y su enfasis en la reproducibilidad: el sello criptografico de autoria y la integracion con la plataforma QSAR IA permiten auditar el origen de un modelo y encadenar contribuciones de distintos investigadores. La ficha del modelo indica que `trains/1/model.pt` es un modelo derivado con cadena de autoria Ana Julia Velasque (0009-0006-4627-958X) → Caio dos Santos Fusco (0009-0003-6416-9788). El repositorio tiene un tamano de 0.0 GB y cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `model.pt` (PyTorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo (transformer, red neuronal de grafos, modelo clasico de regresion o cualquier otra familia). La model card no describe el numero de capas, dimensiones ocultas, mecanismos de atencion ni si se trata de un modelo de aprendizaje profundo o de un modelo de machine learning tradicional aplicado a descriptores moleculares.

Tampoco se detallan los datos de entrenamiento: no se indica el numero de compuestos, el dataset de origen, la tarea concreta de QSAR (clasificacion, regresion, prediccion de toxicidad, actividad biologica, etc.) ni si se aplicaron tecnicas de validacion como validacion cruzada, split temporal o scaffold split. La unica innovacion tecnica documentada es el sistema de sello de autoria: un fichero `autoria.json` con el hash SHA-256 del modelo, el ORCID del autor y una firma Ed25519, que se conserva para modelos no modificados y se encadena en modelos reentrenados.

## Capacidades

- Prediccion QSAR: el modelo esta orientado a tareas de relacion cuantitativa estructura-actividad en quimioinformatica y descubrimiento de farmacos.
- Reproducibilidad cientifica: cada modelo incluye un sello de autoria verificable criptograficamente (SHA-256 + Ed25519 + ORCID).
- Trazabilidad de autoria: soporta cadenas de autoria firmadas cuando un modelo se deriva o reentrena a partir de otro.
- Integracion con la plataforma QSAR IA para gestionar el ciclo de vida de proyectos QSAR y machine learning.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling, agentes, multilinguismo ni modo de razonamiento.

## Casos de uso

- Cribado virtual de compuestos: el modelo puede emplearse para priorizar moleculas candidatas en etapas tempranas del descubrimiento de farmacos, reduciendo el numero de compuestos que pasan a ensayos experimentales.
- Prediccion de actividad biologica: util para estimar la actividad de nuevas moleculas frente a una diana terapeutica a partir de su estructura quimica, dentro de un pipeline QSAR.
- Filtrado de toxicidad temprana: aplicable como filtro computacional para descartar compuestos con perfiles desfavorables antes de sintesis o ensayos in vitro.
- Reproduccion de estudios publicados: el sello de autoria permite verificar que el modelo empleado en un articulo coincide exactamente con el publicado, facilitando la replicacion de resultados.
- Auditoria de modelos derivados: en entornos academicos o regulatorios, la cadena de firmas Ed25519 permite rastrear que investigador entreno cada version y que modificaciones se hicieron.
- Colaboracion multi-institucional: investigadores de distintas organizaciones pueden reutilizar el modelo y, si lo reentrenan, mantener la cadena de autoria firmada para atribuir correctamente las contribuciones.
- Docencia y formacion en quimioinformatica: la plataforma QSAR IA y el modelo sirven como ejemplo practico de flujo QSAR completo con trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 0.0 GB, lo que sugiere un artefacto de pesos muy pequeno, pero no se confirma el numero de parametros ni el peso real del fichero `model.pt`.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamano aparente del repositorio, es plausible que quepa en cualquier GPU de consumo, pero no puede confirmarse sin conocer los pesos.
- Opciones de despliegue: el formato `model.pt` es propio de PyTorch, por lo que el despliegue requeriria cargar el fichero con PyTorch o con el codigo de la plataforma QSAR IA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no a modelos QSAR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (QSAR o quimioinformatica) ni datos de rendimiento que permitan establecer una comparacion objetiva.

## Limitaciones y advertencias

- Ausencia de documentacion tecnica: no se especifican arquitectura, parametros, datos de entrenamiento ni metricas, lo que impide evaluar su calidad y adecuacion para un uso concreto.
- Cero descargas y cero likes: el modelo no cuenta con validacion por parte de la comunidad, por lo que su fiabilidad no esta contrastada.
- Dominio restringido: es un modelo QSAR; no debe emplearse para tareas de lenguaje natural, generacion de texto ni propositos generales.
- Riesgo de extrapolacion: en modelos QSAR es habitual que el rendimiento se degrade fuera del dominio quimico de entrenamiento (scaffolds no vistos, quimica novedosa); sin datos de validacion no puede acotarse este riesgo.
- Sesgos en los datos: al desconocerse el dataset de entrenamiento, no puede evaluarse el sesgo hacia determinadas familias quimicas, dianas o rangos de actividad.
- Licencia MIT: permite uso comercial y modificacion, pero exige conservar el aviso de copyright y la atribucion; conviene revisar las implicaciones del sello de autoria si se redistribuye una version reentrenada.
- Validacion experimental requerida: cualquier prediccion debe contrastarse con ensayos in vitro o in vivo antes de tomar decisiones terapeuticas o regulatorias.
- Fecha de creacion futura (2026-11-07): conviene verificar la integridad y procedencia del repositorio antes de confiar en el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/caiofusco/qsar-prov-a
- Repositorio de la plataforma QSAR IA: https://github.com/altobellibm/qsar_ia_project
