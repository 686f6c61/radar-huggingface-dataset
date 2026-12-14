# MarxistLeninist/AGILLM-128B-bin8

## Resumen

AGILLM-128B-bin8 es una coleccion de instantaneas periodicas del entrenamiento de AGILLM-128B, un modelo de lenguaje de tipo mixture-of-experts (MoE) con pesos binarios desarrollado por el usuario de Hugging Face MarxistLeninist. El modelo consta de 80 bloques con dimension de modelo 8192 y dimension de feed-forward 32768, con 2 o 3 expertos por bloque, sumando 126.700 millones de pesos binarios con latentes int8 y solo 21,7 millones de parametros en coma flotante. El repositorio publicado no contiene el checkpoint nativo, sino packs de signos de 1 bit en formato `agillm128b-bits-1`, que son exactos para inferencia y ocupan 16,1 GB frente a los 128,7 GB del checkpoint original.

La relevancia de esta publicacion es fundamentalmente experimental: demuestra un pipeline de entrenamiento e inferencia con pesos binarios sobre una GPU de consumo, con una ventana de 2048 tokens por paso, y documenta el proceso mediante un unico fichero `trainer_source.py` que actua como entrenador, motor de inferencia y empaquetador. El tokenizador es `o200k_base` de tiktoken y el contexto maximo es de 2048 tokens.

Conviene subrayar que se trata de una publicacion con cero descargas y cero likes, sin licencia declarada ni idiomas especificados, y con instantaneas poco frecuentes por diseno. La informacion disponible no incluye resultados de benchmarks ni una model card convencional, por lo que esta ficha se limita a lo que el autor documenta en el README del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con pesos binarios y latentes int8; 80 bloques, d=8192, ff=32768, 2-3 expertos por bloque |
| Parametros totales | 126.700 millones de pesos binarios + 21,7 millones de parametros en coma flotante |
| Parametros activos | no disponible (el autor indica 2-3 expertos por bloque, sin detallar el enrutamiento activo) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | Pesos binarios de 1 bit (signos empaquetados); latentes int8 en el checkpoint nativo; packs de 1 bit exactos para inferencia |
| Idiomas soportados | no disponible (el dataset de entrenamiento incluye fineweb-edu, GitHub code, FineMath, Wikipedia, Project Gutenberg, arXiv y FineWeb-2 en ru/zh/ko/de/fr/es) |
| Licencia | no disponible |
| Formato de pesos | Formato propietario `agillm128b-bits-1` (ficheros `model_bits.bin`, `table_bits.bin`, `meta.json`, `ckpt.pt`, `state.json`); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de 80 bloques con dimension de modelo 8192 y dimension de feed-forward 32768, con 2 o 3 expertos por bloque. La innovacion central es el entrenamiento con pesos binarios: la pasada forward lee unicamente el signo de cada latente int8, de modo que `w = +1` si el latente es mayor o igual que cero. Esto permite que un pack de signos sea exacto para inferencia y 8 veces mas pequeno que el checkpoint nativo (16,1 GB frente a 128,7 GB). El modelo usa el tokenizador `o200k_base` de tiktoken y una tabla LM binaria de 200064 x 8192.

