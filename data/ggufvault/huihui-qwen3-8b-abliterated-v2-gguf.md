# ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF

## Resumen

Huihui-Qwen3-8B-abliterated-v2-GGUF es la version cuantizada en formato GGUF del modelo huihui-ai/Huihui-Qwen3-8B-abliterated-v2, un derivado "abliterated" (sin las direcciones de rechazo aplicadas mediante la tecnica de abliteration) de Qwen/Qwen3-8B. La publica el usuario ggufvault, que se limita a convertir los pesos originales a cuantizaciones estaticas K-Quant mediante llama.cpp para su uso en entornos locales.

El modelo conserva la arquitectura Qwen3ForCausalLM con 8.190.735.360 parametros y una ventana de contexto maxima de 40.960 tokens. Se distribuye en cuatro cuantizaciones (Q8_0, Q6_K, Q5_K_M y Q4_K_M) y esta pensado para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de datacenter.

Su relevancia radica en que ofrece un modelo conversacional de 8B con plantilla ChatML "thinking-ready", soporte de tool calling y sin los filtros de rechazo del modelo original, bajo licencia Apache 2.0, lo que facilita su despliegue en entornos de investigacion y pruebas de robustez donde se necesita evaluar el comportamiento del modelo sin capas de censura adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 8.190.735.360 (~8,19B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors en huihui-ai/Huihui-Qwen3-8B-abliterated-v2) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer decoder-only denso de 8,19B parametros con atencion causal estandar y una ventana de contexto de 40.960 tokens. La variante "abliterated-v2" de huihui-ai se obtiene aplicando abliteration sobre el modelo Qwen3-8B original: una tecnica que identifica y elimina las direcciones de activacion asociadas al rechazo, de modo que el modelo deja de negarse a responder a ciertas peticiones sin necesidad de reentrenamiento completo. La version v2 indica una segunda iteracion del proceso de abliteration.

Esta ficha corresponde unicamente a la conversion a GGUF realizada por ggufvault con llama.cpp. La calibracion de las cuantizaciones K-Quant usa el corpus "bartowski_v6 - GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (~20.480 tokens de calibracion). No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo original Qwen3-8B ni sobre si hubo fases de RLHF o DPO en su construccion, mas alla de lo que publique el autor original.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML (Qwen / thinking-ready).
- Razonamiento con modo "thinking": la plantilla Jinja2 incrustada reconoce y separa contenido de razonamiento mediante etiquetas think.
- Soporte de tool calling / function calling mediante etiquetas XML `<tool_call>` y `<tools>`, con esquema JSON para argumentos.
- Razonamiento multi-paso con herramientas (el template gestiona respuestas `<tool_response>` y encadena llamadas).
- Generacion de codigo y resolucion de problemas matematicos (el corpus de calibracion incluye GSM8K y Python Code Instructions).
- Capacidades multilingues: no disponibles en la informacion proporcionada (heredadas de Qwen3-8B, pero sin detalle en esta ficha).
- Comportamiento "uncensored": al estar abliterated, no aplica las capas de rechazo del modelo original.
- Parametros de muestreo recomendados por el autor: temperature=0.6, top_p=0.95, top_k=20.
- Tokens de parada: `<|im_end|>` y `<|im_start|>`.

## Casos de uso

- Asistente conversacional local sin conexion: el modelo puede ejecutarse en Ollama o LM Studio con cuantizacion Q4_K_M o Q5_K_M en equipos de consumo, gestionando conversaciones multi-turno con hasta 40.960 tokens de contexto gracias a su ventana amplia.
- Investigacion sobre seguridad y robustez de LLM: al estar abliterated, permite estudiar el comportamiento del modelo sin filtros de rechazo, evaluar sesgos residuales y comparar respuestas frente a Qwen3-8B original en tareas de red teaming.
- Generacion de codigo en pipelines locales: el soporte de tool calling y la calibracion con Python Code Instructions lo hacen adecuado para asistentes de codigo integrados en editores o scripts CLI que invocan herramientas externas.
- Automatizacion de agentes multi-paso: la plantilla ChatML con soporte de `<tools>` y `<tool_response>` permite construir agentes que encadenan llamadas a funciones (busqueda, calculo, acceso a ficheros) en entornos con poca VRAM.
- Prototipado de chatbots con requisitos de contenido permisivo: para casos donde el equipo necesita un modelo que no bloquee respuestas en dominios sensibles (ficcion, analisis de seguridad, contenido para adultos) y se ejecuta en hardware propio.
- Evaluacion de cuantizaciones: al ofrecer Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo modelo, sirve para medir la degradacion de calidad frente a tamano en tareas de chat, codigo y matematicas.
- Educacion e investigacion academica: la licencia Apache 2.0 y el formato GGUF permiten su uso en aulas y laboratorios sin coste de licencia ni infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente describe el corpus de calibracion de las cuantizaciones y los parametros de muestreo, sin cifras de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia (8,19B parametros, solo pesos):
  - Q8_0: ~8,7 GB
  - Q6_K: ~6,7 GB
  - Q5_K_M: ~5,8 GB
  - Q4_K_M: ~4,9 GB
  - A estas cifras hay que sumar el espacio de contexto KV cache, que crece con la longitud de contexto (hasta 40.960 tokens).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M o Q5_K_M con contexto moderado; 12-16 GB para Q6_K o Q8_0 con contexto largo; A100/H100 no son necesarias pero permiten contexto completo y mayor throughput.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y GPUs AMD equivalentes con 8-16 GB de VRAM. En GPUs de 8 GB conviene usar Q4_K_M y limitar el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card). El repo incluye plantilla Jinja2 lista para `--jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Huihui-Qwen3-8B-abliterated-v2-GGUF (este) | 8,19B | 40.960 | Apache 2.0 | GGUF cuantizado, abliterated, tool calling |
| Qwen/Qwen3-8B | 8,19B | 40.960 (hasta 131.072 en variantes) | Apache 2.0 | Modelo original con filtros de rechazo |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8,19B | 40.960 | Apache 2.0 | Pesos safetensors sin cuantizar, mismo origen |
| Llama 3.1 8B Instruct | 8,03B | 131.072 | Llama 3.1 Community License | Alternativa popular, con restricciones de uso comercial |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para cuantificar diferencias de rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Al ser un modelo abliterated, no aplica capas de rechazo: puede generar contenido sensible, ofensivo o inseguro segun el prompt. No es adecuado para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion inherente a modelos de 8B; la cuantizacion Q4_K_M puede incrementar ligeramente la degradacion en tareas de razonamiento y codigo frente a Q8_0.
- La ventana de contexto es de 40.960 tokens; no se indica en esta ficha si soporta extensiones mayores.
- Los idiomas soportados no se detallan en la informacion proporcionada; aunque Qwen3-8B es multilingue, no hay confirmacion especifica para esta variante.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las obligaciones de atribucion y las politicas del modelo base Qwen3-8B.
- La plantilla de chat usa etiquetas think para el modo de razonamiento; el cliente debe soportarlas correctamente para evitar fugas de contenido de razonamiento en la respuesta final.
- Al ser una cuantizacion estatica K-Quant de llama.cpp, no se garantiza paridad numerica exacta con los pesos safetensors originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF
- Modelo base (safetensors): https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo original: https://huggingface.co/Qwen/Qwen3-8B
- Repo de cuantizaciones iQuant: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
