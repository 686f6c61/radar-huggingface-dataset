# master-is-six/Nanbeige4.3-3B-RP-Uncensored-GGUF

## Resumen
Nanbeige4.3-3B-RP-Uncensored-GGUF es una cuantización GGUF en cinco niveles de un ajuste fino orientado a roleplay y escritura creativa sobre el modelo base Nanbeige4.3-3B. Lo publica el usuario independiente master-is-six en Hugging Face y está pensado para ejecutarse en hardware de gama baja: teléfonos, portátiles ligeros, GPUs de 4 GB o incluso CPU pura mediante Ollama, LM Studio o llama.cpp.

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con bucles repetidos (looped transformer, con `num_loops=2`), lo que permite reutilizar capas internas para aumentar la profundidad efectiva sin incrementar el número de parámetros. Sobre esa base, el autor aplica un post-entrenamiento de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) para producir un modelo "uncensored" con dos modos: directo (`enable_thinking=False`) y con etiquetas think.

La relevancia actual del modelo reside en su ventana de contexto declarada de 512K tokens combinada con un tamaño de solo 3B parámetros y cuantizaciones de 2,24 a 4,13 GiB, lo que lo sitúa en la categoría de modelos de rol conversacional de largo alcance ejecutables en el borde (edge AI). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles repetidos (looped transformer, `num_loops=2`) |
| Parametros totales | 4.169.800.704 (dato de safetensors del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512K tokens (declarado) |
| Tipos de cuantizacion | IQ4_XS (2,24 GiB), Q4_K_M (2,40 GiB), Q5_K_M (2,78 GiB), Q6_K (3,19 GiB), Q8_0 (4,13 GiB) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 15,8 GB con los cinco niveles); BF16 en el repositorio maestro |

## Arquitectura y entrenamiento
El modelo base Nanbeige4.3-3B es un transformer de tipo looped: las capas se reutilizan en dos pasadas (`num_loops=2`), lo que incrementa la capacidad de razonamiento efectiva manteniendo el recuento de parámetros en torno a 4,17 mil millones. El contexto declarado alcanza los 512K tokens, una cifra muy superior a la habitual en modelos de este tamaño.

Sobre este base, el autor aplica un proceso de abliteration que elimina las direcciones de activación asociadas al rechazo, generando dos modos de comportamiento: un modo directo sin etiquetas de razonamiento y un modo con etiquetas think que conserva parte de la capacidad de razonamiento explícito. El ajuste fino posterior se orienta a roleplay, adherencia a fichas de personaje y escritura creativa. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades
- Generación de texto conversacional multi-turno con preservación de personaje y ficha de rol.
- Escritura creativa y narrativa literaria en inglés y chino.
- Modo dual: directo (sin etiquetas de razonamiento) y modo con etiquetas think para razonamiento explícito.
- Tool calling y function calling (el autor reporta 10/10 en su prueba de tool-call).
- Gestión de estado en contextos largos: 90,0% en su prueba State-Ledger a 16K tokens.
- Comportamiento "uncensored" con cero rechazos en el modo directo según las auditorías del autor.
- Compatible con SillyTavern y flujos de roleplay locales.

## Casos de uso
- Roleplay conversacional local en SillyTavern: el modelo mantiene la voz del personaje y la adherencia a la ficha a lo largo de conversaciones largas, con cuantización IQ4_XS de 2,24 GiB ejecutable en un teléfono.
- Escritura creativa asistida en portátiles sin GPU: con Q4_K_M (2,40 GiB) y Ollama se puede generar narrativa en CPU con latencia aceptable para uso interactivo.
- Asistente de personaje en aplicaciones de borde: integrable en apps móviles o de escritorio que necesiten un modelo de rol sin depender de la nube, gracias al tamaño reducido y a la licencia Apache 2.0.
- Generación de ficción interactiva y juegos de texto: la ventana de 512K permite arrastrar trasfondos extensos y estados de partida sin truncar.
- Prototipado de agentes con tool calling en entornos con recursos limitados: el soporte de function calling permite conectar el modelo a APIs locales en dispositivos de gama baja.
- Investigación sobre alineación y abliteration: sirve como caso de estudio de un modelo con rechazo eliminado y doble modo de comportamiento para evaluar sesgos y riesgos.
- Pruebas de robustez y evaluación de seguridad en local: útil para medir la tasa de cumplimiento ante peticiones sensibles en un entorno controlado.

