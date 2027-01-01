# aofusa/jp-tiny-chat-c2-gemma3-270m-jis1-c2-kd

## Resumen

`aofusa/jp-tiny-chat-c2-gemma3-270m-jis1-c2-kd` es un modelo de chat en japones de muy reducido tamano, derivado y destilado a partir de `google/gemma-3-270m-it`. Lo desarrolla el usuario aofusa y se publica como prueba de concepto (PoC) orientada a un nicho muy concreto: conversacion cotidiana en japones, limitada al repertorio de caracteres CP932 / JIS de primer nivel y a respuestas de como maximo 140 caracteres.

El modelo tiene 108,19 millones de parametros y un vocabulario de 12.288 tokens. Su interes no radica en el rendimiento cognitivo, sino en demostrar que un modelo diminuto puede garantizar de forma estricta dos restricciones de formato (solo caracteres CP932/JIS1 y respuestas cortas) con un 100% de cumplimiento medido, algo relevante para integraciones con sistemas heredados japoneses (terminales, SMS, aplicaciones de texto plano en CP932) que no toleran caracteres fuera de ese conjunto.

Es un modelo de etapa 1 (Stage 1 PoC), con pesos en safetensors (206,4 MB) y cuantizaciones GGUF (desde 58,2 MB en Q2_K). La licencia es Gemma Terms of Use. No esta pensado para codigo, conocimiento experto, generacion de textos largos ni idiomas distintos del japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 text (transformer decoder-only, base `google/gemma-3-270m-it`) |
| Parametros totales | 108,19 M (108.190.336) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ4_XS (62,2 MB), Q2_K (58,2 MB), Q4_K_M (73,5 MB), Q8_0 (110,2 MB); safetensors FP de referencia (206,4 MB) |
| Idiomas soportados | japones (ja) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors y GGUF |
| Vocabulario | 12.288 tokens |
| Tamano del repositorio | 0,5 GB |
| Modelo base | `google/gemma-3-270m-it` |
| Metodo de ajuste | destilacion sobre datos sinteticos de chat japones generados con `google/gemma-4-31b-it` (Apache 2.0) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de texto de `google/gemma-3-270m-it`, un transformer decoder-only compacto con 108,19 M de parametros y un vocabulario reducido a 12.288 tokens. Sobre esa base se aplica una destilacion de etapa 1 (Stage 1) usando datos sinteticos de conversacion cotidiana en japones generados por `google/gemma-4-31b-it` (Apache 2.0). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas como RLHF o DPO.

La innovacion tecnica del proyecto no esta en la arquitectura sino en el control de salida: el entrenamiento persigue que el modelo solo emita caracteres pertenecientes al conjunto CP932 / JIS de primer nivel y que las respuestas no excedan de 140 caracteres. En las mediciones publicadas por el autor, tanto la tasa de conformidad CP932/JIS1 como la tasa de respuestas de 140 caracteres o menos son del 100,0%, verificado tambien con el GGUF `gemma3_270m_jis1_c2_kd_q4_k_m.gguf`.

## Capacidades

- Generacion de texto conversacional en japones de uso diario, con respuestas tipicamente breves y cortesanas.
- Cumplimiento estricto de restricciones de formato: 100,0% de caracteres conformes a CP932/JIS de primer nivel y 100,0% de respuestas de hasta 140 caracteres.
- Conversacion multiturno basica en japones (etiqueta `conversational`).
- Operacion en entornos muy restringidos de memoria gracias a su tamano (desde 58,2 MB en GGUF Q2_K).
- Compatibilidad con endpoints y entornos tipo GGUF/llama.cpp para despliegue ligero.
- No soporta: generacion de codigo, conocimiento experto, textos largos, ni idiomas distintos del japones.
- Tool calling, function calling, uso como agente y capacidades multimodales: no disponibles segun la informacion publicada.

## Casos de uso

- Atencion al cliente en terminales o aplicaciones con codificacion CP932: el modelo garantiza que la respuesta no contenga caracteres fuera del repertorio JIS de primer nivel, lo que evita problemas de visualizacion en sistemas heredados japoneses.
- Mensajeria y SMS con limite de caracteres: la garantia de respuestas de 140 caracteres o menos encaja directamente con plataformas de mensajes cortos donde los mensajes largos se segmentan o se rechazan.
- Asistentes conversacionales embebidos en dispositivos con muy poca memoria: con una cuantizacion Q4_K_M (73,5 MB) o Q2_K (58,2 MB) cabe en dispositivos de borde sin GPU dedicada.
- Prototipado de interfaces de chat para nichos japoneses: permite probar flujos conversacionales de escasa complejidad (saludos, agradecimientos, cierre de conversacion) con un consumo de recursos minimo.
- Filtrado y preprocesado de textos en pipelines japoneses: como generador de respuestas canonicas restringidas a un alfabeto reducido, util en tareas de normalizacion o generacion de plantillas de texto.
- Pruebas de regresion de restricciones de formato: sirve como caso base para validar harness de evaluacion que comprueban conformidad de caracteres y limite de longitud, ya que publica metricas de cumplimiento al 100%.
- Experimentacion学术界 sobre destilacion de modelos diminutos: como ejemplo reproducible de destilacion desde un modelo grande a uno de 108 M de parametros con restricciones de vocabulario y longitud.

