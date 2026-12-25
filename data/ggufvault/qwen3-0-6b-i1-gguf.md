# ggufvault/Qwen3-0.6B-i1-GGUF

## Resumen

Qwen3-0.6B-i1-GGUF es una recopilación de pesos cuantizados en formato GGUF del modelo Qwen/Qwen3-0.6B, publicada por el usuario ggufvault bajo el perfil de cuantización "i1" con calibración mediante iMatrix y cuantización no lineal IQ4_XS. El modelo base pertenece a la familia Qwen3 de Alibaba, con 752 millones de parámetros y una arquitectura transformer causal (`Qwen3ForCausalLM`) optimizada para generación de texto conversacional.

La relevancia de esta versión radica en su reducido tamaño (el repositorio ocupa 0,6 GB) y en que está preparada para ejecutarse en entornos locales mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU dedicada. El modelo soporta una ventana de contexto de 40.960 tokens, plantilla de chat ChatML con etiquetas think para modo razonamiento, y llamadas a herramientas mediante tool calling.

Esta ficha describe tanto el modelo base Qwen3-0.6B como las particularidades de esta cuantización GGUF concreta, incluyendo la protección de tensores de salida y embeddings en Q8_0 y la metodología de calibración aplicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (`Qwen3ForCausalLM`) |
| Parámetros totales | 751.632.384 (≈752M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantización | IQ4_XS (con capa de protección Q8_0 en tensores de salida y embeddings) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye `tokenizer.chat_template` embebido) |

## Arquitectura y entrenamiento

El modelo base Qwen3-0.6B emplea la arquitectura `Qwen3ForCausalLM`, un transformer causal estándar de 0,6B parámetros. La versión distribuida en este repositorio ha sido cuantizada sobre el modelo público Qwen/Qwen3-0.6B, que a su vez deriva del modelo preentrenado Qwen3-0.6B-Base.

Esta cuantización concreta se ha generado con llama.cpp usando el método iMatrix (`kaggle_27b_q8` como perfil de protección de tensores) y una cuantización no lineal IQ4_XS. El corpus de calibración es GGUFVault v6 Hybrid, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir de forma estratificada chatting multi-turno, tool calling, razonamiento matemático de tipo chain-of-thought y fragmentos de código. No se dispone de información sobre el proceso de entrenamiento original del modelo base (número de tokens, composición del dataset ni si hubo RLHF/DPO) a partir de la información proporcionada.

