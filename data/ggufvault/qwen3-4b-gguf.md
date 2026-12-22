# ggufvault/Qwen3-4B-GGUF

## Resumen

Qwen3-4B-GGUF es la versión cuantizada en formato GGUF del modelo Qwen3-4B, desarrollado por el equipo Qwen de Alibaba y redistribuido en cuantizaciones estáticas K-Quant por el usuario ggufvault. Se trata de un modelo de lenguaje causal de 4.022 millones de parámetros con arquitectura Qwen3ForCausalLM, pensado para generación de texto conversacional y despliegue local en entornos con recursos limitados.

El modelo base Qwen3-4B pertenece a la familia Qwen3, que incorpora modo de razonamiento (etiquetas think), soporte de tool calling mediante plantilla ChatML y una ventana de contexto de 40.960 tokens. Esta versión GGUF facilita su ejecución en llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de GPU de gama alta, manteniendo la licencia Apache 2.0 del modelo original.

Su relevancia actual radica en que permite ejecutar un modelo de 4B con contexto de 40K y capacidades de razonamiento y function calling en hardware de consumo, algo que amplía el abanico de aplicaciones locales de agentes y asistentes sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); variantes iMatrix en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3ForCausalLM, un transformer causal decoder-only de 4,02B parámetros. La model card no detalla la composición del dataset de entrenamiento del modelo base ni si hubo fases de RLHF o DPO; únicamente se indica que la cuantización se realizó con llama.cpp mediante K-Quants estáticos y que la calibración usó el corpus bartowski_v6, una mezcla de Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, orientada a chat multi-turno, tool calling, matemáticas con cadena de pensamiento y código.

La plantilla de chat es ChatML con soporte de razonamiento (etiquetas think) y de function calling mediante bloques XML `<tool_call>` y `<tools>`, con tokens de parada `<|im_end|>` y `<|im_start|>`. Los valores de muestreo por defecto son temperature=0.6, top_p=0.95 y top_k=20.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento con etiquetas think (thinking-ready).
- Soporte de tool calling / function calling mediante JSON dentro de etiquetas XML.
- Razonamiento matemático y de cadena de pensamiento (el corpus de calibración incluye GSM8K).
- Generación de código (el corpus incluye instrucciones de Python).
- Ventana de contexto de 40.960 tokens para conversaciones y documentos largos.
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en escritorio: ejecutar el modelo con Ollama o LM Studio en un portátil con GPU de consumo para conversaciones multi-turno con contexto de hasta 40K tokens, sin enviar datos a la nube.
- Agente con tool calling en local: integrar el modelo en un pipeline que invoque funciones mediante el formato `<tool_call>` para automatizar tareas como consultas a bases de datos o llamadas a APIs internas.
- Generación de código asistida en IDE: usar la cuantización Q5_K_M o Q6_K como backend local de autocompletado y explicación de código Python, aprovechando el entrenamiento de calibración con instrucciones de código.
- Razonamiento matemático paso a paso: emplear el modo think para resolver problemas de aritmética y álgebra en entornos educativos o de validación, con la ventaja de trazabilidad del razonamiento.
- Procesamiento de documentos largos: resumir o extraer información de textos de hasta 40K tokens en pipelines de análisis documental offline.
- Chatbot de atención interna: desplegar en Open WebUI o Jan para equipos que necesitan un asistente privado con licencia Apache 2.0 y sin coste por token.
- Prototipado de agentes multi-paso: usar el modelo como planificador en entornos de investigación con llama.cpp, aprovechando el soporte de tool responses en la plantilla Jinja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB en Q4_K_M, 5,5 GB en Q5_K_M, 6,5 GB en Q6_K y 8,5 GB en Q8_0 (estimación a partir de 4,02B parámetros; el repo ocupa 9,0 GB en total).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput; también funciona en CPU con llama.cpp.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más usando Q4_K_M o Q5_K_M; Q8_0 requiere alrededor de 10 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo TGI/vLLM para GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-GGUF (este) | 4,02B | 40.960 | Apache 2.0 | GGUF | Cuantizaciones K-Quant estáticas |
| Qwen/Qwen3-4B (base) | 4,02B | 40.960 | Apache 2.0 | safetensors | Pesos originales sin cuantizar |
| ggufvault/Qwen3-4B-i1-GGUF | 4,02B | 40.960 | Apache 2.0 | GGUF | Variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M |

No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del modelo base Qwen3-4B.
- Riesgo de alucinación: presente como en cualquier LLM de 4B; el modo de razonamiento puede mitigarlo parcialmente pero no lo elimina.
- Limitaciones de contexto o idioma: contexto máximo de 40.960 tokens; los idiomas soportados no están documentados en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base Qwen3-4B.
- Caveats para producción: las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de precisión frente a los pesos originales; para tareas sensibles se recomienda Q6_K o Q8_0. El repositorio tiene 0 descargas y 1 like, por lo que su validación comunitaria es mínima; se recomienda contrastar con el modelo base oficial antes de desplegar en producción.
- La calibración se realizó con un corpus concreto (bartowski_v6); el rendimiento puede variar en dominios alejados de chat, código y matemáticas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variantes iMatrix: https://huggingface.co/ggufvault/Qwen3-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
