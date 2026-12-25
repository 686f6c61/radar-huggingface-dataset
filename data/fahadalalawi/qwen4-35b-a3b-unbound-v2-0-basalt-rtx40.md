# FahadAlAlawi/Qwen4-35B-A3B-Unbound-v2.0-Basalt-RTX40

## Resumen
FahadAlAlawi/Qwen4-35B-A3B-Unbound-v2.0-Basalt-RTX40 es un empaquetado cuantizado del modelo Qwen4-35B-A3B-Unbound v2.0, una variante "abliterated" (sin censura) del Qwen4-35B-A3B original, publicada por el usuario FahadAlAlawi. Se distribuye en formato propietario Basalt-RTX40, un build de inferencia adaptado a GPUs NVIDIA RTX 40 Series (arquitectura Ada), y esta pensado para ejecutarse mediante la herramienta Basalt-RTX40 del autor.

El modelo base es un modelo de mezcla de expertos (MoE) de Qwen con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token (según la denominacion A3B), con capacidad multimodal image-text-to-text, soporte de tool calling, codigo y escritura creativa. La variante Unbound v2.0 se reconstruye a partir del Qwen4 stock con el objetivo declarado de mejorar el multilingüismo, la estabilidad de las llamadas a herramientas, el codigo y el seguimiento de instrucciones.

