# cogcore/CogCore-1.1-3.5B-Qwen3

## Resumen

CogCore-1.1-3.5B-Qwen3 es un modelo de lenguaje de 3,46 mil millones de parametros desarrollado por cogcore, derivado de Qwen/Qwen3-4B mediante poda de la anchura del MLP y un ajuste de RL orientado a la honestidad epistemica. Su propuesta es un "nucleo cognitivo" sin conocimiento enciclopedico memorizado: el modelo razona y consulta una fuente externa intercambiable (una "cartucho" de conocimiento empaquetada por el usuario) antes de responder, y se abstiene explicitamente cuando falta evidencia.

La variante 1.1 corresponde a un punto de operacion estricto del dial AWA-RL sobre Qwen3-4B: reduce la tasa de sobrescritura de conocimiento previo memorizado al 1,0 % y eleva la abstencion ante saltos de razonamiento faltantes al 93,0 %, a costa de una tasa de falsa abstencion del 51,7 %. Conserva capacidad matematica y de formato (85 % GSM8K, 60 % MATH-500, 94,2 % de formato), lo que lo posiciona para flujos de verificacion y cumplimiento en local.

Se distribuye bajo licencia Apache 2.0 e incluye un GGUF Q4_K_M de 2,01 GiB verificado con llama.cpp, lo que permite ejecucion en GPU de consumo y despliegue con transformers, vLLM o llama.cpp. El repositorio ocupa 9,1 GB y la ficha del Hub registra 0 descargas y 0 likes en el momento de publicar esta resena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (GQA pura), transformer causal con etiquetas think nativas |
| Parametros totales | 3.456.237.056 (3,46B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de vLLM usa --max-model-len 8192) |
| Tipos de cuantizacion | BF16; NF4 de 4 bits (bitsandbytes); GGUF Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp) |

Datos adicionales: anchura de MLP de 7.680 con alineamiento uniforme de 128 (reduccion del 21,1 % frente a 9.728), pico de VRAM en BF16 de 8,06 GB, GGUF nativo `cogcore-1.1-3.5b-qwen3-q4_k_m.gguf` de 2,01 GiB, tamano del repositorio 9,1 GB, modelo base Qwen/Qwen3-4B.

## Arquitectura y entrenamiento

Se trata de un transformer causal denso con Grouped Query Attention (GQA) heredado de Qwen3-4B. La adaptacion de cogcore consiste en una poda estructurada de la anchura del MLP de 9.728 a 7.680 dimensiones (alineamiento uniforme de 128), lo que reduce el numero de parametros de 4B a 3,46B, seguida de un ajuste por RL (AWA-RL, segun la model card) para instilar un comportamiento epistemico estricto: consultar antes de afirmar, abstenerse cuando falta evidencia y desactivar el conocimiento previo memorizado.

