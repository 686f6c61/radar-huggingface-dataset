# ggufvault/Qwen3-0.6B-Base-i1-GGUF

## Resumen

Qwen3-0.6B-Base-i1-GGUF es una cuantización del modelo base Qwen3-0.6B-Base de Qwen, publicada por el usuario ggufvault en formato GGUF para su uso con llama.cpp, Ollama, LM Studio y otros runtimes compatibles. El modelo original cuenta con 596 millones de parámetros y una ventana de contexto de 32.768 tokens, y esta versión emplea cuantización no lineal IQ4_XS con protección de tensores de salida y embeddings en Q8_0, calibrada con un corpus híbrido de chat, tool calling, código y cadena de razonamiento.

La relevancia práctica de esta ficha radica en que permite ejecutar un modelo de la familia Qwen3 en hardware muy modesto, incluido un portátil sin GPU dedicada, manteniendo el formato de prompt ChatML y la plantilla Jinja2 con soporte de herramientas que trae el modelo base. Es una opción pensada para prototipado local, pruebas offline y despliegues en el borde (edge), no para cargas de producción exigentes.

El repositorio ocupa unos 0,4 GB, se distribuye bajo licencia Apache 2.0 y fue creado el 24 de diciembre de 2026, con última actualización el 29 de diciembre de 2026. No se han publicado resultados de benchmarks ni datos de entrenamiento del modelo base en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parámetros totales | 596.049.920 (≈596M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | IQ4_XS con tensores de salida y embeddings en Q8_0 (perfil `kaggle_27b_q8`, corpus de calibración `bartowski_v6`) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 0,4 GB); transformers como librería declarada en metadatos |

## Arquitectura y entrenamiento

La arquitectura corresponde a `Qwen3ForCausalLM`, un transformer causal decoder-only de 596 millones de parámetros con una ventana máxima de 32.768 tokens. Esta publicación no contiene el entrenamiento del modelo original, sino su cuantización a GGUF realizada con llama.cpp usando cuantizaciones no lineales IQ* y el esquema iMatrix: los tensores de salida y de embeddings se mantienen en Q8_0 para reducir la degradación de calidad típica de las cuantizaciones agresivas de 4 bits.

