# AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF es una cuantización en formato GGUF del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por AtomicChat para su ejecución local con llama.cpp y su aplicación Atomic Chat. El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidad image-text-to-text, es decir, acepta texto e imágenes como entrada y genera texto. Los pesos completos declarados en los metadatos del Hub suman 748.494.643.824 parámetros (unos 748,5 mil millones).

La relevancia de esta publicación radica en que ofrece recetas de cuantización agresivas (de 1,75 a 2,80 bits por peso en el backbone) que reducen un modelo de este tamaño a entre 222,88 GB y 303,70 GB, repartidos en siete shards por descarga, lo que lo hace desplegable en nodos de 8 × A100 80 GB. La model card documenta métricas de acuerdo top-1 frente al modelo de referencia en texto y código, así como comparativas entre variantes de cuantización y precisión de la tabla Engram.

La ficha se centra en la cuantización GGUF; los datos de entrenamiento, contexto nativo o benchmarks académicos del modelo base no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal image-text-to-text (según tags) |
| Parámetros totales | 748.494.643.824 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 8192`) |
| Tipos de cuantización | IQ1_M, IQ2_XXS, IQ2_XS, Q2_K-Fast; tablas Engram en IQ4_NL, Q3_K y Q2_K |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), 7 shards por descarga; proyector de visión BF16 opcional |
| Tamaño del repo | 902,1 GB |
| Tamaño por descarga | 222,88 GB a 303,70 GB |
| Bits por peso (backbone) | 1,752 a 2,799 |
| Bits por peso (global) | 2,382 a 3,246 |
| Cuantizado por | AtomicChat |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |

## Arquitectura y entrenamiento

La información disponible describe el modelo como un MoE multimodal con pipeline `image-text-to-text`. La cuantización emplea una receta denominada GSQ-RCO que combina cuantización del backbone con una tabla adicional llamada Engram, almacenada en precisiones independientes (IQ4_NL, Q3_K o Q2_K según la variante). El runtime de referencia es llama.cpp (build a1029209), con soporte de `--jinja`, flash attention (`-fa on`) y offload completo de capas (`-ngl 99`). La model card menciona además un modelo borrador opcional DSpark para decodificación especulativa y un proyector de visión BF16 separado para entrada de imagen.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones de atención del modelo base. La model card tampoco documenta el mecanismo interno de Engram ni el número de expertos o parámetros activos. Las métricas publicadas son de fidelidad de cuantización (acuerdo top-1 y KL p99 frente al modelo de referencia), no de rendimiento de tareas.

## Capacidades

- Generación de texto conversacional en formato chat (soporte de plantilla Jinja mediante `--jinja`).
- Entrada multimodal de imagen y texto mediante el proyector de visión BF16 opcional.
- Generación de código, con métricas de acuerdo top-1 en código superiores al 88 % en todas las variantes.
- Ejecución local en llama.cpp y en la aplicación Atomic Chat.
- Compatibilidad con endpoints (`endpoints_compatible` según tags).
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponibles en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Despliegue local de un MoE de gran escala en nodos de 8 × A100 80 GB: la variante IQ2_XXS-Engram-Q3_K (222,88 GB) permite cargar el modelo completo con offload total en un nodo de 640 GB de VRAM, usando llama-server con `-ngl 99`.
- Asistencia de código en entornos con requisitos de privacidad: la variante IQ2_XS con Engram IQ4_NL alcanza un 93,372 % de acuerdo top-1 en código, adecuada para autocompletado y generación de código sin salida a la nube.
- Análisis de documentos con imágenes: el pipeline image-text-to-text y el proyector BF16 permiten extraer información de capturas, diagramas o documentos escaneados en flujos locales.
- Chat conversacional multi-turno: la plantilla Jinja y el servidor compatible con API permiten integrar el modelo en aplicaciones de chat con historial, ajustando `-c` al presupuesto de memoria.
- Evaluación de recetas de cuantización: las métricas top-1 y KL p99 por variante permiten a investigadores comparar el compromiso entre tamaño y fidelidad antes de elegir un despliegue.
- Servicio de inferencia compatible con endpoints: los tags `endpoints_compatible` y el servidor HTTP de llama.cpp facilitan exponer el modelo tras una API interna.
- Prototipado de agentes multimodales: la combinación de entrada de imagen y texto sirve para prototipos que requieren interpretar capturas y responder en texto, aunque el soporte de tool calling no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica métricas de fidelidad de cuantización frente al modelo de referencia:

| Descarga | Engram | Tamaño | Shards | Bits/peso backbone | Bits/peso global | Texto top-1 | Código top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| IQ2_XXS-Engram-Q3_K | Q3_K | 222,88 GB | 7 | 2,006 | 2,382 | 85,153 % | 90,063 % |
| IQ1_M | IQ4_NL | 231,47 GB | 7 | 1,752 | 2,474 | 81,957 % | 88,662 % |
| IQ2_XS-Engram-Q2_K | Q2_K | 246,09 GB | 7 | 2,632 | 2,630 | 88,536 % | 91,300 % |
| IQ2_XXS | IQ4_NL | 248,99 GB | 7 | 2,006 | 2,661 | 85,202 % | 90,258 % |
| IQ2_XS | IQ4_NL | 292,17 GB | 7 | 2,632 | 3,123 | 88,980 % | 93,372 % |
| Q2_K-Fast | IQ4_NL | 303,70 GB | 7 | 2,799 | 3,246 | 89,611 % | 93,344 % |

Comparativas declaradas en la model card: IQ2_XXS con Engram Q3_K ahorra 8,60 GB frente a IQ1_M y mejora el acuerdo top-1 en 3,196 puntos en texto y 1,401 en código. IQ2_XS con Engram Q2_K ahorra 2,91 GB frente a IQ2_XXS con Engram IQ4_NL, con un aumento de 3,334 puntos en texto y 1,042 en código (intervalo de confianza del 95 % emparejado de −0,554 a +2,614 puntos); el KL p99 en código sube de 1,775 a 1,857. La velocidad de inferencia no fue medida.

## Requisitos de hardware

- VRAM estimada: entre 222,88 GB (IQ2_XXS-Engram-Q3_K) y 303,70 GB (Q2_K-Fast) solo para pesos; el consumo real de RAM y VRAM depende del contexto y de los ajustes de offload.
- Configuración validada: 8 × A100 80 GB (640 GB totales) con llama.cpp build a1029209 y `-ngl 99`.
- GPU recomendadas: nodos multi-GPU de clase A100/H100 80 GB; no cabe en GPU de consumo individual.
- Proyector de visión BF16 opcional y modelo borrador DSpark opcionales, con tamaño no disponible.
- Opciones de despliegue: llama.cpp (`llama-server`), aplicación Atomic Chat; se menciona una API externa (Uncensored API) para acceso gestionado.
- Latencia y throughput: no disponibles; la model card indica explícitamente que la velocidad de inferencia no se ha medido.
- Nota de compatibilidad: el runtime Maya DS4 r7 soporta tablas Engram IQ4_NL, pero no las variantes terminadas en `-Engram-Q3_K` y `-Engram-Q2_K`; estas últimas no se probaron de extremo a extremo en Maya.

## Comparativa con modelos similares

No hay datos de modelos comparables en la información proporcionada. La única comparación interna disponible es entre las propias variantes de cuantización de esta publicación (ver tabla de benchmarks). En cuanto a alternativas publicadas por el mismo autor, la model card menciona DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF como variante sin censura, sin datos de parámetros ni rendimiento.

## Limitaciones y advertencias

- La cuantización a 1,75-2,80 bits por peso en el backbone implica degradación medible: el acuerdo top-1 en texto cae hasta el 81,957 % en IQ1_M frente al 89,611 % de Q2_K-Fast.
- La variante IQ2_XS-Engram-Q2_K tiene un intervalo de confianza del 95 % en código que cruza cero (−0,554 a +2,614 puntos), por lo que la mejora en código no es concluyente.
- Las variantes `-Engram-Q3_K` y `-Engram-Q2_K` no están soportadas por Maya DS4 r7 y no se probaron de extremo a extremo en Maya.
- La model card no documenta el comportamiento del modelo base en tareas de razonamiento, matemáticas o multilingüismo; no hay datos de idiomas soportados.
- No se documenta soporte de tool calling ni de agentes; no asumir su disponibilidad en producción.
- El tamaño de descarga (222-304 GB) y el repo (902,1 GB) exigen infraestructura multi-GPU y almacenamiento considerable; no es viable en equipos de consumo.
- Licencia MIT según los metadatos, pero la model card no detalla condiciones adicionales del modelo base ni del proyector de visión; conviene verificar la licencia del modelo base antes de uso comercial.
- La model card incluye enlaces de afiliación y promoción de servicios externos; no constituyen documentación técnica.
- No hay datos de sesgos conocidos ni de tasas de alucinación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-deepseek-locally
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- Variante sin censura: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- API gestionada: https://aimlapi.com/uncensored-ai-api
- llama.cpp (build de referencia): https://github.com/ggml-org/llama.cpp/tree/a10292098171621ff1daae85e880f6db0c0aeea4
- Proyector de visión BF16: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/resolve/main/mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf
