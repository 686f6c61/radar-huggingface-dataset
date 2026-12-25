# ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-i1-GGUF

## Resumen

Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic (edicion i1-GGUF) es una cuantizacion en formato GGUF del modelo homonimo publicado por xtools-at, distribuida por el usuario ggufvault. Se trata de un merge por SLERP a partir de linajes derivados de Qwen3.5-4B, orientado a tareas de razonamiento, generacion de codigo, matematicas, uso de herramientas (tool calling) y agentes, con soporte de modo de pensamiento mediante etiquetas think en su plantilla de chat.

El modelo base tiene 4.326.350.848 parametros (aproximadamente 4,33B) y su arquitectura se declara como `Qwen3_5ForConditionalGeneration` en los metadatos del repositorio, aunque la model card indica 4,66B como cifra nominal. Esta edicion concreta se publica con cuantizacion no lineal `IQ4_XS` generada con llama.cpp e imatrix, utilizando el corpus de calibracion `bartowski_v6` (mezcla estratificada de chat multi-turno, tool calling, chain-of-thought matematico y codigo).

Su relevancia practica radica en que ofrece un modelo de ~4B parametros, licencia Apache 2.0, multilingue (en, zh, es, ru, ja) y con soporte nativo para llama.cpp, Ollama y LM Studio, lo que permite desplegarlo en GPU de consumo con un tamano de repositorio de 2,8 GB. El modelo ha recibido 920 descargas desde su creacion el 21 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (declarada en la model card); transformer con merge SLERP |
| Parametros totales | 4.326.350.848 (~4,33B) segun metadatos del Hub; la model card indica 4,66B |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS con imatrix (perfil tensor-protected `kaggle_27b_q8`, corpus `bartowski_v6`); los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en un repositorio aparte |
| Idiomas soportados | en, zh, es, ru, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base tambien se publica en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo es el resultado de un merge por SLERP (Spherical Linear Interpolation) de pesos, con factor 2x, entre linajes derivados de Qwen3.5-4B. El linaje ascendente citado es `xtools-at/Qwopus3.5-4B-Coder-UNCENSORED-heretic`, y el modelo base directo es `xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic`. La arquitectura declarada en la model card es `Qwen3_5ForConditionalGeneration`, coherente con la familia Qwen3.5 de 4B parametros.

Los datasets asociados al entrenamiento y ajuste del modelo base son `Jackrong/Claude-opus-4.6-TraceInversion-9000x`, `Jackrong/Claude-opus-4.7-TraceInversion-5000x` y `lambda/hermes-agent-reasoning-traces`, lo que sugiere un ajuste orientado a trazas de razonamiento y comportamiento agentico. La cuantizacion se realizo con llama.cpp e imatrix sobre un corpus de calibracion hibrido (`bartowski_v6`) compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con proteccion de tensores de salida y de embedding en Q8_0. No se detalla en la informacion disponible si el base model recibio RLHF, DPO u otra fase de alineamiento.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML compatible con modo de pensamiento (etiquetas think).
- Razonamiento de cadena de pensamiento (chain-of-thought) segun los tags `reasoning` y el calibrado con trazas de razonamiento.
- Generacion y asistencia de codigo, con el tag `coding` y calibracion sobre `python_code_instructions_18k_alpaca`.
- Matematicas y problemas STEM, con el tag `math` y calibracion sobre GSM8K.
- Tool calling y function calling, con los tags `tool-use` y `function-calling` y trazas de agentes (`lambda/hermes-agent-reasoning-traces`).
- Uso en flujos agenticos y de razonamiento multi-paso.
- Multilingue: ingles, chino, espanol, ruso y japones.
- Compatible con endpoints (tag `endpoints_compatible`) y con el pipeline de `text-generation`.

## Casos de uso

- Asistente de codigo local: el modelo esta calibrado con instrucciones de codigo Python y puede generar y completar fragmentos de codigo en IDE o terminal sin depender de la nube, gracias a su tamano de ~4B y a la cuantizacion IQ4_XS que cabe en GPUs de consumo.
- Automatizacion agentica con tool calling: al estar ajustado sobre trazas de agentes (`hermes-agent-reasoning-traces`) y soportar function calling, puede encadenar llamadas a APIs o funciones del entorno en agentes multi-paso.
- Tutor o asistente de matematicas y STEM: el calibrado con GSM8K y los tags `math` y `stem` lo hacen adecuado para resolver problemas paso a paso en modo de razonamiento en entornos educativos o documentales.
- Atencion al cliente multilingue: con soporte de cinco idiomas (en, zh, es, ru, ja) y plantilla ChatML, puede gestionar conversaciones multi-turno en servicios de soporte en esos idiomas.
- Razonamiento local con privacidad: al ejecutarse en llama.cpp, Ollama o LM Studio sin conexion a servicios externos, sirve para tareas de analisis de texto sensible donde no se quiere enviar datos a terceros.
- Prototipado e investigacion de tecnicas de merging: al tratarse de un merge SLERP 2x sobre modelos Qwen3.5-4B con linaje documentado, es util como objeto de estudio reproducible de tecnicas de fusion de pesos y cuantizacion imatrix.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base (referencia previa a la cuantizacion). No hay resultados de benchmarks propios publicados para la version IQ4_XS.

