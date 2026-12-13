# mradermacher/Jumping-Omni-Qwen4-35B-A3B-Uncensored-i1-GGUF

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-i1-GGUF es una cuantizacion en formato GGUF, generada con imatrix por mradermacher, del modelo base master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado de la familia Qwen4, con capacidades multimodales (vision-lenguaje) y una ventana de contexto declarada de hasta 1 millon de tokens. El modelo base ha sido sometido a un proceso de "abliteration" y post-entrenamiento orientado a eliminar rechazos (zero-refusal, dual-mode-uncensored), de ahi la etiqueta "Uncensored".

El repositorio contiene unicamente pesos cuantizados en GGUF (no safetensors en este repo), pensados para inferencia local con llama.cpp y derivados. El tamano del repo (697,8 GB) refleja la suma de todas las variantes de cuantizacion disponibles, desde IQ1_S (~20,8 GB) hasta Q6_K y superiores. El dato real de parametros en safetensors del modelo base es de 56.376.690.560, aunque la nomenclatura comercial lo denomine "35B-A3B" (35 mil millones totales, 3 mil millones activos por token segun la convencion MoE).

Es relevante para desarrolladores que necesitan un modelo multimodal con contexto muy largo, sin filtros de rechazo, ejecutable en hardware de consumo mediante cuantizacion agresiva. La licencia Apache 2.0 facilita su uso comercial, aunque el caracter "uncensored" implica riesgos de seguridad que deben gestionarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), multimodal (VLM) |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base); nomenclatura comercial "35B-A3B" |
| Parametros activos | 3B (segun nomenclatura "A3B"; no verificado en la informacion disponible) |
| Longitud de contexto | 1M tokens (declarado en tags "1m-context") |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (imatrix/weighted) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |
| Tamano del repo | 697,8 GB (suma de todas las variantes) |
| Descargas | 8462 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con capacidad multimodal (procesa texto e imagen, segun los tags "multimodal", "vlm" y la mencion a ficheros mmproj en el repositorio estatico). La nomenclatura "35B-A3B" indica 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, un patron habitual en arquitecturas MoE eficientes. El contexto declarado alcanza 1 millon de tokens.

El modelo base ha pasado por un proceso de abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones) y post-entrenamiento con modos "dual-mode-uncensored" y "zero-refusal". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Esta cuantizacion concreta emplea cuantizacion ponderada con imatrix (fichero imatrix incluido de 0,5 GB) para preservar la calidad en bits bajos. No se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Procesamiento multimodal vision-lenguaje (ficheros mmproj en el repositorio estatico).
- Contexto largo de hasta 1M tokens para documentos extensos.
- Modo "zero-refusal" / "dual-mode-uncensored": responde sin rechazos por defecto.
- Razonamiento y generacion de codigo (heredado de la familia Qwen4; no verificado con benchmarks).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas a en y zh segun la model card.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir libros tecnicos, expedientes o bases de codigo completas en una sola pasada y responder preguntas sobre ellos sin fragmentacion.
- Procesamiento de imagenes con descripcion textual: al ser un VLM, permite extraer informacion de capturas, diagramas o documentos escaneados combinados con instrucciones en lenguaje natural.
- Investigacion sobre alineacion y seguridad: el caracter abliterated lo hace util como objeto de estudio para medir como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo en tareas sensibles.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido editorial donde los filtros de rechazo estandar resultan un obstaculo, con revision humana posterior.
- Despliegue local en hardware de consumo: las cuantizaciones IQ2/IQ3 (22-28 GB) permiten ejecutar el modelo en GPUs de 24-32 GB o en configuraciones CPU+GPU con llama.cpp.
- Prototipado de asistentes bilingues en/zh: para productos dirigidos a mercados angloparlantes y sinofonos, con contexto largo para historial de conversacion.
- Fine-tuning posterior sobre los quants: el fichero imatrix permite generar cuantizaciones propias adaptadas a dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ1_S ~20,8 GB; IQ2_M ~25 GB; IQ3_M ~28,2 GB; IQ4_XS ~32 GB; Q4_K_M ~37 GB; Q5_K_M y superiores por encima de 40 GB.
- GPU recomendadas: RTX 4090 (24 GB) para IQ2/IQ3 con offload parcial; A100 40/80 GB o H100 para Q4_K_M y superiores sin offload.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones IQ2 o IQ3 y offload de capas a RAM; en GPUs de 32 GB (RTX 5090) con IQ3_M o IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros mmproj requieren soporte multimodal del runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored (este) | 56,4B totales / 3B activos | 1M | Apache 2.0 | GGUF | Multimodal, uncensored, abliterated |
| Modelo base master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored | 56,4B totales / 3B activos | 1M | Apache 2.0 | safetensors | Version sin cuantizar |
| mradermacher/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF | 56,4B totales / 3B activos | 1M | Apache 2.0 | GGUF (static) | Cuantizaciones estaticas, incluye mmproj |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration y el modo "zero-refusal" eliminan los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, ilegal o sesgado sin filtro.
- Riesgo elevado de alucinacion, agravado por el contexto de 1M tokens donde el modelo puede perder precision en el centro de ventanas muy largas.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- La cuantizacion agresiva (IQ1, IQ2, Q2_K) degrada notablemente la calidad; el propio autor marca IQ1 como "for the desperate".
- El tamano real de parametros (56,4B) difiere de la nomenclatura "35B", lo que puede confundir en el calculo de requisitos de memoria.
- Uso comercial permitido por Apache 2.0, pero la responsabilidad legal y etica del contenido generado recae en el desplegador.
- No se confirma soporte de tool calling ni de agentes; verificar antes de integrar en pipelines automatizados.
- El repositorio suma 697,8 GB; descargar solo el quant necesario, no el repo completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Jumping-Omni-Qwen4-35B-A3B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Jumping-Omni-Qwen4-35B-A3B-Uncensored-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