El entrenamiento se realizo sobre una mezcla multi-dataset fijada (pinned) que incluye fineweb-edu, codigo de GitHub, FineMath, Wikipedia, Project Gutenberg, arXiv y FineWeb-2 en ruso, chino, coreano, aleman, frances y espanol. Segun el autor, el entrenamiento corre en una unica GPU de consumo, con una ventana de 2048 tokens por paso, y las instantaneas son poco frecuentes por diseno. La instantanea publicada corresponde al paso 4566 (24 de octubre de 2026) y es la primera exportacion. No se documenta el numero total de tokens de entrenamiento, ni si hubo RLHF o DPO, ni tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva con el tokenizador `o200k_base` y contexto de 2048 tokens.
- Razonamiento y codigo: el dataset de entrenamiento incluye GitHub code y FineMath, lo que sugiere capacidad para codigo y matematicas, aunque no hay evaluacion publicada.
- Capacidades multilingues parciales: el dataset incluye FineWeb-2 en ruso, chino, coreano, aleman, frances y espanol, ademas de contenido en ingles.
- Inferencia exacta desde packs de 1 bit mediante `trainer_source.py infer`, con opcion de verificacion (`--verify-only`).
- Verificacion de integridad de los packs: poblaciones, hashes de registro y de partes (`pack128 verify`).
- Expansion de packs a directorio nativo (`pack128 expand`), con reconstruccion de latentes con margen de ±32.
- Reanudacion de entrenamiento desde una expansion como warm restart (el pack no conserva las magnitudes de los latentes).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Investigacion sobre entrenamiento con pesos binarios: el repositorio permite reproducir el pipeline completo con `trainer_source.py`, verificar los packs y reanudar el entrenamiento, lo que lo hace util para estudiar tecnicas de cuantizacion extrema en modelos MoE.
- Experimentos de inferencia de bajo coste de almacenamiento: los packs de 1 bit de 16,1 GB permiten desplegar un modelo de 126.700 millones de pesos binarios en un espacio mucho menor que el checkpoint nativo de 128,7 GB, adecuado para entornos con almacenamiento limitado.
- Validacion de integridad de checkpoints: los ficheros `SHA256SUMS`, `meta.json` y `EXPORT_COMPLETE.json` permiten auditar la correspondencia entre el pack y el checkpoint nativo, util en pipelines de verificacion de artefactos.
- Estudio de mezclas de datos multilingues: el dataset fijado incluye FineWeb-2 en seis idiomas, lo que permite analizar el comportamiento del modelo en ruso, chino, coreano, aleman, frances y espanol frente al ingles.
- Prototipado de generacion de texto con contexto corto: con 2048 tokens de ventana, el modelo sirve para tareas de generacion acotadas como completado de texto o resumenes breves en un entorno de investigacion.
- Reproducibilidad de experimentos: al incluir el estado completo de entrenamiento (`state.json`) y el codigo del entrenador, el repositorio facilita la replicacion de la instantanea del paso 4566 en una GPU de consumo.
- Formacion y docencia: el formato de pesos binarios y el codigo de un solo fichero son un material didactico concreto para explicar cuantizacion de 1 bit y arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint nativo expandido ocupa unos 128,7 GB en disco y los packs de 1 bit 16,1 GB, pero el autor no detalla el consumo de VRAM en inferencia.
- GPU recomendadas: no disponible; el autor solo indica que el entrenamiento corre en una unica GPU de consumo, sin especificar el modelo.
- Cabe en GPU de consumo: el entrenamiento si, segun el autor; la inferencia del modelo completo de 126.700 millones de pesos binarios no se documenta como viable en GPU de consumo.
- Opciones de despliegue: exclusivamente mediante `trainer_source.py` (comandos `pack128 verify`, `pack128 expand` e `infer`); no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| AGILLM-128B-bin8 | 126,7 B binarios + 21,7 M fp | 2048 | no disponible | `agillm128b-bits-1` | Repositorio Hugging Face, 0 descargas |
| Alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada; la comparativa con alternativas de la misma categoria no esta disponible.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay resultados de MMLU, HumanEval, GSM8K ni ninguna otra evaluacion, por lo que el rendimiento real es desconocido.
- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; tratar como no apto para produccion hasta confirmarlo.
- Contexto muy limitado: 2048 tokens restringen casos de uso que requieran documentos largos o conversaciones multi-turno extensas.
- Idiomas no declarados formalmente: aunque el dataset incluye seis idiomas ademas del ingles, no hay garantia de calidad ni evaluacion por idioma.
- Riesgo de alucinacion: no documentado por el autor; al ser un modelo en entrenamiento con instantaneas poco frecuentes, la fiabilidad es incierta.
- Pesos binarios: la inferencia es exacta respecto a los signos, pero la reanudacion del entrenamiento desde una expansion es solo un warm restart, ya que el pack no conserva las magnitudes de los latentes.
- Formato propietario: no hay conversion a safetensors ni GGUF, lo que limita la integracion con herramientas estandar del ecosistema.
- Madurez: el repositorio tiene cero descargas y cero likes, y la instantanea publicada es la primera exportacion de un entrenamiento en curso, no un modelo final.
- Sesgos: no documentados; la mezcla de datos incluye fuentes web y de codigo sin filtrado descrito, lo que puede introducir sesgos no evaluados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MarxistLeninist/AGILLM-128B-bin8
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
