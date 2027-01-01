# ggufvault/VibeThinker-1.5B-GGUF

## Resumen

VibeThinker-1.5B-GGUF es la version cuantizada en formato GGUF de WeiboAI/VibeThinker-1.5B, un modelo de lenguaje de 1,78 mil millones de parametros orientado a razonamiento matematico, generacion de codigo y conversacion. La cuantizacion la publica el usuario ggufvault y esta pensada para ejecucion local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter.

El modelo base deriva de la linea Qwen2.5-Math-1.5B y conserva la arquitectura Qwen2ForCausalLM con una ventana de contexto de 131.072 tokens. El repositorio ofrece cuatro niveles de cuantizacion estatica K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) calibrados con un corpus hibrido de chat, tool calling, codigo y razonamiento en cadena de pensamiento, lo que permite desplegar el modelo en equipos de consumo con un equilibrio controlado entre tamano y fidelidad numerica.

Su relevancia actual radica en que reduce a unos pocos gigabytes un modelo especializado en matematicas y codigo con licencia MIT, facilitando su integracion en entornos de desarrollo, pipelines de CI/CD o asistentes locales donde la privacidad y el coste de inferencia son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2ForCausalLM, un transformer decoder-only con atencion causal estandar. Cuenta con 1.777.088.000 parametros y una ventana de contexto maxima de 131.072 tokens. La plantilla de chat es ChatML, heredada de WeiboAI/VibeThinker-1.5B, con tokens de parada `<|im_end|>` y `<|im_start|>`, y soporte para `--jinja` en llama.cpp.

Esta publicacion concreta es una cuantizacion estatica mediante llama.cpp, no un reentrenamiento. El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid, con mezcla de chat, tools, codigo y CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion detallada de su dataset original ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento matematico y resolucion de problemas paso a paso (etiquetas de pensamiento en cadena, con instruccion por defecto de razonar y colocar la respuesta final en `\boxed{}`).
- Generacion y asistencia en codigo, incluyendo snippets y problemas de programacion.
- Soporte de tool calling / function calling mediante bloques XML `<tool_call>` con argumentos en JSON.
- Soporte de razonamiento multi-paso y encadenamiento de llamadas a herramientas.
- Razonamiento de tipo GPQA (preguntas de nivel avanzado) segun los tags del repositorio.
- Capacidad de contexto largo (hasta 131.072 tokens) para conversaciones o documentos extensos.
- No dispone de vision, audio ni otras modalidades.

## Casos de uso

- Asistente local de matematicas: el modelo resuelve problemas paso a paso y devuelve la respuesta en `\boxed{}`, aprovechando su especializacion heredada de Qwen2.5-Math y su calibracion con gsm8k.
- Generacion de codigo en pipelines de CI/CD: su soporte de tool calling y ChatML permite integrarlo en scripts que generen parches, tests o explicaciones de errores sin salir del entorno.
- Tutor interactivo en ingles para estudiantes: gracias a su ventana de 128K puede mantener conversaciones largas con historial y ejercicios previos en contexto.
- Agente de herramientas en local: con el formato `<tool_call>` puede orquestar funciones (consulta de APIs, calculo, recuperacion de datos) en flujos multi-paso.
- Analisis de documentos tecnicos extensos: la ventana de 131.072 tokens permite cargar manuales o repositorios completos y realizar preguntas de razonamiento sobre ellos.
- Despliegue en portatiles o estaciones sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M caben en memoria RAM modesta y son ejecutables con Ollama o llama.cpp.
- Prototipado rapido con LM Studio u Open WebUI: la plantilla ChatML embebida y el formato GGUF facilitan pruebas de concepto sin infraestructura adicional.
- Evaluacion comparativa de cuantizaciones: al ofrecer cuatro niveles K-Quant, permite medir degradacion de calidad frente a tamano en tareas de matematicas y codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye dos imagenes de referencia del modelo base WeiboAI/VibeThinker-1.5B, pero sin valores textuales que puedan tabularse.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion (aproximada por tamano de pesos de 1,78B):
  - Q8_0: en torno a 2 GB de pesos; ~2,5-3 GB con overhead de contexto.
  - Q6_K: en torno a 1,6 GB; ~2-2,5 GB con contexto.
  - Q5_K_M: en torno a 1,4 GB; ~1,8-2,2 GB con contexto.
  - Q4_K_M: en torno a 1,2 GB; ~1,5-2 GB con contexto.
  - Con contexto de 128K completo, el coste de KV cache crece proporcionalmente y puede superar varios GB adicionales.
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en datacenter, A100 o H100 no son necesarias pero funcionan sin problema.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas; tambien en CPU con 8 GB de RAM para Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio tambien es compatible con transformers y endpoints compatibles.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/VibeThinker-1.5B-GGUF (este) | 1,78B | 128K | MIT | GGUF en HF | Cuantizaciones K-Quant de VibeThinker-1.5B |
| WeiboAI/VibeThinker-1.5B | 1,78B | 128K | MIT | Pesos originales en HF | Modelo base sin cuantizar |
| Qwen/Qwen2.5-Math-1.5B | 1,5B | 128K (linea Qwen2.5) | no disponible en esta ficha | Pesos originales en HF | Ancestro de la linea; especializado en matematicas |
| ggufvault/VibeThinker-1.5B-i1-GGUF | 1,78B | 128K | MIT | GGUF en HF | Variante con iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M) |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a modelos de 1,78B, especialmente en tareas de conocimiento factual o razonamiento largo.
- La cuantizacion introduce degradacion adicional frente al modelo base; las variantes Q4_K_M y Q5_K_M son las mas afectadas.
- Las imagenes de benchmarks del modelo base no aportan valores numericos verificables en esta ficha.
- Aunque la licencia es MIT, conviene revisar las condiciones del modelo base original (WeiboAI/VibeThinker-1.5B) y de su ancestro (Qwen2.5-Math-1.5B) para uso comercial derivado.
- La ventana de 128K no garantiza buen rendimiento efectivo en los extremos; el coste de KV cache a esa longitud puede ser prohibitivo en equipos de consumo.
- El prompt por defecto fuerza razonamiento paso a paso y salida en `\boxed{}`, lo que puede no ser deseable en aplicaciones conversacionales generales si no se ajusta la plantilla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/VibeThinker-1.5B-GGUF
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-1.5B
- Ancestro de la linea: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- Variante i1-GGUF: https://huggingface.co/ggufvault/VibeThinker-1.5B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion OpenHermes: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python Code Instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
