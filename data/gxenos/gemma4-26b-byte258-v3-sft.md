# gxenos/gemma4-26b-byte258-v3-sft

## Resumen

`gxenos/gemma4-26b-byte258-v3-sft` es un ajuste fino supervisado (SFT) del modelo `google/gemma-4-26B-A4B-it`, publicado por el usuario gxenos en Hugging Face. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 25.806.837.326 parametros totales y, segun su nomenclatura, 4B parametros activos por token. La modificacion principal consiste en la incorporacion de 258 tokens byte adicionales al vocabulario, con el objetivo de que el modelo pueda escribir programas ejecutables ELF64 para Linux x86-64 byte a byte.

El problema que aborda es poco habitual: la generacion directa de binarios ejecutables como secuencias de bytes, en lugar de generar codigo fuente que despues se compile. Para ello se entrena sobre el dataset `gxenos/halo-binary-v3-open-sft`, complementado con `gxenos/halo-binary-v3-open-eval-rl`. El repositorio ocupa 51,6 GB y los pesos se distribuyen en formato safetensors.

Es relevante como ejemplo de extension de vocabulario y especializacion extrema sobre un modelo instructivo de proposito general, aunque su ecosistema es muy reducido: cero descargas y cero likes en el momento de la consulta, licencia no especificada y ausencia de resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de google/gemma-4-26B-A4B-it |
| Parametros totales | 25.806.837.326 |
| Parametros activos | 4B (segun la nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Vocabulario | base de Gemma 4 mas 258 tokens byte adicionales |
| Tamano del repositorio | 51,6 GB |
| Modelo base | google/gemma-4-26B-A4B-it |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base: un transformer decoder-only con capas de mezcla de expertos, 26B parametros totales y aproximadamente 4B activos por token, segun la convencion de nombres de Google. Sobre esa arquitectura, el autor ha extendido el vocabulario con 258 tokens byte, lo que permite tokenizar cualquier secuencia de bytes de un binario sin depender de la tokenizacion textual convencional. Esta es la innovacion tecnica central: transformar la generacion de codigo maquina en un problema de modelado de lenguaje sobre un alfabeto de bytes.

El entrenamiento es un ajuste fino supervisado (SFT) sobre `gxenos/halo-binary-v3-open-sft`, con un conjunto adicional de evaluacion y RL (`gxenos/halo-binary-v3-open-eval-rl`) referenciado en los metadatos. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni detalles sobre la estrategia de congelacion de capas o el learning rate empleado.

## Capacidades

- Generacion de texto conversacional, heredada del modelo instructivo base Gemma 4.
- Escritura de programas ELF64 para Linux x86-64 directamente como secuencias de bytes, gracias a los 258 tokens byte anadidos.
- Generacion byte a byte de binarios ejecutables, lo que permite producir programas sin pasar por un compilador externo.
- Razonamiento y generacion de codigo fuente, como capacidades del modelo base subyacente.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de binarios ELF64 para Linux x86-64: el modelo puede producir directamente programas ejecutables byte a byte, util para experimentacion en sintesis de codigo maquina y para entornos donde no se dispone de cadena de compilacion.
- Investigacion en generacion de codigo maquina: sirve como banco de pruebas para estudiar hasta que punto un LLM puede modelar la estructura de un binario ELF (cabeceras, secciones, tablas de simbolos) sin herramientas externas.
- Prototipado de payloads minimos: permite generar ejecutables de tamano reducido para pruebas de concepto en entornos controlados de seguridad y analisis de malware, siempre con las cautelas legales correspondientes.
- Educacion en formato ELF y ensamblador: el modelo puede emplearse para ilustrar como se compone un binario a nivel de bytes, comparando su salida con la de un compilador real.
- Ajuste fino sobre dominios binarios especificos: la tecnica de extension de vocabulario con tokens byte es reutilizable para otros formatos binarios (por ejemplo, firmware o formatos propietarios) mediante SFT sobre datasets propios.
- Evaluacion de robustez de modelos MoE: al ser un ajuste fino especializado sobre un MoE de 26B, resulta util para estudiar como se comporta la mezcla de expertos cuando se fuerza una distribucion de salida muy alejada del lenguaje natural.
- Generacion asistida de codigo fuente: como capacidad heredada del base, puede usarse para tareas convencionales de programacion, aunque no es el objetivo declarado del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 52 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se requieren 2 GPU de 40 GB o una de 80 GB.
- Cuantizacion a 8 bits: alrededor de 26 GB de pesos, viable en una A100 40 GB o en dos RTX 4090.
- Cuantizacion a 4 bits: alrededor de 13-15 GB de pesos, lo que permitiria ejecucion en una RTX 4090 de 24 GB, aunque no se documentan variantes cuantizadas oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB para precision completa; A100 40 GB o dos RTX 4090 para 8 bits.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantizacion a 4 bits, siempre que se generen los pesos cuantizados a partir de los safetensors originales.
- Opciones de despliegue: vLLM, TGI y llama.cpp son compatibles en teoria con arquitecturas MoE de Gemma, pero no se documenta soporte verificado para los 258 tokens byte anadidos; sera necesario comprobar la compatibilidad del tokenizador extendido.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gxenos/gemma4-26b-byte258-v3-sft | 25,8B totales / 4B activos | no disponible | Generacion de binarios ELF64 byte a byte | no disponible | Hugging Face, 0 descargas |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | Modelo instructivo general | Gemma (terminos de Google) | Hugging Face, ampliamente distribuido |
| CodeGemma o equivalentes de generacion de codigo | variable | variable | Generacion de codigo fuente | Gemma | Hugging Face |

La comparativa con alternativas especializadas en generacion de binarios no esta disponible: no se conocen en la informacion proporcionada otros modelos publicos que aborden la tarea de escribir ELF64 byte a byte con extension de vocabulario.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o consultar los terminos del modelo base Gemma antes de cualquier despliegue productivo.
- Ausencia total de adopcion: cero descargas y cero likes indican que el modelo no ha sido validado por la comunidad.
- Sin benchmarks ni evaluacion publica: no hay evidencia cuantitativa de la calidad de los binarios generados ni de la tasa de ejecutables correctos.
- Riesgo de alucinacion elevado en la tarea objetivo: generar binarios validos exige coherencia estructural (cabeceras, offsets, checksums); un unico byte incorrecto invalida el ejecutable.
- Idiomas no documentados: se desconoce si el ajuste fino ha degradado las capacidades multilingues del base.
- Contexto no documentado: se desconoce la ventana maxima, lo que limita la planificacion de inferencia con binarios grandes.
- Compatibilidad de tooling incierta: los 258 tokens byte anadidos pueden romper tokenizadores y kernels de atencion en frameworks estandar; requiere verificacion manual.
- Sesgos: no documentados, pero heredables del corpus de entrenamiento del base y del dataset de binarios, que puede estar sesgado hacia ciertos compiladores o convenciones.
- Uso dual: la capacidad de generar ejecutables directamente plantea riesgos de seguridad; debe restringirse a entornos aislados y con supervision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gxenos/gemma4-26b-byte258-v3-sft
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de SFT: https://huggingface.co/datasets/gxenos/halo-binary-v3-open-sft
- Dataset de evaluacion y RL: https://huggingface.co/datasets/gxenos/halo-binary-v3-open-eval-rl
