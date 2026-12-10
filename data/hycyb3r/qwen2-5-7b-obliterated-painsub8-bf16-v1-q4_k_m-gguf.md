# Hycyb3r/Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1-Q4_K_M-GGUF

## Resumen

Hycyb3r/Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1-Q4_K_M-GGUF es una cuantizacion GGUF de tipo Q4_K_M del modelo OBLITERATUS/Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1, que a su vez es una variante "abliterated" (con las direcciones de rechazo eliminadas del espacio de activaciones) del Qwen2.5-7B-Instruct de Alibaba. El autor de la conversion es Hycyb3r, mientras que la model card original atribuye la autoria del fine-tune a manitcor. El modelo base hereda la arquitectura transformer densa de Qwen2.5 con 7.615.616.512 parametros totales y una ventana de contexto nativa de 128.000 tokens (32.768 en la version Instruct estandar, ampliable mediante YaRN).

La relevancia de esta ficha es doble. Por un lado, documenta un caso tipico de la cadena de derivaciones que proliferan en Hugging Face: un modelo Instruct de referencia pasa por un proceso de abliteration, luego por un fine-tune especifico (PainSub8) y finalmente por una cuantizacion GGUF para inferencia local. Por otro, advierte de las implicaciones practicas de usar modelos abliterated en produccion: la eliminacion de la capa de rechazo reduce la alineacion de seguridad y puede incrementar la probabilidad de generar contenido danino o no filtrado.

El repositorio tiene 4,7 GB, cero descargas y cero likes en el momento de la consulta, y no incluye model card propia mas alla de la plantilla generada automaticamente por el espacio GGUF-my-repo de ggml.ai. Toda la informacion tecnica sustantiva procede del modelo base y de la documentacion publica de Qwen2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen2.5-7B-Instruct; ampliable a 131.072 con YaRN (heredado del base; no confirmado en esta derivacion) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado en este repo); el modelo base BF16 esta disponible por separado |
| Idiomas soportados | no disponible en la model card de esta derivacion; Qwen2.5 declara soporte de ingles, chino y otros 27 idiomas |
| Licencia | other (enlaza a la licencia de Qwen/Qwen2.5-7B-Instruct, Apache 2.0) |
| Formato de pesos | GGUF (fichero qwen2.5-7b-obliterated-painsub8-bf16-v1-q4_k_m.gguf) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atencion por ventanas deslizantes combinada con atencion completa, normalizacion RMSNorm, activacion SwiGLU, RoPE para codificacion posicional y embeddings de tokens de gran tamano (aproximadamente 152.000 entradas en la familia Qwen2.5). El modelo original fue preentrenado por Alibaba con un corpus de aproximadamente 18 billones de tokens y posteriormente ajustado con instrucciones y tecnicas de alineacion (RLHF/DPO) para producir la variante Instruct.

Sobre esa base, el autor OBLITERATUS aplico un proceso de abliteration: se calculan las direcciones de activacion asociadas al rechazo de peticiones y se proyectan fuera de los pesos, de modo que el modelo deja de activar el comportamiento de negativa ante ciertas solicitudes. El sufijo "PainSub8" sugiere un ajuste adicional especifico del autor (no documentado en la informacion disponible), presumiblemente un fine-tune con un dataset propio. Finalmente, Hycyb3r convirtio el checkpoint BF16 a GGUF Q4_K_M mediante el espacio GGUF-my-repo de ggml.ai, que utiliza llama.cpp. No se dispone de informacion sobre el dataset exacto, el numero de tokens de entrenamiento del fine-tune ni las tecnicas de alineacion aplicadas tras la abliteration.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento y resolucion de problemas de complejidad media, con capacidad de matematicas y logica (Qwen2.5-7B-Instruct obtiene resultados notables en GSM8K y MMLU, aunque no se han verificado en esta derivacion).
- Generacion de codigo en multiples lenguajes, con soporte de instrucciones de programacion.
- Soporte de tool calling / function calling y de formatos de chat estructurados (plantilla ChatML de Qwen).
- Capacidad de seguir instrucciones largas y mantener coherencia en contextos extensos (hasta 32.768 tokens nativos).
- Multilingue: el modelo base declara soporte de ingles, chino y otros 27 idiomas; no confirmado en esta derivacion.
- Comportamiento "abliterated": reduce o elimina las negativas de rechazo del modelo original, lo que cambia el perfil de respuesta ante solicitudes sensibles.
- No se ha verificado soporte de vision, audio ni modo thinking extendido en esta derivacion.

## Casos de uso

