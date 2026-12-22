# ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF

## Resumen

Repositorio de cuantizaciones GGUF estáticas del modelo Qwen2.5-7B-Instruct-abliterated-v2, publicado por el usuario ggufvault. Se trata de una versión "abliterated" (sin mecanismos de rechazo) del Qwen2.5-7B-Instruct original de Alibaba Cloud, convertida a formatos K-Quant de llama.cpp para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base tiene 7.615.616.512 parámetros (7,62B), arquitectura Qwen2ForCausalLM y una ventana de contexto de 32.768 tokens. La cuantización estática K-Quant se ha calibrado con el corpus bartowski_v6 (mezcla híbrida de chat, tool calling, código y chain-of-thought). El repositorio ofrece ficheros Q8_0, Q6_K, Q5_K_M y Q4_K_M, con un tamaño total de 25,5 GB.

Es relevante ahora porque permite desplegar localmente un modelo conversacional de 7B con contexto largo, soporte de tool calling y sin la censura del modelo original, con licencia Apache 2.0, lo que facilita su uso en entornos controlados y para investigación sobre seguridad y alineación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticas de llama.cpp) |
| Idiomas soportados | zho, eng, fra, spa, por, deu, ita, rus |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only de la familia Qwen2.5 de Alibaba Cloud, con 7,62B de parámetros y ventana de 32.768 tokens. Sobre él, huihui-ai aplicó una técnica de "abliteration" para eliminar los mecanismos de rechazo del modelo instruct original, produciendo la versión Qwen2.5-7B-Instruct-abliterated-v2. No se dispone en la información proporcionada de detalles sobre el proceso de abliteración (método exacto, capas intervenidas, datos de entrenamiento del upstream, uso de RLHF o DPO).

La cuantización GGUF es de tipo estática K-Quant mediante llama.cpp. La calibración usa el corpus bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (~20.480 tokens de calibración). La plantilla de chat es ChatML (heredada del modelo base, compatible con `--jinja`). Los parámetros de muestreo por defecto del `generation_config.json` son temperature=0.7, top_p=0.8, top_k=20 y repetition_penalty=1.05.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento, matemáticas y código (capacidades heredadas de Qwen2.5-7B-Instruct).
- Soporte de tool calling / function calling mediante etiquetas XML `<tool_call>` y `<tools>` en la plantilla Jinja.
- Capacidades multilingües en ocho idiomas: chino, inglés, francés, español, portugués, alemán, italiano y ruso.
- Modo "abliterated": el modelo no aplica los filtros de rechazo del original, lo que permite respuestas sin censura sobre temas que el modelo base rechazaría.
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para mantener historiales largos y documentación de producto en la ventana sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD o asistentes de IDE mediante la plantilla ChatML con secciones `<tools>`.
- Investigación sobre seguridad y alineación: al ser una versión abliterated, permite estudiar el comportamiento de un modelo sin mecanismos de rechazo y comparar respuestas frente al Qwen2.5-7B-Instruct original.
- Despliegue local en estaciones de trabajo: los ficheros Q4_K_M y Q5_K_M caben en GPUs de consumo (ver sección de hardware) y permiten ejecutar un asistente conversacional sin conexión a servicios en la nube.
- Agentes multi-paso en local: el soporte de tool calling y la ventana de 32K permiten construir agentes que encadenen llamadas a funciones dentro de un flujo de razonamiento.
- Generación de contenido multilingüe: cubre ocho idiomas (incluido español), adecuado para traducción, redacción y resúmenes en entornos con requisitos de privacidad.
- Evaluación de cuantizaciones: el repositorio permite comparar la degradación de calidad entre Q8_0, Q6_K, Q5_K_M y Q4_K_M sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,5 GB para Q8_0, 6,5 GB para Q6_K, 5,5 GB para Q5_K_M y 4,7 GB para Q4_K_M (estimación basada en el tamaño típico de estos K-Quants para 7,62B parámetros; no consta en la información proporcionada).
- GPU recomendadas: A100, H100 o L40S para despliegues de producción con mayor throughput; RTX 4090 o RTX 3090 para uso local de alta gama.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM usando Q4_K_M o Q5_K_M; Q8_0 requiere alrededor de 10 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (según la model card). No se menciona soporte de vLLM ni TGI para estos ficheros GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF | 7,62B | 32.768 | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Versión abliterated cuantizada |
| huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2 | 7,62B | 32.768 | apache-2.0 | Pesos originales (safetensors) | Modelo base de esta cuantización |
| Qwen/Qwen2.5-7B-Instruct | 7,62B | 32.768 | apache-2.0 | Pesos originales y GGUF de terceros | Modelo oficial con filtros de rechazo |
| ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF | 7,62B | 32.768 | apache-2.0 | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M, ...) | Variante iQuant del mismo modelo |

## Limitaciones y advertencias

- Al ser una versión abliterated, el modelo puede generar contenido que el Qwen2.5-7B-Instruct original rechazaría; no es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de 7B; conviene validar salidas en dominios sensibles.
- La abliteración puede degradar ligeramente el rendimiento en tareas estándar respecto al modelo original; no se han publicado benchmarks que lo cuantifiquen.
- La cuantización K-Quant introduce pérdida de precisión adicional respecto a los pesos originales en safetensors, especialmente en Q4_K_M.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base abliterated puede no estar cubierto por las mismas garantías que el Qwen2.5-7B-Instruct oficial; revisar los términos del repositorio huihui-ai antes de producción.
- El repositorio no incluye datos de benchmarks ni de latencia; el rendimiento real depende del runtime y del hardware.
- Los idiomas soportados son ocho; el rendimiento en idiomas fuera de esa lista no está garantizado.
- El modelo no tiene capacidades de visión ni audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Variante iQuant: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
