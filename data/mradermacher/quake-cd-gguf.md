# mradermacher/QUAKE-CD-GGUF

## Resumen

QUAKE-CD-GGUF es la version cuantizada del modelo QUAKE-CD, publicada por el usuario mradermacher en formato GGUF para su uso con llama.cpp y herramientas compatibles. El modelo original (An-Xiao/QUAKE-CD) es un modelo conversacional de aproximadamente 8.190 millones de parametros, lo que lo situa en la categoria de modelos de tamano medio (8B) aptos para despliegue en hardware de consumo. Esta version GGUF incluye multiples niveles de cuantizacion (desde Q2_K hasta F16, pasando por IQ4_XS y Q8_0), lo que permite ajustar el equilibrio entre calidad y uso de memoria.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de 8B en local mediante llama.cpp, Ollama o interfaces compatibles con GGUF. Sin embargo, la informacion publicada por el autor es muy escasa: no se especifican licencia, idiomas, contexto, datos de entrenamiento ni benchmarks. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026, lo que sugiere un modelo reciente y de baja difusion.

Dado que la model card original no aporta detalles tecnicos sobre arquitectura, entrenamiento o evaluacion, esta ficha se limita a los datos verificables (parametros, formatos de cuantizacion, tamano del repo) e indica explicitamente "no disponible" en todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferido por el formato GGUF y el pipeline conversacional) |
| Parametros totales | 8.190.735.360 (~8,19B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 18,3 GB; original en safetensors segun datos de parametros) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo original QUAKE-CD. Por el numero de parametros (8,19B) y el pipeline "conversational" declarado en los tags, se trata presumiblemente de un transformer decoder-only de escala 8B, pero no hay confirmacion oficial. La model card del repositorio GGUF no incluye detalles sobre tipo de atencion, uso de MoE, capas, dimensiones ocultas ni vocabulario.

Tampoco se dispone de datos sobre el entrenamiento: numero de tokens, composicion del dataset, uso de RLHF/DPO, tecnicas de alineacion o innovaciones como decodificacion especulativa o atencion lineal. La unica informacion tecnica verificable es que la cuantizacion se genero con quantize_version 2 y output_tensor_quantised 1, y que el tipo de conversion fue "hf" (a partir de pesos Hugging Face). Cualquier afirmacion adicional sobre el entrenamiento seria especulativa y no se incluye.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" indica que el modelo esta orientado a dialogos multi-turno, aunque no se detallan capacidades especificas.
- Razonamiento y codigo: no disponible; no hay evidencia publicada de capacidades de codigo, matematicas o razonamiento multi-paso.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas en la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponible.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede servirse mediante la infraestructura de Hugging Face, pero no se detalla mas.

## Casos de uso

- Prototipado de chatbots locales: al estar en formato GGUF, el modelo puede cargarse con llama.cpp u Ollama en un equipo de sobremesa para experimentar con dialogos conversacionales sin depender de la nube. Es adecuado por su tamano de 8B, que cabe en GPUs de consumo con cuantizaciones Q4.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion (desde Q2_K hasta F16), lo que permite medir la degradacion de calidad frente al uso de memoria en un mismo modelo base, util para decidir el nivel optimo en produccion.
- Despliegue en entornos con recursos limitados: las variantes Q2_K y Q3_K permiten ejecutar el modelo en equipos con poca VRAM o incluso en CPU, a costa de menor fidelidad, para tareas de generacion de texto no criticas.
- Integracion en pipelines de Hugging Face: el tag "endpoints_compatible" posibilita servirlo mediante endpoints gestionados, util para pruebas de concepto rapidas sin infraestructura propia.
- Base para fine-tuning posterior: al existir pesos originales en safetensors (segun el dato de parametros), el modelo puede servir como punto de partida para ajuste fino, aunque la falta de licencia clara es un riesgo a evaluar.
- Experimentacion academica con modelos de 8B: investigadores pueden usar las distintas cuantizaciones para estudiar el efecto de la precision en tareas conversacionales, siempre que la licencia lo permita (no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun 8,19B parametros):
  - F16: ~16,4 GB solo pesos, mas overhead de contexto; requiere GPU de 24 GB o superior.
  - Q8_0: ~8,7 GB; viable en RTX 4090 (24 GB) y A100/H100.
  - Q6_K: ~6,7 GB; cabe en RTX 4080/4090 y GPUs de 12 GB o mas.
  - Q5_K_M: ~5,7 GB; cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB.
  - Q4_K_M: ~4,9 GB; cabe en GPUs de 8 GB (RTX 3070, RTX 4060) con contexto moderado.
  - Q3_K_M: ~3,9 GB; viable en GPUs de 6-8 GB.
  - Q2_K: ~3,0 GB; ejecutable en CPU o GPUs de 4 GB con contexto reducido.
- GPU recomendadas: A100 40/80 GB o H100 para F16 y Q8_0 con contexto largo; RTX 4090 para Q8_0/Q6_K; RTX 3090/4080 para Q5/Q4; RTX 3060 12 GB para Q4/Q3.
- Cabe en GPU de consumo: si, en practicamente todas las cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan los pesos originales en safetensors.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales. Se comparan con modelos genericos de escala 8B ampliamente conocidos, sin afirmar superioridad en calidad.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| QUAKE-CD-GGUF | ~8,19B | no disponible | no disponible | GGUF | Hugging Face (0 descargas) |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community | safetensors, GGUF | Amplia |
| Mistral 7B | 7,3B | 32K | Apache 2.0 | safetensors, GGUF | Amplia |
| Qwen2.5 7B | 7,6B | 128K | Apache 2.0 (mayoria variantes) | safetensors, GGUF | Amplia |

La comparativa de rendimiento no esta disponible para QUAKE-CD, por lo que no es posible establecer una jerarquia de calidad frente a estos modelos.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un riesgo critico para produccion.
- Idiomas no declarados: se desconoce si el modelo soporta castellano con calidad suficiente; probablemente este orientado al ingles u otro idioma no especificado.
- Contexto desconocido: sin dato de ventana de contexto, no se puede planificar su uso en tareas de documentos largos o conversaciones extensas.
- Riesgo de alucinacion: inherente a los modelos generativos de 8B; sin benchmarks ni evaluacion publicada, el riesgo es dificil de cuantificar.
- Sesgos conocidos: no disponibles; no se ha publicado informacion sobre alineacion o mitigacion de sesgos.
- Baja difusion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Cuantizaciones agresivas (Q2_K, Q3_K_S): pueden degradar notablemente la coherencia y la calidad del dialogo; se recomienda Q4_K_M o superior para uso real.
- Fecha de creacion (diciembre de 2026): modelo muy reciente; puede carecer de soporte en herramientas y de documentacion adicional.
- Sin informacion sobre tool calling ni agentes: no se debe asumir que soporte function calling en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/QUAKE-CD-GGUF
- Modelo original: https://huggingface.co/An-Xiao/QUAKE-CD
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
