# namuguru/graft-410m-2k

## Resumen

`namuguru/graft-410m-2k` es un artefacto de interpretabilidad publicado por el usuario namuguru en Hugging Face, etiquetado como crosscoder y sparse autoencoder (SAE) y entrenado sobre el dataset `namuguru/canopy-crosscoder`. No es un modelo de lenguaje generativo, sino una herramienta de analisis de representaciones internas: un crosscoder que descompone y compara activaciones de modelos de lenguaje en espacios dispersos para estudiar que caracteristicas aprenden y como evolucionan.

El nombre sugiere que se trata de un crosscoder entrenado sobre representaciones de un modelo de ~410M de parametros (probablemente una variante de la familia Pythia-410M, aunque no se confirma en la informacion disponible) durante 2.000 pasos o sobre 2.000 checkpoints, lo que encaja con el tag `training-dynamics`. El repositorio ocupa 0,6 GB y su acceso esta restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de descargarlo.

Su relevancia radica en que los crosscoders permiten comparar caracteristicas entre dos o mas modelos o entre distintos puntos de entrenamiento de un mismo modelo, algo util para investigar dinámicas de entrenamiento, transferencia de caracteristicas y alineamiento mecanistico. La ficha se redacta con la informacion disponible en la model card; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (SAE) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, gated) |
| Formato de pesos | no disponible (repo de 0,6 GB) |

## Arquitectura y entrenamiento

La informacion disponible indica que el artefacto es un crosscoder combinado con un sparse autoencoder, orientado a interpretabilidad y a analisis de dinámicas de entrenamiento. Un crosscoder es una variante de SAE que aprende un diccionario compartido de caracteristicas dispersas a partir de activaciones de dos o mas fuentes (por ejemplo, dos modelos o dos checkpoints), de modo que cada caracteristica puede compararse entre ellas y detectar que representaciones son compartidas y cuales especificas de una fuente.

El tag `training-dynamics` y el sufijo `2k` del nombre apuntan a un entrenamiento de 2.000 pasos o a un seguimiento de 2.000 checkpoints, pero el numero exacto de tokens de entrenamiento, la composicion del dataset `namuguru/canopy-crosscoder`, el coeficiente de dispersidad (L1), el diccionario de caracteristicas y si hubo tecnicas como dead-feature resampling no estan disponibles en la informacion proporcionada. No se documenta el modelo base sobre el que se extrajeron las activaciones.

## Capacidades

- Analisis de representaciones: descompone activaciones de modelos de lenguaje en un diccionario de caracteristicas dispersas interpretables.
- Comparacion entre modelos o checkpoints: al ser un crosscoder, permite medir caracteristicas compartidas y especificas entre dos fuentes de activaciones.
- Seguimiento de dinámicas de entrenamiento: el tag `training-dynamics` indica que puede usarse para estudiar como emergen o desaparecen caracteristicas a lo largo del entrenamiento.
- Extraccion de caracteristicas para interpretabilidad mecanistica: util para localizar circuitos, neuronas o direcciones asociadas a conceptos.
- No es un modelo generativo: no soporta generacion de texto, tool calling, agentes, vision ni audio.
- Capacidades multilingues: no disponibles (el artefacto no procesa texto directamente).

## Casos de uso

- Analisis de interpretabilidad de un modelo base: cargar el crosscoder junto con las activaciones del modelo de ~410M y examinar que caracteristicas se activan ante prompts concretos, para identificar direcciones asociadas a conceptos como toxicidad, codigo o entidades.
- Estudio de dinamicas de entrenamiento: comparar caracteristicas entre checkpoints tempranos y tardios para detectar cuando emerge una capacidad o cuando se consolida una representacion, usando el tag `training-dynamics` como guia.
- Comparacion de dos modelos: entrenar o reutilizar el crosscoder para medir solapamiento de caracteristicas entre dos modelos de tamano similar y evaluar cuanto comparten sus representaciones internas.
- Investigacion de alineamiento mecanistico: localizar caracteristicas relacionadas con comportamientos indeseados y verificar si son compartidas entre modelos, como paso previo a tecnicas de edicion o steering.
- Deteccion de caracteristicas especificas de dominio: aislar caracteristicas activadas por codigo, matematicas o texto multilingue para construir clasificadores ligeros o sondas.
- Auditoria de modelos pequenos: al estar asociado a un modelo de ~410M, sirve para auditar modelos ligeros desplegables en consumer GPU, donde las tecnicas de interpretabilidad son mas baratas computacionalmente.
- Docencia y reproduccion: como ejemplo reproducible de pipeline de crosscoder sobre un modelo pequeno, util para cursos de interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de interpretabilidad y no de un modelo generativo, las metricas habituales (MMLU, HumanEval, GSM8K) no aplican directamente; las metricas relevantes serian reconstruccion, dispersidad, numero de caracteristicas muertas y fraccion de varianza explicada, ninguna de las cuales aparece en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 0,6 GB, por lo que el crosscoder cabe holgadamente en cualquier GPU consumer; el coste real depende de las activaciones del modelo base (~410M), que ocupan del orden de 1-2 GB en fp16.
- GPU recomendadas: cualquier GPU con >=4 GB de VRAM es suficiente para el crosscoder; para extraer activaciones del modelo base de ~410M basta una RTX 3060 o superior.
- Cabe en consumer GPU: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: no se documentan. Al ser un artefacto de investigacion, el uso tipico seria mediante scripts de PyTorch o librerias de SAE (por ejemplo, SAELens o TransformerLens, aunque no se confirma compatibilidad).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| namuguru/graft-410m-2k | Crosscoder / SAE | no disponible | no disponible | other | gated |
| SAEs de Pythia-410M (p. ej. SAELens) | Sparse autoencoder | no disponible | no aplica | variable | publico |
| Crosscoders de Anthropic (referencia) | Crosscoder | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento en la informacion proporcionada. La comparativa se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; la licencia `other` puede imponer restricciones adicionales de uso comercial que deben revisarse antes de cualquier despliegue.
- No es un modelo generativo: no puede usarse para generacion de texto, codigo, tool calling ni agentes; cualquier expectativa en ese sentido es incorrecta.
- Documentacion escasa: no se especifica el modelo base, el numero de caracteristicas, el coeficiente de dispersidad ni el dataset de activaciones, lo que dificulta reproducir o validar resultados.
- Riesgo de interpretacion erronea: las caracteristicas de un SAE o crosscoder no son necesariamente causales; conclusiones sobre comportamiento del modelo base deben validarse con intervenciones.
- Sesgos: al derivar de activaciones de un modelo de lenguaje, el crosscoder hereda los sesgos del modelo base, que no se documenta.
- Idiomas y contexto: no disponibles; el artefacto no tiene ventana de contexto propia.
- Caveat de produccion: pensado para investigacion, no para entornos de produccion; el repo de 0,6 GB y la falta de pipeline sugieren un uso experimental.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-410m-2k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
