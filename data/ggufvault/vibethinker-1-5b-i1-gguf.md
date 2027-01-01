# ggufvault/VibeThinker-1.5B-i1-GGUF

## Resumen

VibeThinker-1.5B-i1-GGUF es la version cuantizada en formato GGUF del modelo WeiboAI/VibeThinker-1.5B, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 1,78 mil millones de parametros orientado a razonamiento matematico y generacion de codigo, con una ventana de contexto maxima de 131.072 tokens. La cuantizacion emplea el metodo iMatrix de ggufvault (perfil i1-GGUF) con proteccion de tensores de embedding y salida en Q8_0.

El modelo base deriva de la linea Qwen2.5-Math-1.5B de Qwen y utiliza la arquitectura Qwen2ForCausalLM. Esta pensado para ejecutarse localmente en entornos de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, lo que lo hace relevante para desarrolladores que necesitan un modelo compacto de razonamiento y codigo sin depender de infraestructura en la nube. La licencia MIT facilita su uso comercial.

El repositorio ocupa 3,5 GB e incluye cuantizaciones compactas no lineales (IQ4_NL, IQ4_XS, IQ3_M) calibradas con un corpus hibrido de chat, tool calling, codigo y cadena de pensamiento (bartowski_v6). Las versiones con cuantizacion K estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se distribuyen en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix, perfil i1-GGUF con proteccion Q8_0 en embedding y salida) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien disponible en safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2ForCausalLM, un transformer decoder-only de 1,78B de parametros con atencion causal estandar. El modelo base VibeThinker-1.5B procede de la linea Qwen2.5-Math-1.5B de Qwen, especializada en razonamiento matematico. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion i1-GGUF de ggufvault utiliza cuantizaciones no lineales compactas IQ* con proteccion de tensores criticos en Q8_0. La calibracion se realizo con el corpus bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada cubre chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. El formato de prompt es ChatML, con tokens de parada `<|im_end|>` e `<|im_start|>` y soporte de plantilla Jinja (`--jinja`) para tool calling mediante etiquetas `<tool_call>`.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento matematico paso a paso (el template por defecto solicita razonamiento y respuesta final en `\boxed{}`).
- Generacion de codigo, con especializacion heredada de la linea Qwen2.5-Math.
- Tool calling / function calling mediante etiquetas `<tool_call>` y firmas de funciones en XML.
- Razonamiento multi-paso orientado a tareas de matematicas y logica.
- Ventana de contexto de 131.072 tokens para conversaciones y documentos largos.
- Compatibilidad con runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No dispone de capacidades de vision, audio ni modo de pensamiento explicito (etiquetas think) segun la informacion disponible.

## Casos de uso

- Tutoria matematica automatizada: el modelo resuelve problemas paso a paso y entrega la respuesta en formato `\boxed{}`, adecuado para entornos educativos o asistentes de estudio locales.
- Asistente de programacion en el IDE: con 1,78B de parametros cabe en portatiles y puede integrarse mediante Ollama o llama.cpp para autocompletar y explicar fragmentos de codigo sin conexion.
- Procesamiento de documentos largos: la ventana de 128K tokens permite resumir o responder preguntas sobre contratos, informes o articulos extensos en una sola pasada.
- Agentes locales con tool calling: la plantilla ChatML con soporte de `<tool_call>` permite conectar el modelo a APIs o funciones locales en flujos de automatizacion.
- Generacion de problemas y soluciones de razonamiento para datasets sinteticos: util para crear pares pregunta-respuesta de matematicas y logica en pipelines de entrenamiento.
- Asistente de atencion al cliente en ingles: el contexto largo y el formato conversacional permiten mantener hilos multi-turno con historial extenso en despliegues de bajo coste.
- Prototipado en investigacion: al ser cuantizado y ligero, sirve para experimentar con tecnicas de prompting o evaluacion de razonamiento en hardware modesto.

## Benchmarks y rendimiento

La model card del repositorio cuantizado incluye dos imagenes de la model card del modelo base WeiboAI/VibeThinker-1.5B con figuras de referencia previas a la cuantizacion, pero no se proporcionan valores numericos de benchmarks en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB con IQ4_NL/IQ4_XS, y en torno a 1,5-2,0 GB con cuantizaciones Q8_0 o ventanas de contexto muy amplias.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sobradamente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM, e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con la plantilla Jinja (`--jinja`).
- Latencia y throughput estimados: no disponible en la informacion proporcionada; al tratarse de 1,78B de parametros se espera una generacion fluida incluso en hardware modesto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| VibeThinker-1.5B-i1-GGUF | 1,78B | 131.072 | MIT | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Hugging Face, llama.cpp, Ollama, LM Studio |
| Qwen2.5-Math-1.5B | 1,5B | 32.768 (segun documentacion publica de Qwen) | no disponible en la informacion proporcionada | safetensors, GGUF | Hugging Face |
| VibeThinker-1.5B-GGUF (K-quants) | 1,78B | 131.072 | MIT | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face, llama.cpp, Ollama, LM Studio |

La comparativa de rendimiento entre estas variantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo entrenado principalmente en ingles; el soporte multilingue no esta garantizado y la model card declara solo el idioma en.
- Riesgo de alucinacion inherente a modelos de 1,78B de parametros, especialmente en tareas abiertas o fuera de su dominio de matematicas y codigo.
- La cuantizacion IQ3_M puede degradar la precision en tareas de razonamiento sensibles; se recomienda IQ4_NL o IQ4_XS para uso en produccion.
- La model card no documenta sesgos conocidos, pero al derivar de Qwen2.5-Math-1.5B cabe esperar sesgos similares a los de la familia Qwen.
- Aunque la licencia es MIT y permite uso comercial, el modelo base y sus derivados deben verificarse frente a las condiciones de la licencia del modelo upstream Qwen2.5-Math-1.5B antes de su uso en produccion.
- La ventana de 131.072 tokens es el maximo declarado; el rendimiento real con contextos muy largos puede degradarse y no se proporcionan capacidades de vision, audio ni modo de pensamiento.
- Para tool calling es necesario usar el runtime con soporte de plantilla Jinja (`--jinja`) y la plantilla ChatML incluida en el GGUF.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/ggufvault/VibeThinker-1.5B-i1-GGUF
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-1.5B
- Cuantizaciones K estandar: https://huggingface.co/ggufvault/VibeThinker-1.5B-GGUF
- Linea upstream Qwen2.5-Math-1.5B: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
