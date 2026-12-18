# antirez/mistral-5-flash-gguf

## Resumen

`antirez/mistral-5-flash-gguf` es una coleccion de conversiones a formato GGUF del modelo `mistralai/NemoChonk-Flash-422B-A24B-Preview`, preparadas por el desarrollador antirez para su runtime DwarfStar (`ds4`). El modelo subyacente es un transformer de tipo Mixture-of-Experts con 433.775.133.995 parametros totales (etiquetado como 422B-A24B, es decir, aproximadamente 422B totales y 24B activos por token) y capacidad multimodal de imagen a texto, ya que cada fichero GGUF empaqueta el modelo de lenguaje, su predictor MTP (multi-token prediction) y el codificador de imagen BF16 correspondiente en un unico archivo.

La relevancia de esta publicacion es practica: demuestra que un modelo MoE de mas de 400B parametros puede ejecutarse en una sola maquina de 128 GB de RAM mediante streaming desde SSD, con cuantizaciones agresivas de 2 bits en los expertos enrutados y Q8_0 en las proyecciones densas. Los tres ficheros publicados oscilan entre 133,75 GiB y 226,32 GiB, lo que permite elegir el equilibrio entre fidelidad de pesos y requisitos de almacenamiento.

Conviene senalar que el repositorio tiene 0 descargas y 1 like en el momento de la consulta, y que la model card advierte explicitamente de que el soporte en lectores GGUF distintos de DwarfStar no ha sido probado. Es, por tanto, un artefacto experimental orientado a un runtime concreto mas que una distribucion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con predictor MTP y codificador de imagen BF16 integrado |
| Parametros totales | 433.775.133.995 (etiquetado 422B-A24B) |
| Parametros activos | 24B (segun nomenclatura A24B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa `--ctx 8192`) |
| Tipos de cuantizacion | Q8_0 en proyecciones densas; expertos enrutados en IQ2_XXS-Q2_K, Q2_K o MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other" en el Hub) |
| Formato de pesos | GGUF (un unico fichero por variante, con vision y MTP incluidos) |
| Tamano del repo | 544,9 GB |
| Pipeline | image-text-to-text |
| Modelo base | mistralai/NemoChonk-Flash-422B-A24B-Preview |

Variantes publicadas:

| Fichero | Tamano con vision |
|---|---|
| `NemoChonk-Flash-422B-A24B-Preview-Q8_0-IQ2_XXS-Q2_K.gguf` | 133,75 GiB |
| `NemoChonk-Flash-422B-A24B-Preview-Q8_0-Q2_K.gguf` | 147,41 GiB |
| `NemoChonk-Flash-422B-A24B-Preview-Q8_0-MXFP4.gguf` | 226,32 GiB |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de gran escala: 433.775.133.995 parametros totales con aproximadamente 24B activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. La conversion de antirez mantiene las proyecciones densas en Q8_0 y cuantiza unicamente los expertos enrutados, de modo que la parte del modelo que se activa en cada paso conserva mas precision relativa que los expertos en reposo. En las variantes con dos formatos en el nombre del fichero, el primero corresponde a las proyecciones "up" y el segundo a las "down"; las proyecciones up de 2 bits se calibraron especificamente sobre texto y codigo.

