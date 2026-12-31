# ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF

## Resumen

`DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF` es una cuantizacion GGUF en formato i1 (con matrices de importancia, imatrix) del modelo `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`, publicada por ggufvault. El modelo base pertenece a la linea derivada de `Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B`, un destilado de 9,41B parametros sobre arquitectura Qwen3.5 (`Qwen3_5ForConditionalGeneration`) orientado a razonamiento y conversacion multilingue. Esta edicion emplea cuantizacion no lineal `IQ4_NL` e `IQ4_XS` con proteccion de tensores de embedding y salida en `Q8_0`, pensada para ejecucion local en llama.cpp, Ollama, LM Studio y Jan.

Su relevancia practica radica en que comprime un modelo de ~9,4B a ficheros cuantizados de 4 bits que caben en GPU de consumo y en equipos con 8-12 GB de VRAM o memoria unificada, manteniendo un perfil de calidad calibrado con un corpus mixto (chat, tool calling, codigo y cadena de pensamiento). Es un modelo de texto con seis idiomas declarados (ingles, chino, coreano, japones, espanol y ruso) y plantilla ChatML compatible con razonamiento y function calling. La model card no aporta resultados de benchmarks propios; toda la informacion disponible es de metadatos, linaje y detalles de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 9,41B (metadatos del Hub: 9.197.093.888) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `IQ4_NL`, `IQ4_XS` (i1/imatrix, con tensores de embedding y salida en `Q8_0`) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio); el modelo base en transformers/safetensors |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Metodo de cuantizacion | i1-GGUF con imatrix (`bartowski_v6`) y perfil `sota_protect` |
| Corpus de calibracion | Mezcla hibrida chat + tool + codigo + CoT (~20.480 tokens, 40 chunks de 512) |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 8.735 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_start|>`, `<|im_end|>` (etiquetas de plantilla ChatML) |
| Tamano del repo | 12,6 GB (todos los ficheros de cuantizacion) |
| Libreria declarada | transformers |

## Arquitectura y entrenamiento

La arquitectura del modelo base es `Qwen3_5ForConditionalGeneration`, un transformer denso de 9,41B parametros. La model card de esta cuantizacion no detalla el numero de capas, dimensiones ocultas ni cabezas de atencion, ni la longitud de contexto nativa, ni el numero de tokens de preentrenamiento. Tampoco documenta si los componentes de vision que aparecen en la plantilla Jinja (`image_pad`, `video_pad`) estan realmente activos en los pesos cuantizados o son residuales de la plantilla heredada.

En la linea de entrenamiento declarada por las etiquetas del repositorio se mencionan destilacion, SFT, RL, GSPO y MTP. El nombre del modelo indica un destilado del linaje DeepSeek-V4-Pro sobre una base Qwen3.5 de 9B, con un afinado posterior "UNCENSORED-heretic" que, por el nombre, apunta a la reduccion de rechazos y filtros de alineamiento; no obstante, la model card no describe el dataset de ese afinado, ni la metodologia de RL/GSPO, ni el numero de pasos. Tampoco hay informacion sobre el contexto maximo soportado ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento: la plantilla se declara "thinking-ready", lo que sugiere soporte de etiquetas think, aunque la model card no detalla su comportamiento.
- Soporte de function calling / tool calling, con formato `<tool_call>` documentado en la plantilla.
- Capacidad multilingue en seis idiomas: ingles, chino, coreano, japones, espanol y ruso.
- Capacidad de generacion de codigo como dominio incluido en la calibracion de cuantizacion.
- Razonamiento matematico de tipo cadena de pensamiento como dominio presente en el corpus de calibracion.
- No se documentan capacidades de vision, audio ni agentes multi-paso explicitos en la informacion disponible.

## Casos de uso

- Asistente conversacional local multilingue: el modelo puede atender conversaciones en espanol, ingles, chino, coreano, japones y ruso con plantilla ChatML, lo que facilita desplegar un asistente en un portatil o una estacion de trabajo con GPU de consumo mediante Ollama o LM Studio.
- Automatizacion de tool calling en flujos internos: la plantilla incluye formato `<tool_call>` con JSON, de modo que se puede conectar a APIs internas (consultas a bases de datos, envio de correos, operaciones CRUD) desde llama.cpp o vLLM con servidor compatible con OpenAI.
- Generacion de codigo en entornos sin conexion: al ejecutarse en local y estar calibrado con codigo Python (`iamtarun/python_code_instructions_18k_alpaca`), es adecuado para autocompletado y explicacion de fragmentos en entornos con requisitos de confidencialidad.
- Prototipado de asistentes con razonamiento: la plantilla "thinking-ready" y la presencia de CoT en la calibracion lo hacen util para experimentos de razonamiento paso a paso en investigacion, con Groq/llama.cpp como runtime ligero.
- Evaluacion y comparacion de tecnicas de cuantizacion: al existir una variante estandar de K-quants (`Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0`) en otro repositorio del mismo autor, este modelo sirve para comparar el impacto de i1/imatrix frente a cuantizacion estatica sobre un mismo modelo base.
- Filtrado de contenido y jailbreak research: el sufijo "UNCENSORED-heretic" indica un ajuste con menor rechazo, adecuado para estudios de seguridad y robustez, siempre que su uso respete la licencia y las politicas aplicables.
- Base para destilacion o fine-tuning adicional: al ser un GGUF de un modelo de 9,41B con licencia Apache 2.0, puede servir como referencia de calidad para pipelines de destilacion sobre modelos mas pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para `IQ4_XS` e `IQ4_NL` en 9,41B parametros: aproximadamente 5,5-6,5 GB para pesos, mas 1-2 GB para contexto y overhead, lo que situa el total practico en 7-9 GB.
- GPU recomendadas para latencia baja: NVIDIA RTX 4090 (24 GB), RTX 3090 (24 GB), A10G (24 GB) o A100 40/80 GB si se requiere concurrencia elevada.
- Cabe en GPU de consumo: RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 3060 12 GB; tambien en Apple Silicon con 16 GB o mas de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien es compatible con endpoints compatibles con OpenAI (etiqueta `endpoints_compatible`).
- No se declara throughput ni latencia concretos en la informacion disponible.
- Si se usan las variantes K-quants `Q5_K_M`/`Q6_K` del repositorio complementario, la VRAM sube a aproximadamente 7-8 GB (Q5) y 8-9 GB (Q6) para los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF` | 9,41B | no disponible | no disponible | apache-2.0 | GGUF en Hugging Face (imatrix) |
| `ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF` | 9,41B | no disponible | no disponible | apache-2.0 | GGUF estandar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) |
| `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic` (modelo base) | 9,41B | no disponible | no disponible | apache-2.0 | transformers/safetensors |
| `Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B` (linea upstream) | 9B (declarado) | no disponible | no disponible | no disponible | Hugging Face |

