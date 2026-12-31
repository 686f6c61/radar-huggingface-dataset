# ggufvault/gpt-oss-20b-i1-GGUF

## Resumen

`ggufvault/gpt-oss-20b-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo `openai/gpt-oss-20b`, publicado por el usuario ggufvault. No se trata de un modelo entrenado desde cero, sino de una reelaboración del modelo base de OpenAI en formatos compactos orientados a inferencia local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base tiene 20,91 mil millones de parametros y arquitectura `GptOssForCausalLM` (familia `gpt_oss`), con una ventana de contexto de 131.072 tokens y plantilla de chat Harmony, lista para `--jinja`. El repositorio se distingue por usar cuantizaciones no lineales i1 (`IQ4_NL`, `IQ4_XS`, `IQ3_M`, `IQ2_M`) generadas con iMatrix y protección de tensores de salida y embedding en `Q8_0`, lo que permite comprimir el modelo manteniendo una calidad razonable.

La relevancia de esta ficha es práctica: permite saber qué perfil de cuantización elegir según la VRAM disponible, y aclara que los metadatos del Hub no informan de los idiomas soportados ni de resultados de benchmarks específicos de estas cuantizaciones. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `GptOssForCausalLM` (`gpt_oss`), transformer causal |
| Parametros totales | 20.914.757.184 (20,91 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | `IQ4_NL`, `IQ4_XS`, `IQ3_M`, `IQ2_M` (edición i1 con iMatrix); los K-quants estándar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) están en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tokenizer y plantilla de chat Jinja2 embebidos); el repositorio declara también `transformers` |
| Modelo base | `openai/gpt-oss-20b` |
| Tamano del repositorio | 49,9 GB |
| Plantilla de chat | Harmony (OpenAI / GPT-OSS), 16.714 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|return|>`, `<|end|>` |
| Calibración | iMatrix sobre corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool, código y CoT) |
| Fin de inferencia / pipeline | `text-generation`, conversacional |
| Descargas / likes | 5.407 descargas, 0 likes |
| Fecha de creación / actualización | 2026-12-21 / 2026-12-29 |

## Arquitectura y entrenamiento

La arquitectura corresponde a la clase `GptOssForCausalLM` del modelo base `openai/gpt-oss-20b`, un transformer causal con 20,91 B de parámetros totales y ventana de contexto de 131.072 tokens. Los detalles internos de atención, capas y composición del dataset de entrenamiento no están documentados en la información proporcionada; no se especifica si el modelo base es denso o de mezcla de expertos, ni el número de tokens de preentrenamiento, ni si hubo fases de RLHF o DPO.

En cuanto al proceso de cuantización, el autor generó ficheros GGUF con llama.cpp utilizando iMatrix como método de calibración sobre el corpus `bartowski_v6`. Ese corpus se compone de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, llamadas a herramientas, matemáticas de razonamiento paso a paso y código Python. El perfil declarado es `kaggle_27b_q8` con protección de tensores de salida y embedding en `Q8_0`, lo que reduce la degradación habitual en cuantizaciones agresivas.

La plantilla de chat Harmony se copia del modelo base e incluye macros para renderizar definiciones de herramientas en TypeScript, además de argumentos opcionales como `builtin_tools` (browser y python), `model_identity` y `reasoning_effort` (valor por defecto `medium`). La plantilla está embebida en la clave `tokenizer.chat_template` del GGUF.

## Capacidades

- Generación de texto conversacional en formato multimensaje con la plantilla Harmony.
- Razonamiento explícito en canales de pensamiento según la plantilla de chat, con control de esfuerzo mediante `reasoning_effort`.
- Soporte de definiciones de herramientas y llamadas a funciones, con esquemas de parámetros renderizados en el prompt.
- Posible invocación de herramientas integradas declaradas en la plantilla (`browser`, `python`), aunque su disponibilidad real depende del runtime.
- Generación de código y razonamiento matemático, inferidos del corpus de calibración y del formato de chat.
- Conversación multi-turno con ventana de hasta 131.072 tokens.
- Funcionamiento en runtimes locales de llama.cpp: Ollama, LM Studio, Jan, Open WebUI y vLLM (según etiquetas del repositorio).
- Capacidades multilingües: no disponibles en los metadatos.

## Casos de uso