La calibración del proceso de cuantización se realizó con el corpus `bartowski_v6` (GGUFVault v6 Hybrid, con mezcla de chat, tool calling, código y CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este dataset de calibración es el del cuantizador, no el corpus de entrenamiento del modelo Qwen3-0.6B-Base; los detalles sobre datos de entrenamiento, número de tokens, composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada y deben consultarse en la ficha del modelo base Qwen/Qwen3-0.6B-Base.

Como innovaciones prácticas del empaquetado GGUF destacan la plantilla de chat ChatML (Qwen / Thinking-Ready) copiada del modelo base, con soporte de `--jinja`, etiquetas think para separar razonamiento y respuesta, y un formato explícito para llamadas a herramientas con bloques `<tools>` y `<tool_call>`. Los tokens de parada son `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generación de texto y completado de prompts en formato conversacional y base.
- Conversación multi-turno con hasta 32.768 tokens de contexto.
- Razonamiento con modo think-controlado mediante etiquetas think en la plantilla de chat.
- Llamada a herramientas y funciones (tool/function calling) mediante bloques `<tool_call>` con nombre y argumentos en JSON.
- Uso en flujos de agente de varios pasos, con historial de mensajes y respuestas a herramientas.
- Generación de código y fragmentos de programación, habilitada por la arquitectura subyacente y por el corpus de calibración usado.
- Capacidad multilingüe: no disponible de forma explícita en la información proporcionada; depende del modelo base.
- Compatible con Ollama, llama.cpp, LM Studio, Jan y Open WebUI para despliegue local.
- No dispone de soporte de visión ni audio según la información disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: con 596 millones de parámetros y cuantización IQ4_XS, el modelo se ejecuta en portátiles y máquinas sin GPU dedicada, lo que permite probar plantillas ChatML y flujos de chat sin coste de infraestructura.
- Agentes ligeros en el borde (edge): su soporte de tool calling mediante `<tool_call>` permite integrarlo en automatizaciones locales (por ejemplo, ejecutar scripts o consultar APIs) donde el presupuesto de cómputo es muy limitado.
- Autocompletado de código en el IDE: la ventana de 32.768 tokens permite incluir archivos completos como contexto y la cuantización de 4 bits reduce el consumo de memoria, adecuado para asistentes de programación en local.
- Resumen y clasificación de documentos cortos en pipelines offline: el contexto de 32K tokens permite procesar manuales, correos o informes sin dividir en fragmentos excesivos, ideal para entornos sin conexión a servicios en la nube.
- Base para experimentos de fine-tuning e investigación: al ser una cuantización del modelo base Qwen3-0.6B-Base, resulta útil como punto de partida para comparar cuantizaciones IQ4_XS frente a K-quants estándar (disponibles en el repo hermano `ggufvault/Qwen3-0.6B-Base-GGUF`) y medir impacto en calidad y latencia.
- Generación de respuestas en asistentes integrados con Open WebUI o Jan: el formato de chat Qwen y la compatibilidad con `--jinja` permiten conectarlo directamente a interfaces web locales sin adaptadores personalizados.
- Evaluación de despliegue en contenedores con recursos restringidos: el repositorio de 0,4 GB cabe fácilmente en imágenes Docker de baja huella y facilita pruebas de CI que requieran un modelo generativo mínimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,4–0,6 GB con cuantización IQ4_XS; la memoria real depende de la ventana de contexto y del runtime (la caché KV crece con el contexto, hasta 32.768 tokens).
- GPU recomendadas: innecesaria para uso básico; funciona con cualquier GPU equipada para llama.cpp (GTX 1060, RTX 3060, RTX 4090, A100, H100) o directamente en CPU.
- Cabe holgadamente en cualquier GPU de consumo, incluso con pocos gigas de VRAM, y también en Raspberry Pi o máquinas con 2–4 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con endpoints OpenAI.
- Latencia y throughput: no disponible en la información proporcionada; con un modelo de 596M en cuantización 4-bit, se espera una ejecución muy rápida en CPU y casi instantánea en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3-0.6B-Base-i1-GGUF | ≈596M | 32.768 tokens | GGUF IQ4_XS con Q8_0 en salida/embeddings | Apache 2.0 | Esta ficha; iMatrix, calibración bartowski_v6 |
| ggufvault/Qwen3-0.6B-Base-GGUF | ≈596M | 32.768 tokens | GGUF K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Apache 2.0 | Repo hermano del mismo autor; orientado a cuantizaciones estáticas |
| Qwen/Qwen3-0.6B-Base | ≈596M | 32.768 tokens | Safetensors (formato original) | Apache 2.0 | Modelo base original en el Hub; requiere conversión a GGUF para uso en llama.cpp |
| No disponible | — | — | — | — | No se han identificado otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Modelo pequeño (596M parámetros): la capacidad de razonamiento, conocimiento factual y precisión en tareas complejas es inferior a la de modelos de 7B o superiores; es previsible una tasa de alucinación notable en preguntas abiertas y datos actuales.
- La cuantización IQ4_XS introduce pérdida de precisión respecto al modelo base en safetensors; conviene validar tareas críticas con la versión de mayor precisión (`Q8_0`) si se dispone de recursos.
- El modelo base es un modelo sin ajuste conversacional específico, aunque la plantilla ChatML está preparada para chat; el estilo de respuesta depende de cómo se formule el prompt y del ajuste aplicado por Qwen en el modelo base.
- Idiomas soportados no declarados en esta ficha: conviene comprobar el comportamiento en castellano antes de usarlo en producción, ya que el modelo base Qwen3 se orienta principalmente a inglés y chino.
- La calibración del cuantizador se realizó con datos en inglés (OpenHermes, GSM8K, Python code), lo que puede sesgar la calidad hacia ese idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben conservar los avisos de licencia y atribución del modelo base y del cuantizador.
- Al ser un modelo base pequeño, no debe usarse en decisiones críticas (médicas, legales, financieras) sin supervisión humana y validación adicional.
- La plantilla Jinja2 y el manejo de las etiquetas think deben respetarse al integrarlo; un uso incorrecto del formato de prompt degrada el rendimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Qwen3-0.6B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Repo hermano con K-quants estándar: https://huggingface.co/ggufvault/Qwen3-0.6B-Base-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración `teknium/OpenHermes-2.5`: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibración `openai/gsm8k`: https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibración `iamtarun/python_code_instructions_18k_alpaca`: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Datasets y assets del autor: https://huggingface.co/datasets/ggufvault/brand-assets
