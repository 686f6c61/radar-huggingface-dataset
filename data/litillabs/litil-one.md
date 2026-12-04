# litillabs/LiTiL-One

## Resumen

LiTiL One es un modelo de lenguaje de 27.781 millones de parámetros desarrollado por LiTiL Labs, obtenido mediante post-entrenamiento sobre Qwen/Qwen3.8-27B. Está especializado en trabajo contractual y legal: recibe expedientes reales de operaciones (borradores, redlines de la contraparte, cadenas de correo, enmiendas, anexos financieros e instrucciones del cliente) y produce el entregable final del abogado, es decir, un redline con control de cambios, una copia limpia para firma y una nota al cliente. Su propuesta es alcanzar rendimiento de frontera en tareas legales completas con un modelo denso de 27B que cabe en una estación de trabajo o en una GPU de consumo.

El modelo conserva la ventana de contexto nativa de 262.144 tokens, mantiene la torre de visión del modelo base, soporta tool calling estructurado y permite ajustar el esfuerzo de razonamiento. Se distribuye bajo licencia Apache 2.0 en tres formatos: BF16 Safetensors de referencia (55,6 GB, autónomo, sin necesidad de descargar el modelo base), FP8 (30,9 GB) y GGUF con cuantización Q4_K_M (16,5 GB), lo que habilita su ejecución en un MacBook o Mac Studio con 32 GB o más de memoria unificada, o en una GPU única de 24-32 GB.

La relevancia actual del modelo reside en su posicionamiento en la frontera de Pareto del trabajo contractual: según la model card, ningún modelo de pesos abiertos por debajo de 300B de parámetros lo supera en finalización completa de tareas, y sería el primer modelo publicado que alcanza rendimiento de frontera en tareas legales completas sobre una sola máquina. El repositorio es muy reciente (creado el 30 de noviembre de 2026) y acumula 3 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B), con torre de visión preservada |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | BF16 (referencia), FP8, GGUF Q4_K_M, GGUF BF16, mmproj de visión F16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16 y FP8), GGUF (Q4_K_M y BF16) |

## Arquitectura y entrenamiento

LiTiL One parte de Qwen/Qwen3.8-27B, un transformer denso de 27,78B parámetros, y aplica un post-entrenamiento orientado a expedientes contractuales completos en lugar de a tareas aisladas de un solo párrafo. El modelo recibe un fichero de operación realista que combina borradores, redlines de la contraparte, cadenas de correo, enmiendas, anexos financieros e instrucciones del cliente, y debe adoptar la posición del abogado: leer todo el material, identificar lo relevante y generar el producto de trabajo terminado (redline con control de cambios, copia de ejecución limpia y memo al cliente). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO; esa información no está disponible.

Entre las capacidades técnicas conservadas del modelo base destacan la ventana de contexto nativa de 262.144 tokens, la torre de visión (el pipeline declarado es image-text-to-text) y el tool calling estructurado. El modelo incorpora además un modo de razonamiento con esfuerzo ajustable. La model card no especifica innovaciones adicionales como decodificación especulativa o atención lineal, por lo que no se dispone de datos sobre ellas.

## Capacidades

- Generación de texto y razonamiento jurídico sobre expedientes completos, no solo sobre cláusulas aisladas.
- Redlining contractual: producción de redlines con control de cambios y copias limpias de ejecución.
- Redacción de memos al cliente a partir del análisis del expediente.
- Tool calling estructurado para integración en flujos agénticos.
- Razonamiento agéntico multi-paso sobre documentos largos (etiqueta "agentic" en la model card).
- Procesamiento de contexto largo: hasta 262.144 tokens, suficiente para contratos, anexos y cadenas de correo extensas.
- Capacidades de visión preservadas (pipeline image-text-to-text), útiles para documentos escaneados o capturas.
- Modo de razonamiento con esfuerzo ajustable.
- Soporte multilingüe limitado al inglés según la model card.

## Casos de uso

- Revisión y redlining de contratos en un despacho: el modelo recibe el borrador y las redlines de la contraparte, identifica desviaciones respecto a la posición del cliente y genera un redline con control de cambios listo para revisión humana, aprovechando su ventana de 256K tokens para abarcar el contrato completo con anexos.
- Generación de copias de ejecución limpias: tras la negociación, el modelo consolida los cambios aceptados y produce una versión limpia para firma, reduciendo el trabajo manual de consolidación.
- Elaboración de memos al cliente: a partir del expediente completo (correo, enmiendas, anexos financieros), el modelo redacta una nota que resume riesgos y posiciones, adecuada para equipos jurídicos internos que necesitan documentación rápida.
- Despliegue en estación de trabajo de un equipo legal: con la versión GGUF Q4_K_M de 16,5 GB, el modelo se ejecuta en un MacBook o Mac Studio con 32 GB o más mediante llama.cpp, Ollama o LM Studio, lo que permite procesar documentación confidencial sin salir de la infraestructura de la firma.
- Servicio empresarial en GPU única: la versión FP8 de 30,9 GB se sirve en una H100, H200 o B300 mediante SGLang o vLLM, habilitando un endpoint interno de asistencia contractual para varios usuarios.
- Auditoría y control de calidad de borradores: el modelo puede actuar como revisor que comprueba referencias cruzadas, instrucciones incumplidas y coherencia entre cláusulas, un escenario donde la métrica de criterio individual (91,2% en Harvey) resulta relevante.
- Integración en pipelines agénticos de gestión contractual: gracias al tool calling estructurado, el modelo puede encadenarse con sistemas de gestión documental para extraer cláusulas, comparar versiones o escalar casos al equipo legal.