- Asistente de código en local: se puede desplegar un perfil `IQ4_XS` en una RTX 3090 o 4090 y usar el modelo detrás de un editor o terminal para autocompletado conversacional y explicación de código. El corpus de calibración incluye instrucciones de Python, lo que reduce la pérdida de calidad en ese dominio.
- Atención al cliente automatizada: la ventana de 131.072 tokens permite mantener historiales largos de conversación y documentos de producto en contexto, algo relevante para agentes de soporte multisesión.
- Agentes con tool calling: la plantilla Harmony renderiza esquemas de herramientas y admite canales de razonamiento, lo que facilita integrar el modelo en un bucle de agente que llame a APIs externas y verifique resultados.
- Ejecución de razonamiento matemático en local: para pipelines de análisis donde no se puede enviar datos a la nube, el perfil `IQ4_NL` ofrece un compromiso entre tamaño y precisión, mientras que `IQ2_M` permite cargar el modelo en equipos más modestos.
- Inferencia en portátiles o equipos sin GPU dedicada: el perfil `IQ2_M` (junto a `IQ3_M` en hardware de gama media) permite ejecutar el modelo con llama.cpp u Ollama en CPU, útil para prototipos y demostraciones.
- Procesamiento de documentos largos con resumen y extracción: la ventana de 128 K tokens permitería ingerir contratos, informes o transcripciones extensas y generar resúmenes estructurados o extracción de campos.
- Integración en vLLM para servicios internos: las etiquetas del repositorio indican compatibilidad con vLLM; las cuantizaciones GGUF permiten servir el modelo junto a otros formatos en un entorno de inferencia unificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El repositorio incluye la etiqueta `eval-results`, pero no se han incluido en la ficha los resultados numéricos concretos (MMLU, HumanEval, GSM8K y similares), por lo que no se presentan comparaciones numéricas.

## Requisitos de hardware

- `IQ2_M`: es la variante más pequeña; estimación de VRAM en el entorno de 8 a 10 GB incluyendo contexto moderado, adecuada para GPUs de consumo como RTX 3070, RTX 4070 o RTX 4060 Ti de 16 GB.
- `IQ3_M`: estimación en torno a 10 a 12 GB; encaja en RTX 4080, RTX 4090 y GPUs profesionales de 16 GB o más.
- `IQ4_XS`: estimación de 13 a 15 GB; requiere RTX 4080/4090, RTX 3090, A6000 o A100/H100 para aprovechar el contexto completo.
- `IQ4_NL`: estimación de 15 a 17 GB; recomendado para RTX 4090 o tarjetas profesionales con al menos 24 GB.
- Contexto largo (128 K tokens): necesita presupuesto adicional de KV cache; para ventanas completas lo razonable son GPUs de 40 a 80 GB (A100 40/80 GB, H100 80 GB) o descargar parte de las capas a RAM con llama.cpp.
- Despliegue recomendado: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (según etiquetas del repositorio). La variante `IQ4_NL`/`IQ4_XS` suele ser la elección por defecto en runtimes con soporte de cuantización IQ.
- Latencia y throughput estimados: no disponibles. Dependen del runtime, del hardware y de la cuantización concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/gpt-oss-20b-i1-GGUF` (esta ficha) | 20,91 B | 131.072 | GGUF (`IQ2_M`, `IQ3_M`, `IQ4_XS`, `IQ4_NL`) | Apache 2.0 | Hugging Face, 5.407 descargas |
| `ggufvault/gpt-oss-20b-GGUF` (K-quants estándar del mismo autor) | 20,91 B | 131.072 | GGUF (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) | Apache 2.0 | Hugging Face |
| `openai/gpt-oss-20b` (modelo base sin cuantizar) | 20,91 B | 131.072 | safetensors (pesos originales) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de `gpt-oss-20b` de terceros | 20,91 B | no disponible | GGUF | Apache 2.0 | no disponible en la información proporcionada |

La comparación se limita al mismo modelo base y a su versión sin cuantizar, porque no se han proporcionado datos de modelos alternativos de la misma categoría. Las diferencias prácticas entre filas son el método de cuantización (iMatrix con protección `Q8_0` frente a K-quants estándar) y la disponibilidad de perfiles más agresivos en esta ficha.

## Limitaciones y advertencias

- No se informa de los idiomas soportados, por lo que no se puede garantizar el rendimiento en castellano sin evaluación propia.
- No hay resultados de benchmarks publicados en la información disponible; el impacto de cada cuantización en la precisión no está cuantificado.
- Los perfiles `IQ2_M` e `IQ3_M` suponen pérdidas notables de calidad en tareas de razonamiento y código; no son recomendables para producción sensible.
- Las capacidades de tool calling y de canales de razonamiento dependen del runtime y de la versión soportada de la plantilla Harmony; distintos clientes pueden renderizar el prompt de forma distinta.
- El riesgo de alucinación es el propio del modelo base `gpt-oss-20b`; la cuantización puede amplificarlo en perfiles pequeños.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base `openai/gpt-oss-20b` por si existen condiciones adicionales.
- El tamaño del repositorio es de 49,9 GB alojando múltiples perfiles; no es necesario descargar todo, solo el fichero de la cuantización elegida.
- La etiqueta `endpoints_compatible` no garantiza que todos los proveedores acepten esta variante cuantizada; conviene verificar antes de integrar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gpt-oss-20b-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- K-quants estándar: https://huggingface.co/ggufvault/gpt-oss-20b-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Recursos de marca del autor: https://huggingface.co/datasets/ggufvault/brand-assets
