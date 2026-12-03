# Morrowmake/Inkling-2-Mini-DFlash2-FITQ-6.00bpw-Morrowmake

## Resumen

Inkling-2-Mini-DFlash2-FITQ-6.00bpw-Morrowmake es una cuantizacion en formato FITQ de 6.00 bits por peso (bpw) del modelo borrador (drafter) incoai/Inkling-2-Mini-DFlash2, publicada por Morrowmake. No se trata de un modelo de lenguaje autonomo: es un checkpoint disenado especificamente para decodificacion especulativa junto a un modelo objetivo de la familia Inkling-2-Mini, cargado por el motor TensorFold mediante el flag `--drafter`. El archivo unico `.fitq` ocupa 500,4 MB (500.369.024 bytes) y contiene las capas lineales empaquetadas a 6.00 bpw, la cabeza completa de vocabulario de 200K tokens y las normas y sesgos 1D en precision exacta.

El modelo base, Inkling-2-Mini-DFlash2, esta etiquetado con el tag `qwen3` en Hugging Face, lo que sugiere una arquitectura derivada de la familia Qwen 3, si bien la model card no detalla la arquitectura interna, el numero de parametros ni la longitud de contexto del modelo original. La relevancia de esta publicacion radica en su enfoque de despliegue: permite acelerar la decodificacion de los objetivos cuantizados de Inkling-2-Mini (4.70 bpw y 2.89 bpw) en GPUs de consumo y de gama profesional, con verificacion bit a bit de las respuestas codiciosas (16 de 16 identicas al modelo objetivo).

La cuantizacion esta pensada para integrarse en los recipes de servido de Morrowmake para RTX 3090 (24 GB) y CMP 170HX (64 GB), que descargan y activan este drafter automaticamente. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen 3 (tag `qwen3`); detalles no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el drafter; los objetivos soportan 64K y 128K segun recipe |
| Tipos de cuantizacion | FITQ a 6.00 bpw (500,4 MB); capas lineales empaquetadas, cabeza de 200K en formato completo, normas y sesgos 1D exactos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ (archivo unico `.fitq`, 500.369.024 bytes) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Inkling-2-Mini-DFlash2 mas alla del tag `qwen3`, que apunta a un transformer de la familia Qwen 3. El componente DFlash2 hace referencia al mecanismo de decodificacion especulativa que el drafter implementa: el modelo propone bloques de tokens que el modelo objetivo verifica, de modo que la salida final coincide con la del objetivo. La model card reporta que las 16 respuestas codiciosas de prueba resultaron identicas bit a bit a las del modelo objetivo, lo que confirma que la decodificacion especulativa no altera la distribucion de salida en modo greedy.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La cuantizacion FITQ aplica empaquetado de capas lineales a 6.00 bpw manteniendo la cabeza de vocabulario completa y los tensores 1D (normas y sesgos) en precision exacta, una decision de diseno orientada a preservar la fidelidad de la verificacion durante la decodificacion especulativa. El emparejamiento con el modelo objetivo es automatico mediante `model_type` y `config_sha256`, lo que evita combinaciones incompatibles de drafter y target.

## Capacidades

- Decodificacion especulativa: actua como modelo borrador para los objetivos Inkling-2-Mini-FITQ-4.70bpw y Inkling-2-Mini-FITQ-2.89bpw, verificando cada bloque propuesto contra el modelo objetivo.
- Preservacion de salidas: en modo greedy, las respuestas verificadas son identicas bit a bit a las del objetivo (16 de 16 en las pruebas del autor).
- Generacion de texto: hereda las capacidades del modelo base a traves del objetivo; no es un modelo autonomo.
- Compatibilidad de emparejamiento: deteccion automatica mediante `model_type` y `config_sha256`.
- Aceleracion en tres regimenes de salida: prosa, codigo y salida estructurada, con ganancias medidas distintas en cada uno.
- No se dispone de informacion sobre tool calling, capacidades de agente, multilingueismo ni modos de razonamiento del modelo base.

## Casos de uso

- Servido de baja latencia en RTX 3090: con el objetivo de 2.89 bpw y contexto de 64K x 8, el drafter eleva el throughput de 238 a 625 tok/s en prosa y de 524 a 1.732 tok/s en salida estructurada, lo que lo hace adecuado para APIs interactivas en una GPU de 24 GB.
- Servido en CMP 170HX: con el objetivo de 4.70 bpw y contexto de 128K x 8, alcanza de 232 a 502 tok/s en prosa y de 486 a 1.434 tok/s en salida estructurada, util para despliegues con contextos largos en 64 GB de memoria.
- Generacion de codigo en produccion: el regimen de codigo muestra 333 a 939 tok/s en la RTX 3090 y 375 a 798 tok/s en la CMP 170HX, apropiado para asistentes de autocompletado y generacion de parches en pipelines de CI/CD.
- Salida estructurada y JSON: el mayor incremento medido (hasta 1.732 tok/s) se da en salida estructurada, lo que encaja con extraccion de datos, function calling y generacion de respuestas con esquema fijo.
- Despliegue con recetas listas: los repositorios Inkling-2-Mini-RTX-3090-TensorFold e Inkling-2-Mini-CMP-170HX-TensorFold descargan y activan el drafter automaticamente, lo que simplifica la puesta en marcha sin configuracion manual.
- Evaluacion de decodificacion especulativa: sirve como referencia para medir el impacto de un drafter cuantizado a 6.00 bpw sobre un objetivo cuantizado, con verificacion bit a bit de la fidelidad.

