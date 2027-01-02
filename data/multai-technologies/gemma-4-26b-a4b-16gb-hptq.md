# MultAI-Technologies/Gemma-4-26B-A4B-16GB-HPTQ

## Resumen

MultAI-Technologies/Gemma-4-26B-A4B-16GB-HPTQ es una version cuantizada del modelo google/gemma-4-26b-a4b-it, publicada por MultAI-Technologies. Se trata de un modelo de arquitectura Mixture of Experts (por el sufijo A4B, que indica parametros activos), con 26 000 millones de parametros totales y aproximadamente 4000 millones activos por token, segun la nomenclatura del modelo base. La cuantizacion se ha realizado con la herramienta MultAI NEXUS Edge v0.5.0 en formato HPTQ-INT4 con un esquema denominado MoeCompact.

El objetivo de esta version es reducir el peso del modelo base hasta aproximadamente 13,8 GB (el tamano del repositorio), lo que permite desplegarlo en hardware de consumo o de gama media con 16 GB de memoria, manteniendo el residual stream en BF16 y aplicando tecnicas de compresion especificas para expertos MoE enrutados (Compressed Expert Capsules alineadas a 256 bytes) y RoPE parcial (p-RoPE). Es relevante porque facilita la ejecucion local de un modelo MoE de gran tamano sin depender de GPUs de centro de datos, aunque el ecosistema de ejecucion es propio (libreria multai-nexus-edge) y no los formatos estandar habituales.

La informacion disponible es escasa: el repositorio no incluye model card extensa, datos de entrenamiento, benchmarks ni lista de idiomas. Esta ficha refleja unicamente los datos verificables de la pagina de Hugging Face y del README del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE); RoPE parcial (p-RoPE); residual stream en BF16 |
| Parametros totales | 26 000 millones (segun nomenclatura del modelo base; no se detalla en la model card) |
| Parametros activos | Aproximadamente 4000 millones (segun nomenclatura A4B del modelo base) |
| Longitud de contexto | No disponible en la model card; el ejemplo de Quickstart usa `--max-seq 16384`, es decir, 16 384 tokens |
| Tipos de cuantizacion | HPTQ-INT4 con esquema MoeCompact (cápsulas de expertos comprimidas, alineadas a 256 B); cuantizacion KV k4v2 en el ejemplo de ejecucion |
| Idiomas soportados | No disponible |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | GGUF (generado por toolbox MultAI NEXUS Edge v0.5.0) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del modelo base google/gemma-4-26b-a4b-it, que emplea una arquitectura Mixture of Experts. El sufijo A4B y el nombre del modelo sugieren 26 000 millones de parametros totales y alrededor de 4000 millones activos por token; sin embargo, la model card no describe la arquitectura original ni el numero de expertos. La cuantizacion reduce los expertos enrutados MoE a INT4 mediante el esquema MoeCompact, que agrupa los expertos en capsulas alineadas a 256 bytes para mantener acceso eficiente a memoria, mientras que el flujo residual permanece en BF16 y se usa RoPE parcial para preservar la calidad posicional.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO, etc.) ni innovaciones del modelo base. El autor solo documenta el proceso de cuantizacion: MultAI NEXUS Edge v0.5.0 con HPTQ-INT4 y MoeCompact.

## Capacidades

- Generacion de texto por instrucciones (el modelo base es de la variante "it", es decir, ajustado para instrucciones).
- Razonamiento y generacion de codigo: no se documentan capacidades especificas en la model card; se asumen las heredadas del modelo base Gemma 4, pero no hay confirmacion en la informacion disponible.
- Uso de herramientas y function calling: no documentado en la model card.
- Razonamiento multi-paso y agentes: no documentado.
- Capacidades multilingues: no documentadas; la model card no lista idiomas.
- Capacidades especiales: no documentadas (ni vision, ni audio, ni modo de razonamiento explicito).

## Casos de uso

