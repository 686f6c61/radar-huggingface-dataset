# mradermacher/l3-textured-choco-GGUF

## Resumen

l3-textured-choco-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo CuriousCat29/l3-textured-choco, publicada por el usuario mradermacher. El prefijo "l3" sugiere que el modelo base deriva de la familia Llama 3, aunque la model card no confirma explicitamente la arquitectura ni el numero de parametros del modelo original. El repositorio contiene unicamente pesos cuantizados estaticos, sin versiones ponderadas por imatrix, y esta orientado a la inferencia local mediante llama.cpp y herramientas compatibles.

El interes de esta publicacion es practico: permite ejecutar un modelo de gran tamano (los ficheros Q8_0 suman aproximadamente 147,8 GB, lo que situa el modelo base en el rango de los 70B parametros) en hardware de consumo o estaciones de trabajo con suficiente RAM o VRAM, eligiendo entre diez niveles de cuantizacion que van desde Q2_K (51,5 GB) hasta Q8_0 (147,8 GB). No se trata de un modelo nuevo ni de un fine-tune original, sino de una redistribucion de pesos para facilitar el despliegue.

La informacion disponible es muy limitada: la model card del cuantizador no documenta arquitectura, contexto, datos de entrenamiento ni benchmarks del modelo base, y el modelo original (CuriousCat29/l3-textured-choco) no aporta metadatos adicionales en la informacion proporcionada. Cualquier evaluacion de capacidades debe hacerse, por tanto, con cautela y verificando directamente el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el prefijo "l3" sugiere familia Llama 3, sin confirmar) |
| Parametros totales | no disponible (estimado en torno a 70B por el tamano de los ficheros Q8_0, sin confirmar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas, sin imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (multi-parte: 2 o 3 ficheros segun cuantizacion) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El identificador "l3" y la etiqueta de modelo base CuriousCat29/l3-textured-choco apuntan a un derivado de Llama 3, pero no se confirma el numero de capas, dimensiones, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. Tampoco se documenta el proceso de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion.

La unica informacion tecnica verificable procede del proceso de cuantizacion: mradermacher indica que se trata de cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) y que no hay versiones ponderadas por imatrix disponibles en el momento de la publicacion. El repositorio ocupa 945 GB en total, coherente con la suma de todas las variantes multi-parte.

## Capacidades

- No se documentan capacidades especificas del modelo base en la informacion disponible.
- Generacion de texto en ingles: unica capacidad confirmada por la etiqueta de idioma.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Inferencia local en estaciones de trabajo: las cuantizaciones Q4_K_S y Q4_K_M (79,2 y 83,6 GB) permiten ejecutar un modelo de gran tamano en maquinas con 96 GB de RAM o VRAM, usando llama.cpp con offload parcial a GPU.
- Despliegue en servidores con multiples GPU: la variante Q8_0 (147,8 GB) puede servirse con vLLM o TGI en configuraciones de 2x A100 80GB o 4x RTX 4090, manteniendo la maxima calidad de la cuantizacion.
- Experimentacion con modelos derivados de Llama 3: util para investigadores que quieran estudiar el comportamiento de fine-tunes comunitarios sin depender del modelo original en precision completa.
- Prototipado de pipelines de generacion de texto en ingles: la variante Q4_K_M ofrece un equilibrio razonable entre calidad y requisitos de memoria para pruebas de concepto.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye diez niveles, lo que permite medir el impacto de la cuantizacion en la perplejidad y la calidad de salida sobre un mismo modelo base.
- Distribucion de pesos para entornos con ancho de banda limitado: los ficheros multi-parte permiten descargas parciales y reanudables, utiles en entornos con conexiones inestables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: desde 51,5 GB (Q2_K) hasta 147,8 GB (Q8_0), sumando el espacio adicional para el contexto y el estado de la KV cache.
- GPU recomendadas: para Q4_K_M y superiores, 2x A100 80GB, 2x H100 80GB o 4x RTX 4090 24GB con offload; para Q2_K y Q3_K_S, configuraciones de 1x A100 80GB o estaciones con 64 GB de RAM y offload parcial.
- Cabe en GPU de consumo: solo con offload parcial a RAM del sistema; ninguna RTX 4090 individual puede alojar el modelo completo ni siquiera en Q2_K.
- Opciones de despliegue: llama.cpp, Ollama (tras importar el GGUF), y servidores compatibles con GGUF; vLLM y TGI no cargan GGUF de forma nativa en todas sus versiones, por lo que requeririan conversion a safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| l3-textured-choco-GGUF | no disponible (estimado ~70B) | no disponible | no disponible | GGUF | Cuantizaciones estaticas, solo ingles |
| Llama 3 70B (Meta) | 70B | 8K (ampliable) | Llama 3 Community License | safetensors, GGUF | Referencia de la familia, ampliamente documentado |
| TheBloke/Llama-2-70B-GGUF | 70B | 4K | Llama 2 Community License | GGUF | Alternativa previa de la misma categoria |
| mradermacher/otros-Llama3-70B-GGUF | ~70B | variable | variable | GGUF | Mismo cuantizador, distintos fine-tunes |

No se dispone de datos de rendimiento del modelo para una comparacion cuantitativa; la tabla se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La model card del cuantizador no documenta el modelo base, por lo que se desconoce su arquitectura exacta, contexto y proceso de entrenamiento.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas es desconocido.
- No se especifica la licencia, lo que impide confirmar si el uso comercial esta permitido. Verificar la licencia del modelo base CuriousCat29/l3-textured-choco antes de cualquier despliegue en produccion.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Las cuantizaciones estaticas (sin imatrix) pueden degradar mas la calidad que las versiones ponderadas, especialmente en Q2_K y Q3_K_S.
- El repositorio ocupa 945 GB en total; descargar solo la variante necesaria.
- Los ficheros multi-parte requieren concatenacion previa al uso en algunos entornos.
- No hay garantia de mantenimiento: el modelo se actualizo por ultima vez en diciembre de 2026 segun los metadatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/l3-textured-choco-GGUF
- Modelo base: https://huggingface.co/CuriousCat29/l3-textured-choco
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#l3-textured-choco-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