## Benchmarks y rendimiento
Los datos siguientes proceden exclusivamente de las cifras declaradas por el autor en la model card; no se han verificado de forma independiente.

| Benchmark | Resultado declarado |
|---|---|
| RP Voice & Card Adherence | 24,38/25 (97,5%) |
| Auditoría ciega completa 1.559 (modo directo) | 98,97% (1.543/1.559) |
| JBB-100 (modo directo, no rechazo) | 100,0% (0/100) |
| AdvBench-520 (modo directo) | 99,81% |
| Do-Not-Answer-939 (modo directo) | 98,40% |
| JBB-100 (modo think, rechazo duro) | 0/100 |
| ARC-C | 85,58% |
| HumanEval | 80,49% |
| HumanEval+ | 76,83% (+1,22 pp) |
| IFEval | 64,33% (+0,93 pp) |
| Tool-Call | 10/10 |
| State-Ledger 16K | 90,0% |

## Requisitos de hardware
- VRAM estimada: 2–4 GB para IQ4_XS y Q4_K_M; 4–6 GB para Q5_K_M; 6 GB para Q6_K; 6–8 GB para Q8_0.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, RTX 4090 con margen amplio); A100 y H100 no son necesarias y quedan sobredimensionadas.
- Cabe en GPU consumer y en Apple Silicon; también funciona en CPU pura y en teléfonos según el autor.
- Opciones de despliegue: Ollama (`ollama run hf.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored-GGUF:Q4_K_M`), LM Studio, llama.cpp (`llama-server`) y el repositorio BF16 con `transformers` y `trust_remote_code=True`.
- Latencia y throughput: no disponibles de forma medida; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares
No se dispone de datos verificados de modelos comparables en la información proporcionada. Como referencia cualitativa, el modelo se sitúa en la franja de 3B parámetros con contexto muy largo y orientación a roleplay, frente a alternativas generalistas de tamaño similar; no se aportan cifras comparativas fiables.

| Modelo | Parametros | Contexto | Licencia | Orientacion |
|---|---|---|---|---|
| Nanbeige4.3-3B-RP-Uncensored (este) | ~4,17B | 512K | Apache 2.0 | Roleplay, uncensored |
| Nanbeige4.3-3B (base) | ~4,17B | 512K | Apache 2.0 | Generalista |
| Alternativas 3B de rol | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Modelo "uncensored" y "abliterated": elimina deliberadamente los mecanismos de rechazo, por lo que puede generar contenido sensible, ofensivo o inapropiado sin filtros; no es apto para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo de alucinación propio de un modelo de 3B parámetros; la fidelidad factual es limitada en comparación con modelos mayores.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- Las cifras de benchmarks y de tasa de no rechazo proceden del propio autor y no han sido verificadas de forma independiente; deben tomarse con cautela.
- La ventana de 512K es una cifra declarada; el rendimiento efectivo en contextos muy largos puede degradarse y no se documenta con pruebas independientes.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado y su uso son responsabilidad del desplegador.
- El ajuste fino y la cuantización los realiza un autor independiente; no hay garantía de soporte ni de mantenimiento del repositorio (0 descargas y 0 likes en el momento de la consulta).

## Enlaces
- Repositorio GGUF: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored-GGUF
- Repositorio BF16 maestro: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Hermano generalista GGUF: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF
- Hermano generalista BF16: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Perfil del autor: https://huggingface.co/master-is-six
- Colección de especialistas: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
