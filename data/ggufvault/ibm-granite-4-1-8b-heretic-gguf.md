# ggufvault/IBM-granite-4.1-8b-heretic-GGUF

## Resumen

IBM-granite-4.1-8b-heretic-GGUF es la version cuantizada en formato GGUF del modelo heretic-org/IBM-granite-4.1-8b-heretic, una variante "abliterated" o sin censura del modelo base ibm-granite/granite-4.1-8b de IBM. La cuantizacion la ha realizado ggufvault, un tercero especializado en publicar conversiones GGUF para inferencia local. El modelo tiene 8.380.551.168 parametros (8,38B) y una ventana de contexto maxima de 131.072 tokens (128K), con arquitectura GraniteForCausalLM.

El modelo original de IBM es un transformer causal denso (sin Mixture of Experts) orientado a generacion de texto y conversacion. La variante heretic reduce drasticamente las negativas del modelo (5 de 416 frente a 409 de 416 del original segun la model card) a costa de una divergencia KL de 0,0285. Es relevante ahora porque permite ejecutar localmente en GPUs de consumo un modelo de 8,38B con contexto de 128K, tool calling via plantilla Jinja y funcionamiento en Ollama, llama.cpp y LM Studio.

El repositorio ofrece cuantizaciones estaticas K-Quant en cuatro niveles (Q8_0, Q6_K, Q5_K_M, Q4_K_M) y ocupa 27,3 GB en total. La licencia es Apache 2.0, lo que permite uso comercial. No hay informacion disponible sobre los idiomas soportados en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal denso) |
| Parametros totales | 8.380.551.168 (8,38B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant via llama.cpp); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es GraniteForCausalLM, un transformer causal denso con 8,38B parametros y ventana de contexto de 131.072 tokens. El modelo es una conversion GGUF mediante K-Quant estatico de llama.cpp del modelo heretic-org/IBM-granite-4.1-8b-heretic, que a su vez deriva de ibm-granite/granite-4.1-8b. La variante heretic es un modelo "abliterated" o decensored, una tecnica que interviene las direcciones de rechazo en los pesos para eliminar respuestas negativas. La model card del modelo base indica 5 negativas de 416 frente a 409 de 416 del original, y una divergencia KL de 0,0285 respecto al modelo de IBM.

El proceso de cuantizacion usa un corpus de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La mezcla es estratificada y combina conversacion multi-turno, llamadas a funciones, razonamiento matematico de cadena de pensamiento y codigo. No se han publicado en la informacion disponible detalles sobre el dataset de entrenamiento del modelo original, si hubo RLHF o DPO, ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto y conversacion multi-turno en modelos de chat.
- Tool calling y function calling mediante plantilla Jinja2 con etiquetas XML `<tools>` y `<tool_call>`.
- Uso de documentos proporcionados en contexto con etiquetas `<documents>`.
- Razonamiento matematico de cadena de pensamiento (el corpus de calibracion incluye gsm8k).
- Generacion de codigo (el corpus de calibracion incluye instrucciones de Python).
- Contexto largo de 131.072 tokens para resumen y analisis de documentos extensos.
- Respuestas sin negativas excesivas por la tecnica abliterated (5/416 negativas frente a 409/416).
- Compatible con endpoints, llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades de vision, audio o modo thinking: no disponibles.

## Casos de uso

- **Asistente conversacional local sin restricciones de censura**: el modelo permite desplegar en Ollama o LM Studio un asistente que no rechaza peticiones legitimas que otros modelos censurados suelen bloquear; util para evaluacion de seguridad y red team.
- **Analisis de documentos extensos**: con 131.072 tokens de contexto se pueden resumir contratos, informes o codebases completos sin trocear, pasando los documentos en la plantilla `<documents>`.
- **Agentes con function calling**: la plantilla Jinja embebida define el protocolo `<tool_call>` con JSON, lo que permite integrar el modelo en pipelines de agentes que llaman a APIs externas.
- **Generacion de codigo en local**: el corpus de calibracion incluye instrucciones de Python; apropiado para autocompletado y generacion de scripts en entornos sin acceso a la nube.
- **Chatbot interno para empresas**: la licencia Apache 2.0 permite uso comercial sin restricciones, y la ejecucion en una GPU consumer evita costes de API.
- **Razonamiento matematico y resolucion de problemas paso a paso**: el modelo fue calibrado con gsm8k, lo que favorece respuestas con cadena de pensamiento para problemas aritmeticos.
- **Generacion de datos sinteticos**: al eliminar gran parte de los rechazos, se puede usar el modelo para producir datasets de conversacion sin filtros.
- **Prototipado de aplicaciones RAG**: la ventana de 128K y el soporte de `<documents>` facilitan pruebas de retrieval augmented generation antes de pasar a produccion.

