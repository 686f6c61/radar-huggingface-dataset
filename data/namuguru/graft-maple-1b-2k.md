# namuguru/graft-maple-1b-2k

## Resumen

`namuguru/graft-maple-1b-2k` es un artefacto publicado en Hugging Face por el usuario `namuguru` bajo las etiquetas `crosscoder`, `sparse-autoencoder`, `interpretability` y `training-dynamics`. Por la nomenclatura y las etiquetas, se trata de un crosscoder (un sparse autoencoder entrenado sobre las activaciones de dos o mas modelos para comparar sus representaciones internas) asociado a un modelo base de aproximadamente 1.000 millones de parametros y a una ventana o paso de entrenamiento de 2.000 ("2k"). No es, por tanto, un modelo generativo desplegable, sino una herramienta de interpretabilidad mecanicista.

El repositorio ocupa 2,3 GB y esta vinculado al dataset `namuguru/canopy-crosscoder`, lo que sugiere que los pesos se entrenaron sobre activaciones extraidas de un corpus propio. La ficha de Hugging Face no declara pipeline, idiomas ni detalles de arquitectura del modelo subyacente, y el acceso esta restringido (gated): es necesario aceptar las condiciones en la plataforma antes de descargar los ficheros.

Su relevancia es acotada pero especifica: los crosscoders permiten estudiar como cambian las caracteristicas latentes entre dos modelos o entre dos checkpoints de un mismo modelo, lo que resulta util para analisis de dinamica de entrenamiento, deteccion de caracteristicas compartidas y comparacion de representaciones. No hay informacion publica sobre resultados, benchmarks ni adopcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder sobre activaciones de modelos; arquitectura interna no disponible) |
| Parametros totales | no disponible (el sufijo "1b" sugiere un modelo base de ~1.000 millones de parametros, no confirmado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other (condiciones especificas no detalladas; acceso gated) |
| Formato de pesos | no disponible (repo de 2,3 GB; se desconoce si safetensors, PyTorch u otro) |

## Arquitectura y entrenamiento

Las etiquetas del repositorio indican que se trata de un crosscoder combinado con un sparse autoencoder, orientado a interpretabilidad y a dinamica de entrenamiento. Un crosscoder de este tipo se entrena para reconstruir las activaciones de dos o mas modelos (o de dos checkpoints) mediante un diccionario latente disperso compartido, de modo que las caracteristicas aprendidas puedan clasificarse como compartidas, especificas de un modelo o especificas de un checkpoint.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset `namuguru/canopy-crosscoder`, la funcion de perdida exacta, la tasa de dispersion objetivo ni si se aplicaron tecnicas de regularizacion adicionales. Tampoco se documenta que modelo o modelos subyacentes se usaron para extraer las activaciones, ni en que capas o componentes (atencion, MLP, residual) se recogieron. El sufijo "2k" podria referirse a un tamano de diccionario, a un numero de pasos o a una ventana de contexto, pero no hay confirmacion en la informacion disponible.

## Capacidades

- Extraccion de caracteristicas latentes dispersas a partir de activaciones de modelos transformer.
- Comparacion de representaciones entre dos modelos o dos checkpoints (analisis de caracteristicas compartidas y especificas).
- Analisis de dinamica de entrenamiento: seguimiento de la evolucion de caracteristicas a lo largo del entrenamiento.
- Soporte de interpretabilidad mecanicista: identificacion de circuitos y caracteristicas monosesemanticas.
- No es un modelo generativo: no produce texto, codigo ni respuestas.
- Soporte de tool calling / function calling: no disponible (no aplica).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingues: no disponibles (no aplica).
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Analisis de interpretabilidad comparada: entrenar o cargar el crosscoder para identificar que caracteristicas latentes comparten dos modelos de ~1B de parametros y cuales son exclusivas de cada uno, lo que ayuda a decidir que modelo destilar o fusionar.
- Seguimiento de dinamica de entrenamiento: aplicar el crosscoder a checkpoints intermedios de un mismo modelo para observar cuando emergen caracteristicas concretas (por ejemplo, detectores de sintaxis o de entidades) y correlacionarlo con caidas de perdida.
- Auditoria de sesgos: localizar caracteristicas latentes asociadas a topicos sensibles y comparar su presencia entre modelos para detectar diferencias de representacion antes de desplegar.
- Investigacion de mecanismos de edicion de modelos: usar las direcciones latentes del crosscoder como candidatas para intervenciones (ablacion o amplificacion de caracteristicas) y medir el efecto en el comportamiento del modelo base.
- Deteccion de deriva entre versiones: comparar un checkpoint pre-entrenado y otro ajustado con instrucciones para cuantificar que caracteristicas se preservan y cuales se reescriben durante el ajuste.
- Docencia y reproduccion de experimentos: servir como artefacto de referencia en cursos o articulos sobre sparse autoencoders y crosscoders, siempre que se acepten las condiciones de acceso en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de interpretabilidad y no de un modelo generativo, las metricas habituales (MMLU, HumanEval, GSM8K) no aplican; las metricas relevantes serian de reconstruccion (MSE, varianza explicada), dispersion (L0, L1) y fraccion de caracteristicas compartidas, ninguna de las cuales aparece documentada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 2,3 GB, lo que sugiere que los pesos en precision de 16 bits cabrian en una GPU consumer de 8-12 GB, pero no se confirma el formato ni el modelo base sobre el que se aplican las activaciones.
- GPU recomendadas: no disponible. Para ejecutar el crosscoder en si, una RTX 4090 o A100 seria suficiente; para extraer activaciones del modelo base de ~1B, se requeriria ademas VRAM para ese modelo (aproximadamente 2-4 GB en fp16, estimacion no confirmada).
- Cabe en GPU consumer: probablemente si, en tarjetas con 8 GB o mas, siempre que el modelo base y el crosscoder se carguen por separado o con cuantizacion; no confirmado.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al no ser un modelo generativo, estas herramientas no aplican directamente. El uso esperado seria mediante scripts de PyTorch o librerias de interpretabilidad (por ejemplo, TransformerLens o nnsight), aunque no se confirma en la informacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-maple-1b-2k | Crosscoder / SAE | no disponible (~1B base sugerido) | no disponible | other (gated) | Hugging Face, acceso restringido |
| Alternativas publicas de crosscoders | Crosscoder / SAE | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas. Existen crosscoders publicos de otros autores y sparse autoencoders de referencia (por ejemplo, los publicados por laboratorios de interpretabilidad), pero no se han incluido datos verificables en la informacion proporcionada, por lo que la comparativa queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al derivarse de las activaciones de un modelo base no identificado, heredaria los sesgos de ese modelo, pero se desconoce cual es.
- Riesgo de alucinacion: no aplica directamente al crosscoder, pero si al modelo base sobre el que se usa; no hay informacion al respecto.
- Limitaciones de contexto o idioma: no disponibles; no se declaran idiomas soportados ni ventana de contexto.
- Restricciones de licencia: la licencia es "other" y el acceso esta restringido (gated). Es obligatorio aceptar las condiciones en Hugging Face antes de descargar; no se detallan los terminos de uso comercial, por lo que debe revisarse la licencia completa antes de cualquier uso en produccion o publicacion.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia (2026-12-12), lo que indica que es un artefacto muy reciente y sin validacion externa. No hay model card con instrucciones de uso, ni pipeline declarado, ni ejemplos de codigo. No debe asumirse que los pesos esten listos para uso sin verificar su contenido y su correspondencia con el modelo base.
- Al no ser un modelo generativo, no debe intentarse cargar con pipelines de texto de Hugging Face ni con servidores de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-maple-1b-2k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
