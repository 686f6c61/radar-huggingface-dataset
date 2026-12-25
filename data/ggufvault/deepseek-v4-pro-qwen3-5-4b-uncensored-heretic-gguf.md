# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic en formato GGUF es una conversión cuantizada del modelo base `xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic`, realizada por el usuario ggufvault. Se trata de un modelo de generación de texto de aproximadamente 4,54 mil millones de parámetros, con arquitectura Qwen3_5ForConditionalGeneration, derivado de la línea ascendente `Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B`. La variante "UNCENSORED-heretic" indica que el modelo ha sido sometido a un proceso de desbloqueo (abliteración o eliminación de rechazos) tras un entrenamiento de destilación y SFT.

El interés de esta ficha reside en que empaqueta el modelo en cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listas para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter. Su tamaño reducido permite desplegarlo en hardware de consumo. El modelo declara soporte para seis idiomas (inglés, chino, coreano, japonés, español y ruso), modo razonamiento con etiquetas think y plantilla ChatML lista para tool calling.

La relevancia actual radica en la popularidad de los modelos cuantizados de 4B para inferencia local y en el ecosistema de herramientas derivadas de llama.cpp que permiten integrar el modelo en entornos de desarrollo con muy poca infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer decoder-only) |
| Parametros totales | 4.326.350.848 (~4,54B segun badges del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | K-Quant estaticos: Q8_0, Q6_K, Q5_K_M, Q4_K_M (iQuants IQ4_NL, IQ4_XS, IQ3_M en repo i1-GGUF separado) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con chat template Jinja2 embebida |

## Arquitectura y entrenamiento

La arquitectura del modelo base es Qwen3_5ForConditionalGeneration, un transformer decoder-only con atención causal estándar. La model card de la conversión no detalla hiperparámetros internos (número de capas, dimensiones de ocultas, heads, ventana de atención) ni el número de tokens consumidos en el preentrenamiento. Los tags del repositorio indican que el modelo ha pasado por destilación sobre DeepSeek, SFT y MTP (multi-token prediction), además de pertenecer a la familia Qwen 3.5, lo que sugiere que el autor del modelo base combinó el entrenamiento de un modelo Qwen 3.5 con datos o trazas de razonamiento de DeepSeek. No se dispone de información sobre el uso de RLHF o DPO.

La conversión GGUF realizada por ggufvault no reentrena los pesos: aplica cuantización estática K-Quant mediante llama.cpp con un corpus de calibración propio, `bartowski_v6` (GGUFVault v6 Hybrid: chat, herramientas, código y cadena de pensamiento). Ese corpus combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con parámetros `--chunks 40 --chunk 512`, es decir, aproximadamente 20.480 tokens de calibración. La plantilla de chat Jinja2 embebida es versión de terceros con soporte de visión y vídeo en el template, aunque el repositorio no declara capacidades multimodales.

## Capacidades

- Generación de texto en modo conversacional multi-turno con plantilla ChatML.
- Razonamiento con modo "thinking": el chat template es "Thinking-Ready" y el modelo usa etiquetas think para cadenas de pensamiento, según se infiere de sus tags y de la plantilla incluida.
- Tool calling / function calling siguiendo el formato ChatML con bloque `<tool_call>` y contenido JSON.
- Razonamiento matemático (tag `math`) y generación de código (cuantizado con datos de código Python en la calibración).
- Multilingüe: inglés, chino, coreano, japonés, español y ruso declarados.
- Soporte de system prompt y mensajes de sistema.
- Variante "UNCENSORED-heretic": el modelo ha sido modificado para eliminar rechazos de seguridad, por lo que no aplica filtros de contenido (véase Limitaciones).
- Compatible con endpoints estándar tipo OpenAI (tag `endpoints_compatible`).

## Casos de uso

- Asistente local de desarrollo: integrado en Ollama o LM Studio como endpoint compatible con OpenAI, permite autocompletado y generación de código Python en entornos donde no se puede enviar código a la nube; el tag `mtp` y el tipo K-Quant Q5_K_M lo mantienen ejecutable en una GPU de 8 GB.
- Razonamiento matemático y tutoría: la presencia del tag `math` y el modo chain-of-thought en etiquetas think permiten usarlo como solver paso a paso en notebooks locales; su calibración con gsm8k refuerza este perfil.
- Agentes con tool calling: la plantilla ChatML con `<tool_call>` y JSON permite orquestar llamadas a funciones en pipelines de automatización (por ejemplo, consultas a APIs internas de empresa) en entornos de 4-8 GB de VRAM.
- Traducción asistida multilingüe: con seis idiomas declarados (incluido español y ruso), sirve para tareas de traducción inglés-chino o japonés-inglés en aplicaciones de chat locales, aunque la calidad no está avalada por benchmarks.
- Generación de texto creativo y contenido sin filtros: al tratarse de una variante "UNCENSORED", encaja en entornos de investigación sobre alineación o red-teaming donde se necesita un modelo que no rechace peticiones.
- Clasificación y resumen de documentos en contexto corto: el tamaño de 4,54B permite ejecutarlo junto a otros modelos en la misma máquina, siendo útil para tareas auxiliares (etiquetado, extracción de entidades) en pipelines con llama.cpp.
- Educación sobre modelos de lenguaje: la disponibilidad simultánea de cinco cuantizaciones (de Q8_0 a Q4_K_M) permite estudiar el efecto de la cuantización sobre la calidad de salida con comparaciones medibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM aproximada para inferencia (estimaciones típicas para un transformer decoder-only de 4,3B parámetros en GGUF, no confirmadas en el repo):
  - Q8_0: ~4,6 GB de pesos más overhead de KV cache, en torno a 5-6 GB en total.
  - Q6_K: ~3,5-4 GB de pesos.
  - Q5_K_M: ~3,0-3,5 GB de pesos.
  - Q4_K_M: ~2,5-3 GB de pesos.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para mayor margen; A100/H100 no son necesarias salvo para servir múltiples instancias.
- Cabe en GPU de consumo: sí; Q4_K_M entra en tarjetas de 4 GB y Q8_0 en 8 GB, con contexto moderado.
- Opciones de despliegue declaradas en la model card: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; también endpoints compatibles con OpenAI (tag `endpoints_compatible`). No se menciona soporte para vLLM ni TGI.
- Latencia y throughput: no disponibles (no se han publicado mediciones en la información proporcionada).
- Repo en el Hub: 14,6 GB, lo que incluye los 4 ficheros GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF | ~4,54B | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Base de este análisis; variante sin censura. |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | ~4,54B | no disponible | apache-2.0 | safetensors / transformers | Modelo base sin cuantizar del que procede esta conversión; útil como referencia de calidad. |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | Línea ascendente sin la modificación "uncensored"; licencia y contexto no confirmados en la información disponible. |
| Qwen/Qwen3-4B u otros Qwen 3.5 de ~4B | ~4B | varía | según variante | safetensors / GGUF | Alternativa del mismo rango de tamaño, orientada a chat y razonamiento; no se han comparado benchmarks en los datos disponibles. |

## Limitaciones y advertencias

- La variante "UNCENSORED-heretic" ha eliminado mecanismos de rechazo; el modelo puede producir contenido sensible, ofensivo o peligroso. No es apta para aplicaciones cara al público sin capa de moderación propia.
- Riesgo de alucinación no evaluado: no hay benchmarks publicados en la información disponible, por lo que se recomienda validar las salidas en tareas críticas.
- La longitud de contexto no se especifica en la ficha del repo, por lo que no conviene asumir ventanas superiores a los valores recomendados para modelos Qwen 3.5 sin confirmación.
- El chat template Jinja2 incluido contempla visión y vídeo (etiquetas `<|vision_start|>`, `<|image_pad|>`), pero el repositorio no declara capacidades multimodales; no debe asumirse que el modelo procese imágenes.
- La calibración GGUF procede de un corpus propio del cuantizador (bartowski_v6 + OpenHermes + GSM8K + Python code instructions); puede introducir sesgos hacia código Python y matemáticas en detrimento de otros dominios.
- La licencia apache-2.0 cubre los pesos GGUF y, presumiblemente, el modelo base, pero no se detallan restricciones adicionales del entrenamiento heredado; conviene revisar la licencia del modelo ascendente (Jackrong) antes de un uso comercial.
- El tamaño de 4,54B limita el razonamiento complejo frente a modelos de 7B+ o MoE; el modo "thinking" puede degradar el tiempo de respuesta en CPU.
- El modelo solo ha sido probado, según la información disponible, en llama.cpp/Ollama/LM Studio; no hay evidencias de estabilidad en vLLM, TGI u otros servidores de alto rendimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Repositorio i1 (iQuants): https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Línea ascendente: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