- Despliegue local de un MoE de gran tamano en equipos con 16 GB de memoria: el modelo cabe en aproximadamente 13,8 GB, lo que permite ejecutarlo en una GPU de consumo o en un portatil con memoria unificada mediante el runtime nexus-cli.
- Prototipado de aplicaciones sobre Gemma 4 sin acceso a GPUs de centro de datos: al reducir los requisitos de memoria, un desarrollador puede evaluar el comportamiento del modelo base antes de pasar a produccion.
- Inferencia en entornos con restricciones de memoria (edge o portatil): el residual en BF16 y las capsulas de expertos comprimidas estan pensados para reducir el consumo de ancho de banda de memoria en expertos enrutados.
- Investigacion sobre cuantizacion de MoE: el repositorio sirve como ejemplo reproducible de HPTQ-INT4 con MoeCompact para estudio comparativo de tecnicas de cuantizacion.
- Procesamiento de documentos o conversaciones con contexto de hasta 16 384 tokens: el ejemplo de Quickstart configura `--max-seq 16384`, apto para tareas que requieren contexto medio.
- Integracion en apps de escritorio mediante las ruedas precompiladas del runtime nexus-edge (publicadas en GitHub), para quien quiera distribuir el modelo junto con su aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 13,8 GB, por lo que se necesita al menos esa cantidad de memoria para los pesos. A ello hay que sumar la cache KV cuantizada (k4v2 en el ejemplo) y el overhead del runtime; no se dan cifras exactas en la model card.
- GPUs recomendadas: no especificadas por el autor. Por tamano de memoria, encaja en GPUs con 16 GB o mas (por ejemplo, RTX 4080, RTX 4090, RTX 5080, o GPUs profesionales de 16-24 GB), aunque no hay confirmacion oficial.
- GPU de consumo: el nombre "16GB" del modelo sugiere que cabe en una GPU de consumo de 16 GB, pero no se documenta de forma explicita ni se listan modelos concretos.
- Opciones de despliegue: el autor solo documenta su propio CLI y runtime: `nexus-cli --model Gemma-4-26B-A4B-16GB-HPTQ.gguf --tokenizer tokenizer.json --max-seq 16384 --kv k4v2 --host-embed`, con ruedas precompiladas en https://github.com/MultAI-Technologies-Inc/nexus-edge. Al ser formato GGUF, en teoria podria cargarse con herramientas compatibles con GGUF, pero no esta confirmado que la cuantizacion HPTQ/MoeCompact sea compatible con llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-26B-A4B-16GB-HPTQ (este) | 26B / ~4B (segun nomenclatura) | 16 384 en ejemplo de Quickstart | Gemma | Hugging Face, runtime nexus-edge |
| google/gemma-4-26b-a4b-it (modelo base) | 26B / ~4B | No disponible en esta ficha | Gemma | No disponible en esta ficha |
| Alternativas cuantizadas GGUF de Gemma 4 | No disponible | No disponible | Gemma | No disponible |

No se dispone de datos sufientes para comparar rendimiento con alternativas; la model card no aporta benchmarks.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; deben asumirse los del modelo base google/gemma-4-26b-a4b-it.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion INT4 de los expertos puede degradar la calidad respecto al modelo base, pero no hay mediciones.
- Idiomas: no se especifica la lista de idiomas soportados; no se puede confirmar un rendimiento fiable en castellano ni en otros idiomas.
- Licencia: depende de la licencia Gemma de Google; el uso comercial puede estar sujeto a condiciones especificas que deben revisarse antes de desplegar.
- Compatibilidad de ejecucion: la cuantizacion HPTQ-INT4 con MoeCompact es un esquema propio de MultAI NEXUS Edge; no hay evidencia de que funcione con llama.cpp, Ollama, vLLM u otras herramientas GGUF estandar. El despliegue requiere el runtime nexus-edge.
- Repositorio recien publicado (creado el 2027-01-02) con 0 descargas y 0 likes; no hay validacion de la comunidad.
- Tamano del repositorio (13,8 GB) puede no coincidir exactamente con el nombre "16GB" del modelo; conviene verificar los pesos reales al descargar.
- No se documenta la longitud de contexto maxima real del modelo, solo el valor de ejemplo del CLI (16 384).

## Enlaces

- Hugging Face: https://huggingface.co/MultAI-Technologies/Gemma-4-26B-A4B-16GB-HPTQ
- Repositorio del runtime: https://github.com/MultAI-Technologies-Inc/nexus-edge
- Modelo base: google/gemma-4-26b-a4b-it (no se incluye URL en la informacion disponible)
