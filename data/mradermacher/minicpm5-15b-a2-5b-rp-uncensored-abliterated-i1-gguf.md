# mradermacher/MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated-i1-GGUF

## Resumen

`MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated-i1-GGUF` es una cuantizacion en formato GGUF realizada por el usuario mradermacher sobre el modelo `master-is-six/MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated`, que a su vez deriva de la familia MiniCPM5. El identificador indica una arquitectura MoE con 15B de parametros totales y aproximadamente 2.5B activos, afinada para roleplay ("RP") y con modificaciones de "abliteracion" orientadas a reducir los rechazos del modelo. Los metadatos del Hub confirman 15.002.556.640 parametros totales.

El repo ofrece unicamente pesos cuantizados en GGUF (51,8 GB en total, repartidos en mas de veinte variantes de cuantizacion), pensados para su ejecucion local con llama.cpp u Ollama. Se ha generado con el metodo de cuantizacion ponderada por imatrix de mradermacher (sufijo `i1`), lo que suele suponer una perdida de calidad menor que la cuantizacion sin pesos estadisticos, especialmente en las variantes de baja precision.

La ficha resulta relevante porque este tipo de repositorio permite ejecutar un MoE de 15B en hardware de consumo, pero la model card no aporta informacion verificable sobre licencia, idiomas, contexto, dataset ni evaluacion: la ficha, por tanto, debe leerse como un inventario de lo que es cierto y comprobable, y marcar explicitamente lo desconocido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de transformer (deducida del identificador A2.5B activos; no confirmada por la model card) |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2,5B (indicado en el nombre del repo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, small-IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion `i1`, imatrix; convertido desde Hugging Face, `convert_type: hf`) |
| Tamano del repositorio | 51,8 GB |
| Metodo de cuantizacion | imatrix, `quantize_version: 2`, `output_tensor_quantised: 1` |
| Compatibilidad | `endpoints_compatible`, pipeline etiquetado como `conversational` |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia MiniCPM5 y, segun el identificador de pesos, es un Mixture of Experts con 15B de parametros totales y unos 2,5B activos por token. Esa relacion de activacion cercana al 17% permite throughput de un modelo de menor tamano con un techo de capacidad mayor. No se dispone de informacion sobre la configuracion exacta: numero de expertos, expertos por token, dimension oculta, cabezas de atencion, tipo de atencion (estandar o con optimizaciones de contexto largo) ni funciones de normalizacion.

Respecto al entrenamiento, la model card no documenta tokens, composicion del dataset, etapas de preentrenamiento, supervision, RLHF ni DPO. El sufijo "RP" indica un ajuste fino orientado a dialogo de rol, y "Uncensored-Abliterated" indica intervenciones para reducir respuestas de rechazo; no se especifica si se hicieron mediante abliteration ortogonal, finetuning con datos sin filtro o ambas cosas. Tampoco hay informacion sobre procedimientos de cuantizacion previa al GGUF, salvo que se ha generado con el pipeline `i1` de mradermacher a partir de pesos convertidos en Hugging Face.

## Capacidades

- Generacion de texto autoregresiva en modo conversacional multi-turno (`pipeline_tag: conversational`).
- Roleplay y dialogos prolongados como uso principal declarado en el nombre del modelo.
- Razonamiento, matematicas y generacion de codigo: no hay documentacion que confirme capacidades especificas por encima de lo que proporciona el modelo base.
- Tool calling y function calling: no confirmado.
- Uso como agente y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados en los metadatos).
- Modo "thinking" o etiquetas think: no disponible.
- Vision, audio o multimodalidad: no disponible; el modelo parece textual puro.

## Casos de uso

