# MultAI/Gemma-4-26B-A4B-16GB-HPTQ

## Resumen
MultAI/Gemma-4-26B-A4B-16GB-HPTQ es una cuantizacion de Gemma-4-26B-A4B-IT (Google) realizada con la herramienta MultAI NEXUS Edge v0.5.0, publicada por MultAI. El modelo es un transformer MoE de aproximadamente 26 000 millones de parametros totales con unos 4 000 millones activos por token, segun nomenclatura del identificador. La cuantizacion emplea esquema HPTQ-INT4 con "MoeCompact" (capsulas comprimidas de expertos en bloques de 256 B alineados) y mantiene el residual stream en BF16 y RoPE parcial (p-RoPE), empaquetando los expertos MoE en un GGUF orientado a inferencia en hardware de consumo.

El objetivo es reducir la huella en memoria del modelo base "google/gemma-4-26b-a4b-it" de forma compatible con despliegues en GPU de consumo, mediante el runtime propio nexus-edge, con soporte de hasta 16 384 tokens de contexto y configuracion de KV cache k4v2. Este artefacto se enmarca en el ecosistema MultAI NEXUS Edge y no es una publicacion oficial de Google; la licencia heredada es la licencia Gemma del modelo base.

La ficha se basa exclusivamente en los metadatos del repositorio Hugging Face y en la model card distribuida con el artefacto cuantizado. El repositorio se creo el 2 de enero de 2027 y no presenta, por ahora, descargas ni likes.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) segun nomenclatura "26B-A4B" |
| Parametros totales | 26B (segun id del modelo) |
| Parametros activos | 4B (segun id del modelo) |
| Longitud de contexto | 16 384 tokens (segun opcion --max-seq en la model card) |
| Tipos de cuantizacion | HPTQ-INT4 con MoeCompact; residual stream en BF16; KV cache k4v2 en quickstart |
| Idiomas soportados | no disponible |
| Licencia | Gemma (licencia del modelo base google/gemma-4-26b-a4b-it) |
| Formato de pesos | GGUF; libreria multai-nexus-edge |
| Modelo base | google/gemma-4-26b-a4b-it |
| Requisitos adicionales | tokenizer.json y runtime nexus-edge |
| Fecha de publicacion (HF) | 2027-01-02 |

## Arquitectura y entrenamiento
El artefacto es una cuantizacion del modelo base Gemma-4-26B-A4B-IT. La model card indica que se ha generado con MultAI NEXUS Edge v0.5.0 usando HPTQ-INT4 y el esquema "MoeCompact" con capsulas de expertos comprimidas alineadas a 256 B para expertos MoE empaquetados en formato 3D. Se mantiene el residual stream en BF16 y se aplica RoPE parcial ("p-RoPE"). El runtime permite ademas configurar la KV cache con la variante k4v2.

No se han publicado en la informacion disponible datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset, tecnicas de alineamiento (RLHF/DPO) ni innovaciones adicionales del modelo base. La model card solo detalla el proceso de cuantizacion descrito anteriormente.

## Capacidades
- Generacion de texto en un transformer MoE de 26B totales y 4B activos, con residual stream en BF16 para preservar precision de la columna residual.
- Razonamiento, codigo y matematicas: no se documentan resultados ni capacidades especificas para el artefacto; dependen del modelo base Gemma-4-26B-A4B-IT.
- Tool calling / function calling: no se declara de forma explicita en la informacion disponible.
- Modo de razonamiento ("thinking"): no disponible; no se menciona en la model card del artefacto.
- Multilingue: no disponible en los metadatos (el campo de idiomas aparece vacio).
- Vision/audio: no disponible.
- Inferencia con runtime MultAI NEXUS Edge compatible con GGUF, con opciones --max-seq 16384, --kv k4v2 y --host-embed.
- Empaquetado MoeCompact de expertos en bloques 3D alineados a 256 B, orientado a reducir tamaÃ±o sin abandonar BF16 en el residual stream.

