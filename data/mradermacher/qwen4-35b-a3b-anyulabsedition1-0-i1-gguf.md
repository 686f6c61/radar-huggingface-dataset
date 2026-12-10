# mradermacher/Qwen4-35B-A3B-AnyuLabsEdition1.0-i1-GGUF

## Resumen

Qwen4-35B-A3B-AnyuLabsEdition1.0-i1-GGUF es una cuantizacion en formato GGUF realizada por mradermacher sobre el modelo base Qwen4-35B-A3B-AnyuLabsEdition1.0, publicado por AnyuLabs. Se trata de una variante afinada del modelo Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) con 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token, segun indica su nomenclatura A3B. Este repositorio concreto ofrece los pesos cuantizados con la herramienta i1 (imatrix) de mradermacher, pensados para inferencia eficiente en llama.cpp y entornos compatibles con GGUF.

La relevancia de esta ficha radica en que permite ejecutar un modelo de gran tamano en hardware de consumo mediante cuantizaciones agresivas (desde IQ1_S hasta Q6_K), manteniendo el caracter conversacional del modelo original. No obstante, la informacion publica disponible es muy limitada: la model card solo contiene metadatos del proceso de cuantizacion y no documenta arquitectura detallada, datos de entrenamiento, licencia ni idiomas.

El modelo se publico el 10 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni interacciones. Los datos de parametros totales en safetensors ascienden a 56.376.690.560, cifra que no coincide con los 35B que sugiere el nombre, por lo que debe interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun nomenclatura A3B; detalles no disponibles |
| Parametros totales | 56.376.690.560 (según safetensors); el nombre indica 35B |
| Parametros activos | aproximadamente 3B (según nomenclatura A3B); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la nomenclatura del nombre del modelo, que sugiere una mezcla de expertos con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. No se documentan el numero de expertos, la estrategia de enrutamiento, la longitud de contexto nativa ni la composicion del dataset de entrenamiento.

Respecto al proceso de cuantizacion, la model card indica que se trata de cuantizaciones ponderadas con imatrix (i1) generadas a partir del modelo base de AnyuLabs. Los metadatos internos confirman el uso de la version 2 del esquema de cuantizacion, la conversion desde formato Hugging Face y la generacion de hasta 24 variantes de cuantizacion distintas. No hay informacion sobre RLHF, DPO u otras tecnicas de alineacion aplicadas al modelo original.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que permite su despliegue en infraestructuras de inferencia estandar.
- Soporte de multiples niveles de cuantizacion para adaptarse a distintos presupuestos de memoria.
- Capacidades de razonamiento, codigo, matematicas o vision: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido (thinking mode): no disponible.

## Casos de uso

- Despliegue en hardware de consumo: gracias a las cuantizaciones IQ1_S e IQ2_XXS, el modelo puede ejecutarse en GPUs con 8-12 GB de VRAM, lo que permite probar un MoE de gran tamano en equipos locales sin infraestructura de datacenter.
- Prototipado de asistentes conversacionales: la etiqueta "conversational" sugiere su uso para dialogos multi-turno; conviene validar la calidad real antes de integrarlo en produccion.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes, lo que lo hace util para estudiar el impacto de la cuantizacion en la calidad de un MoE.
- Experimentacion en entornos con llama.cpp u Ollama: al ser GGUF, se integra directamente en herramientas de inferencia local para pruebas de rendimiento y latencia.
- Servicio de inferencia en CPU: las cuantizaciones mas agresivas permiten ejecutar el modelo en servidores sin GPU, util para entornos de bajo coste.
- Investigacion sobre modelos afinados de la familia Qwen: sirve como material para analizar el efecto del fine-tuning de AnyuLabs frente al modelo base, aunque la falta de documentacion limita las conclusiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; como referencia orientativa, un MoE de 35B totales cuantizado a Q4_K_M ocupa del orden de 20-22 GB, mientras que IQ1_S podria situarse en torno a 6-8 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: no disponibles; por tamano, un MoE de esta escala requiere GPUs con 24 GB o mas (RTX 3090/4090, A100, H100) para cuantizaciones medias y altas.
- Cabe en GPU de consumo: probablemente en cuantizaciones bajas (IQ1, IQ2) en GPUs de 8-12 GB, y en cuantizaciones medias en GPUs de 24 GB; no confirmado.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; la etiqueta "endpoints_compatible" sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsEdition1.0-i1-GGUF | 35B (aprox. 3B activos) | no disponible | no disponible | GGUF | Cuantizacion i1 de un fine-tuning de AnyuLabs |
| Qwen4-35B-A3B (base) | 35B (aprox. 3B activos) | no disponible | no disponible | safetensors | Modelo original sin cuantizar |
| Otros MoE de escala similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas concretas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo conversacional, es probable que herede sesgos del corpus de entrenamiento original, pero no hay datos que lo confirmen.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- La cuantizacion agresiva (IQ1_S, IQ2_XXS) puede degradar notablemente la calidad y coherencia del modelo; conviene usar cuantizaciones Q4 o superiores para produccion.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; es imprescindible verificar la licencia del modelo base de AnyuLabs antes de cualquier despliegue.
- No se documentan idiomas soportados; no se puede garantizar un rendimiento adecuado en castellano.
- La discrepancia entre el nombre (35B) y los parametros en safetensors (56,3B) genera incertidumbre sobre el tamano real y los requisitos de memoria.
- El repositorio no registra descargas ni validaciones de la comunidad, por lo que su calidad no esta contrastada.
- No hay informacion sobre longitud de contexto, lo que limita la planificacion de casos de uso con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-AnyuLabsEdition1.0-i1-GGUF
- Modelo base: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
