# ggufvault/Qwen3-4B-Instruct-2507-GGUF

## Resumen

Qwen3-4B-Instruct-2507-GGUF es la version cuantizada en formato GGUF del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 4.022.468.096 parametros (aproximadamente 4,02B) con arquitectura Qwen3ForCausalLM y una ventana de contexto maxima de 262.144 tokens, orientado a conversacion y con soporte nativo de ChatML.

La ficha resulta relevante porque ofrece el modelo en cuantizaciones K-Quants estaticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, lo que permite ejecutarlo en local con Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de gama alta. El repositorio ocupa 13,3 GB e incluye resultados de evaluacion y plantilla de chat Jinja2 embebida en el tokenizer.

La licencia es Apache 2.0, lo que facilita el uso comercial. El modelo base fue publicado por Qwen y esta cuantizacion se distribuye como derivado con relacion `quantized`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticas); variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); etiquetado tambien como biblioteca transformers |
| Plantilla de chat | ChatML (Jinja2 embebida en `tokenizer.chat_template`, 2.630 caracteres) |
| Tokens de parada / EOS | `<|im_end|>`, `<|im_start|>` |
| Parametros de muestreo por defecto | temperature=0,7, top_p=0,8, top_k=20 |
| Corpus de calibracion | bartowski_v6 (mezcla chat + tool + code + CoT), --chunks 40, --chunk 512 (~20.480 tokens) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer causal decoder-only de 4,02B parametros. La ventana de contexto alcanza los 262.144 tokens, lo que permite manejar entradas muy extensas en tareas de recuperacion o conversaciones largas. La plantilla de chat es ChatML, con soporte de llamada a herramientas mediante etiquetas XML `<tool_call>` y `<tool_response>`, y una plantilla Jinja2 embebida en el tokenizer que permite usar `--jinja` en llama.cpp.

No se dispone de informacion detallada sobre el entrenamiento del modelo base en la documentacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF o DPO). Respecto a la cuantizacion, se genero mediante K-Quants estaticas de llama.cpp con un corpus de calibracion hibrido denominado bartowski_v6, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, con el proposito de cubrir chat multi-turno, tool calling, razonamiento matematico y codigo. El proceso empleo `--chunks 40` y `--chunk 512`, unos 20.480 tokens de calibracion.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Soporte nativo de tool calling / function calling mediante etiquetas XML `<tool_call>` y `<tool_response>`.
- Capacidades de razonamiento y matematicas potenciadas por el entrenamiento del modelo base (el corpus de calibracion incluye GSM8K).
- Generacion de codigo, con calibracion especifica sobre instrucciones de Python.
- Ventana de contexto larga de 262.144 tokens, adecuada para documentos extensos.
- Compatibilidad con las principales herramientas de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- Compatibilidad con endpoints (`endpoints_compatible`) para despliegue como API.
- Capacidades multilingues: no disponibles en la informacion.
- Modo de vision, audio o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en el portatil o equipo de escritorio del usuario usando Ollama o LM Studio, sin enviar datos a servidores externos y aprovechando la licencia Apache 2.0.
- Analisis de documentos largos: con 262.144 tokens de contexto, puede procesar contratos, informes o libros completos en una sola pasada, resumiendo o respondiendo preguntas sobre el contenido.
- Agentes con tool calling: la plantilla ChatML con soporte de `<tool_call>` permite construir agentes que invocan funciones externas (APIs, bases de datos) y encadenan varios pasos.
- Generacion y revision de codigo en pipelines de desarrollo: su calibracion con instrucciones de Python y su licencia permisiva lo hacen util para asistentes de programacion integrados en entornos locales.
- Atencion al cliente automatizada en entornos privados: para empresas que necesitan un chatbot desplegable en su propia infraestructura y con requisitos de soberania de datos.
- Prototipado rapido de aplicaciones de IA generativa: al caber en GPU de consumo, sirve para validar prompts y flujos de agentes antes de escalar a modelos mayores.
- Educacion y tutoria matematica: el modelo base ha sido entrenado con datos de razonamiento (GSM8K en la calibracion), lo que lo hace util como apoyo en ejercicios y explicaciones paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, pero no se han proporcionado tablas con valores de MMLU, HumanEval, GSM8K u otros en la documentacion accesible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB para Q8_0; unos 3,5 GB para Q6_K; unos 3 GB para Q5_K_M; unos 2,5-3 GB para Q4_K_M. El repositorio completo ocupa 13,3 GB porque contiene todas las cuantizaciones.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM permite ejecutar Q8_0 con holgura; GPUs de gama alta como A100, H100 o RTX 4090 permiten mayor paralelismo y contexto.
- GPU de consumo: cabe en tarjetas como RTX 4060 Ti, RTX 4070, RTX 3060 (con Q4_K_M o Q5_K_M) e incluso en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y cualquier runtime compatible con GGUF. Tambien puede servirse como endpoint compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran de la cuantizacion, la GPU y la longitud de la entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Rendimiento / disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-GGUF (este) | ~4,02B | 262.144 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | apache-2.0 | Disponible en Hugging Face (2.394 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4,02B | 262.144 | safetensors (original) | apache-2.0 | Disponible en Hugging Face; requiere transformers o vLLM |
| ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF (iQuants) | ~4,02B | 262.144 | GGUF IQ4_NL, IQ4_XS, IQ3_M, etc. | apache-2.0 (hereda base) | Disponible en Hugging Face; cuantizaciones mas agresivas |
| Otros modelos 4B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

Los datos de rendimiento y de otros modelos comparables de 4B publicados por otros autores no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo entrenado con datos web genericos, es esperable que reproduzca sesgos similares a los de otros LLM de su clase.
- Riesgo de alucinacion: no se han reportado metricas especificas; como todo LLM de 4B, puede inventar datos, citas o codigo, por lo que se recomienda verificacion humana en entornos de produccion.
- Limitaciones de idioma: la lista de idiomas no esta disponible en la model card, por lo que no se puede garantizar un rendimiento uniforme mas alla del ingles.
- Restricciones de licencia: la licencia es Apache 2.0, que permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; aun asi, conviene revisar la licencia del modelo base y de los datos de entrenamiento.
- Calidad de cuantizacion: las K-Quants estaticas son un compromiso entre tamano y precision; Q4_K_M puede degradar tareas sensibles como razonamiento matematico o tool calling comparado con Q8_0.
- Contexto muy largo: 262.144 tokens es el maximo nominal; el rendimiento practico en contextos cercanos al limite depende del runtime y de la memoria disponible.
- Plantilla de chat: es imprescindible respetar ChatML y los tokens de parada (`<|im_end|>`, `<|im_start|>`), ademas de activar `--jinja` en llama.cpp para aprovechar la plantilla embebida.
- Formato GGUF: no es directamente compatible con librerias de entrenamiento como PyTorch/transformers sin conversion previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de variantes iQuants: https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