Cada fichero GGUF integra tres componentes: el modelo de lenguaje, un predictor MTP (multi-token prediction, utilizable con el flag `--mtp`) y el codificador de imagen BF16, sin necesidad de un proyector separado. El layout de vision es propio de DwarfStar, de un solo fichero. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 422B parametros con 24B activos.
- Procesamiento de imagen a texto (pipeline `image-text-to-text`), con codificador de imagen BF16 incluido en el mismo fichero GGUF.
- Decodificacion con predictor MTP, activable mediante `--mtp`, orientada a acelerar la generacion.
- Ejecucion con streaming desde SSD (`--ssd-streaming`) y cache de expertos configurable (`--ssd-streaming-cache-experts`).
- Capacidad de codigo: la calibracion de las proyecciones up de 2 bits se realizo sobre texto y codigo, lo que sugiere cobertura de tareas de programacion.
- Capacidades multilingues: no disponible.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de un MoE de 422B en hardware de gama alta pero no de datacenter: con streaming desde SSD y cache de expertos, una maquina de 128 GB de RAM puede servir el modelo sin necesidad de un nodo con multiples GPU de 80 GB.
- Experimentacion en investigacion sobre cuantizacion extrema de expertos: las tres variantes (IQ2_XXS-Q2_K, Q2_K y MXFP4) permiten comparar el impacto de distintos esquemas de 2 a 4 bits en los expertos enrutados manteniendo Q8_0 en las capas densas.
- Analisis de imagenes con descripcion textual: el codificador de imagen BF16 integrado permite pasar una imagen con `--image photo.jpg` y obtener una respuesta textual, util para prototipos de vision-lenguaje.
- Generacion de codigo asistida en local: la calibracion de las proyecciones up sobre texto y codigo, junto con la ventana configurable (el ejemplo usa 8192 tokens), lo hace adecuado para tareas de autocompletado y explicacion de codigo en entornos aislados.
- Evaluacion de decodificacion especulativa con MTP: el predictor incluido permite medir ganancias de throughput frente a decodificacion autoregresiva estandar en el runtime DwarfStar.
- Pruebas de despliegue con almacenamiento NVMe: el modelo sirve como banco de pruebas para medir latencia y throughput de streaming de pesos en funcion del tamano de cache de expertos (`--ssd-streaming-cache-experts 8000` en el ejemplo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: entre 133,75 GiB (IQ2_XXS-Q2_K) y 226,32 GiB (MXFP4) de espacio en SSD para los ficheros GGUF, mas el modelo completo de 544,9 GB si se descarga el repositorio entero.
- RAM: la model card indica que se necesita streaming desde SSD en una sola maquina de 128 GB; el modelo no cabe completo en memoria en esa configuracion.
- GPU: no se especifican modelos concretos; la model card indica compilar DwarfStar para la GPU disponible. No hay datos sobre si cabe en GPU de consumo.
- Despliegue: runtime DwarfStar (`ds4`) con soporte de vision Mistral 5 integrado. El soporte en otros lectores GGUF (llama.cpp, Ollama, vLLM, TGI) no ha sido probado segun el autor.
- Parametros de ejecucion de referencia: `--ssd-streaming`, `--ssd-streaming-cache-experts 8000`, `--ctx 8192`, `--mtp` opcional, `--image` para entrada visual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| antirez/mistral-5-flash-gguf | 433,8B totales, ~24B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | GGUF para DwarfStar, 3 variantes |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B-A24B | No disponible | Mistral 5 Ecosystem Open-Weight License | Pesos originales en el Hub (modelo base) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es con el modelo base del que derivan estas conversiones; no se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Soporte limitado de runtime: los ficheros usan el layout de vision de un solo fichero de DwarfStar y el autor indica que el soporte en otros lectores GGUF no ha sido probado. No son intercambiables con llama.cpp u Ollama sin verificacion previa.
- Requisito de streaming: con 128 GB de RAM es obligatorio el streaming desde SSD, lo que implica que el rendimiento dependera de la velocidad del almacenamiento y del tamano de la cache de expertos.
- Cuantizacion agresiva: las variantes IQ2_XXS-Q2_K y Q2_K comprimen los expertos a 2 bits, con la perdida de calidad asociada; la variante MXFP4 retiene los pesos originales de los expertos a costa de 226,32 GiB.
- Licencia: Mistral 5 Ecosystem Open-Weight License, con terminos propios que deben revisarse en `LICENSE.md` antes de cualquier uso comercial.
- Idiomas soportados no documentados, por lo que no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de seguridad, sesgos o tasas de alucinacion para este modelo.
- Madurez del artefacto: 0 descargas y 1 like en el Hub, con fecha de creacion en diciembre de 2026; es una publicacion reciente y poco validada por la comunidad.
- No se documentan capacidades de tool calling ni de agentes, relevantes si se pretende integrar en pipelines automatizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/antirez/mistral-5-flash-gguf
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Runtime DwarfStar: https://github.com/antirez/ds4
- Licencia: LICENSE.md dentro del repositorio de Hugging Face
