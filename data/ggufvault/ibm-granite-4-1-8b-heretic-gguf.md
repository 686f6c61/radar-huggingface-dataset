# ggufvault/IBM-granite-4.1-8b-heretic-GGUF

## Resumen

`ggufvault/IBM-granite-4.1-8b-heretic-GGUF` es un repositorio de pesos cuantizados en formato GGUF de un modelo derivado de IBM Granite 4.1 de 8B, publicado por el usuario ggufvault el 21 de diciembre de 2026. El modelo subyacente, `heretic-org/IBM-granite-4.1-8b-heretic`, es una variante "abliterated" (sin censura) de `ibm-granite/granite-4.1-8b`, orientada a reducir los rechazos del modelo original.

La ficha del repositorio indica 8.380.551.168 parámetros totales (≈8,38B), arquitectura `GraniteForCausalLM` y una ventana de contexto máxima de 131.072 tokens. El repositorio original de IBM ocupa 27,3 GB y las cuantizaciones son de tipo estático K-Quant generadas con llama.cpp.

Es relevante para desarrolladores que quieran desplegar localmente, con Ollama, llama.cpp o LM Studio, un modelo de 8B de contexto largo y comportamiento conversacional menos restrictivo que el modelo original de IBM, con implicaciones de seguridad que conviene evaluar antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `GraniteForCausalLM` (transformer causal) |
| Parámetros totales | 8.380.551.168 (≈8,38B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticas); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado `i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo con cuantizaciones) |
| Modelo base | `heretic-org/IBM-granite-4.1-8b-heretic` |
| Linaje original | `ibm-granite/granite-4.1-8b` |
| Stop/EOS tokens | `<|end_of_text|>` |
| Plantilla de chat | Jinja2 embebida en el GGUF (`--jinja`) |
| Calibración | `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT) |
| Tamaño del repo | 27,3 GB |

## Arquitectura y entrenamiento

Arquitectura transformer causal de 8,38B parámetros identificada por el autor como `GraniteForCausalLM`, con una ventana de contexto de 131.072 tokens (128K). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni técnicas de alineación (RLHF/DPO) del modelo original; el repositorio no las detalla.

El modelo es una variante "abliterated" generada a partir de `ibm-granite/granite-4.1-8b`: según las cifras copiadas en la model card, la modificación reduce los rechazos de 409/416 (modelo original de IBM) a 5/416 sobre un conjunto de 416 pruebas, con una divergencia KL de 0,0285 frente al original. Los archivos GGUF se generaron con llama.cpp mediante cuantización K-Quant estática, calibrada con `bartowski_v6`, una mezcla de chat multi-turno, tool calling, cadenas de razonamiento matemáticas y código.

## Capacidades

- Generación de texto conversacional, con plantilla Jinja2 embebida y soporte de turnos multi-turno.
- Contexto largo de hasta 131.072 tokens.
- Soporte de tool calling / function calling: la plantilla de chat define el formato `<tools>...</tools>` y `<tool_call></tool_call>` con JSON de argumentos.
- Soporte de trabajo con documentos: la plantilla incluye el modo `<documents>...</documents>` para responder alineado con hechos proporcionados.
- Comportamiento "decensored"/"uncensored": reducción de rechazos según las pruebas del autor (5/416 frente a 409/416).
- Idiomas soportados: no disponible.
- Razonamiento, matemáticas y código: no se documenta más allá de la mezcla de calibración usada para cuantizar.

## Casos de uso

- Asistente conversacional local: despliegue con Ollama o llama.cpp para chats privados, aprovechando los 128K tokens de contexto para mantener conversaciones largas y referencias a documentos extensos.
- Generación de código asistida en entorno local: los archivos GGUF se integran en editores o asistentes con llama.cpp, y el formato GGUF reduce el consumo de VRAM frente a los pesos originales.
- Procesamiento de documentos largos: el modelo puede recibir ficheros muy extensos (hasta 128K tokens) mediante la plantilla de documentos, útil para resúmenes y extracción de información en local.
- Agentes con tool calling: la plantilla incluye el formato de tool calling estándar, lo que permite integrar el modelo en flujos de agente que invoquen funciones externas en entornos controlados.
- Experimentación en seguridad y red teaming: la variante abliterated reduce los rechazos y sirve para estudiar comportamientos de modelos sin restricciones, siempre en entornos aislados y con supervisión.
- Despliegue en GPU de consumo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo de 8B en GPUs de gama alta para consumidores, con LM Studio, Jan o Open WebUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas cifras facilitadas por el autor del modelo base son las de rechazos y divergencia KL:

| Métrica | Este modelo | Modelo original (`ibm-granite/granite-4.1-8b`) |
|---|---|---|
| Divergencia KL | 0,0285 | 0 (por definición) |
| Rechazos | 5/416 | 409/416 |

## Requisitos de hardware

- VRAM estimada para inferencia (sin datos oficiales; estimaciones orientativas): Q4_K_M ≈ 5 GB, Q5_K_M ≈ 5,7 GB, Q6_K ≈ 6,6 GB y Q8_0 ≈ 8,9 GB, más memoria para la caché KV, que con 128K de contexto puede crecer notablemente según el modelo.
- GPUs recomendadas: para contexto largo en 128K, GPU con 24 GB o más (RTX 4090, A6000, A100 o H100). No hay cifras de latencia ni de throughput en la información disponible.
- GPU de consumo: las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de 8 GB o más en contexto corto; con contexto largo se requiere más memoria.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según los tags de la model card.
- Repositorio separado con cuantizaciones iQuant (IQ4_NL, IQ4_XS, IQ3_M) para menor huella de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este repositorio | 8,38B | 131.072 tokens | apache-2.0 | GGUF en Hugging Face | Variante abliterated cuantizada |
| `heretic-org/IBM-granite-4.1-8b-heretic` | 8,38B | 131.072 tokens | apache-2.0 | Pesos originales | Modelo base de este repo; 5/416 rechazos según autor |
| `ibm-granite/granite-4.1-8b` | 8,38B | 131.072 tokens | apache-2.0 | Pesos originales | Modelo de IBM; 409/416 rechazos según el autor de la variante |

No se han facilitado comparativas con modelos de otros proveedores de tamaño similar.

## Limitaciones y advertencias

- La variante abliterated reduce deliberadamente los rechazos del modelo original; puede producir contenido inapropiado o dañino con más frecuencia. No debería desplegarse en aplicaciones orientadas al público sin filtros adicionales.
- La divergencia KL de 0,0285 frente al original indica cambios en la distribución de probabilidad: puede degradar la calidad en tareas sensibles.
- Riesgo de alucinación: no disponible en la model card; los modelos de 8B suelen tener tasas no despreciables en contexto largo.
- Idiomas soportados no disponibles; conviene validar el comportamiento en castellano antes de usarlo.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado.
- No se publican benchmarks estándar que permitan evaluar la calidad tras la cuantización y la modificación.
- El contexto de 128K incrementa la memoria de la caché KV; conviene probar el despliegue objetivo antes de producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/IBM-granite-4.1-8b-heretic-GGUF
- Modelo base: https://huggingface.co/heretic-org/IBM-granite-4.1-8b-heretic
- Modelo original de IBM: https://huggingface.co/ibm-granite/granite-4.1-8b
- Repositorio de cuantizaciones iQuant: https://huggingface.co/ggufvault/IBM-granite-4.1-8b-heretic-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