## Benchmarks y rendimiento

| Benchmark y métrica | Ámbito | LiTiL One (27B) | Referencias de frontera y especializadas |
|---|---|---|---|
| Harvey — Task All-Pass | 498 tareas contractuales (100% de criterios cumplidos) | 13,3% | Kimi K3 12,9% · Opus 5.5 9,2% · GPT-6 Astra 7,1% · Fable 5.1 6,7% · GPT-6 Luna 4,2% |
| Harvey — Criterion Pass | 498 tareas contractuales (media de dos jueces) | 91,2% | Kimi K3 93,5% · GPT-6 Astra 91,7% · Opus 5.5 89,8% · GPT-6 Luna 88,3% |
| ContractBench | Redlining comercial y escalado | 54,29% | Opus 5.5 57,98% · Kimi K3 57,37% · Gemini 3.8 Flash 54,81% · GLM-5.3 54,76% · DeepSeek V4 Pro 47,87% · GPT-6 Astra 45,85% |
| LegalBench — Contracts | 87 categorías contractuales | 87,9% | Porción contractual dentro de la suite LegalBench de 161 categorías |
| LegalBench — Overall | 161 categorías legales | 85,6% | Fable 5.1 88,5% · GPT-6 Astra 87,1% · Opus 5.5 87,0% · Kimi K3 86,2% · GPT-5.6 Luna 84,0% |
| LegalReasonBench | Razonamiento legal de asunto continuado | 34,58% | Fable 5.1 50,60% · Opus 5.5 46,50% · Gemini 3.8 Flash 39,60% · GPT-6 Astra 39,50% · GPT-6 Sol 31,90% |

Según la model card, en las once áreas de práctica corporativa de la suite de 498 tareas, LiTiL One obtiene entre 88,2% y 93,8% de precisión por criterio. La evaluación Harvey se ejecutó con una configuración mínima: un modelo y el material fuente.

## Requisitos de hardware

- VRAM estimada para inferencia: 55,6 GB en BF16, 30,9 GB en FP8 y 16,5 GB en GGUF Q4_K_M (más el mmproj de visión F16 en el caso de GGUF).
- GPU recomendadas: H100, H200 o B300 para la versión FP8 con SGLang o vLLM; GPU única de 24-32 GB para la versión GGUF Q4_K_M.
- Cabe en GPU de consumo: sí, en el rango de 24-32 GB (por ejemplo, una RTX 4090 de 24 GB) con la cuantización Q4_K_M; también en MacBook o Mac Studio con 32 GB o más de memoria unificada.
- Opciones de despliegue: SGLang y vLLM para FP8 en servidor; llama.cpp, Ollama y LM Studio para GGUF en local; transformers para los pesos de referencia BF16.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiTiL One | 27,78B denso | 262.144 tokens | Contratos y trabajo legal completo | Apache 2.0 | Pesos abiertos en Hugging Face (BF16, FP8, GGUF) |
| Kimi K3 | No disponible | No disponible | Propósito general con rendimiento legal de frontera | No disponible | No disponible |
| Opus 5.5 | No disponible | No disponible | Propósito general con rendimiento legal de frontera | No disponible | No disponible |
| GPT-6 Astra | No disponible | No disponible | Propósito general con rendimiento legal de frontera | No disponible | No disponible |

La model card compara a LiTiL One con modelos de frontera cerrados y con pesos abiertos (Kimi K3, Opus 5.5, GPT-6 Astra, Fable 5.1, GPT-6 Luna, Gemini 3.8 Flash, GLM-5.3, DeepSeek V4 Pro, GPT-6 Sol), pero no aporta sus parámetros, contexto ni licencia, por lo que esos campos figuran como no disponibles. En la frontera de Pareto de modelos de pesos abiertos, LiTiL One ancla el punto de 27B con 13,25% de task all-pass, por delante de Kimi K3 (12,92%) y GLM 5.3 Flash (10,42%), según los datos de la model card.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se ha validado su rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente crítico en contexto legal, donde un error en una referencia cruzada o una cláusula puede invalidar el entregable.
- En la métrica de task all-pass de Harvey, el mejor resultado es del 13,3%, lo que implica que la mayoría de tareas completas no superan todos los criterios; el modelo requiere revisión humana.
- En LegalReasonBench, con 34,58%, queda por detrás de Fable 5.1 (50,60%), Opus 5.5 (46,50%) y Gemini 3.8 Flash (39,60%), lo que indica debilidad en razonamiento legal de asunto continuado.
- La model card no detalla sesgos conocidos, composición del dataset de entrenamiento ni procesos de alineación; no hay información disponible sobre estos puntos.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad del uso en asesoramiento legal recae en el desplegador; no se documentan restricciones adicionales.
- El repositorio es muy reciente y con muy poca tracción (3 descargas, 0 likes), por lo que la validación independiente es escasa.
- No se dispone de datos de latencia ni throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litillabs/LiTiL-One
- Versión FP8: https://huggingface.co/litillabs/LiTiL-One-FP8
- Versión GGUF: https://huggingface.co/litillabs/LiTiL-One-GGUF
- Colección LiTiL One: https://huggingface.co/collections/litillabs/litil-one-6b0dc11db79effee35b728f6
- Release paper: https://litil.ai/litil-one
- Contacto de LiTiL Labs: https://litil.ai/contact
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
