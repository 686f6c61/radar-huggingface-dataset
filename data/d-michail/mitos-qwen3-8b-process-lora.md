# d-michail/Mitos-Qwen3-8B-Process-LoRA

## Resumen

Mitos-Qwen3-8B-Process-LoRA es un adaptador LoRA sobre el modelo Qwen3-8B de Alibaba, desarrollado por d-michail para responder preguntas en griego sobre procedimientos administrativos del Registro Nacional de Procedimientos Administrativos griego (ΕΜΔΔ / Mitos). El adaptador se entrena sobre 90.145 registros de pregunta-respuesta derivados del texto estructurado de los 4.407 procedimientos del registro, generados mediante plantillas y sin intervención de un LLM. Su proposito es servir como componente de un sistema de atencion ciudadana sobre administracion publica helena.

El repositorio contiene dos adaptadores: uno en la raiz, entrenado sobre todos los procedimientos y pensado como adaptador final (fusionado en el modelo Mitos-Qwen3-8B-Process), y otro en el subdirectorio `holdout/`, entrenado excluyendo 220 procedimientos reservados para evaluacion. El modelo base Qwen3-8B aporta una ventana de contexto nativa de 32.768 tokens (extensible), aunque el entrenamiento del adaptador se limita a 4.096 tokens de longitud de secuencia.

La relevancia actual radica en su enfoque de dominio muy especifico: demuestra como un ajuste fino de bajo rango sobre un modelo generalista de 8.000 millones de parametros puede mejorar la recuperacion de hechos clave en un corpus administrativo griego, pasando de 0,043 a 0,119 en recall sin recuperacion (closed-book) y de 0,442 a 0,554 con RAG de chunks por campo. La licencia CC BY-SA 4.0, heredada del contenido del registro, condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptadores LoRA (rank 16, alpha 32) sobre proyecciones de atencion y MLP |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B); el adaptador LoRA anade un subconjunto de parametros entrenables no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; entrenamiento del adaptador limitado a 4.096 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar de la familia Qwen3) |
| Idiomas soportados | griego (el) |
| Licencia | CC BY-SA 4.0 (adaptador); modelo base Qwen3 bajo Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador emplea LoRA de rango 16 y alpha 32 aplicado a todas las proyecciones de atencion y MLP del transformer Qwen3-8B. El entrenamiento usa tasa de aprendizaje 2e-4, schedule coseno, 2 epocas, batch efectivo de 32 y precision bfloat16, con longitud maxima de secuencia de 4.096 tokens. La perdida se calcula unicamente sobre los tokens del asistente, usando la plantilla de chat de Qwen3 con el modo de razonamiento desactivado y entropia cruzada estandar.

Los datos de entrenamiento son 90.145 registros de pregunta-respuesta generados por plantillas a partir del texto estructurado de los 4.407 procedimientos del registro Mitos, sin uso de LLM en la generacion. El adaptador de la raiz se entrena sobre la configuracion `json-all` del dataset d-michail/mitos-qa; el adaptador `holdout/` se entrena sobre `json-train` (4.187 procedimientos, excluyendo los 220 reservados). No se menciona RLHF ni DPO. La instantanea de datos corresponde a descargas del 1-2 de octubre de 2026, con registros actualizados entre el 26 de junio y el 1 de octubre de 2026.

## Capacidades

- Generacion de texto y respuesta a preguntas en griego sobre procedimientos administrativos.
- Respuesta con recuperacion aumentada (RAG) usando chunks por campo, ventanas o procedimientos completos.
- Respuesta sin recuperacion (closed-book), en la que aprende el registro y formato del dominio pero no los hechos concretos.
- Seguimiento de la estructura de las entradas del registro, con respuestas mas largas y formateadas.
- Conversacion multi-turno mediante la plantilla de chat de Qwen3 (sin system prompt, razonamiento desactivado).
- Capacidades multilingues limitadas al griego en el dominio entrenado; el modelo base conserva las capacidades generales de Qwen3-8B.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al ciudadano sobre tramites administrativos: el modelo responde preguntas sobre procedimientos del registro Mitos, con o sin contexto recuperado, usando la plantilla de chat de Qwen3 y el prompt de recuperacion documentado.
- Sistema RAG de administracion publica: integrado con un recuperador de chunks por campo, alcanza un recall de hechos clave de 0,554 sobre 1.933 preguntas, el mejor resultado de los sistemas evaluados en la model card.
- Asistente de orientacion en portales gubernamentales: genera respuestas con la estructura de las entradas del registro, adecuadas para mostrar al ciudadano los pasos, plazos y documentos de un tramite.
- Investigacion academica en QA sobre administracion publica griega: el adaptador `holdout/` permite reproducir los numeros de benchmark del paper sobre los 220 procedimientos reservados.
- Generacion de borradores de respuestas para funcionarios: el modelo produce texto en el registro administrativo griego que un funcionario puede revisar y verificar contra el procedimiento en vivo.
- Evaluacion comparativa de estrategias de recuperacion: sirve para medir el impacto de RAG por campo, por ventanas y por procedimiento completo sobre un mismo modelo ajustado.
- Prototipado de asistentes conversacionales en griego: el adaptador se carga con PEFT sobre Qwen3-8B y se despliega con transformers, sin necesidad de fusionar pesos.

