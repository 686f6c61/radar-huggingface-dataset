# ggufvault/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5-i1-GGUF

## Resumen

Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5-i1-GGUF es una distribucion cuantizada en formato GGUF de tipo IQ4_XS del modelo Crownelius/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5, publicada por el usuario ggufvault. Se trata de una variante destilada de Qwen3.5 de 4B parametros (linaje tvall43/Qwen3.5-4B-heretic), ajustada con datasets de razonamiento, escritura creativa, conversacion multiturno y datos de agentes, con el objetivo de eliminar comportamientos de rechazo innecesarios.

El modelo resuelve el problema de desplegar localmente un modelo de ~4B con capacidad conversacional y de agentes en hardware de consumo, mediante cuantizacion no lineal IQ4_XS con proteccion de tensores de embedding y salida en Q8_0, calibrada con un corpus estratificado (bartowski_v6: chat, tool calling, code y chain-of-thought matematico).

Es relevante porque combina un tamaño reducido (4,205,751,296 parametros segun metadatos del Hub; 4,54B declarados en la model card) con un formato directamente ejecutable en llama.cpp, Ollama, LM Studio y Jan, y una reduccion declarada de rechazos (8/100 frente a 99/100 del modelo original) manteniendo una divergencia KL baja (0,0361).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer; lineage Qwen3.5) |
| Parametros totales | 4.205.751.296 (metadatos Hub) / 4,54B declarados en model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (imatrix, perfil kaggle_27b_q8, proteccion Q8_0 en embedding/output); los Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en un repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); repo de 2,7 GB; libreria transformers declarada |

## Arquitectura y entrenamiento

Arquitectura basada en Qwen3.5 (clase Qwen3_5ForConditionalGeneration), un transformer de aproximadamente 4B de parametros. El modelo base es Crownelius/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5, derivado a su vez de tvall43/Qwen3.5-4B-heretic, que aplica la tecnica "heretic" de ablacion/ajuste para reducir rechazos conservando el comportamiento del modelo original (KL de 0,0361 y 8/100 rechazos frente a 99/100 del original).

Los datasets declarados para el ajuste son crownelius/Opus4.6-No-Reasoning-260x, crownelius/Opus-4.6-Reasoning-2100x-formatted, crownelius/Creative_Writing_Multiturn_Enhanced, peteromallet/dataclaw-peteromallet, TeichAI/Pony-Alpha-15k y crownelius/Pony-Alpha-3000x-formatted, lo que indica una mezcla de destilacion de razonamiento, escritura creativa, conversacion multiturno y datos de agentes. No se especifica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

La cuantizacion IQ4_XS se genero con llama.cpp usando una matriz de importancia (imatrix) calibrada sobre el corpus bartowski_v6, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca. La plantilla de chat es ChatML (Qwen / thinking-ready), de 7.816 caracteres, embebida en el GGUF y compatible con `--jinja`; los tokens de parada son `<|im_end|>` y `<|im_start|>`. La plantilla incluye soporte para imagenes y video en el formato de mensajes, aunque la model card no documenta capacidades multimodales efectivas.

## Capacidades

- Generacion de texto conversacional multiturno con plantilla ChatML.
- Razonamiento y chain-of-thought, con datasets de razonamiento destilado y plantilla "thinking-ready".
- Soporte de tool calling / function calling mediante bloque `<tools>` y `<tool_call>` con argumentos JSON.
- Orientado a agentes, segun los tags del repositorio y los datasets de agentes declarados.
- Escritura creativa y narrativa, entrenado con datos de Creative_Writing_Multiturn_Enhanced y Pony-Alpha.
- Generacion de codigo, reforzada en la calibracion con datos de instrucciones Python.
- Capacidad matematica basica por inclusion de gsm8k en la calibracion.
- Reduccion de rechazos ("heretic") segun las metricas declaradas del modelo base.

## Casos de uso