No hay datos publicados de rendimiento ni contexto para ninguna de las alternativas en la informacion disponible, por lo que la comparativa se limita a trazabilidad de linaje, formato y licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos, dominios de entrenamiento detallados ni evaluaciones de seguridad; no hay evidencia publicada de su comportamiento sobre temas sensibles.
- El sufijo "UNCENSORED-heretic" y la ausencia de filtros implican un mayor riesgo de respuestas no deseadas o inapropiadas en produccion; es necesario un filtro externo si se despliega a usuarios finales.
- No se documenta la longitud de contexto nativa; usar ventanas largas puede degradar la calidad y no esta cuantificado.
- La cuantizacion a 4 bits introduce perdida de precision frente al modelo base en safetensors; para tareas que exijan maxima fidelidad conviene comparar frente a las variantes `Q6_K` o `Q8_0`.
- La licencia es Apache 2.0, que permite uso comercial, pero el modelo base de terceros podria tener condiciones adicionales no visibles en esta ficha; conviene revisar la model card upstream antes de produccion.
- La plantilla ChatML contiene bloques de vision y video que no estan confirmados en los pesos cuantizados; no asumir capacidades multimodales.
- El modelo esta declarado con la libreria `transformers`, pero los pesos son GGUF: no se cargan con `AutoModelForCausalLM` sin un runtime compatible como llama.cpp o vLLM con soporte GGUF.
- No hay benchmarks publicados que confirmen calidad frente a otros destilados de 9B de la misma categoria.

## Enlaces

- Repositorio de cuantizacion: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Variante K-quants estandar: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Linea upstream: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
