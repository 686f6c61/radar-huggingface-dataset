# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF es un repositorio de cuantizaciones GGUF estáticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp a partir del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, una variante afinada con SFT y destilación sobre la arquitectura Qwen3.5 de 4,54B de parámetros. El modelo upstream se presenta como una versión "uncensored" orientada a razonamiento y matemáticas, con soporte de tool calling mediante formato ChatML y etiquetas específicas de llamada a herramientas.

El interés práctico de este repositorio reside en que empaqueta el modelo en formatos listos para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con tamaños que van de 2,97 GB (Q4_K_M) a 4,61 GB (Q8_0), lo que permite desplegarlo en GPU de consumo. La licencia declarada es Apache 2.0 y los idiomas soportados según los metadatos son inglés, chino, coreano, japonés, español y ruso.

No se dispone de información sobre la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks en la documentación proporcionada, por lo que esos apartados se marcan como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, según metadatos) |
| Parametros totales | 4.326.350.848 (4,33B según metadatos del Hub; 4,54B según la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | Inglés (en), chino (zh), coreano (ko), japonés (ja), español (es), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base usa safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, un transformer de 4,33-4,54B de parámetros. La model card etiqueta el modelo con los términos reasoning, distillation, deepseek, sft, mtp y math, lo que sugiere que el modelo upstream se obtuvo mediante destilación y ajuste supervisado (SFT) orientado a razonamiento y matemáticas, con posible uso de multi-token prediction (MTP). No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Este repositorio concreto no entrena el modelo: aplica una conversión estática a K-Quants mediante llama.cpp sobre los pesos del modelo base. La model card menciona además un repositorio hermano con cuantizaciones ponderadas iMatrix (iQuants) para quienes necesiten mayor compresión.

## Capacidades

- Generación de texto conversacional con plantilla ChatML (`<|im_start|>` / `<|im_end|>`).
- Razonamiento y matemáticas, según las etiquetas reasoning y math de la model card.
- Soporte de tool calling / function calling mediante bloque `<tools>` en el prompt de sistema y etiquetas `<tool_call>` en la respuesta.
- Capacidades multilingües en inglés, chino, coreano, japonés, español y ruso.
- Compatibilidad con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- Modo "uncensored": el modelo upstream está ajustado para reducir rechazos, lo que implica menor alineación de seguridad.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido explícito.

## Casos de uso

- Asistente local de programación: con 4,3B de parámetros y cuantización Q4_K_M (2,97 GB) puede ejecutarse en un portátil con GPU de 6-8 GB y usarse como autocompletado o chat de código sin enviar datos a la nube.
- Automatización de agentes con tool calling: el formato `<tools>` / `<tool_call>` permite integrarlo en pipelines que invocan APIs o funciones locales, por ejemplo un agente que consulta bases de datos o ejecuta scripts.
- Resolución de problemas matemáticos paso a paso: las etiquetas reasoning y math indican un ajuste específico para cadenas de razonamiento, útil en herramientas educativas o de verificación de cálculos.
- Atención al cliente multilingüe en local: al soportar seis idiomas y ejecutarse en Ollama, puede desplegarse en entornos con requisitos de privacidad (sanidad, legal, administración) donde no se permite salida a servicios externos.
- Generación de contenido en español sin filtros corporativos: la variante "uncensored" es adecuada para proyectos de escritura creativa o investigación lingüística donde los rechazos del modelo base resultan limitantes.
- Prototipado rápido con LM Studio o Jan: los archivos GGUF se cargan directamente en interfaces de escritorio, lo que permite evaluar el modelo en horas sin infraestructura de servidores.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece cuatro niveles (Q8_0 a Q4_K_M) para medir la degradación de calidad frente al ahorro de memoria en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima según cuantización (datos de la model card):
  - Q8_0: 4,61 GB de archivo, ~5,6 GB de RAM/VRAM.
  - Q6_K: 3,72 GB de archivo, ~4,5 GB de RAM/VRAM.
  - Q5_K_M: 3,33 GB de archivo, ~4,0 GB de RAM/VRAM.
  - Q4_K_M: 2,97 GB de archivo, ~3,7 GB de RAM/VRAM.
- GPU de consumo: cabe en tarjetas con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) usando Q4_K_M o Q5_K_M; Q8_0 requiere ~6 GB y puede ir justo en 8 GB.
- GPU de datacenter: A100, H100 y similares son sobredimensionadas para este tamaño; el modelo está pensado para ejecución local.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/ggufvault/...:Q4_K_M`), LM Studio, Jan, Open WebUI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (GGUF) | 4,33-4,54B | No disponible | Apache 2.0 | Hugging Face (GGUF) |
| Qwen3.5-4B base (referencia de arquitectura) | ~4B | No disponible | No disponible | No disponible en esta búsqueda |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B (línea upstream) | ~4B | No disponible | No disponible | Hugging Face |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (modelo base) | ~4,3B | No disponible | Apache 2.0 | Hugging Face (safetensors) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo upstream está etiquetado como "uncensored" y "heretic": reduce los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o dañino. No es recomendable en aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación propio de un modelo de 4B, especialmente en tareas de conocimiento factual sin recuperación aumentada.
- La longitud de contexto no está documentada, por lo que no debe asumirse una ventana amplia sin verificación empírica.
- Aunque la licencia declarada es Apache 2.0, el modelo base proviene de una cadena de derivaciones (Jackrong → xtools-at → ggufvault) cuyas licencias y condiciones no se detallan; conviene revisar cada eslabón antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Las cuantizaciones K-Quants estáticas pueden degradar el razonamiento matemático más que las iQuants ponderadas; para tareas sensibles se recomienda Q6_K o Q8_0.
- El soporte de tool calling depende de que el runtime respete el formato ChatML con `<tools>` y `<tool_call>`; runtimes que no lo implementen pueden producir salidas malformadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Línea upstream: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Repositorio iQuants: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