## Benchmarks y rendimiento

Evaluacion del adaptador `holdout/` con metricas sin juez sobre 1.933 preguntas:

| Sistema | Recall de hechos clave (base) | Recall de hechos clave (este modelo) | Token F1 (este modelo) | Palabras (este modelo) |
|---|---|---|---|---|
| Closed-book | 0,043 | 0,119 | 0,157 | 135 |
| RAG (chunks por campo) | 0,442 | 0,554 | 0,348 | 83 |
| RAG-split (ventanas) | 0,260 | 0,344 | 0,270 | 116 |
| RAG-process (procedimientos completos) | 0,236 | 0,296 | 0,223 | 139 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB; el modelo base Qwen3-8B en bfloat16 requiere aproximadamente 16 GB de VRAM para inferencia.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el modelo base en bfloat16; con cuantizacion de 8 bits cabe en GPUs de 12-16 GB.
- Cabe en GPU de consumo como RTX 4090, RTX 3090 o RTX 4080 con cuantizacion; en bfloat16 completo requiere al menos 16 GB.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base), vLLM, TGI, llama.cpp y Ollama para versiones cuantizadas del modelo fusionado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mitos-Qwen3-8B-Process-LoRA | 8.000 M (base) + LoRA | 32.768 tokens (base); 4.096 en entrenamiento | QA administrativa en griego | CC BY-SA 4.0 | Hugging Face |
| Qwen3-8B (base) | 8.000 M | 32.768 tokens | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| Mitos-Qwen3-8B-Process (fusionado) | 8.000 M | 32.768 tokens | QA administrativa en griego, pesos fusionados | CC BY-SA 4.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de QA administrativa en griego en la informacion proporcionada.

## Limitaciones y advertencias

- No es asesoramiento legal: las respuestas no son legalmente autoritativas y el registro cambia con el tiempo.
- Sin recuperacion, el modelo aprende el registro y formato del dominio pero apenas los hechos; el recall de hechos clave en closed-book es de 0,119.
- Puede afirmar datos concretos incorrectos (importes, plazos, documentos).
- Los modelos pequenos degeneran ocasionalmente en bucles de repeticion hasta el limite de tokens; se recomienda penalizacion de repeticion o regla de parada en produccion.
- Los datos de entrenamiento son sinteticos o generados por plantillas a partir de una unica instantanea del registro y pueden reproducir errores y fraseologia del generador.
- El propio registro no garantiza la completitud o correccion de su contenido (terminos de uso de mitos.gov.gr, A.6); el modelo tampoco puede garantizarlo.
- Verificar cada respuesta contra el procedimiento en vivo en `https://id.mitos.gov.gr/<Mitos ID>`.
- El modelo fue entrenado sin system prompt y con razonamiento desactivado; debe usarse la plantilla de chat de Qwen3 con la pregunta en el mensaje de usuario.
- La licencia CC BY-SA 4.0 impone condiciones de compartir igual para obras derivadas, lo que puede afectar al uso comercial.
- No evaluar el adaptador de la raiz sobre el split `unseen` del benchmark: ha visto esos procedimientos; usar `holdout/`.
- Los datos son una instantanea (1-2 de octubre de 2026) y el modelo queda desactualizado a medida que cambian los procedimientos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d-michail/Mitos-Qwen3-8B-Process-LoRA
- Modelo fusionado: https://huggingface.co/d-michail/Mitos-Qwen3-8B-Process
- Dataset: https://huggingface.co/datasets/d-michail/mitos-qa
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Registro Mitos: https://mitos.gov.gr
- API de datos abiertos: https://api.mitos.gov.gr/info
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Procedimientos en vivo: https://id.mitos.gov.gr/<Mitos ID>