## Casos de uso
- Despliegue en estacion de trabajo con GPU de consumo: usar nexus-cli con el GGUF HPTQ-INT4 para cargar el modelo MoE de 26B en un entorno de desarrollo local, aprovechando que solo se activan aproximadamente 4B parametros por token y el empaquetado MoeCompact reduce la huella frente a un cuantizado BF16 equivalente.
- Prototipado de asistentes con contexto medio (hasta 16 384 tokens): la opcion --max-seq 16384 permite mantener conversaciones o documentos de varias decenas de miles de caracteres en KV cache con configuracion k4v2, util para pruebas de prompts largos antes de pasar a produccion.
- Integracion en pipelines de codigo asistido en local: el modelo base es IT (instruido), por lo que puede emplearse en tareas de generacion de codigo y explicacion en entornos sin conexion, usando el runtime nexus-edge con soporte de --host-embed.
- Evaluacion comparativa de cuantizacion: investigadores que necesiten medir la perdida de calidad de HPTQ-INT4 frente a variantes BF16/PQ del modelo Gemma-4-26B-A4B-IT pueden usar este GGUF como brazo experimental en su banco de pruebas.
- Inferencia por lotes de tamano pequeno en entornos con memoria limitada: configurar el runtime con KV cache k4v2 para reducir memoria frente a K/V en BF16 permite servir peticiones cortas en tarjetas de gama alta de consumo, siempre que el total de pesos y cache quepan en VRAM.
- Uso experimental en herramientas NEXUS Edge: la integracion nativa con la libreria multai-nexus-edge permite invocar el modelo desde scripts propios que consuman el formato GGUF y el tokenizer del repositorio, util en entornos de investigacion que dependen de la toolchain MultAI.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El autor indica en el nombre del artefacto "16GB": el GGUF HPTQ-INT4 esta pensado para caber en aproximadamente 16 GB de VRAM, aunque no se detalla si ese total incluye KV cache ni tokens de contexto.
- Con KV cache k4v2 y --max-seq 16384, el consumo adicional por cache depende del numero de capas, cabezas y dimensiones de Gemma-4-26B-A4B-IT; no disponible en la informacion facilitada.
- GPU recomendadas: no se indican de forma enumerada. Por el objetivo de 16 GB, el perfil corresponde a tarjetas de gama alta de consumo (por ejemplo, modelos con 16 GB o mas de VRAM) o, para mayor margen de contexto y lotes, tarjetas profesionales con 24-80 GB.
- Opciones de despliegue: runtime propio MultAI NEXUS Edge (repositorio github.com/MultAI-Technologies-Inc/nexus-edge) con wheels precompiladas para hardware de consumo. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; no se han publicado cifras en la model card ni en los metadatos.
- Los parametros activos de 4B por token segun la nomenclatura del modelo implican un coste computacional por token mucho menor que un denso de 26B, pero no se aportan mediciones reales.

## Comparativa con modelos similares
| Modelo | Parametros (total/activos) | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MultAI/Gemma-4-26B-A4B-16GB-HPTQ | 26B / 4B (segun id) | 16 384 segun quickstart | GGUF (HPTQ-INT4) | Gemma | Hugging Face (MultAI) |
| google/gemma-4-26b-a4b-it | 26B / 4B (segun id) | no disponible en la informacion | no disponible en la informacion | Gemma | modelo base referenciado |
| Otras cuantizaciones de Gemma-4-26B-A4B-IT | no disponible | no disponible | no disponible | Gemma | no disponible |

No se dispone de datos de rendimiento comparado ni de benchmarks en la informacion facilitada.

## Limitaciones y advertencias
- Licencia Gemma: es necesario aceptar y cumplir la licencia del modelo base (google/gemma-4-26b-a4b-it), incluida la politica de uso prohibido y las clausulas de redistribucion; la cuantizacion no exime de esas obligaciones.
- La cuantizacion HPTQ-INT4 puede degradar la calidad respecto al modelo base en BF16; no se publica informacion sobre la magnitud de esa perdida.
- La informacion disponible no acredita si el artefacto mantiene exactamente las capacidades del modelo base (tool calling, contextos, idiomas); conviene validar antes de uso en produccion.
- Riesgo de alucinacion inherente a modelos generativos; no se documentan medidas de mitigacion en el artefacto.
- Contexto maximo declarado en el quickstart: 16 384 tokens; no se informa del contexto nativo del modelo base en la informacion disponible.
- Idiomas soportados: no disponibles en los metadatos; no usar como garantia en aplicaciones multilingues sin validacion propia.
- Dependencia de un runtime especifico (nexus-edge) y de un tokenizer.json concreto; la interoperabilidad con llama.cpp, vLLM u otros no esta documentada.
- El repositorio procede de un autor no oficial (MultAI) sobre un modelo de Google; no existe aun verificacion comunitaria (0 descargas y 0 likes en los metadatos).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/MultAI/Gemma-4-26B-A4B-16GB-HPTQ
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Runtime MultAI NEXUS Edge: https://github.com/MultAI-Technologies-Inc/nexus-edge
- Licencia Gemma: no se proporciona URL especifica en la informacion disponible; consultar la del modelo base.
