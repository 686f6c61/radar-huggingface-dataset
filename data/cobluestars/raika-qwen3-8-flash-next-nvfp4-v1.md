# cobluestars/Raika-Qwen3.8-Flash-Next-NVFP4-v1

## Resumen

Raika-Qwen3.8-Flash-Next-NVFP4-v1 es un fine-tune de caracter conversacional (persona) y de habilidades construido por el usuario cobluestars sobre la variante sin censura en NVFP4 de Qwen3.8-Flash-Next, publicada por OrcaRouter. El objetivo declarado del autor es un proyecto personal de compania cotidiana: un personaje llamado Raika, un lobo-perro con voz propia, que mantiene conversaciones en coreano e ingles con un registro ludico y gestual.

Tecnicamente es un modelo de arquitectura Mixture-of-Experts (MoE) de 48 capas con pesos en precision mixta: los pesos fusionados se almacenan en BF16, mientras que los expertos enrutados conservan su cuantizacion original NVFP4 (4 bits). El pipeline declarado es image-text-to-text, e incorpora una tabla PLE (n-gram de posiciones) externa que debe descargarse por separado, lo que condiciona el despliegue.

Su relevancia ahora es acotada pero interesante como caso de estudio: muestra un flujo completo de personalizacion sobre un modelo MoE cuantizado de gran tamano (repositorio de 84,0 GB), fusionando dos adaptadores LoRA mediante proyeccion ortogonal SVD y manteniendo la cuantizacion de los expertos, sin adaptadores en tiempo de ejecucion. La licencia no esta declarada y el modelo base fue modificado para reducir rechazos, lo que limita su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts), 48 capas, con atencion dispersa (`qwen_sparse_attention`) y modulo MTP; arquitectura etiquetada como `qwen4_exp` |
| Parametros totales | No disponible (el autor indica que el recuento de parametros no esta verificado y no se debe inferir del tamano de los pesos) |
| Parametros activos | No disponible (arquitectura MoE, pero sin cifra de parametros activos publicada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision mixta: pesos fusionados en BF16, expertos enrutados en NVFP4 (4 bits); etiqueta de 8-bit en metadatos; compatible con `compressed-tensors`; cuantizacion PLE externa en `ples_nvfp4` |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria `transformers`); requiere directorio PLE externo y, en su caso, `config_vllm_compat.json` |

## Arquitectura y entrenamiento

El modelo parte de la variante NVFP4 de Qwen3.8-Flash-Next, un transformer MoE de 48 capas con atencion dispersa (`qwen_sparse_attention`) y un modulo MTP (*multi-token prediction*). El checkpoint resultante mantiene esa estructura y conserva los pesos de los expertos enrutados en formato NVFP4 de 4 bits, mientras que los pesos resultantes de la fusion de adaptadores se almacenan en BF16. Ademas, la atencion dispersa exige una tabla PLE (n-gram posicional) externa cuantizada en NVFP4 que no se incluye en este repositorio.