La plantilla de chat del modelo es ChatML con soporte para razonamiento (etiquetas think) y para tool calling, codificada en Jinja2 dentro del propio GGUF. Los tokens EOS/stop son `<|im_end|>` y `<|im_start|>`. La configuración de generación original indica `temperature=0.6`, `top_p=0.95` y `top_k=20`.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo de 40.960 tokens.
- Modo de razonamiento con etiquetas think (thinking-ready) integradas en la plantilla de chat.
- Tool calling / function calling con el esquema XML `<tool_call>` y soporte de múltiples pasos (`multi_step_tool`).
- Generación de código, matemáticas y razonamiento chain-of-thought, reforzada por la calibración con gsm8k y python_code_instructions.
- Compatibilidad directa con entornos de despliegue local: Ollama, llama.cpp, LM Studio, Jan y Open WebUI.
- Plantilla de chat ChatML compatible con el flag `--jinja` de llama.cpp.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en portátil o escritorio: con 0,6 GB de pesos cuantizados, puede ejecutarse en CPU con llama.cpp u Ollama y mantener conversaciones con contexto de hasta 40.960 tokens, adecuado para uso offline sin GPU.
- Prototipado rápido de agentes con tool calling: la plantilla incluye esquemas `<tools>` y `<tool_call>` con soporte multi-paso, lo que permite integrar el modelo en un bucle de herramientas en local antes de pasar a modelos mayores.
- Generación asistida de código en editores locales (LM Studio, Jan): los fragmentos de código de la calibración cubren instrucciones Python, útil para autocompletado y refactorización en un flujo de trabajo personal.
- Tutoría educativa de matemáticas de niveles escolares: el corpus gsm8k utilizado en la calibración ayuda a mantener la coherencia de razonamientos paso a paso en problemas aritméticos.
- Microservicio de generación de texto para pruebas y CI: al ser un GGUF compacto con licencia Apache 2.0, puede servirse desde un contenedor ligero para tests de integración de prompts y plantillas.
- Chat de soporte en entornos con restricciones de privacidad: al ejecutarse completamente en local, permite procesar consultas sensibles sin enviar datos a servicios externos.
- Base para experimentos de investigación sobre cuantización: el repositorio documenta la metodología iMatrix usada, lo que permite comparar la calidad de IQ4_XS frente a K-Quants estándar del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe el corpus de calibración (GGUFVault v6 Hybrid) y los parámetros de protección de tensores, pero no incluye métricas cuantitativas de evaluación (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el archivo GGUF de 0,6 GB; en inferencia real puede requerir entre 1 y 2 GB de RAM/VRAM totales incluyendo overhead de contexto.
- Cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 e incluso en GPUs integradas modestas si se reduce la longitud de contexto.
- También puede ejecutarse únicamente en CPU con llama.cpp, dado el tamaño reducido de los pesos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos mencionados por el autor) y servidores compatibles con la API de endpoints GGUF (`endpoints_compatible` como tag del Hub).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen3-0.6B-i1-GGUF (este) | 752M | 40.960 | Apache 2.0 | GGUF, IQ4_XS | Sin benchmarks publicados en la ficha |
| Qwen/Qwen3-0.6B (original) | 752M | 40.960 | Apache 2.0 | Transformers, safetensors | Sin datos en la información proporcionada |
| ggufvault/Qwen3-0.6B-GGUF (K-Quants) | 752M | 40.960 | Apache 2.0 | GGUF, Q8_0/Q6_K/Q5_K_M/Q4_K_M | Sin datos en la información proporcionada |
| Otros 0.6B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa más directa disponible en la propia documentación es la del repositorio hermano ggufvault/Qwen3-0.6B-GGUF, que ofrece cuantizaciones estándar K-Quants en lugar de IQ4_XS con calibración iMatrix. No se aportan datos de calidad diferencial entre ambos.

## Limitaciones y advertencias

- Modelo de 752M parámetros: la capacidad de razonamiento complejo, seguimiento de instrucciones y conocimiento factual está limitada frente a modelos de mayor tamaño; riesgo elevado de alucinación en dominios especializados.
- La cuantización IQ4_XS introduce pérdida de precisión respecto a los pesos originales; aunque el calibrado protege tensores críticos con Q8_0, no hay benchmarks que cuantifiquen la degradación.
- La model card no especifica los idiomas soportados, por lo que la calidad multilingüe no está garantizada fuera del inglés y el chino (idiomas habituales de la familia Qwen3, aunque no se confirma en esta información).
- El soporte de tool calling depende de que el cliente respete la plantilla Jinja2 embebida (`--jinja` en llama.cpp) y del formato exacto `<tool_call>`; clientes que la ignoren pueden romper el flujo de razonamiento y herramientas.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar la cadena de modelos base (Qwen3-0.6B y Qwen3-0.6B-Base) por si existieran términos adicionales específicos.
- El aviso del autor indica que las cuantizaciones IQ* son más lentas de generar en algunos backends que las K-Quants estándar; para entornos con exigencias de latencia puede preferirse el repositorio Qwen3-0.6B-GGUF.
- Información de descargas (480) y likes (0) en el momento de la consulta: se trata de una cuantización reciente con poca validación de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-0.6B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base preguntado: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Repositorio hermano con K-Quants estándar: https://huggingface.co/ggufvault/Qwen3-0.6B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
