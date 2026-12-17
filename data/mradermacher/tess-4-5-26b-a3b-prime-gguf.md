# mradermacher/Tess-4.5-26B-A3B-Prime-GGUF

## Resumen

Tess-4.5-26B-A3B-Prime-GGUF es una coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo original Tess-4.5-26B-A3B-Prime, publicado por el usuario Duckets en Hugging Face. El identificador sugiere una arquitectura de mezcla de expertos (MoE) con 26 000 millones de parametros totales y aproximadamente 3000 millones activos por token, aunque estos datos no estan confirmados en la informacion disponible. El repositorio contiene unicamente pesos cuantizados estaticos, no el modelo base ni su model card original.

La relevancia de esta ficha es limitada: el repo tiene 0 descargas y 0 likes, no declara licencia, idiomas ni pipeline, y la model card se limita a listar las variantes de cuantizacion disponibles. Se trata, por tanto, de un artefacto de conversion para ejecucion local en hardware de consumo, no de un lanzamiento con documentacion tecnica propia. Cualquier evaluacion rigurosa del modelo requiere consultar el repositorio original del que deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE; sin confirmar) |
| Parametros totales | no disponible (el nombre sugiere 26B; sin verificar) |
| Parametros activos | no disponible (el nombre sugiere 3B; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas, `quantize_version: 2`, `convert_type: hf`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura, el proceso de entrenamiento, el volumen de tokens, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO en la informacion disponible. La model card del repositorio GGUF no incluye ninguno de estos datos: solo indica que se trata de cuantizaciones estaticas del modelo `Duckets/Tess-4.5-26B-A3B-Prime` y lista las variantes generadas.

El unico dato tecnico explicito es el proceso de conversion: `convert_type: hf` (conversion desde pesos Hugging Face), `quantize_version: 2` y `output_tensor_quantised: 1`. No se indica si el modelo original emplea atencion lineal, decodificacion especulativa u otras innovaciones. El nombre "A3B" es coherente con una arquitectura MoE de parametros activos reducidos, pero no hay confirmacion en la documentacion proporcionada.

## Capacidades

- No se han documentado capacidades especificas en la informacion disponible.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- No consta soporte multilingue declarado.
- No consta modo de razonamiento extendido, vision, audio ni capacidades multimodales.
- Al ser un GGUF derivado de un modelo de texto, se espera generacion de texto autoregresiva, pero esto no esta verificado en la documentacion.

## Casos de uso

- Inferencia local en equipos de consumo: al distribuirse en GGUF con variantes desde Q2_K hasta Q8_0 y x-f16, el modelo puede cargarse en llama.cpp, Ollama o LM Studio en funcion de la VRAM disponible, aunque el tamano real de los pesos no esta confirmado.
- Pruebas de cuantizacion y evaluacion de degradacion: la disponibilidad de 12 variantes permite comparar calidad frente a tamano entre Q2_K, Q4_K_M, Q8_0 y x-f16 en un mismo modelo.
- Prototipado offline sin conexion: util para entornos aislados donde no se permite acceso a APIs externas, siempre que se verifique la licencia antes de su uso.
- Integracion en pipelines de inferencia con llama.cpp server: el formato GGUF es compatible con servidores locales que exponen una API compatible con OpenAI.
- Experimentacion academica con arquitecturas MoE: si se confirma la naturaleza MoE del modelo base, podria servir para estudiar el comportamiento de expertos activos reducidos en tareas de generacion.
- Evaluacion comparativa de cuantizaciones en tareas de codigo o matematicas: no hay benchmarks publicados, por lo que cualquier uso de este tipo requeriria una evaluacion propia previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repo es de 1,0 GB, lo que no es coherente con un modelo de 26B en ninguna cuantizacion, por lo que no se puede inferir el tamano real de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con los datos proporcionados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF (formato confirmado por los tags y la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria, y el modelo base carece de documentacion publica verificable.

## Limitaciones y advertencias

- El repositorio no declara licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse el repositorio original `Duckets/Tess-4.5-26B-A3B-Prime` antes de cualquier uso en produccion.
- No hay model card tecnica, benchmarks ni documentacion de entrenamiento; el riesgo de comportamiento impredecible o de alucinacion no puede acotarse.
- El tamano del repo (1,0 GB) es incompatible con un modelo de 26B incluso en Q2_K, lo que sugiere que el repositorio puede estar incompleto, contener solo algunos ficheros o corresponder a un modelo de menor tamano del sugerido por el nombre.
- Los datos de parametros del nombre ("26B-A3B") no estan verificados y no deben usarse para estimar requisitos de hardware.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- No se declaran idiomas soportados; el rendimiento en castellano es desconocido.
- No se especifica la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tess-4.5-26B-A3B-Prime-GGUF
- Modelo original: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Prime