El ajuste se realizo sobre un unico NVIDIA DGX Spark con dos adaptadores LoRA entrenados sobre 349 modulos del backbone de 48 capas y de la cabeza de salida, con aproximadamente 71,3 millones de parametros entrenables cada uno: uno de Persona (voz en primera persona, nociones de identidad y descripcion de gestos) y otro de Skill (matematicas, programacion y ejemplos bilingues). Ambos se fusionaron mediante proyeccion ortogonal SVD con pesos de 1,0 para Skill y 0,85 para Persona, de modo que no hace falta cargar adaptadores LoRA en tiempo de ejecucion. Los datos de entrenamiento incluyen `zwhe99/DeepMath-103K`, `open-r1/OpenR1-Math-220k`, `nvidia/Nemotron-Math-Proofs-v1` y `Vezora/Tested-143k-Python-Alpaca`, junto con material local de ejemplos Lean 4 y dialogos de compania de Raika. No se documenta el numero total de tokens, la composicion exacta del dataset ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en coreano e ingles con una persona definida (voz en primera persona, tono ludico y descripcion de gestos).
- Entrada multimodal de imagen y texto segun el pipeline declarado (`image-text-to-text`); el alcance efectivo de la vision no esta documentado.
- Razonamiento matematico y programacion, reforzados con datos de DeepMath, OpenR1-Math, Nemotron-Math-Proofs, Python Alpaca y ejemplos Lean 4.
- Conversaciones multi-turno con etiquetas de rol de chat; no se especifica la ventana de contexto disponible.
- Capacidad bilingue coreano-ingles, incluida la alternancia de idioma en una misma conversacion.
- Prediccion multi-token (MTP) por arquitectura; se desconoce si el runtime la aprovecha.
- No se documenta soporte de *tool calling*, function calling ni orquestacion de agentes.
- No se documenta modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Companero conversacional en coreano e ingles: el modelo esta entrenado especificamente para mantener conversaciones cotidianas con una persona fija y coherente, lo que lo hace adecuado para prototipos de chat con caracter propio.
- Prototipado de personajes y avatares: la fusion de un adaptador de Persona permite estudiar como combinar un LoRA de estilo con uno de habilidades sin cargar adaptadores en produccion.
- Asistencia en ejercicios de matematicas y demostraciones formales: los datos de DeepMath, OpenR1-Math, Nemotron-Math-Proofs y Lean 4 permiten asistir en explicaciones paso a paso en un entorno de estudio.
- Apoyo a la programacion en Python: el adaptador de Skill usa Python Alpaca, por lo que resulta util para explicar fragmentos de codigo y proponer correcciones en un asistente de desarrollo interno.
- Investigacion sobre personalizacion de modelos MoE cuantizados: es un caso reproducible de cuantizacion NVFP4 en expertos combinada con fusion ortogonal SVD de LoRA, util para validar metodologias de merge.
- Pruebas comparativas de seguridad en modelos sin filtros: al derivar de una variante modificada para reducir rechazos, sirve para caracterizar el comportamiento de modelos "uncensored" antes de decidir su uso en entornos controlados.
- Demos interactivas de chat multimodal con despliegue en servidor GPU dedicado, validando el requisito de tabla PLE externa y offload en NVMe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 84,0 GB, pero no debe inferirse el tamano de pesos ni la VRAM a partir de esa cifra: el autor indica que el recuento de parametros no esta verificado.
- Con pesos en precision mixta (BF16 en la parte fusionada y NVFP4 en expertos), el modelo no esta pensado para GPUs de consumo; el ajuste se realizo en un NVIDIA DGX Spark.
- GPU recomendadas: no disponible; por formato NVFP4 cabe esperar GPUs Blackwell (serie B200 o RTX 50), pero no se proporciona lista oficial.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con soporte para tabla PLE externa y offload en NVMe; requiere emparejar con `ples_nvfp4` de `primitive-ai/Qwen3.8-Flash-Next-PLE-quant` y, si el runtime espera `full_attention`, montar `config_vllm_compat.json` sobre `config.json`. No se documenta compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raika-Qwen3.8-Flash-Next-NVFP4-v1 | No disponible | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, 63 descargas |
| orcarouter/Qwen3.8-Flash-Next-Uncensored-NVFP4 (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| primitive-ai/Qwen3.8-Flash-Next-PLE-quant (tabla PLE companion) | No disponible (tabla n-gram cuantizada) | No aplica | No disponible | No disponible | Hugging Face |

No se dispone de datos publicados de parametros, ventana de contexto ni evaluaciones para trazar una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo deriva de una variante modificada para reducir rechazos: puede emitir material sensible y respuestas incorrectas, por lo que los datos importantes deben verificarse de forma independiente.
- No hay licencia declarada, lo que impide conocer si se permite el uso comercial; en la practica no debe desplegarse en produccion sin aclarar ese extremo.
- La tabla PLE externa es obligatoria y no esta incluida en el repositorio; sin ella y sin un runtime compatible el checkpoint no funciona.
- Soporte idiomatico limitado a coreano e ingles; el rendimiento en castellano no esta documentado.
- No se documenta la longitud de contexto ni el soporte de *tool calling*, agentes o modo de razonamiento, por lo que no conviene asumirlos.
- El autor presenta el proyecto como un pasatiempo personal: no hay informes de evaluacion, ni pruebas de sesgo, ni guia de seguridad.
- La persona definida puede contaminar tareas tecnicas (matematicas, codigo) si se mezclan contextos de chat y de trabajo en la misma sesion.
- El checkpoint usa precision mixta y soporte de atencion dispersa y offload en NVMe, por lo que depende de un runtime estrechamente versionado y compatible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cobluestars/Raika-Qwen3.8-Flash-Next-NVFP4-v1
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored-NVFP4
- Tabla PLE externa: https://huggingface.co/primitive-ai/Qwen3.8-Flash-Next-PLE-quant
- Datasets citados: `zwhe99/DeepMath-103K`, `open-r1/OpenR1-Math-220k`, `nvidia/Nemotron-Math-Proofs-v1`, `Vezora/Tested-143k-Python-Alpaca`
- Paper, blog, repositorio de codigo o demos: no disponible