La relevancia de este repositorio es practica: ofrece packs pre-cuantizados en NVFP4 y MXFP8 junto con configuraciones listas para usar en GPUs Ada de consumo (RTX 40 Series), lo que reduce la barrera de despliegue de un MoE de 35B. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen4, con torre de vision y modulo MTP; no se detalla la arquitectura interna exacta |
| Parametros totales | 35B (segun la denominacion Qwen4-35B-A3B) |
| Parametros activos | 3B (segun la denominacion A3B) |
| Longitud de contexto | No disponible (la configuracion de ejemplo usa 8.192 tokens, pero no se especifica el maximo) |
| Tipos de cuantizacion | NVFP4 y MXFP8 para expertos enrutados; tabla de embeddings en IQ4_NL o Q8_0 |
| Idiomas soportados | No disponibles (los tags indican "multilingual"; la verificacion menciona peticiones en aleman y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (.basalt), formato propio de Basalt-RTX40 |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen4-35B-A3B, un transformer de mezcla de expertos con aproximadamente 35B de parametros totales y 3B activos. El empaquetado incluye torre de vision, modulo MTP (multi-token prediction) etiquetado como "1207" y DFlash 2. Los expertos enrutados se cuantizan en NVFP4 (formato de 4 bits nativo de las arquitecturas NVIDIA recientes) o MXFP8 (formato de 8 bits), mientras que la tabla de embeddings se ofrece en IQ4_NL (4 bits) o Q8_0 (8 bits), generando cuatro combinaciones de pack con tamanos que van de 34,38 GB a 59,72 GB.

La variante Unbound v2.0 parte de una revision BF16 verificada de nokeepai/Qwen4-35B-A3B-Unbound y aplica un proceso de "abliteration" para eliminar los mecanismos de rechazo del modelo original. Segun la model card, v2.0 mejora respecto a la version 1.4 en salida multilingüe, llamadas a herramientas, codigo y seguimiento de instrucciones. No se proporcionan detalles sobre el dataset de entrenamiento, el numero de tokens ni si se empleo RLHF o DPO.

## Capacidades
- Generacion de texto multimodal: pipeline image-text-to-text, con torre de vision incluida en cada pack.
- Razonamiento y matematicas: la verificacion incluye una operacion aritmetica (17 x 23 = 391).
- Generacion de codigo: el autor indica mejoras explicitas en codigo respecto a versiones previas.
- Tool calling / function calling: soportado y etiquetado como capacidad destacada; la model card menciona llamadas a herramientas mas estables.
- Agentes y razonamiento multi-paso: no se detalla explicitamente, pero la API expone el parametro reasoning_effort, lo que indica soporte de modo de razonamiento configurable.
- Multilingüismo: etiqueta "multilingual" y verificacion en aleman y ruso.
- Escritura creativa: etiqueta "creative-writing".
- Modelo sin censura ("abliterated", "uncensored"): el autor elimina los filtros de rechazo del modelo original.
- Servidor compatible con API OpenAI en /v1/chat/completions.

## Casos de uso
- Asistente local multimodal en estacion de trabajo RTX 40: desplegando el pack NVFP4 de 34,38 GB con Basalt-RTX40 y 8.192 tokens de contexto, se obtiene un asistente que procesa imagenes y texto sin salir del equipo del desarrollador.
- Generacion de codigo en pipelines de desarrollo: el soporte de tool calling y la mejora declarada en codigo permiten integrar el modelo como generador de parches o de tests en herramientas internas.
- Automatizacion de agentes con herramientas: las llamadas a herramientas mas estables segun el autor facilitan flujos multi-paso con ejecucion de funciones (consultas a APIs, operaciones sobre ficheros) mediante la API compatible con OpenAI.
- Atencion al cliente multilingüe: la mejora en multilingüismo y el modo sin censura resultan utiles en entornos donde se necesita tono directo y cobertura de idiomas como aleman o ruso, aunque el contexto maximo no esta documentado.
- Escritura creativa asistida: la etiqueta "creative-writing" y la ausencia de rechazos lo hacen adecuado para generacion de ficcion o guiones sin restricciones tematicas del modelo base.
- Investigacion sobre alineacion y modelos abliterated: permite estudiar el comportamiento de un MoE de 35B con los mecanismos de rechazo eliminados, comparandolo con el modelo stock.
- Prototipado de aplicaciones de vision-lenguaje: la torre de vision incluida en cada pack permite clasificar o describir imagenes en local; el autor no ha medido el rendimiento de la parte de vision en Ada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a docs/BENCHMARKS.md del repositorio del modelo base, pero no incluye las cifras en esta ficha. La unica verificacion declarada cubre cuatro packs en NVIDIA Blackwell (sm_120): las peticiones de aritmetica, aleman y ruso devolvieron 391, Berlin y Париж; los packs MXFP8 superaron ademas comprobaciones de codigo y vision. El propio autor advierte que estos resultados no son mediciones en RTX 40 Series y que no se ha medido vision, velocidad de generacion ni contexto maximo util en Ada.

## Requisitos de hardware
- VRAM estimada para inferencia: el pack mas pequeno (NVFP4 + IQ4_NL) ocupa 34,38 GB en disco, por lo que necesita mas de 34 GB de VRAM para cargar los pesos completos; los packs mayores ocupan 44,62 GB, 49,48 GB y 59,72 GB.
- GPU recomendadas: el formato Basalt-RTX40 apunta a GPUs NVIDIA RTX 40 Series (Ada); las pruebas del autor se realizaron en NVIDIA Blackwell (sm_120).
- Cabe en consumer GPU: si, unicamente en modelos de alta gama como RTX 4090 (24 GB) no cabe el pack completo de 34,38 GB; no es viable en RTX 4060/4070. Para RTX 4090 seria necesario un pack mas pequeno que no se ofrece en este repositorio.
- Opciones de despliegue: exclusivamente Basalt-RTX40 (binario basalt serve con fichero de configuracion JSON y API compatible con OpenAI). No se ofrece GGUF en este repositorio; el autor enlaza un GGUF en otro repositorio.
- Latencia y throughput: no disponibles; el autor indica explicitamente que no ha medido velocidad de generacion en Ada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-v2.0-Basalt-RTX40 (este) | 35B totales / 3B activos | No disponible | Sin benchmarks publicados en esta ficha | Apache 2.0 | Hugging Face, formato Basalt |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 35B / 3B activos | No disponible | Referencia de benchmark del modelo base (docs/BENCHMARKS.md) | Apache 2.0 | Hugging Face, BF16 |
| Qwen4-35B-A3B stock | 35B / 3B activos | No disponible | Sin datos en esta informacion | Apache 2.0 (segun la ficha | Hugging Face, sin cuantizar |

## Limitaciones y advertencias
- Es un modelo "abliterated" y "uncensored": no aplica mecanismos de rechazo, por lo que puede generar contenido inapropiado, y el responsable del despliegue debe asumir la moderacion.
- Sesgos conocidos: no documentados; al proceder de Qwen4 y de un proceso de abliteration, es previsible que herede sesgos del modelo original.
- Riesgo de alucinacion: no se ha evaluado; la verificacion declarada solo cubre peticiones simples.
- Limitaciones de contexto e idioma: el maximo de contexto no esta documentado y solo hay pruebas anecdoticas en aleman y ruso; no se ha medido el contexto maximo util en Ada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se aclaran las condiciones del modelo base adicionales a la licencia declarada.
- Caveats para produccion: los resultados de verificacion se obtuvieron en Blackwell, no en RTX 40; la inferencia depende exclusivamente del software Basalt-RTX40, no de vLLM, llama.cpp u Ollama; el tamano minimo de 34,38 GB exige GPUs de gama muy alta; y no se ha medido throughput ni latencia.
- El repositorio ocupa 188,2 GB en total al contener los cuatro packs, aunque la descarga sea de uno solo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/FahadAlAlawi/Qwen4-35B-A3B-Unbound-v2.0-Basalt-RTX40
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Repositorio GitHub de Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
- Changelog del modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/main/docs/CHANGELOG.md
- Benchmarks del modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/main/docs/BENCHMARKS.md
- Lista SHA-256: https://huggingface.co/FahadAlAlawi/Qwen4-35B-A3B-Unbound-v2.0-Basalt-RTX40/blob/main/SHA256SUMS.txt
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
