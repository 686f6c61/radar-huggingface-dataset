# namuguru/graft-410m

## Resumen

Graft-410m es un artefacto de interpretabilidad publicado por el usuario namuguru en Hugging Face, no un modelo de lenguaje generativo al uso. Sus etiquetas lo identifican como un *crosscoder* y *sparse autoencoder* (SAE) orientado al estudio de la dinámica de entrenamiento, entrenado sobre el dataset `namuguru/canopy-crosscoder`. El repositorio ocupa 1,2 GB y esta sujeto a acceso restringido (gated), por lo que requiere aceptar condiciones en la plataforma antes de la descarga.

La informacion publica disponible es muy limitada: no se especifican arquitectura, numero de parametros, longitud de contexto ni idiomas soportados. El sufijo "410m" del identificador sugiere una vinculacion con un modelo base de aproximadamente 410 millones de parametros (posiblemente Pythia-410M, frecuente en estudios de crosscoders), pero este dato no esta confirmado en la informacion proporcionada.

Por su naturaleza, el artefacto esta pensado para investigadores que analizan representaciones internas y su evolucion durante el entrenamiento, no para despliegue en produccion ni para tareas de generacion de texto. Cualquier uso practico requerira consultar la model card original y las condiciones de la licencia "other" en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | crosscoder / sparse autoencoder (segun etiquetas del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (requiere revision de los terminos en Hugging Face) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La unica informacion tecnica verificable proviene de las etiquetas del repositorio: crosscoder, sparse-autoencoder, interpretability y training-dynamics, con el dataset `namuguru/canopy-crosscoder` como fuente de entrenamiento. Un crosscoder es una variante de sparse autoencoder disenada para comparar o alinear representaciones entre dos modelos (o entre dos checkpoints de un mismo modelo), descomponiendo activaciones en caracteristicas dispersas compartidas y especificas. La etiqueta "training-dynamics" apunta a que el artefacto se entrena para rastrear como evolucionan esas caracteristicas a lo largo del entrenamiento.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales. El tamano del repositorio (1,2 GB) es coherente con un conjunto de pesos de SAE o crosscoder de escala moderada, pero no permite inferir la dimension del modelo base ni del diccionario de caracteristicas.

## Capacidades

- Extraccion y descomposicion de caracteristicas dispersas a partir de activaciones internas de un modelo base (funcion propia de un crosscoder/SAE).
- Analisis comparativo de representaciones entre checkpoints o entre modelos, segun la naturaleza del crosscoder.
- Estudio de dinamica de entrenamiento: seguimiento de la aparicion, consolidacion o desaparicion de caracteristicas a lo largo del entrenamiento.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Generacion de texto, codigo, matematicas o vision: no disponible (no es un modelo generativo).

## Casos de uso

- Investigacion en interpretabilidad mecanicista: usar el crosscoder para descomponer activaciones de un transformer de ~410M de parametros en caracteristicas interpretables y estudiar que circuitos se activan ante entradas concretas.
- Analisis de dinamica de entrenamiento: comparar las caracteristicas extraidas en distintos checkpoints para identificar en que fase del entrenamiento emerge una capacidad concreta.
- Deteccion de caracteristicas compartidas entre modelos: emplear la naturaleza de crosscoder para aislar representaciones comunes entre dos modelos emparentados y distinguirlas de las especificas de cada uno.
- Auditoria de sesgos y comportamientos: localizar direcciones o caracteristicas asociadas a comportamientos indeseados y monitorizar su presencia en las activaciones.
- Investigacion academica reproducible: servir como artefacto complementario en publicaciones sobre SAEs y crosscoders, dado que el dataset de entrenamiento esta referenciado en el propio repositorio.
- Base para experimentos de steering o edicion de activaciones: las caracteristicas dispersas pueden reutilizarse para intervenir sobre las activaciones del modelo base en tareas de control de comportamiento.
- Docencia en cursos de interpretabilidad: ejemplo practico de pipeline SAE/crosscoder sobre un modelo pequeno, aunque el acceso gated limita su distribucion masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio pesa 1,2 GB, lo que sugiere que los pesos caben en cualquier GPU consumer con al menos 4-6 GB de VRAM libre, dependiendo del framework y del modelo base sobre el que se apliquen las activaciones.
- GPU recomendadas: no disponible. Para analisis de activaciones de un modelo de ~410M de parametros, una RTX 3060 o superior seria suficiente en la mayoria de escenarios; para modelos base mayores, se requeriria A100/H100.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio, aunque no confirmado.
- Opciones de despliegue: no disponibles; al ser un artefacto de interpretabilidad, el uso tipico seria mediante scripts de PyTorch o librerias especializadas en SAEs (por ejemplo, TransformerLens o SAELens), no mediante vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye artefactos comparables ni datos de rendimiento que permitan establecer una comparacion rigurosa con otros crosscoders o SAEs publicos.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el repositorio, lo que puede limitar la reproducibilidad y el uso en entornos automatizados.
- Licencia "other": los terminos exactos no estan detallados en la informacion disponible; es imprescindible revisar la licencia antes de cualquier uso comercial o redistribucion.
- Ausencia de model card publica detallada en la informacion proporcionada: no se puede verificar el modelo base, la dimension del diccionario, el numero de caracteristicas ni la metodologia de evaluacion.
- No es un modelo generativo: no debe emplearse para tareas de texto, codigo o razonamiento; su valor es exclusivamente analitico.
- Riesgo de interpretaciones erroneas: las caracteristicas de un SAE/crosscoder no son necesariamente monosemanticas ni causalmente relevantes; cualquier conclusion requiere validacion experimental.
- Sesgos heredados: cualquier sesgo presente en el modelo base o en el dataset `canopy-crosscoder` se reflejara en las caracteristicas extraidas.
- Sin datos de benchmarks ni de validacion externa: no es posible avalar su calidad frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/graft-410m
- Dataset de entrenamiento referenciado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