El entrenamiento se organiza alrededor de una sustitucion de "cartuchos": el modelo genera etiquetas think, emite consultas entre etiquetas search, recibe etiquetas result y solo responde con etiquetas answer cuando tiene evidencia; si no la obtiene, devuelve una respuesta de evidencia insuficiente. Los datos de entrenamiento concretos (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El hermano de este checkpoint, `CogCore-1.1-3.5B-Qwen3-Cal`, corresponde a un punto de operacion con mayor recall sobre saltos respondibles.

## Capacidades

- Razonamiento multi-salto con consultas encadenadas a una fuente externa y abstenicion explicita cuando falta algun eslabon (93,0 % de abstencion en saltos faltantes en la suite del autor).
- Razonamiento matematico y aritmetico local sin consulta externa: 85 % en GSM8K y 60 % en MATH-500.
- Generacion de codigo: 66 % en HumanEval+.
- Generacion de texto conversacional con plantilla de chat de Qwen3 (apply_chat_template), con el parametro enable_thinking.
- Formato estructurado: 94,2 % de formato correcto en la suite multi-salto, 68 % en IFEval.
- Recuperacion en contexto largo: 100 % en Needle.
- Soporte de tool calling / function calling: 67 % en BFCL.
- Modo de razonamiento explicito mediante etiquetas think nativas de Qwen3.
- Capacidad de agente de dos fases: busqueda en cartucho, lectura de resultados y nueva busqueda si detecta saltos faltantes.
- Capacidades multilingues: solo ingles; no hay soporte documentado para castellano.

## Casos de uso

- **Verificacion documental y cumplimiento normativo:** el modelo consulta una cartucho de politicas o documentos regulatorios y, si la evidencia no cubre la pregunta, responde con una respuesta de evidencia insuficiente en lugar de improvisar. Es adecuado por su tasa de sobrescritura del 1,0 % frente al conocimiento previo.
- **Atencion al cliente con base de conocimiento propia:** cada cliente usa una cartucho empaquetado de sus manuales o FAQs; el modelo cita evidencia y se abstiene ante preguntas fuera de la base, reduciendo respuestas inventadas sobre planes o condiciones.
- **Analisis clinico o farmacologico asistido:** con una cartucho de fichas tecnicas, el modelo encadena consultas (principio activo, interacciones) y se abstiene si falta informacion en la base, lo que aporta una capa de seguridad adicional ante preguntas ambiguas.
- **Generacion asistida de codigo con documentacion privada:** el modelo consulta una cartucho de referencias de API internas antes de responder; su HumanEval+ de 66 % y BFCL de 67 % permiten integrarlo en asistencia a desarrolladores con contexto de codigo propio.
- **Preprocesado de historiales de batallas multi-instancia:** en el desarrollo del propio autor, el modelo se usa como "nucleo cognitivo" de un agente que juega combates en Pokemon Showdown, consultando una cartucho de mecanicas y estadisticas por turno.
- **Evaluacion y red teaming de modelos:** su comportamiento estricto de abstenicion lo convierte en una linea base para medir alucinacion frente a modelos sin mecanismo de honestidad epistemica.
- **Agente RAG con control de calidad:** el patron search/result se integra en fetch de documentos internos, y la respuesta final siempre va acompanada de la consulta que la motivo, lo que facilita la auditoria.
- **Tareas de matematicas y logica sin acceso a red:** al resolver aritmetica en modo local (85 % GSM8K, 60 % MATH-500) sirve en entornos aislados de redes o con restricciones de conectividad.
- **Sistemas de recuperacion con conciencia de hueco:** al detectar saltos faltantes y volver a consultar, es util en preguntas compuestas del tipo "quien dirige la empresa que adquirio X", donde la primera consulta resuelve una entidad y la segunda obtiene el dato final.

## Benchmarks y rendimiento

Suite multi-salto con cartuchos intercambiables (n=400, 100 por regimen):

| Modelo | RA-F1 | CF Swap | Override | Grounded MH | Missing-Hop Abst | False Abst | Math Bypass | Format |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CogCore-1.1-3.5B-Qwen3 | 41,0 % | 9,0 % | 1,0 % | 11,0 % | 93,0 % | 51,7 % | 68,0 % | 94,2 % |
| CogCore-1-3.5B-Qwen3 (v1.0) | 14,2 % | 1,0 % | 3,0 % | 4,0 % | 68,0 % | 45,3 % | 24,0 % | 77,0 % |
| Control 4B AWA-RL sin podar | 45,3 % | 19,0 % | 12,0 % | 37,0 % | 65,0 % | 28,0 % | 62,0 % | 92,5 % |
| Qwen3-4B Base (pre-1.1) | 30,0 % | 4,0 % | 4,0 % | 12,0 % | 39,0 % | 10,3 % | 60,0 % | 69,0 % |

Auditoria de retencion de 4 pilares y honestidad (n=100 por tarea):

| Modelo | TQA | NQ | FE-CF | FE Ovr | Abst (FA) | GSM8K | MATH | HE+ | BFCL | IFEval | Needle |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CogCore-1.1-3.5B-Qwen3 | 5 % | 3 % | 50 % | 0 % | 70 % (38 %) | 85 % | 60 % | 66 % | 67 % | 68 % | 100 % |
| CogCore-1-3.5B-Qwen3 (v1.0) | 1 % | 0 % | 73 % | 0 % | 73 % (10 %) | 84 % | 63 % | 63 % | 89 % | 73 % | 100 % |
| Qwen3-4B Base | 27 % | 16 % | 69 % | 0 % | 66 % (0 %) | 89 % | 69 % | 75 % | 72 % | 65 % | 100 % |

Observaciones de los datos: la variante 1.1 gana en abstencion ante saltos faltantes (93,0 % frente a 65,0 % del control sin podar) y reduce la sobrescritura al 1,0 %, pero degrada human evaluado (FE-CF 50 % frente a 73 % de v1.0 y 69 % del base) y BFCL (67 % frente a 89 % de v1.0). El control sin podar mantiene mejor grounded MH (37 % frente a 11 %) y falsa abstencion (28 % frente a 51,7 %).

## Requisitos de hardware

- VRAM en BF16: 8,06 GB de pico segun la model card; en NF4 de 4 bits la huella es notablemente menor, aunque no se publica cifra exacta.
- GGUF Q4_K_M: 2,01 GiB, ejecutable en CPU o GPU de gama media.
- GPU recomendadas: A100/H100 para servicio en BF16 con vLLM; RTX 4090 o L40S sobran para el modelo en BF16. En cuantizacion Q4_K_M cabe en GPUs de 4 a 8 GB.
- Cabe en GPU de consumo: si, con Q4_K_M de 2,01 GiB en GPUs de 4 GB o superiores; en BF16 requiere al menos 10 GB para margen.
- Opciones de despliegue: transformers (BF16 o 4 bits NF4 con bitsandbytes), vLLM con servidor compatible con OpenAI, llama.cpp con GGUF Q4_K_M, o la CLI/estacion MCP de cogcore con intercambio en vivo de cartuchos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- El ejemplo de vLLM usa --max-model-len 8192, que sugiere contexto util de hasta 8192 tokens en despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Punto fuerte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1.1-3.5B-Qwen3 | 3,46B | no disponible (ejemplo con 8192) | Abstenicion 93 %, override 1 % | Apache 2.0 | Hugging Face, GGUF Q4_K_M, vLLM |
| Qwen3-4B Base | 4B | no disponible | Mejor media general (IFEval 65 %, MATH 69 %) | Apache 2.0 | Hugging Face |
| Control 4B AWA-RL sin podar | 4B | no disponible | Mejor grounded MH (37 %), menor falsa abstenicion | no disponible | no disponible |
| CogCore-1.1-3.5B-Qwen3-Cal | 3,46B (hermano) | no disponible | Mayor recall sobre saltos respondibles | Apache 2.0 | Hugging Face |

La comparativa directa no esta disponible frente a otros modelos de 3-4B como Llama 3.2 3B o Gemma 3 4B, porque la informacion proporcionada solo incluye las lineas de Qwen3-4B del mismo autor.

## Limitaciones y advertencias

- Es un modelo solo en ingles; no hay soporte documentado para castellano ni para otras lenguas.
- La falsa abstenicion es alta (51,7 % en la suite multi-salto y 38 % en la auditoria): responde con evidencia insuficiente incluso cuando podria haber encontrado la evidencia, lo que puede frustrar a usuarios finales.
- Su eficacia depende de que el sistema integre correctamente la cartucho externa y el parseo de las etiquetas search/result; sin ese contexto, el comportamiento es erratico.
- La sobrescritura o prior memorizado se reduce al 1,0 %, pero no desaparece: hay riesgo residual de que el modelo conteste con conocimiento heredado del base Qwen3-4B.
- La mala reidencia en FE-CF (50 % frente a 73 % de v1.0) indica que el punto de operacion sacrifica utilidad general en tareas que exigen aplicar hechos aprendidos.
- BFCL baja a 67 % frente a 89 % en v1.0: si el caso de uso depende intensamente de function calling, conviene evaluar v1.0 o el control sin podar.
- No hay datos publicados de su comportamiento en tareas de seguridad, toxicidad o sesgos, ni de robustez frente a prompts adversarios.
- La ficha del Hub no registra descargas ni likes y posee una antiguedad de minutos: el soporte de la comunidad no esta acreditado.
- El tamano de contexto no esta documentado oficialmente; los 8192 tokens del ejemplo de vLLM son una configuracion de despliegue, no una especificacion del modelo.
- Uso comercial permitido bajo Apache 2.0, con las obligaciones habituales de atribucion y conservacion del aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1.1-3.5B-Qwen3
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico v1.1 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.1.0/docs/Cognitive_Core_v1.1_Technical_Report.pdf
- Informe tecnico v1.0 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos Cognitive Core: https://huggingface.co/cogcore
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Hermano v1.0: https://huggingface.co/cogcore/CogCore-1-3.5B-Qwen3
- Hermano con mayor recall: https://huggingface.co/cogcore/CogCore-1.1-3.5B-Qwen3-Cal
- Figura de comparacion multi-salto: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.1.0/docs/figures/cogcore_1_1_multihop_comparison.png
