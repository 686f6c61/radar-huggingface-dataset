# mradermacher/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X-i1-GGUF

## Resumen

Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X-i1-GGUF es una cuantizacion en formato GGUF del modelo base Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X, publicado por el usuario DavidAU en Hugging Face. La version aqui descrita la ha generado mradermacher, un perfil conocido por producir cuantizaciones GGUF de modelos comunitarios, en este caso mediante el metodo i1 (imatrix) desarrollado por el propio autor.

El modelo original se presenta como un fine-tune "uncensored" de la familia Inkling-2-Mini, con 26 mil millones de parametros nominales segun el nombre, aunque los metadatos del Hub indican 22.657.976 parametros de pesos completos. El sufijo "50X" y la nomenclatura del autor sugieren una mezcla o fusion de modelos (merge) orientada a potenciar ciertas capacidades, aunque no se dispone de documentacion tecnica detallada en la informacion proporcionada.

La relevancia de esta ficha es limitada desde el punto de vista de evaluacion tecnica: se trata de un artefacto derivado (una cuantizacion) de un modelo comunitario sin model card descriptiva, sin benchmarks publicados y con licencia no especificada. Resulta util para quienes quieran ejecutar localmente el modelo original en hardware modesto, pero no debe confundirse con un modelo oficial ni con un checkpoint validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, sin confirmar) |
| Parametros totales | 22.657.976 (metadatos del Hub); el nombre indica 26B nominales |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El nombre "Inkling-2-Mini" sugiere una familia de modelos de tipo transformer, pero no se confirma ni el tipo de atencion, ni si emplea mezcla de expertos, ni la longitud de contexto nativa. Tampoco se documentan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similares.

Lo unico verificable es el proceso de cuantizacion: mradermacher ha generado las cuantizaciones con el metodo i1 (imatrix), que utiliza una matriz de importancia calculada sobre un corpus de calibracion para mejorar la calidad de las cuantizaciones de baja precision (IQ1, IQ2, IQ3). El repositorio incluye 24 variantes de cuantizacion, desde IQ1_S hasta Q6_K, lo que permite ajustar el equilibrio entre tamano y fidelidad. El modelo base, segun el nombre, es un merge o fine-tune "uncensored" de DavidAU, pero no se detalla la receta de fusion ni los datos empleados.

## Capacidades

- Generacion de texto autoregresiva en formato GGUF, ejecutable con llama.cpp y derivados.
- Razonamiento y generacion de codigo: capacidades presumibles por el tamano del modelo, no verificadas con benchmarks.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo "thinking" o vision: no disponible.
- Variantes "uncensored": el nombre indica que el fine-tune reduce los rechazos del modelo base, aunque no hay documentacion que lo confirme.

## Casos de uso

- Inferencia local en equipos de sobremesa: las cuantizaciones IQ2/IQ3 permiten ejecutar un modelo de ~26B nominales en GPUs consumer con 8-12 GB de VRAM, util para experimentacion sin conexion.
- Prototipado de asistentes conversacionales sin restricciones de contenido: el caracter "uncensored" del fine-tune lo hace adecuado para entornos de investigacion donde se estudian respuestas sin filtros, siempre con supervision humana.
- Generacion de texto creativo y narrativa: el sufijo "Turbo-Brilliance" sugiere un ajuste orientado a estilo, aunque sin benchmarks no puede confirmarse la calidad frente a alternativas.
- Evaluacion de tecnicas de cuantizacion: al ofrecer 24 variantes del mismo modelo, es util para comparar la degradacion de calidad entre IQ1, Q2, Q3, Q4, Q5 y Q6 en un mismo checkpoint.
- Despliegue en entornos con recursos limitados mediante llama.cpp u Ollama: la disponibilidad de cuantizaciones IQ1/IQ2 permite probar el modelo en CPU o GPUs integradas.
- Fines educativos: estudiar el efecto de merges y fine-tunes comunitarios sobre modelos base, comparando el original con sus cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y ~22,6B parametros):
  - IQ1_S / IQ1_M: ~4-6 GB
  - IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: ~6-8 GB
  - IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M: ~8-10 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~10-12 GB
  - Q4_0 / Q4_1 / Q4_K_S / Q4_K_M / IQ4_XS / small-IQ4_NL: ~12-15 GB
  - Q5_K_S / Q5_K_M: ~15-18 GB
  - Q6_K: ~18-21 GB
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones IQ3/Q4; RTX 4090 24 GB o A100 40 GB para Q5/Q6.
- Cabe en GPUs consumer: si, en la mayoria de cuantizaciones IQ1-IQ4 con 8-16 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp. vLLM y TGI no soportan GGUF de forma nativa para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B (este, cuantizado) | ~22,6B | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Modelo base DavidAU Inkling-2-Mini-26B | ~22,6B (nominal 26B) | no disponible | no disponible | safetensors (presumible) | Hugging Face (DavidAU) |
| Alternativas de ~20-30B en GGUF (p. ej. familia Mistral/Mixtral, Qwen) | variable | variable | variable | GGUF | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa fiable con modelos de la misma categoria.

## Limitaciones y advertencias

- La licencia no esta especificada, lo que impide determinar si se permite uso comercial. Antes de cualquier despliegue en produccion debe contactarse con el autor del modelo base.
- El caracter "uncensored" implica que el modelo puede generar contenido no filtrado; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- No hay benchmarks publicados, por lo que no puede afirmarse su calidad relativa frente a alternativas del mismo tamano.
- El modelo base es un merge/fine-tune comunitario sin documentacion tecnica; el riesgo de alucinacion y de comportamientos erraticos es mayor que en checkpoints oficiales.
- Las cuantizaciones de muy baja precision (IQ1, IQ2) degradan notablemente la calidad; para uso serio se recomienda Q4_K_M o superior.
- No se documentan los idiomas soportados ni la longitud de contexto nativa; asumir contexto corto (2K-4K) salvo verificacion empirica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Los metadatos del Hub (22.657.976 parametros) no coinciden con el nombre "26B"; conviene verificar el checkpoint original antes de asumir el tamano real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X-i1-GGUF
- Modelo base en Hugging Face: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