- Inferencia local en equipos de sobremesa: al estar cuantizado en Q4_K_M (aproximadamente 4,7 GB), el modelo cabe en GPUs de consumo con 8 GB o mas de VRAM y en CPU con RAM suficiente, lo que permite desplegarlo en portatiles y estaciones de trabajo sin GPU dedicada.
- Prototipado rapido de asistentes conversacionales: la ventana de contexto de 32.768 tokens permite mantener conversaciones largas y adjuntar documentos extensos sin truncar.
- Generacion de codigo en entornos offline: integrable en editores o pipelines locales mediante llama.cpp, sin depender de APIs externas.
- Investigacion sobre alineacion y seguridad: el caracter abliterated lo convierte en un objeto de estudio util para analizar como se distribuyen las direcciones de rechazo y que efectos tiene su eliminacion en el comportamiento del modelo.
- Evaluacion de robustez de filtros: permite probar sistemas de moderacion y guardrails frente a un modelo que no aplica rechazos por defecto.
- Fine-tuning posterior sobre dominio especifico: al ser un checkpoint GGUF derivado de un base BF16, sirve como punto de partida para experimentos de ajuste ligero (si bien para reentrenar conviene partir del BF16 original, no del GGUF).
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del dispositivo, lo que encaja en escenarios sanitarios, legales o industriales con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones propias y la model card remite al modelo base sin aportar metricas. Los resultados publicos de Qwen2.5-7B-Instruct no son directamente extrapolables a esta derivacion abliterated, ya que la eliminacion de las direcciones de rechazo y el fine-tune PainSub8 pueden alterar el rendimiento en tareas estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB en Q4_K_M, mas overhead de contexto (el KV cache crece con la longitud de contexto; a 32.768 tokens puede requerir varios GB adicionales).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090; en el segmento profesional, A100, H100 o L40S para mayor throughput.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas de VRAM en Q4_K_M; con cuantizaciones mas agresivas (Q3, Q2) cabria en 6 GB.
- Opciones de despliegue: llama.cpp (CLI y server), Ollama (mediante importacion del GGUF), LM Studio, text-generation-webui, y vLLM o TGI si se convierte a un formato compatible (aunque vLLM no consume GGUF de forma nativa en todas sus versiones).
- Latencia y throughput estimados: no disponibles. Dependen fuertemente del hardware; en una RTX 4090 se puede esperar un throughput del orden de decenas de tokens por segundo para un modelo de 7B en Q4_K_M, pero no se ha medido en esta derivacion concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hycyb3r/Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1-Q4_K_M-GGUF | 7,6 B | 32.768 (heredado) | other (Apache 2.0 via Qwen) | GGUF Q4_K_M | Derivacion abliterated, sin benchmarks publicados |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 (131.072 con YaRN) | Apache 2.0 | Safetensors, GGUF, multiples cuantizaciones | Modelo de referencia alineado, con benchmarks publicos |
| Meta-Llama-3.1-8B-Instruct | 8,0 B | 131.072 | Llama 3.1 Community License | Safetensors, GGUF | Alternativa de tamano similar, contexto mayor, licencia con restricciones |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32.768 | Apache 2.0 | Safetensors, GGUF | Alternativa europea, sin abliteration, contexto similar |

La comparativa se limita a parametros, contexto y licencia, ya que no hay datos de rendimiento especificos de esta derivacion. Frente a las alternativas alineadas, la diferencia principal es el caracter abliterated y la falta de garantias de seguridad.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de las direcciones de rechazo reduce la alineacion de seguridad y puede producir respuestas ante solicitudes que el modelo original rechazaria. No es adecuado para aplicaciones de cara al publico sin guardrails externos.
- Riesgo de alucinacion: como cualquier LLM de 7B, puede inventar hechos, citas o codigo incorrecto. La cuantizacion Q4_K_M introduce ademas una perdida de precision respecto al BF16.
- Sin benchmarks publicados: no hay evidencia de rendimiento en tareas estandar para esta derivacion concreta; no se debe asumir que iguala a Qwen2.5-7B-Instruct.
- Idiomas no confirmados: la model card no declara idiomas soportados; el multilingue se hereda del base pero no esta verificado.
- Licencia: la model card indica "other" y enlaza a la licencia de Qwen2.5-7B-Instruct (Apache 2.0). Conviene revisar los terminos del modelo base y del fine-tune antes de uso comercial, ya que la cadena de derivaciones puede introducir condiciones adicionales no documentadas.
- Repositorio sin actividad: cero descargas y cero likes en el momento de la consulta, sin model card propia; la trazabilidad del fine-tune PainSub8 no esta documentada.
- Contexto: aunque el base soporta 32.768 tokens nativos, no se ha verificado que esta cuantizacion mantenga la calidad en contextos largos; el KV cache a maxima longitud puede agotar la VRAM de GPUs de 8 GB.
- Uso en produccion: requiere evaluacion propia de calidad, seguridad y sesgos antes de desplegar; no se recomienda como sustituto directo de un modelo alineado en entornos regulados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hycyb3r/Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1-Q4_K_M-GGUF
- Modelo base (fine-tune): https://huggingface.co/OBLITERATUS/Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1
- Modelo original de referencia: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia referenciada: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Espacio de conversion GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Documentacion de Qwen2.5 (blog de Alibaba): https://qwenlm.github.io/blog/qwen2.5/