## Benchmarks y rendimiento

La model card solo recoge dos metricas del modelo base before quantization, comparadas con el modelo original de IBM:

| Metrica | Este modelo (heretic) | Original (ibm-granite/granite-4.1-8b) |
|---|---|---|
| Divergencia KL | 0,0285 | 0 (por definicion) |
| Negativas | 5/416 | 409/416 |

No se han publicado resultados de benchmarks sobre MMLU, HumanEval, GSM8K ni otros en la informacion disponible.

## Requisitos de hardware

- **Q8_0**: aproximadamente 8,9 GB de VRAM estimada (8,38B x 8 bits x 1,06).
- **Q6_K**: aproximadamente 6,7 GB de VRAM estimada.
- **Q5_K_M**: aproximadamente 5,7 GB de VRAM estimada.
- **Q4_K_M**: aproximadamente 4,9 GB de VRAM estimada.
- **GPUs recomendadas**: para Q8_0, una RTX 3090/4090 (24 GB) o A/H100 para contexto completo; para Q4_K_M cabe en GPUs de 8 GB como RTX 3060 Ti, RTX 4060 o incluso Apple Silicon de 16 GB de memoria unificada.
- **Contexto completo de 128K**: requiere KV cache adicional; con 128K tokens en un modelo denso de 8,38B la memoria asociada al KV cache es significativa y puede exigir GPUs de 24 GB o mas segun la cuantizacion.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y endpoints compatibles.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Variante sin censura | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/IBM-granite-4.1-8b-heretic-GGUF | 8,38B | 128K | Apache 2.0 | Si (heretic) | GGUF, 772 descargas |
| ibm-granite/granite-4.1-8b | ~8B | 128K (segun modelo base) | Apache 2.0 | No | safetensors |
| heretic-org/IBM-granite-4.1-8b-heretic | 8,38B | 128K | Apache 2.0 | Si | safetensors, no cuantizado |
| ggufvault/IBM-granite-4.1-8b-heretic-i1-GGUF | 8,38B | 128K | Apache 2.0 | Si | GGUF con iQuants (IQ4_NL, IQ4_XS, IQ3_M) |

No se dispone en la informacion proporcionada de datos de rendimiento comparative (MMLU, HumanEval) frente a otros modelos de 8B como Llama 3.1 8B o Qwen 2.5 7B, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- La variante heretic es un modelo abliterated: eliminar los rechazos puede producir respuestas inapropiadas o poco seguras en dominios sensibles; no se recomienda en produccion sin filtros adicionales.
- La divergencia KL de 0,0285 respecto al original indica cambios en la distribucion de salida; puede haber degradacion en tareas especificas no evaluadas.
- No hay datos publicados de sesgos conocidos, idiomas soportados ni benchmarking tecnico (MMLU, HumanEval, GSM8K) en la informacion disponible.
- Riesgo de alucinacion no cuantificado; el modelo es de generacion de texto y no dispone de mecanismo de verificacion.
- Al ser una cuantizacion K-Quant, los niveles Q4_K_M y Q5_K_M pueden introducir perdidas de precision frente a Q8_0; conviene validar en la tarea concreta.
- La ventana de 131.072 tokens es la maxima declarada, pero el rendimiento efectivo con el contexto saturado no esta medido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base heretic debe cumplir ademas las condiciones de su autor original.
- La plantilla de chat requiere `--jinja` en llama.cpp; sin esta bandera el formato de tool calling no funciona correctamente.
- El modelo lo ha cuantizado ggufvault (tercero) y no IBM; la responsabilidad sobre la calidad de la conversion recae en el cuantizador.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/IBM-granite-4.1-8b-heretic-GGUF
- Modelo base heretic: https://huggingface.co/heretic-org/IBM-granite-4.1-8b-heretic
- Modelo original de IBM: https://huggingface.co/ibm-granite/granite-4.1-8b
- Repositorio i1-GGUF con iQuants: https://huggingface.co/ggufvault/IBM-granite-4.1-8b-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
