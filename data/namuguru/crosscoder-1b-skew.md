# namuguru/crosscoder-1b-skew

## Resumen

`namuguru/crosscoder-1b-skew` es un crosscoder (una variante de sparse autoencoder diseñada para comparar representaciones internas entre dos o más modelos) publicado por el usuario namuguru en Hugging Face. El repositorio tiene un tamano de 4,8 GB y esta etiquetado con los términos `crosscoder`, `sparse-autoencoder`, `interpretability` y `training-dynamics`, lo que lo situa en el campo de la interpretabilidad mecanicista: el objetivo tipico de este tipo de artefactos es descomponer las activaciones de una o varias redes neuronales en caracteristicas dispersas y comparables entre si.

El sufijo "skew" del nombre sugiere que el crosscoder se ha entrenado sobre un regimen concreto de dinámica de entrenamiento (posiblemente con distribuciones de activaciones sesgadas o desbalanceadas entre los modelos comparados), aunque la model card no documenta explícitamente esta decisión. El repositorio esta asociado al dataset `namuguru/canopy-crosscoder`, que presumiblemente contiene los datos de entrenamiento.

La relevancia de este artefacto es acotada y muy especializada: no es un modelo generativo, sino una herramienta de análisis que permite a investigadores estudiar como se representan las caracteristicas internas en modelos de aproximadamente 1B de parametros (a juzgar por el nombre) y comparar dichas representaciones entre checkpoints o arquitecturas. Su acceso esta restringido (gated) y no cuenta con descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder sobre activaciones); detalles exactos no disponibles |
| Parametros totales | no disponible (el nombre sugiere modelos base de ~1B, pero no se confirma) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no especificados; acceso gated) |
| Formato de pesos | no disponible (repo de 4,8 GB; probablemente safetensors o similar, sin confirmar) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del crosscoder: no se especifica el numero de caracteristicas latentes, la tasa de dispersión (L1 o similar), ni el numero de modelos o checkpoints comparados. Por la naturaleza del artefacto, cabe esperar un encoder lineal compartido o por modelo y un decoder comun que reconstruye las activaciones de cada red, pero estos detalles no estan documentados en la informacion proporcionada.

Tampoco se documentan el volumen de tokens de activaciones recolectadas, la composicion del dataset `namuguru/canopy-crosscoder`, ni si se aplicaron tecnicas de regularizacion adicionales (por ejemplo, reanimacion de caracteristicas muertas o normalizacion por capa). El termino "skew" en el nombre podria referirse a un sesgo controlado en la distribucion de entrenamiento, pero no hay confirmacion textual en la informacion disponible.

## Capacidades

- Extraccion de caracteristicas dispersas a partir de activaciones internas de modelos de lenguaje (interpretabilidad mecanicista).
- Comparacion de representaciones entre modelos o checkpoints (crosscoder multi-modelo).
- Analisis de dinamica de entrenamiento, segun la etiqueta `training-dynamics`.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No dispone de capacidades multilingues, vision ni audio.
- No se documenta modo thinking ni ninguna capacidad conversacional.

## Casos de uso

- Analisis de interpretabilidad comparada: cargar las activaciones de dos checkpoints de un modelo de ~1B y usar el crosscoder para identificar caracteristicas compartidas y especificas de cada checkpoint, facilitando el estudio de que aprende cada fase de entrenamiento.
- Deteccion de caracteristicas sesgadas: dado el sufijo "skew", el artefacto puede emplearse para localizar direcciones latentes sobrerrepresentadas en una de las redes comparadas y analizar su impacto en el comportamiento.
- Auditoria de modelos previa a despliegue: inspeccionar que caracteristicas internas se activan ante dominios sensibles (toxicity, sesgo de genero, etc.) antes de publicar un modelo de 1B en produccion.
- Investigacion academica sobre dinamica de entrenamiento: usar el crosscoder como instrumento de medida para comparar la evolucion de representaciones a lo largo de checkpoints intermedios.
- Reproduccion de experimentos de interpretabilidad: el dataset `namuguru/canopy-crosscoder` permite reentrenar o validar el crosscoder en un entorno controlado.
- Docencia y formacion: servir como ejemplo practico de crosscoder en cursos de interpretabilidad mecanicista, dado su tamano manejable (4,8 GB) frente a SAEs de modelos mucho mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Un repo de 4,8 GB sugiere pesos en el rango de 1-2 GB en fp16, pero se desconoce el desglose exacto (encoder/decoder, numero de modelos).
- GPU recomendadas: no disponible. Por tamano, una GPU consumer con 8-16 GB de VRAM (RTX 3060, 4060 Ti, 4070) deberia bastar para cargar los pesos, pero no se confirma.
- Cabe en GPU consumer: probablemente si, aunque no confirmado.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplica, al no ser un modelo generativo). El uso tipico seria via PyTorch y las librerias de interpretabilidad (TransformerLens, SAELens, nnsight), aunque no se confirma compatibilidad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/crosscoder-1b-skew | Crosscoder (SAE comparativo) | no disponible | no aplica | other (gated) | Hugging Face, acceso restringido |
| SAELens (libreria + SAEs publicos) | SAE por modelo | variable | no aplica | MIT (libreria) | Abierto |
| Gemma Scope | SAE por capa | variable | no aplica | Gemma Terms | Abierto con condiciones |
| Anthropic / OpenAI SAEs publicos | SAE por modelo | variable | no aplica | variable | Parcialmente abierto |

No se dispone de datos comparativos de rendimiento (reconstruction loss, L0, etc.) entre este crosscoder y las alternativas citadas.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que limita la reproducibilidad inmediata.
- Licencia "other" sin texto visible: no se puede confirmar si el uso comercial esta permitido; hay que revisar los terminos del repositorio antes de cualquier uso en produccion.
- Falta de documentacion: no se especifican hiperparametros, dataset, ni metricas de calidad (L0, varianza explicada, caracteristicas muertas), lo que dificulta evaluar su fidelidad.
- No es un modelo de lenguaje: no debe emplearse para generacion, razonamiento ni tareas conversacionales.
- Riesgo de interpretacion erronea: los crosscoders pueden producir caracteristicas espurias o absorbentes; sin validacion downstream, las conclusiones sobre "caracteristicas sesgadas" deben tomarse con cautela.
- Sesgos: al entrenarse sobre activaciones de modelos base, hereda los sesgos de dichos modelos; el propio nombre "skew" sugiere un sesgo deliberado en el regimen de entrenamiento que no esta documentado.
- Sin datos de benchmarks ni evaluaciones de fidelidad publicadas: no se puede comparar objetivamente con otros SAEs o crosscoders.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/crosscoder-1b-skew
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