- Asistente conversacional local: con 4B de parametros y cuantizacion IQ4_XS (~2,7 GB de repo) puede ejecutarse en portatiles con GPU de consumo o incluso en CPU, gestionando conversaciones multiturno mediante la plantilla ChatML embebida.
- Agentes con tool calling: la plantilla incluye un formato explicito de herramientas y llamadas, adecuado para orquestacion de funciones en pipelines locales (por ejemplo, consultas a APIs o ejecucion de comandos controlados).
- Generacion de codigo asistida en IDE local: el modelo esta calibrado con datos de instrucciones Python y puede integrarse en flujos tipo autocompletado o refactorizacion offline sin enviar codigo a la nube.
- Escritura creativa y generacion de contenido narrativo: los datasets de escritura multiturno y Pony-Alpha lo hacen adecuado para redaccion de ficcion, dialogos y continuaciones creativas.
- Prototipado de razonamiento en investigacion: util para experimentar con destilacion de chain-of-thought y comparar el efecto de la cuantizacion IQ4_XS frente a K-quants estandar.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse con llama.cpp, Ollama o LM Studio, permite procesar datos sensibles sin salida a servicios externos.
- Evaluacion de politicas de rechazo: su perfil "heretic" (8/100 rechazos frente a 99/100) lo hace interesante para estudiar el equilibrio entre seguridad y utilidad en modelos pequenos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden al modelo base tvall43/Qwen3.5-4B-heretic, copiados como referencia previa a la cuantizacion:

| Metrica | Este modelo (base heretic) | Modelo original (unsloth/Qwen3.5-4B) |
|---|---|---|
| Divergencia KL | 0,0361 | 0 (por definicion) |
| Rechazos | 8/100 | 99/100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye una imagen de resultados de Qwen3.5 de tamano pequeno alojada en los servidores de Alibaba, pero sin valores numericos extractables.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con IQ4_XS (repo de 2,7 GB), mas overhead de contexto KV; en torno a 4-6 GB en funcion de la longitud de contexto.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); tambien funciona en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6 GB o mas; tambien es viable en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio declara compatibilidad con endpoints y con `--jinja` para la plantilla.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5 (IQ4_XS, este repo) | ~4,2B | no disponible | KL 0,0361; 8/100 rechazos (base) | other | GGUF en HF |
| tvall43/Qwen3.5-4B-heretic | ~4B | no disponible | KL 0,0361; 8/100 rechazos | no disponible | HF |
| unsloth/Qwen3.5-4B | ~4B | no disponible | 99/100 rechazos | no disponible | HF |
| Crownelius/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5 | ~4,2B | no disponible | no disponible | other | HF (pesos completos) |

La comparativa detallada de benchmarks frente a otros modelos de 4B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es "other" con condiciones no detalladas en la informacion disponible; es necesario revisar los terminos del repositorio base antes de uso comercial.
- El ajuste "heretic" reduce deliberadamente los rechazos (8/100 frente a 99/100), lo que implica un mayor riesgo de generar contenido que el modelo original rechazaria; no es adecuado para aplicaciones con requisitos estrictos de moderacion sin capas adicionales.
- La cuantizacion IQ4_XS introduce perdida de precision frente a los pesos originales; aunque la divergencia KL declarada es baja (0,0361), no se han publicado evaluaciones especificas de la version cuantizada.
- No se dispone de informacion sobre la longitud de contexto soportada, los idiomas cubiertos ni sesgos conocidos.
- Riesgo de alucinacion inherente a modelos de 4B destilados; se recomienda verificar salidas en tareas facticas.
- La plantilla menciona marcadores de imagen y video, pero no hay evidencia de capacidades multimodales reales en este modelo de texto.
- El repositorio tiene muy poca traccion (954 descargas, 1 like) y fue creado en diciembre de 2026; la validacion comunitaria es limitada.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ggufvault/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5-i1-GGUF
- Modelo base: https://huggingface.co/Crownelius/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5
- Lineage upstream: https://huggingface.co/tvall43/Qwen3.5-4B-heretic
- Modelo original Qwen3.5-4B: https://huggingface.co/unsloth/Qwen3.5-4B
- Repositorio de K-quants estandar: https://huggingface.co/ggufvault/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