- Roleplay y novela interactiva local: el modelo esta explicitamente ajustado para RP, y al ser en formato GGUF se puede ejecutar en escritorio con llama.cpp u Ollama, sin enviar conversaciones a una API externa. El importe de 15B con 2,5B activos hace viable este uso en una GPU de consumo.
- Asistentes personales de escritorio sin conexion: para entornos con privacidad estricta, las variantes Q4_K_M o IQ4_XS permiten desplegar el modelo en un portatil o estacion de trabajo con el runtime GGUF y mantener los datos en local.
- Generacion creativa y guiones de ficcion: al haber quedado reducida la tendencia al rechazo por el ajuste de "abliteracion", el modelo es adecuado para contenidos creativos que otros modelos filtran, con la responsabilidad consiguiente en el contenido producido.
- Servidores de chat compatibles con OpenAI: la etiqueta `endpoints_compatible` permite exponer el GGUF a traves de servidores como llama.cpp server o vLLM con capa compatible OpenAI para integrarlo en clientes existentes.
- Banchmarking y estudio de cuantizacion: este repo, con 24 variantes de Q1 a Q6_K, sirve para medir la degradacion de calidad segun el tipo de cuantizacion en un MoE de 15B con imatrix en un mismo modelo.
- Pruebas de calidad de modelos "uncensored": util para equipos que evaluan la diferencia entre model cards filtradas y modelos abliterados en tareas de seguridad y adherencia a restricciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye datos de MMLU, HumanEval, GSM8K, MT-Bench ni evaluaciones de roleplay, y tampoco se han encontrado cifras de comparacion con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la variante elegida. Para un modelo de 15B en GGUF, orientativamente Q4_K_M ronda los 9-10 GB de memoria de pesos, Q5_K_M unos 11 GB, Q6_K unos 12-13 GB e IQ2/IQ1 por debajo de 7 GB; hay que anadir el contexto (en MoE suele crecer poco en KV si se usa atencion por capas) y sobrecoste de runtime.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para inferencia a maxima velocidad y contexto largo; RTX 4090 (24 GB) para ejecutar sin problemas Q5/Q6_K con contexto amplio; RTX 4080/4070 Ti (16 GB) para Q4/Q5_K; GPUs de 8-12 GB solo con Q2 y Q3 parciales o kludge de offload.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB / RTX 4060 Ti 16 GB / RX 7900 XT con cuantizaciones Q3 a Q4, y en RTX 4090 con Q6_K.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio, llama-cpp-python, vLLM con soporte GGUF y servidores OpenAI-compatibles. El motor mas probado para este repo es llama.cpp.
- Latencia y throughput: no disponibles. Con 2,5B activos por token, el throughput esperado es mas cercano a un modelo de 3B que a uno de 15B denso, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated (este, GGUF) | 15B totales / ~2,5B activos | no disponible | sin benchmarks | no disponible | HF, repo comunitario |
| Modelo base MiniCPM5-15B-A2.5B | 15B totales / ~2,5B activos | no disponible | sin datos en esta ficha | no disponible | HF |
| Mixtral 8x7B (referencia MoE de 7B activos) | 46,7B / 12,9B activos | 32K | benchmarks publicados | Apache 2.0 | HF, Ollama |
| Qwen2.5-MoE-A2.7B (referencia MoE de 2,7B activos) | 14,3B / 2,7B activos | 32K | benchmarks publicados | Apache 2.0 | HF, Ollama |

La comparacion de rendimiento no puede hacerse de forma rigurosa porque la model card no incluye evaluaciones; los dos modelos de referencia se incluyen solo por su forma arquitectonica comparable.

## Limitaciones y advertencias

- Licencia no disponible: usar comercialmente este modelo sin aclarar la licencia del repo y la del modelo base es un riesgo legal; contacte con el autor de los pesos antes de llevarlo a produccion.
- Sin metadatos de idioma ni contexto: no se puede garantizar el rendimiento en castellano ni contextos largos.
- "Uncensored-Abliterated" implica ausencia de filtros: el modelo puede producir contenido sensible, dañino o sexual sin restriccion. Es responsabilidad del operador aplicar moderacion aguas arriba o aguas abajo.
- La abliteracion puede degradar la instruccion y la calidad general; si se usa en tareas serias conviene compararlo con el modelo base.
- Riesgo alto de alucinacion en tareas de conocimiento factual, dado que no hay evaluacion publicada ni proceso de RLHF documentado.
- Cuantizaciones Q1/Q2 pueden degradar severamente el razonamiento; evite por debajo de Q4 si importa la calidad.
- Sin benchmark ni documentacion, no es un modelo recomendable para produccion sin validacion propia previa.
- El repo tiene 0 descargas y 1 like en el momento de la ficha, lo que indica poca o nula validacion de la comunidad.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated-i1-GGUF
- Modelo origen de los pesos: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
