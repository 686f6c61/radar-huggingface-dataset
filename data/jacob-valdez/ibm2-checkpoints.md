# jacob-valdez/ibm2-checkpoints

## Resumen

IBM-2 es un codebase de investigacion que construye un modelo estructural de cerebro y cuerpo con anatomia explicita y lo evalua en tareas de prediccion neuronal, respuesta a estimulacion y tareas corporales bajo protocolos preregistrados. El repositorio `jacob-valdez/ibm2-checkpoints` publica un subconjunto de checkpoints de entrenamiento de IBM-2 cuya licencia de datos permite redistribuir modelos derivados. No es un modelo de lenguaje ni un modelo generativo de proposito general: es una coleccion de artefactos de investigacion en neurociencia computacional.

Tras la revision del 10 de octubre de 2026, el autor retiro 351 ficheros correspondientes a checkpoints de fMRI dependientes de la parcelacion Yeo-2011, a la espera de una licencia de redistribucion (sus configuraciones embeben los seis centroides de red de dicha parcelacion). Quedan 23 checkpoints entrenados exclusivamente con datos sinteticos generados dentro del propio codebase. El repositorio ocupa 0.0 GB y no registra descargas ni likes.

El autor declara explicitamente que estos checkpoints son artefactos de investigacion, no modelos validados: no se reclama validez biologica, utilidad clinica ni posicion en benchmarks. Los resultados registrados corresponden a smokes de ingenieria y gates sinteticos, varios de ellos negativos o no puntuados. La relevancia actual es acotada: sirve como ejemplo de gestion de licencias en la publicacion de checkpoints y como material reproducible para quien trabaje con el codebase IBM-2 en el commit indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo estructural cerebro/cuerpo con anatomia explicita (detalles no disponibles en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC0-1.0 |
| Formato de pesos | `.pt` (`torch.save` con `state_dict`, `optimizer`, `config`, `config_sha256`, `provenance`, `progress` y estado RNG) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de los modulos (capas, dimensiones, tipo de bloque). Lo que si se especifica es el formato de serializacion: cada `.pt` es un diccionario de `torch.save` que requiere el codigo fuente de IBM-2 en el commit listado para reconstruir el modulo, y su carga exige `torch.load(path, weights_only=False)` por tratarse de pickle. Las configuraciones embebidas pueden contener rutas absolutas locales originales.

El entrenamiento de los 23 checkpoints restantes usa exclusivamente datos sinteticos generados en el propio codebase (por ejemplo, el fixture `covariance_contrast_fixture` en `src/ibm/experiments/supervised_diagnosis.py`). No se incluyen datasets, datos reservados o sellados, ni predicciones: solo ficheros de checkpoint, la model card y un `manifest.json` con sha256 por fichero. Ningun checkpoint se entreno con datos de test reservados o sellados. Los checkpoints entrenados con datos de licencia no resuelta, no comercial, share-alike poco clara, DUA o solo local (EEGMMIDB, Sleep-EDF, THINGS, LibriBrain, OSF wsgzp, Midnight Scan Club, NLB/DANDI, assets de modelo corporal y todo modelo que embeba el atlas BrainGraph/DK83) no se subieron.

## Capacidades

- No es un modelo de lenguaje: no genera texto, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso de proposito general.
- No tiene capacidades multilingues.
- No dispone de modo thinking, vision ni audio.
- Los modulos entrenados abordan, segun el protocolo, prediccion neuronal, respuesta a estimulacion y tareas corporales, pero los checkpoints publicados son smokes sinteticos de ingenieria, demos y gates sinteticos, no modelos funcionales.
- Requiere el codebase IBM-2 en el commit correspondiente para instanciar los modulos.

## Casos de uso

- Reproduccion de smokes de ingenieria: cargar los checkpoints de `checkpoints (legacy synthetic demos)` con el commit `ab5ec8c` para verificar que el pipeline de entrenamiento y serializacion funciona de extremo a extremo en una anatomia de demo y un fixture de alcance de codo.
- Auditoria de gestion de licencias: usar el historial de retirada del 10-10-2026 (351 ficheros fMRI retirados por la parcelacion Yeo-2011) como caso de estudio de como separar checkpoints redistribuibles de los que no lo son.
- Validacion de gates sinteticos negativos: reproducir el gate de `out/field-comparison-v2/synthetic` (15 ficheros, 3 semillas) para confirmar que ningun brazo de fine-tuning con null cero pasa y que el sesgo corto supera al ablacionado (0.658 frente a 0.508).
- Desarrollo sobre el codebase IBM-2: emplear los checkpoints como punto de partida para pruebas de integracion del modulo `supervised_diagnosis` con el fixture de covarianza en memoria.
- Docencia sobre artefactos de investigacion: mostrar a estudiantes la diferencia entre un checkpoint de investigacion no validado y un modelo publicado con benchmarks, usando los resultados registrados (ft_bias held-out 0.90 borderline con flag float fallido, ft_ablated 0.50 que memoriza).
- Verificacion de integridad de artefactos: comprobar los sha256 de `manifest.json` contra los ficheros descargados antes de cargarlos con pickle, como practica de cadena de custodia en repositorios de investigacion.

## Benchmarks y rendimiento

Los unicos resultados registrados son de gates sinteticos internos, no comparables con benchmarks estandar:

| Protocolo | Configuracion | Resultado registrado |
|---|---|---|
| Field comparison v2 synthetic gate | short bias frente a ablated frente a random-null-key, 3 semillas | Negativo: ningun brazo de FT con null cero pasa; short bias 0.658 frente a ablated 0.508; random null key 0.867 |
| Field comparison stage 3 (synthetic covariance gate) | FT ft_bias | Held-out 0.90 (borderline, flag float fallido); semilla unica |
| Field comparison stage 3 (synthetic covariance gate) | FT ft_ablated | Held-out 0.50 (memoriza); semilla unica |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es 0.0 GB, lo que sugiere checkpoints de pocos MB, pero no se especifica el numero de parametros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probablemente si dado el tamano del repositorio, pero no confirmado en la informacion proporcionada.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; la carga requiere el codigo fuente de IBM-2 y `torch.load(..., weights_only=False)`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada modelos comparables de la misma categoria (checkpoints de investigacion en neurociencia computacional con modelo estructural cerebro/cuerpo).

## Limitaciones y advertencias

- Estos checkpoints son artefactos de investigacion, no modelos validados: no se reclama validez biologica, utilidad clinica ni posicion en benchmarks.
- Varios de los resultados registrados son negativos o no puntuados (smokes de ingenieria, gates negativos, semilla unica en el stage 3).
- La carga requiere pickle (`weights_only=False`): solo debe hacerse si se confia en el repositorio; las configuraciones embebidas pueden contener rutas absolutas locales originales.
- Dependencia estricta del codigo fuente de IBM-2 en el commit indicado; sin el, los `.pt` no se pueden reconstruir.
- El subconjunto fMRI quedo retirado el 10-10-2026 por falta de licencia de redistribucion de la parcelacion Yeo-2011; no esta disponible publicamente.
- Sin datos de sesgo, alucinacion o cobertura idiomatica por no ser un modelo de lenguaje.
- La licencia CC0-1.0 cubre los ficheros de checkpoint, pero no implica derechos sobre el codebase IBM-2 ni sobre datos de terceros no incluidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jacob-valdez/ibm2-checkpoints