## Benchmarks y rendimiento

Resultados publicados por el autor (PoC):

| Metrica | Resultado |
|---|---|
| Conformidad CP932/JIS1 | 100,0% |
| Respuestas <= 140 caracteres | 100,0% |
| Velocidad (GGUF Q4_K_M) | 150,2 tok/s |
| JCommonsenseQA | 24,0% |
| JGLUE JNLI | 15,0% |
| JMMLU (extracto) | 25,0% |
| Japanese MT-Bench (juicio de Gemma4-31B) | 1,5 / 10,0 |

Comparacion con el modelo de referencia en el mismo harness:

| Modelo | JComQA | JNLI | JMMLU | MT-Bench |
|---|---|---|---|---|
| `jp-tiny-chat-c2-gemma3-270m-jis1-c2-kd` | 24,0% | 15,0% | 25,0% | 1,5 / 10,0 |
| `ref_gemma4_31b_it` (referencia) | 97,0% | 81,0% | 83,0% | 7,2 / 10,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones GGUF; aproximadamente 58,2 MB de pesos en Q2_K, 73,5 MB en Q4_K_M y 110,2 MB en Q8_0, mas overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer, incluso integradas, dado que el modelo cabe en menos de 1 GB. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en modelos como GTX 1650, RTX 3060, RTX 4090 o incluso GPU integradas, y tambien en CPU.
- Opciones de despliegue: llama.cpp (formato GGUF), Ollama, y cualquier runtime compatible con GGUF; los safetensors permiten despliegue con frameworks basados en PyTorch o Transformers.
- Latencia y throughput estimados: 150,2 tokens por segundo medidos por el autor con el GGUF Q4_K_M (hardware no especificado en la informacion disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en japones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aofusa/jp-tiny-chat-c2-gemma3-270m-jis1-c2-kd` | 108,19 M | no disponible | JComQA 24%, JNLI 15%, MT-Bench 1,5/10 | Gemma Terms of Use | safetensors y GGUF en Hugging Face |
| `google/gemma-3-270m-it` (base) | 270 M | no disponible | no disponible en la informacion | Gemma Terms of Use | Hugging Face |
| `ref_gemma4_31b_it` | 31 B (referencia) | no disponible | JComQA 97%, JNLI 81%, MT-Bench 7,2/10 | Apache 2.0 (segun la informacion) | referencia del benchmark del autor |

El modelo destaca unicamente por su cumplimiento de formato (100% en CP932/JIS1 y limite de 140 caracteres) frente al modelo base y al de referencia, que no compilan dichas restricciones en la misma medida.

## Limitaciones y advertencias

- Es un PoC de etapa 1: los resultados en benchmarks de conocimiento y razonamiento japones son muy bajos (JNLI 15,0%, JCommonsenseQA 24,0%, MT-Bench 1,5/10) y no aptos para produccion en tareas que requieran comprension real.
- No soporta codigo, conocimiento especializado, generacion de textos largos ni idiomas distintos del japones.
- Riesgo alto de alucinacion y de respuestas incoherentes; los ejemplos publicados muestran respuestas con errores gramaticales o contenido inesperado (por ejemplo, responder con una despedida a un saludo de buenos dias).
- Limitacion deliberada de formato: solo caracteres CP932/JIS de primer nivel y respuestas de 140 caracteres o menos, lo que puede truncar informacion util.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a dichos terminos y a la atribucion "Built with Gemma" sobre `google/gemma-3-270m-it`; debe revisarse antes de cualquier despliegue productivo.
- El modelo fue destilado con datos sinteticos generados por `google/gemma-4-31b-it` (Apache 2.0), por lo que hereda posibles sesgos y patrones de ese generador.
- No hay informacion sobre longitud de contexto soportada ni sobre el hardware en que se midieron las cifras de velocidad.
- Descargas y likes en Hugging Face: 0 en el momento de la consulta; no hay evidencias de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/aofusa/jp-tiny-chat-c2-gemma3-270m-jis1-c2-kd
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Modelo generador de datos sinteticos (referenciado en la model card): `google/gemma-4-31b-it` (Apache 2.0)
- Repositorio de codigo, paper o demo: no disponibles en la informacion proporcionada
