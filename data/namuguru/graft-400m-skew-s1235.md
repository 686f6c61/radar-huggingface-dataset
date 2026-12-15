# namuguru/graft-400m-skew-s1235

## Resumen

`namuguru/graft-400m-skew-s1235` es un artefacto de interpretabilidad publicado por el usuario namuguru en Hugging Face, etiquetado como crosscoder y sparse-autoencoder, y entrenado sobre el dataset `namuguru/canopy-crosscoder`. No es un modelo de lenguaje generativo: se trata de un componente de analisis (un crosscoder, es decir, un sparse autoencoder entrenado de forma conjunta sobre las activaciones de dos o mas modelos) cuyo objetivo es descomponer representaciones internas en caracteristicas dispersas y comparables entre modelos.

El nombre sugiere un crosscoder de aproximadamente 400 millones de parametros, con una configuracion de sesgo ("skew") y una semilla o ejecucion identificada como `s1235`, orientada al estudio de dinamicas de entrenamiento. El repositorio ocupa 1,2 GB y esta sujeto a acceso restringido (gated), por lo que su descarga requiere aceptar condiciones en Hugging Face.

Su relevancia es acotada pero especifica: resulta util para investigadores que trabajan en interpretabilidad mecanicista, extraccion de caracteristicas y comparacion de representaciones entre checkpoints o modelos, no para tareas de inferencia de proposito general. La informacion publica disponible es muy limitada: no consta pipeline, idiomas, resultados de benchmarks ni documentacion tecnica en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según etiquetas del repositorio) |
| Parametros totales | Aproximadamente 400 millones (inferido del nombre del repositorio; no confirmado en la ficha) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | No disponible (el repositorio ocupa 1,2 GB; no se especifica el formato de los ficheros) |

## Arquitectura y entrenamiento

La unica informacion arquitectonica disponible proviene de las etiquetas del repositorio: `crosscoder`, `sparse-autoencoder`, `interpretability` y `training-dynamics`. Un crosscoder es una variante de sparse autoencoder disenada para entrenarse sobre las activaciones de varios modelos (o de varios checkpoints de un mismo modelo) de forma simultanea, de modo que las caracteristicas aprendidas sean comparables entre ellos y permitan medir similitud, divergencia o especializacion de representaciones.

El dataset asociado es `namuguru/canopy-crosscoder`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, las funciones de perdida, el coeficiente de dispersidad, la tasa de aprendizaje, ni si se emplearon tecnicas como RLHF o DPO (poco habituales en este tipo de artefactos). Tampoco se documenta que modelos base se usaron para extraer las activaciones ni que innovaciones concretas introduce la configuracion "skew" del nombre.

## Capacidades

- Extraccion de caracteristicas dispersas a partir de activaciones internas de modelos de lenguaje.
- Analisis comparativo de representaciones entre modelos o checkpoints, gracias a la naturaleza conjunta del crosscoder.
- Estudio de dinamicas de entrenamiento (la etiqueta `training-dynamics` sugiere seguimiento de la evolucion de caracteristicas a lo largo del entrenamiento).
- Soporte de tool calling / function calling: no disponible; no es un modelo generativo.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Analisis de interpretabilidad en investigacion academica: el crosscoder permite descomponer activaciones de un modelo en caracteristicas interpretables y estudiar que neuronas o direcciones se activan ante conceptos concretos, lo que facilita auditorias de comportamiento interno.
- Comparacion entre checkpoints de un mismo modelo: al entrenarse de forma conjunta sobre varios puntos del entrenamiento, permite medir que caracteristicas aparecen, desaparecen o se reorientan durante el proceso de entrenamiento.
- Deteccion de caracteristicas compartidas entre modelos distintos: util para estudiar si dos modelos de arquitectura o tamano similar representan la misma informacion de forma equivalente, un paso previo a tecnicas de transferencia o destilacion.
- Auditoria de sesgos y conceptos sensibles: las caracteristicas dispersas pueden inspeccionarse para localizar direcciones asociadas a topicos concretos, lo que ayuda a documentar sesgos representacionales.
- Investigacion sobre seguridad y alineamiento: el analisis de caracteristicas internas se usa para identificar representaciones asociadas a comportamientos no deseados (por ejemplo, evasion de instrucciones) antes de desplegar un modelo.
- Reproduccion de experimentos de dinamicas de entrenamiento: el identificador `s1235` sugiere una ejecucion concreta con una semilla determinada, lo que facilita la replicabilidad de estudios comparativos sobre el efecto de la inicializacion o del orden de los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de interpretabilidad y no de un modelo de lenguaje, las metricas habituales (MMLU, HumanEval, GSM8K) no son aplicables; en su lugar se usarian metricas especificas de sparse autoencoders (por ejemplo, L0, varianza explicada o fraccion de caracteristicas muertas), que no constan en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa, un crosscoder de unos 400 millones de parametros en precision de 16 bits ocuparia del orden de 0,8 GB solo en pesos, mas el espacio necesario para las activaciones del modelo base sobre el que se aplica.
- GPU recomendadas: no disponible. Para cargar el artefacto en memoria basta una GPU consumer con 8-12 GB de VRAM; para aplicar el crosscoder sobre activaciones de un modelo base grande se necesitaria ademas la VRAM de dicho modelo.
- Cabe en GPU consumer: previsiblemente si, aunque no hay confirmacion en la documentacion.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al no ser un modelo generativo, estas herramientas no son directamente aplicables.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (crosscoders publicados por otros autores) con datos verificables de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La ficha de Hugging Face no documenta arquitectura detallada, datos de entrenamiento ni metricas, por lo que cualquier uso en produccion o en investigacion publicada exigiria contactar con el autor o inspeccionar los ficheros del repositorio.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el artefacto, lo que puede limitar la reproducibilidad automatica en pipelines.
- La licencia es `other`, sin texto de licencia visible en la informacion proporcionada; no se puede asumir permiso para uso comercial ni para redistribucion.
- Al ser un artefacto de interpretabilidad, no genera texto ni responde a instrucciones; no debe confundirse con un modelo de lenguaje utilizable.
- El tamano de 400 millones de parametros es una inferencia a partir del nombre del repositorio y no esta confirmado en la documentacion.
- No hay informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica, ya que el artefacto no produce salidas textuales.
- La fecha de creacion indicada (2026-12-15) es posterior a la fecha actual de redaccion de esta ficha segun la informacion disponible; conviene verificar la vigencia del repositorio antes de citarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/graft-400m-skew-s1235
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Perfil del autor: https://huggingface.co/namuguru
- Paper, blog o demo: no disponible.
