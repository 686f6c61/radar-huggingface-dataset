# namuguru/crosscoder-410m-base

## Resumen

Crosscoder-410m-base es un crosscoder (una variante de autoencoder disperso, o sparse autoencoder) entrenado sobre las activaciones de un modelo de lenguaje de 410 millones de parametros, presumiblemente de la familia Pythia-410m. Lo desarrolla el usuario namuguru y se distribuye en Hugging Face bajo acceso restringido (gated). El artefacto no es un modelo generativo: es una herramienta de interpretabilidad mecanicista que descompone las activaciones internas del modelo base en caracteristicas latentes dispersas y potencialmente monosemanticas.

El interes tecnico del crosscoder radica en que permite comparar representaciones entre distintos puntos del entrenamiento o entre distintos modelos, algo que un autoencoder disperso clasico no facilita. Segun los tags del repositorio, esta orientado al estudio de "training dynamics", es decir, a rastrear como evolucionan las caracteristicas latentes a lo largo del entrenamiento del modelo base. El dataset asociado es `namuguru/canopy-crosscoder`.

El repositorio ocupa 1.2 GB, un tamano coherente con los pesos de un diccionario disperso de dimension latente moderada, aunque no se publican en la informacion disponible ni el numero de caracteristicas, ni la capa o capas objetivo, ni los hiperparametros de entrenamiento. La licencia figura como "other" y el acceso requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder sobre activaciones de un transformer de 410M) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: es un artefacto de interpretabilidad) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (repo de 1.2 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

Un crosscoder es una extension del autoencoder disperso en la que la capa de codificacion se aplica de forma compartida a las activaciones de multiples puntos de anclaje (por ejemplo, varias capas, varios checkpoints o varios modelos) y la decodificacion reconstruye cada uno de ellos por separado. Esto fuerza al diccionario latente a capturar caracteristicas comunes y especificas de cada fuente, lo que permite analizar la evolucion de las representaciones. No se dispone en la informacion proporcionada del detalle exacto de la arquitectura (dimension de entrada, numero de caracteristicas latentes, coeficiente de esparsidad, funcion de activacion del latente), ni del numero de tokens de activacion recolectados.

El tag "training-dynamics" sugiere que el crosscoder se entreno sobre activaciones extraidas de varios checkpoints intermedios del modelo de 410M durante su entrenamiento, de modo que las caracteristicas latentes puedan alinearse entre etapas. El dataset `namuguru/canopy-crosscoder` seria la fuente de esas activaciones o el resultado del analisis. No consta informacion sobre el modelo base exacto, las capas seleccionadas ni el procedimiento de optimizacion.

## Capacidades

- Extraccion de caracteristicas latentes dispersas a partir de las activaciones internas de un modelo de 410M.
- Analisis de dinamica de entrenamiento: comparacion de caracteristicas entre checkpoints o etapas.
- Interpretabilidad comparativa entre capas o modelos mediante representaciones compartidas.
- Analisis de monosemanticidad y de superposicion en las activaciones del modelo base.
- No genera texto, no razona, no ejecuta codigo ni soporta tool calling: es un artefacto de analisis.
- No dispone de capacidades multilingues propias; hereda las del modelo base solo en la medida en que sus activaciones se analicen.

## Casos de uso

- Auditoria de representaciones internas: cargar el crosscoder y proyectar activaciones de un checkpoint de Pythia-410m para identificar caracteristicas latentes activas en una tarea concreta y comprobar si son estables entre capas.
- Estudio de dinamica de entrenamiento: comparar los coeficientes latentes obtenidos en distintos checkpoints para detectar cuando emerge una caracteristica (por ejemplo, deteccion de sintaxis o de entidades) y en que fase del preentrenamiento se consolida.
- Investigacion en seguridad y alineamiento: localizar caracteristicas asociadas a comportamientos indeseados mediante el diccionario disperso y evaluar su activacion ante prompts de prueba, como paso previo a tecnicas de steering o ablacion.
- Analisis de superposicion: medir cuantas caracteristicas latentes se activan simultaneamente para un input dado y estimar el grado de polisemanticidad de las neuronas del modelo base.
- Docencia y reproducibilidad: usar el artefacto como ejemplo practico de pipeline de interpretabilidad (recoleccion de activaciones, entrenamiento de SAE, evaluacion de reconstruccion) en cursos o laboratorios.
- Comparacion entre modelos pequenos: si se dispone de crosscoders equivalentes sobre otros modelos de ~400M, alinear diccionarios para estudiar que caracteristicas son universales y cuales especificas de cada arquitectura o corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Para un artefacto de interpretabilidad los indicadores relevantes serian la varianza explicada, la tasa de caracteristicas muertas y las metricas de autointerpretabilidad, ninguno de los cuales figura en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo pesa 1.2 GB, por lo que los pesos en precision original caben holgadamente en cualquier GPU consumer con 8 GB o mas. El cuello de botella real es la memoria necesaria para ejecutar el modelo base de 410M y almacenar sus activaciones.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB para el modelo base de 410M mas el crosscoder; RTX 3060/4060 en adelante. Para recoleccion de activaciones a gran escala, A100 o H100 reducen el tiempo de proceso.
- Cabe en GPU consumer: si, siempre que se disponga de suficiente RAM/VRAM para el modelo base y los lotes de activaciones.
- Opciones de despliegue: carga directa con PyTorch y la libreria de interpretabilidad correspondiente (por ejemplo, TransformerLens o SAELens, si el formato es compatible); no aplica vLLM, llama.cpp ni Ollama, que estan pensados para modelos generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo base | Tipo | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| crosscoder-410m-base (namuguru) | 410M (presumiblemente Pythia) | Crosscoder | no aplica | other | Restringido (gated) |
| SAE de Pythia-410m (comunidad EleutherAI / SAELens) | Pythia-410m | Sparse autoencoder | no aplica | habitualmente MIT/Apache | Publico |
| Crosscoder de la familia "crosscoders" de Anthropic | Modelos pequenos de investigacion | Crosscoder | no aplica | no disponible | Variable |

La comparacion cuantitativa (numero de caracteristicas, esparsidad, varianza explicada) no esta disponible en la informacion proporcionada para ninguno de los artefactos.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; no es descargable de forma anonima.
- Licencia "other": no se especifican los terminos exactos, por lo que el uso comercial debe verificarse antes de cualquier despliegue.
- No es un modelo de lenguaje: no debe emplearse para generacion, razonamiento ni tareas de NLP; su unico proposito es el analisis de activaciones.
- Dependencia del modelo base: los resultados solo son validos para el modelo y las capas concretas sobre las que se entreno; extrapolar a otros modelos carece de garantia.
- Sin documentacion publica de hiperparametros: la ausencia de detalles sobre esparsidad, numero de caracteristicas y datos de entrenamiento limita la reproducibilidad.
- Riesgo de caracteristicas muertas o poco interpretables, comun en autoencoders dispersos; no se publican metricas que lo cuantifiquen.
- Fecha de creacion futura en los metadatos (2026-12-09), lo que puede indicar un artefacto de prueba o un error de registro; conviene verificar la integridad antes de usarlo.
- Sin datos de sesgo ni de alucinacion aplicables, al no ser un modelo generativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/crosscoder-410m-base
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
