# AAATK/codev-kev-v5_5

## Resumen

AAATK/codev-kev-v5_5 es un ajuste fino (finetune) publicado por el usuario AAATK sobre el modelo base jaredpalmer/kev-27b, con una variante adicional derivada de jaredpalmer/kev-9b segun los metadatos del repositorio. El modelo se distribuye en formato safetensors con licencia Apache 2.0 y acceso restringido (gated), lo que obliga a aceptar las condiciones en Hugging Face antes de descargarlo.

Por los identificadores del repositorio (tags `kev`, `codev`) y el prefijo del nombre, el ajuste esta orientado a tareas de generacion de codigo, aunque la model card publica no detalla el pipeline, los idiomas soportados ni el regimen de entrenamiento. El repositorio ocupa 359.6 GB, un tamano coherente con pesos de un modelo del orden de 27.000 millones de parametros en precision alta, pero no se han publicado fichas tecnicas con la arquitectura exacta, la longitud de contexto o los datos de entrenamiento.

Su relevancia es limitada en el momento de redactar esta ficha: cuenta con 0 descargas y 1 like, fue creado el 28 de diciembre de 2026 y actualizado el 29 de diciembre de 2026, y no incluye resultados de benchmarks ni documentacion adicional. Cualquier evaluacion en produccion deberia tratar esta ficha como una descripcion de disponibilidad y trazabilidad, no como una validacion de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: jaredpalmer/kev-27b y jaredpalmer/kev-9b) |
| Parametros totales | no disponible (el nombre del base sugiere 27B, no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors publicados; no se listan GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la informacion disponible. Los metadatos indican unicamente que se trata de un finetune del modelo base jaredpalmer/kev-27b (con referencia adicional a jaredpalmer/kev-9b), por lo que la arquitectura subyacente, el numero de capas, el tipo de atencion y el mecanismo de tokenizacion no pueden confirmarse.

Tampoco hay datos sobre el corpus de entrenamiento: numero de tokens, composicion del dataset, uso de SFT, RLHF o DPO, ni tecnicas de optimizacion como decodificacion especulativa o atencion lineal. El tamano del repositorio (359.6 GB) es compatible con pesos sin cuantizar de un modelo de gran tamano, pero no permite inferir la arquitectura ni el regimen de entrenamiento.

## Capacidades

- Generacion de texto: no confirmada en la documentacion publicada.
- Generacion de codigo: presumible por el nombre `codev` y los tags `codev` y `kev`, pero no documentada en la model card.
- Razonamiento y matematicas: no disponible.
- Vision: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas aparece vacio).
- Capacidad especial (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Evaluacion de ajustes comunitarios sobre kev-27b: el modelo permite reproducir y comparar el efecto de un finetune especifico sobre el modelo base jaredpalmer/kev-27b en tareas de generacion de codigo, siempre que se acepte previamente la licencia gated y se disponga del hardware necesario.
- Asistencia a la generacion de codigo en entornos internos: con licencia Apache 2.0, puede desplegarse en infraestructura propia para autocompletado y generacion de funciones, sujeto a la validacion de calidad que no se ha publicado.
- Prototipado de pipelines de codigo: al publicarse en safetensors, puede integrarse en frameworks de inferencia habituales (vLLM, TGI, transformers) para pruebas de concepto, aunque sin garantias documentadas de rendimiento.
- Investigacion sobre herencia de capacidades: permite estudiar como un finetune de codigo sobre un modelo base de 27B afecta a capacidades generales, comparando con el base original.
- Base para nuevos ajustes: el repositorio sirve como punto de partida para experimentos de SFT adicionales sobre el mismo linaje kev, con la ventaja de la licencia Apache 2.0.
- Analisis de trazabilidad y gobernanza: util como caso de estudio sobre modelos gated con metadata minima, para equipos que evaluan riesgos de adopcion de modelos comunitarios sin benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo del orden de 27.000 millones de parametros, la inferencia en FP16/BF16 requeriria aproximadamente 54 GB de VRAM, cifra consistente con el tamano del repositorio de 359.6 GB (ratio coherente con pesos fp32 y multiples ficheros), pero no confirmada en la model card.
- GPU recomendadas: no disponibles. Por tamano, encajaria en A100 80 GB, H100 80 GB o configuraciones multi-GPU con reparto de pesos.
- GPU de consumo: no confirmado. En consumer GPU de 24 GB (RTX 4090) solo cabria con cuantizacion agresiva a 4 bits (estimacion no publicada), y no se ofrecen pesos cuantizados en el repo.
- Opciones de despliegue: vLLM, TGI o transformers con safetensors; llama.cpp/Ollama requeriria conversion a GGUF no disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| AAATK/codev-kev-v5_5 | no disponible (base 27B) | no disponible | Apache 2.0 | Gated en Hugging Face | Sin benchmarks publicados |
| jaredpalmer/kev-27b (base) | 27B (segun nombre) | no disponible | no disponible | no disponible | no disponible |
| jaredpalmer/kev-9b (base alternativo) | 9B (segun nombre) | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria; no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones publicadas.
- Limitaciones de contexto o idioma: no disponibles; el campo de idiomas esta vacio.
- Restricciones de licencia: la licencia es Apache 2.0, pero el acceso es gated, por lo que es necesario aceptar condiciones en Hugging Face antes de descargar o redistribuir.
- Caveat para produccion: ausencia total de model card tecnica, benchmarks y ejemplos de uso; 0 descargas y 1 like indican una adopcion practicamente nula y, por tanto, ausencia de validacion comunitaria.
- Repositorio de 359.6 GB: implica un coste de almacenamiento y descarga significativo, ademas de requisitos de VRAM elevados para inferencia sin cuantizar.
- Linaje ambiguo: la metadata cita dos modelos base distintos (kev-27b y kev-9b), lo que introduce incertidumbre sobre el tamano real del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/AAATK/codev-kev-v5_5
- Modelo base jaredpalmer/kev-27b: https://huggingface.co/jaredpalmer/kev-27b
- Modelo base jaredpalmer/kev-9b: https://huggingface.co/jaredpalmer/kev-9b
