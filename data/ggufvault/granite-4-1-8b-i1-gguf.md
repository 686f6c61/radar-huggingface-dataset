# ggufvault/granite-4.1-8b-i1-GGUF

## Resumen

`ggufvault/granite-4.1-8b-i1-GGUF` es una version cuantizada del modelo `ibm-granite/granite-4.1-8b` de IBM, publicada por el usuario ggufvault el 24 de diciembre de 2026. Se trata de una cuantizacion GGUF generada con llama.cpp mediante el metodo iMatrix (`IQ4_NL`), pensada para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo base es un transformer causal de 8.791.592.960 parametros (8,79 B) con arquitectura `GraniteForCausalLM`.

La ficha resulta relevante porque permite desplegar en hardware de consumo un modelo de casi 9.000 millones de parametros con ventana de contexto de 131.072 tokens, licencia Apache 2.0 y soporte de tool calling y documentos mediante plantilla Jinja2 embebida en el propio fichero GGUF. Los archivos se protegen con cuantizacion `Q8_0` en tensores de embedding y salida, lo que preserva precision en capas criticas. El repositorio ocupa 5,5 GB en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal) |
| Parametros totales | 8.791.592.960 (8,79 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF `IQ4_NL` con tensores de salida y embedding en `Q8_0` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Metodo de cuantizacion | iMatrix (cuantizacion no lineal compacta `IQ*`) |
| Token de parada | `<|end_of_text|>` |
| Plantilla de chat | Jinja2 embebida (`tokenizer.chat_template`, 6.099 caracteres) |
| Libreria declarada | transformers |
| Tamano del repo | 5,5 GB |

## Arquitectura y entrenamiento

El modelo base es `GraniteForCausalLM`, un transformer causal denso de 8,79 B de parametros con 131.072 tokens de ventana de contexto. La cuantizacion aplica el formato `IQ4_NL` de llama.cpp generado con iMatrix (matriz de importancia para guiar la cuantizacion), y protege los tensores de embedding y salida en `Q8_0` para reducir degradacion en la salida. La plantilla de chat original de `ibm-granite/granite-4.1-8b` se ha copiado sin cambios en el GGUF, incluyendo las plantillas de herramientas (`<tools>`, `<tool_call>`) y documentos (`<documents>`).

La informacion proporcionada no incluye datos sobre corpus de entrenamiento, numero de tokens, uso de RLHF/DPO ni innovaciones de atencion del modelo base. El modelo usa las etiquetas think documentadas en el modelo base, aunque la model card del repositorio cuantizado no detalla su comportamiento.

## Capacidades

- Generacion de texto conversacional en formato chat (formato Jinja2 embebido).
- Tool calling / function calling con llamadas en JSON dentro de etiquetas `<tool_call>` y firma de herramientas en `<tools>`.
- Uso guiado de documentos (RAG) con citas dentro de etiquetas `<documents>`.
- Razonamiento multi-turno con ventana de hasta 131.072 tokens.
- Capacidades de codigo, matematicas y multilingues: no disponible en la informacion proporcionada.
- Modo thinking: etiquetas think presentes en el modelo base, sin detalles adicionales.

## Casos de uso

- Asistente conversacional local: el modelo puede atender conversaciones multi-turno en Ollama o LM Studio con 131.072 tokens de contexto, cubriendo sesiones extensas sin truncados agresivos.
- Agente con herramientas en local: la plantilla Jinja2 integra la descripcion de herramientas y el formato de llamada en JSON, por lo que puede conectarse a APIs internas (calendario, busqueda, base de datos) ejecutandose en una estacion de trabajo.
- RAG sobre documentos propios: la plantilla de documentos obliga al modelo a responder estrictamente con las fuentes incluidas en `<documents>`, util para consulta documental en entornos con datos sensibles que no pueden salir a la nube.
- Procesado de ficheros largos: 131.072 tokens permiten resumir contratos, informes tecnicos o transcripciones largas en una sola pasada con 4 bits de cuantizacion y consumo moderado de VRAM.
- Generacion de codigo asistida offline: el modelo puede ejecutarse en un portatil con GPU de 8-12 GB dentro de un IDE compatible con llama.cpp o LM Studio.
- Chatbot de atencion interna con politica de contexto: combinando documentos e instrucciones de sistema en una misma peticion, se pueden inyectar politicas internas y base de conocimiento por cada consulta.
- Prototipado de agentes sin coste de API: siempre que el modelo base mantenga las capacidades de function calling, la cuantizacion IQ4 permite construir prototipos de agentes multi-paso en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cuantizada etiqueta el repo con `eval-results`, pero no incluye valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: ~5,5 GB por el tamano del repositorio y del archivo GGUF `IQ4_NL`; con overhead de contexto (KV cache para 131.072 tokens) la demanda crece significativamente y no se proporcionan cifras concretas.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU consumer: el peso en 4 bits (en torno a 5 GB) cabe en GPUs consumer con 8 GB o mas (RTX 3060 Ti/4060 Ti/4070, Apple Silicon con 16 GB unificados), sin calculo de KV cache extenso.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / Cuantizacion | Notas |
|---|---|---|---|---|---|
| granite-4.1-8b-i1-GGUF (este) | 8,79 B | 131.072 | Apache 2.0 | GGUF IQ4_NL | Cuantizacion iMatrix con Q8_0 en salida/embedding |
| ibm-granite/granite-4.1-8b | 8,79 B | 131.072 | Apache 2.0 | Pesos originales (safetensors) | Modelo base sin cuantizar |
| Otras cuantizaciones GGUF de granite-4.1-8b | 8,79 B | 131.072 | Apache 2.0 | GGUF Q4/Q5/Q8 | No se dispone de datos de otras cuantizaciones en la informacion proporcionada |
| Modelos densos de ~8B en GGUF (p. ej. Llama 3.1 8B) | 8 B | 131.072 | Licencia propia | GGUF | Comparativa no disponible en los materiales proporcionados |

## Limitaciones y advertencias

- Al ser una cuantizacion `IQ4_NL`, existe degradacion de calidad frente al modelo base; no se aportan evaluaciones comparativas que cuantifiquen la caida.
- La informacion proporcionada no documenta sesgos del modelo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la plantilla de documentos ayuda a mitigarlo solo cuando se aportan fuentes.
- Ventana de contexto de 131.072 tokens: usar el maximo implica un KV cache considerable que puede exceder la VRAM disponible en hardware de consumo.
- Idiomas soportados: no especificados; conviene verificar el comportamiento en castellano antes de desplegar en produccion.
- Licencia Apache 2.0: permite uso comercial; debe conservarse el aviso de licencia y mencionar al modelo base de IBM.
- La model card cuantizada advierte que el contenido de la ficha original del modelo base debe consultarse en `ibm-granite/granite-4.1-8b` para detalles completos.
- Repositorio con 0 descargas y 0 likes en la fecha de la consulta; sin validacion comunitaria publica.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ggufvault/granite-4.1-8b-i1-GGUF
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-4.1-8b
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp (motor de cuantizacion y ejecucion): https://github.com/ggml-org/llama.cpp
