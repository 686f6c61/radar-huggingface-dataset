# mradermacher/Halcyon-35B-A3B-i1-GGUF

## Resumen

Halcyon-35B-A3B-i1-GGUF es la colección de cuantizaciones GGUF, generadas con calibración imatrix, del modelo PresenceAI/Halcyon-35B-A3B, un modelo de lenguaje de arquitectura MoE (mixture of experts) de tipo Qwen4, afinado con DPO y on-policy DPO para conversación, compañía y roleplay, con soporte declarado de tool calling. Lo publica mradermacher, un cuantizador habitual de la comunidad open source, y se distribuye bajo licencia Apache 2.0.

El modelo base tiene 35B parámetros totales con 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B manteniendo la capacidad de uno de 35B. Los metadatos del Hub reportan 56.376.690.560 parámetros en los pesos completos, cifra que no coincide con la nomenclatura 35B-A3B del nombre; se indica tal cual sin interpretación adicional.

Es relevante porque ofrece una vía práctica de ejecutar un MoE de 35B en hardware de consumo mediante cuantizaciones GGUF desde 20,1 GB (IQ1_S) hasta 51,8 GB (Q6_K), con la opción recomendada de 36,7 GB (Q4_K_M). El repositorio ocupa 687,6 GB e incluye 25 variantes de cuantización más el fichero imatrix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (qwen4_moe), transformer |
| Parametros totales | 35B (según nomenclatura); 56.376.690.560 según metadatos del Hub (dato discrepante) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, más fichero imatrix |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con 35B parámetros totales y 3B activos. La model card únicamente etiqueta el modelo como qwen4_moe y moe; no detalla número de expertos, dimensión de capas, mecanismo de enrutamiento ni atención (lineal o estándar). Tampoco se documenta la longitud de contexto ni el número de tokens de entrenamiento.

El ajuste incluye DPO y on-policy DPO, según las etiquetas de la model card, orientados a conversación, companion, roleplay y tool calling. No se especifica la composición del dataset de entrenamiento ni si hubo fases adicionales de RLHF. La model card de esta publicación indica que se trata de un modelo de visión y remite los ficheros mmproj al repositorio de cuantizaciones estáticas, aunque no se aporta detalle del codificador visual.

Las cuantizaciones se han generado con calibración imatrix (etiqueta imatrix y fichero imatrix.gguf de 0,5 GB), lo que suele mejorar la perplejidad de las cuantizaciones IQ de baja precisión frente a las estáticas equivalentes.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y conversación multi-turno orientada a companion y roleplay.
- Tool calling / function calling, según las etiquetas declaradas.
- Capacidades multimodales de visión (el autor indica que es un modelo de visión y que los mmproj están en el repositorio estático).
- Ajuste específico con DPO y on-policy DPO para alineamiento conversacional.
- No se documentan capacidades de audio, thinking mode explícito ni agentes multi-paso más allá del tool calling declarado.

## Casos de uso

- Personajes conversacionales y companion: el afinado con DPO y on-policy DPO sobre datos de roleplay y conversación lo hace adecuado para chatbots de personaje con memoria de conversación, siempre que se configure el contexto según la plantilla del modelo base.
- Atención al cliente multi-turno: el soporte de tool calling permite consultar APIs de pedidos o estado de cuenta dentro de una conversación; el coste por token es bajo al activar solo 3B parámetros.
- Asistente de escritura creativa en inglés y chino: generación de diálogo y narrativa con control de estilo mediante system prompt, aprovechando el ajuste de roleplay.
- Ejecución local en estación de trabajo: la variante i1-Q4_K_M (36,7 GB) cabe en una GPU de 48 GB o en dos GPU de 24 GB, permitiendo prototipado sin depender de la nube.
- Despliegue en servidor con llama.cpp u Ollama: los GGUF son directamente compatibles con llama.cpp, Ollama y servidores derivados, lo que simplifica la integración en entornos sin stack de transformers.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 25 variantes y el fichero imatrix, útil para medir el impacto de IQ1 a Q6_K en calidad y latencia sobre una misma tarea.
- Fine-tuning posterior sobre el modelo base: al estar el base en safetensors y con licencia Apache 2.0, se puede partir de PresenceAI/Halcyon-35B-A3B para ajustes específicos y luego cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: 20,1 GB (i1-IQ1_S) hasta 51,8 GB (i1-Q6_K); la opción recomendada i1-Q4_K_M ocupa 36,7 GB y i1-Q4_K_S 35,3 GB.
- Con MoE de 3B activos, el cuello de botella es la memoria para cargar todos los expertos, no el cálculo por token; el throughput es alto una vez cargado el modelo.
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones Q5/Q6; A6000 48 GB o L40S 48 GB para Q4_K_M; dos RTX 4090 de 24 GB para Q4_K_M con reparto de capas.
- En GPU de consumo: una RTX 4090 de 24 GB solo admite cuantizaciones IQ2 (22,2-24,4 GB) con riesgo de calidad; una RTX 3090/4090 no permite Q4 sin offload a RAM del sistema.
- Despliegue: llama.cpp, Ollama y servidores compatibles con GGUF; el modelo base en safetensors se sirve con vLLM o TGI si se dispone de VRAM suficiente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Halcyon-35B-A3B-i1-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF (25 cuants) | Ajuste DPO para roleplay y tool calling; en y zh |
| Qwen3-30B-A3B (referencia de familia MoE) | 30B totales / 3B activos | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Familia Qwen; no confirmado como base exacto |
| Modelos densos de 7-8B | 7-8B activos | variable | variable | safetensors, GGUF | Menor capacidad, sin ventaja MoE de coste |

Los datos de contexto y benchmarks de los modelos comparables no están disponibles en la información proporcionada; la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino declarados; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no documentada: hay que verificarla en la configuración del modelo base antes de usarlo en producción con contextos largos.
- Discrepancia en el número de parámetros: el nombre indica 35B-A3B pero los metadatos del Hub reportan 56.376.690.560 parámetros; conviene comprobar el tamaño real del modelo base.
- Riesgo de alucinación inherente a modelos de 3B activos, especialmente en tareas factuales y matemáticas; el ajuste está orientado a conversación y roleplay, no a precisión factual.
- Las cuantizaciones IQ1 e IQ2 (20-24 GB) tienen pérdida de calidad significativa; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de ajuste pueden tener condiciones adicionales no detalladas en esta ficha.
- El repositorio ocupa 687,6 GB; descargar todas las variantes no es práctico, hay que seleccionar una.
- La model card indica que es un modelo de visión, pero los ficheros mmproj no están en este repositorio sino en el estático; hay que descargarlos por separado para usar la entrada de imagen.
- No hay benchmarks publicados que permitan validar las afirmaciones de calidad del ajuste DPO.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Halcyon-35B-A3B-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Halcyon-35B-A3B-GGUF
- Modelo base: https://huggingface.co/PresenceAI/Halcyon-35B-A3B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Halcyon-35B-A3B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad por tipo de cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