## Benchmarks y rendimiento

El autor publica mediciones de throughput de decodificacion con DFlash2 activado (un usuario a ocho usuarios concurrentes):

| Objetivo y hardware | Contexto | Prosa (1u → 8u) | Codigo (1u → 8u) | Estructurado (1u → 8u) |
|---|---|---:|---:|---:|
| 2.89 bpw en 1x RTX 3090 (24 GB, 350 W) | 64K x 8 | 238 → 625 tok/s | 333 → 939 tok/s | 524 → 1.732 tok/s |
| 4.70 bpw en 1x CMP 170HX (64 GB, 250 W) | 128K x 8 | 232 → 502 tok/s | 375 → 798 tok/s | 486 → 1.434 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM del drafter: el archivo `.fitq` ocupa 500,4 MB, por lo que el drafter anade aproximadamente 0,5 GB de memoria sobre el modelo objetivo.
- Configuracion RTX 3090: objetivo de 2.89 bpw con contexto de 64K x 8 en 24 GB y 350 W; throughput medido de 238 a 1.732 tok/s segun regimen.
- Configuracion CMP 170HX: objetivo de 4.70 bpw con contexto de 128K x 8 en 64 GB y 250 W; throughput medido de 232 a 1.434 tok/s segun regimen.
- GPU de consumo: si, cabe en una RTX 3090 (24 GB) junto al objetivo de 2.89 bpw.
- Opciones de despliegue: motor TensorFold con el flag `--drafter`; recipes de servido en los repositorios de GitHub de Morrowmake para RTX 3090 y CMP 170HX.
- Otros motores (vLLM, llama.cpp, Ollama, TGI): no disponible; el formato FITQ esta ligado a TensorFold.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Funcion |
|---|---|---|---|---|---|
| Inkling-2-Mini-DFlash2-FITQ-6.00bpw (este) | no disponible | no disponible | FITQ 6.00 bpw | Apache 2.0 | Drafter para objetivos Inkling-2-Mini |
| Inkling-2-Mini-FITQ-4.70bpw-Morrowmake | no disponible | 128K (recipe) | FITQ 4.70 bpw | Apache 2.0 | Modelo objetivo |
| Inkling-2-Mini-FITQ-2.89bpw-Morrowmake | no disponible | 64K (recipe) | FITQ 2.89 bpw | Apache 2.0 | Modelo objetivo |
| incoai/Inkling-2-Mini-DFlash2 | no disponible | no disponible | no disponible | Apache 2.0 | Modelo base del drafter |

No se dispone de datos de parametros, contexto ni rendimiento de calidad para establecer una comparacion con modelos de la misma categoria fuera de la familia Inkling-2-Mini.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un modelo objetivo compatible y el motor TensorFold; no puede usarse con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Compatibilidad restringida: solo esta verificado con los objetivos 4.70 bpw y 2.89 bpw de Morrowmake; el emparejamiento se valida por `model_type` y `config_sha256`.
- Fidelidad verificada solo en modo greedy: la comprobacion de 16 de 16 respuestas identicas corresponde a decodificacion codiciosa; el comportamiento en muestreo no esta documentado.
- Datos del modelo base ausentes: no hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto del modelo Inkling-2-Mini-DFlash2.
- Rendimiento dependiente del regimen: las ganancias de throughput varian de forma notable entre prosa, codigo y salida estructurada, y entre las dos configuraciones de hardware.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo `NOTICE` incluido y las condiciones del modelo base.
- Madurez: el repositorio tiene 44 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Morrowmake/Inkling-2-Mini-DFlash2-FITQ-6.00bpw-Morrowmake
- Modelo base: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Objetivo 4.70 bpw: https://huggingface.co/Morrowmake/Inkling-2-Mini-FITQ-4.70bpw-Morrowmake
- Objetivo 2.89 bpw: https://huggingface.co/Morrowmake/Inkling-2-Mini-FITQ-2.89bpw-Morrowmake
- Recipe RTX 3090: https://github.com/Morrowmake/Inkling-2-Mini-RTX-3090-TensorFold
- Recipe CMP 170HX: https://github.com/Morrowmake/Inkling-2-Mini-CMP-170HX-TensorFold
- Formato FITQ: https://github.com/Morrowmake/fitq
- Motor TensorFold: https://github.com/ashhart/TensorFold