| Tarea (metrica) | DeepSeek-V4-Pro-Qwen3.5-4B | Qwopus3.5-4B-Coder | Qwen3.5-4B-DeepThought-STEM | Wukong-4B (base de esta cuantizacion) |
|---|---|---|---|---|
| ARC-Easy (acc_norm) | 0,7567 | 0,7508 | 0,7778 | 0,7525 |
| ARC-Challenge (acc_norm) | 0,5350 | 0,5367 | 0,5478 | 0,5512 |
| GSM8K (exact_match) | 0,7756 | no disponible | no disponible | no disponible (tabla truncada en la informacion disponible) |

Nota: la tabla de benchmarks de la model card esta truncada en la informacion proporcionada; el resto de filas (incluida la puntuacion GSM8K del propio Wukong-4B) no se ha podido leer. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en IQ4_XS: aproximadamente 2,4-2,8 GB para los pesos (el repositorio completo ocupa 2,8 GB), mas overhead de contexto y KV cache; en la practica, alrededor de 3-4 GB con contextos moderados.
- Cabe en GPU de consumo: si, en tarjetas con 4-8 GB o mas (por ejemplo, RTX 3060 6/12 GB, RTX 4060 8 GB, RTX 4090 24 GB con margen amplio).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; en entorno profesional, A100 o H100 no aportan ventaja significativa respecto a GPUs de consumo para una cuantizacion IQ4_XS de este tamano.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La model card no menciona vLLM ni TGI para este formato GGUF concreto.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wukong-4B-Qwen3.5-...-SLERP-2xMerge-heretic i1-GGUF (este) | ~4,33B (model card: 4,66B) | no disponible | ARC-Challenge 0,5512; ARC-Easy 0,7525 (base, pre-cuantizacion) | Apache 2.0 | GGUF en Hugging Face (llama.cpp, Ollama, LM Studio) |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | ~4B (derivado de Qwen3.5-4B) | no disponible | ARC-Challenge 0,5350; ARC-Easy 0,7567; GSM8K 0,7756 | no disponible | Hugging Face |
| Jackrong/Qwopus3.5-4B-Coder | ~4B (derivado de Qwen3.5-4B) | no disponible | ARC-Challenge 0,5367; ARC-Easy 0,7508 | no disponible | Hugging Face |
| xtools-at/Qwen3.5-4B-DeepThought-STEM | ~4B (derivado de Qwen3.5-4B) | no disponible | ARC-Challenge 0,5478; ARC-Easy 0,7778 | Apache 2.0 (asumido del linaje; la model card de la cuantizacion declara Apache 2.0) | Hugging Face |

## Limitaciones y advertencias

- Es un merge de modelos (`heretic`, `UNCENSORED` en el linaje ascendente): el ajuste elimina o reduce barreras de rechazo en el modelo, por lo que puede producir contenido sensible o inapropiado si no se aplica un filtro posterior.
- Riesgo de alucinacion tipico de modelos de ~4B parametros; no hay benchmarks del propio modelo cuantizado que permitan medir la degradacion introducida por la cuantizacion IQ4_XS.
- La longitud de contexto no esta documentada en la informacion disponible; no asumir ventanas largas.
- El repo no incluye un archivo detallado de degradacion por cuantizacion; el perfil imatrix puede alterar ligeramente el rendimiento respecto al modelo base en FP16/BF16.
- La model card mezcla cifras de parametros (4.326.350.848 en el Hub frente a 4,66B en texto); no hay aclaracion sobre la discrepancia.
- Aunque la licencia declarada es Apache 2.0, conviene revisar las licencias del linaje ascendente (`xtools-at/Qwopus3.5-4B-Coder-UNCENSORED-heretic`) y de los modelos base Qwen3.5 antes de uso comercial.
- El modelo base se describe como `heretic`; el termino no define formalmente sus diferencias de comportamiento y su impacto en produccion no esta documentado.
- La plantilla de chat es ChatML y usa etiquetas think; los clientes deben soportar `--jinja` o aplicar la plantilla correctamente para que el modo de razonamiento funcione.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-i1-GGUF
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic
- Linaje ascendente: https://huggingface.co/xtools-at/Qwopus3.5-4B-Coder-UNCENSORED-heretic
- Modelos comparados: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, https://huggingface.co/Jackrong/Qwopus3.5-4B-Coder, https://huggingface.co/xtools-at/Qwen3.5-4B-DeepThought-STEM
- Datasets citados: https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x, https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x, https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
- Datasets de calibracion: https://huggingface.co/datasets/teknium/OpenHermes-2.5, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca, https://huggingface.co/datasets/allenai/ai2_arc
- Runtime: https://github.com/ggml-org/llama.cpp
