# mradermacher/Qwen4-35B-A3B-heretic-i1-GGUF

## Resumen

Qwen4-35B-A3B-heretic-i1-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B-heretic, publicada por el usuario mradermacher. El nombre del modelo sugiere una arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, aunque esta informacion no se puede confirmar con los datos disponibles en la model card. La variante "heretic" hace referencia a un proceso de ablacion o fine-tuning orientado a eliminar el rechazo de peticiones (alignment removal), una practica habitual en la comunidad open source.

El repositorio contiene unicamente pesos cuantizados en formato GGUF generados con tecnicas de cuantizacion ponderada con matriz de importancia (imatrix), lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. Se ofrecen multiples niveles de cuantizacion que van desde IQ1_S hasta Q6_K, cubriendo un rango amplio de compromisos entre calidad y uso de memoria.

La relevancia de esta ficha es limitada por la escasez de informacion verificable: no se dispone de model card descriptiva, licencia declarada, idiomas soportados ni resultados de benchmarks. El dato de parametros totales reportado por Hugging Face (97.310.637) corresponde probablemente a un tensor individual o a un subconjunto, no al modelo completo, y entra en contradiccion con el nombre del repositorio (35B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | 35B segun el nombre del repositorio; 97.310.637 segun el campo de safetensors (dato inconsistente) |
| Parametros activos | aproximadamente 3B segun el nombre (A3B), no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones ponderadas con imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base. El nombre "Qwen4-35B-A3B" sugiere una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, siguiendo el patron de nomenclatura empleado en la familia Qwen3 (por ejemplo, Qwen3-30B-A3B). Sin embargo, no hay model card que confirme esta estructura, el numero de expertos, la dimension oculta ni el mecanismo de enrutamiento.

Respecto al entrenamiento, la model card solo indica que se trata de cuantizaciones ponderadas con imatrix del modelo edougawa/Qwen4-35B-A3B-heretic. El sufijo "heretic" indica que el modelo base paso por un proceso de ablacion de direcciones de rechazo (refusal ablation) o fine-tuning con el objetivo de reducir las negativas del modelo ante peticiones consideradas sensibles. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Las cuantizaciones fueron generadas con la herramienta de cuantizacion de llama.cpp en su version 2, con tensor de salida cuantizado y conversion de tipo hf.

## Capacidades

- Generacion de texto: el modelo base es presumiblemente un modelo de lenguaje de gran escala, aunque no hay confirmacion de sus capacidades especificas.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Reduccion de rechazos: la variante "heretic" implica un comportamiento menos restrictivo ante peticiones que el modelo original rechazaria, aunque esto no se documenta formalmente.

## Casos de uso

- Despliegue local en hardware de consumo: las cuantizaciones IQ2 e IQ3 permiten ejecutar un modelo de 35B en GPUs con 12-16 GB de VRAM o en configuraciones CPU+GPU mediante llama.cpp, algo inviable con los pesos originales en bf16.
- Experimentacion con alineacion y seguridad: la variante heretic permite estudiar como responde el modelo sin las capas de rechazo, util para investigacion sobre comportamiento de modelos y evaluacion de mecanismos de seguridad.
- Prototipado de aplicaciones de texto en entornos sin conectividad: al ser un GGUF ejecutable localmente, puede integrarse en aplicaciones de escritorio o embebidas que requieran generacion de texto sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes de cuantizacion, lo que permite medir la degradacion de calidad entre IQ1_S y Q6_K sobre una misma tarea.
- Servicio de inferencia de bajo coste: con llama.cpp server o Ollama, puede desplegarse en una sola GPU para servir peticiones concurrentes con throughput moderado, aunque sin datos verificados de latencia.
- Filtrado y generacion de contenido en pipelines: puede emplearse como componente de generacion en flujos de procesamiento por lotes donde el coste por token es critico y la precision no es el requisito principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Para un modelo de 35B, las estimaciones orientativas son: IQ1_S/IQ2_XXS en torno a 8-10 GB, IQ3 en torno a 14-16 GB, Q4_K_M en torno a 20-22 GB, Q5_K_M en torno a 24-26 GB y Q6_K en torno a 28-30 GB. Estas cifras son estimaciones basadas en el tamano nominal del modelo, no en mediciones verificadas de este repositorio.
- GPU recomendadas: para cuantizaciones altas (Q5, Q6) se requiere una GPU con 24 GB o mas, como RTX 3090, RTX 4090 o A100 40GB. Para cuantizaciones bajas (IQ2, IQ3) puede ser suficiente una RTX 3060 de 12 GB o una RTX 4070.
- Cabe en GPU de consumo: si, en las cuantizaciones IQ2, IQ3 y Q4 con GPUs de 12-24 GB, dependiendo del nivel elegido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este tipo de modelos sin conversion adicional.
- Latencia y throughput: no disponible. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-heretic-i1-GGUF | 35B (segun nombre) | no disponible | no disponible | GGUF | Hugging Face |
| Qwen3-30B-A3B (referencia de la familia) | 30B totales, 3B activos | 128K (segun model card publica) | Apache 2.0 (segun model card publica) | safetensors, GGUF | Hugging Face |
| Modelos heretic de la comunidad | variable | no disponible | variable | GGUF | Hugging Face |

La comparativa es limitada porque no se dispone de datos verificados del modelo evaluado. La referencia a Qwen3-30B-A3B se incluye unicamente como posible antecesor por similitud de nomenclatura, no como confirmacion de que este repositorio derive de el.

## Limitaciones y advertencias

- La model card no incluye informacion sobre licencia, lo que impide determinar si el uso comercial esta permitido. Es imprescindible contactar con el autor o consultar el modelo base antes de cualquier despliegue en produccion.
- El campo de parametros totales de Hugging Face (97.310.637) es inconsistente con el nombre del repositorio (35B) y probablemente corresponde a un tensor aislado o a un error de metadatos.
- La variante "heretic" implica la eliminacion o reduccion de mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido danino, sesgado o inapropiado. No se recomienda su uso en aplicaciones orientadas al publico sin filtros adicionales.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni calidad en lenguas distintas del ingles.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de gran escala, sin datos especificos de este modelo.
- Las cuantizaciones de baja precision (IQ1, IQ2) degradan notablemente la calidad de generacion y pueden producir salidas incoherentes o repetitivas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se dispone de informacion sobre el proceso de entrenamiento del modelo base ni sobre la calidad de los datos utilizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-heretic-i1-GGUF
- Modelo base citado en la model card: https://huggingface.co/edougawa/Qwen4-35B-A3B-heretic
