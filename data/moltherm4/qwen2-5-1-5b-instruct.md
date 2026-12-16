# moltherm4/Qwen2.5-1.5B-Instruct

## Resumen

Qwen2.5-1.5B-Instruct es la variante instruction-tuned de 1.500 millones de parámetros de la familia Qwen2.5, desarrollada por el equipo Qwen de Alibaba Cloud. Este repositorio concreto (`moltherm4/Qwen2.5-1.5B-Instruct`) es una réplica o reempaquetado del modelo oficial `Qwen/Qwen2.5-1.5B-Instruct`, publicado bajo licencia Apache 2.0 y orientado a generación de texto conversacional en inglés.

El modelo emplea una arquitectura transformer causal con RoPE, SwiGLU, RMSNorm, sesgo en las proyecciones QKV y embeddings de palabras atados. Cuenta con 28 capas, 12 cabezas de atención para Q y 2 para KV (GQA), y un total de 1,54 mil millones de parámetros (1,31 mil millones sin contar embeddings). Su ventana de contexto es de 32.768 tokens con capacidad de generar hasta 8.192 tokens.

Es relevante porque representa el escalón más pequeño de la familia Qwen2.5 con soporte de contexto largo, entrenamiento específico en código y matemáticas, y capacidad multilingüe declarada de más de 29 idiomas. Su tamaño reducido lo hace apto para inferencia en GPU de consumo y despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, sesgo QKV y embeddings atados |
| Parametros totales | 1,54B (1.543.714.304 según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (generación hasta 8.192 tokens) |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en safetensors, compatible con cuantización estándar de transformers/llama.cpp) |
| Idiomas soportados | La model card declara más de 29 idiomas (chino, inglés, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, vietnamita, tailandés, árabe, etc.); los metadatos del Hub solo listan `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 28 |
| Cabezas de atención | 12 para Q, 2 para KV (GQA) |
| Tamaño del repositorio | 3,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con 28 capas, atención con query-key-value bias, RoPE para codificación posicional, activación SwiGLU y normalización RMSNorm. Utiliza embeddings de palabras atados (tied word embeddings) y atención con grouped-query attention (GQA) con 12 cabezas de query y 2 de key/value, lo que reduce el coste de memoria del KV cache durante la inferencia.

El entrenamiento se realizó en dos fases: pretraining y post-training (instruction tuning). La model card indica que Qwen2.5 incorpora mejoras sobre Qwen2 en conocimiento, código y matemáticas gracias a modelos expertos especializados en esos dominios, así como mejoras en seguimiento de instrucciones, generación de textos largos (más de 8K tokens), comprensión de datos estructurados (tablas) y generación de salidas estructuradas como JSON. También se menciona una mayor resiliencia frente a la diversidad de system prompts. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento, código y matemáticas con mejoras específicas declaradas frente a Qwen2.
- Generación de textos largos, superior a 8K tokens.
- Comprensión y generación de datos estructurados, incluyendo tablas y salidas JSON.
- Seguimiento de instrucciones y adaptación a system prompts diversos, orientado a role-play y chatbots.
- Capacidad multilingüe declarada de más de 29 idiomas (aunque los metadatos del Hub solo etiquetan inglés).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte explícito de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto, lo que permite mantener historiales largos de interacción y documentos de referencia en la misma ventana sin truncar.
- Generación de código en pipelines de desarrollo: su entrenamiento con modelos expertos en código lo hace adecuado para autocompletado, generación de funciones y explicación de fragmentos, integrable vía `transformers` en herramientas de CI/CD o asistentes de IDE.
- Extracción y generación de JSON estructurado: la mejora declarada en salidas estructuradas permite usarlo para convertir texto libre en objetos JSON validables en flujos de integración de datos.
- Procesamiento de tablas y documentos estructurados: su capacidad de comprensión de datos tabulares lo hace útil para resúmenes y consultas sobre tablas extraídas de informes.
- Prototipado rápido en GPU de consumo: con 1,54B de parámetros y pesos en safetensors, puede ejecutarse en tarjetas de gama media para pruebas de concepto de chatbots y asistentes.
- Traducción y asistencia multilingüe: la model card declara soporte de más de 29 idiomas, lo que permite usarlo en tareas de traducción y atención multilingüe, aunque los metadatos del Hub solo etiquetan inglés.
- Generación de textos largos: con hasta 8.192 tokens de generación, es apto para redacción de informes, resúmenes extensos y borradores de documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al blog oficial de Qwen2.5 y a la documentación de Qwen para consultar evaluaciones detalladas y métricas de velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,1 GB solo para pesos, más overhead de KV cache y activaciones; en la práctica, entre 4 y 6 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6-2 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 1-1,5 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 con contexto moderado; A100, H100 o L40S para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090 y similares; en 4 bits puede caber en GPUs de 4-6 GB.
- Opciones de despliegue: `transformers` (requiere versión igual o superior a 4.37.0 para evitar `KeyError: 'qwen2'`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en general cualquier runtime compatible con arquitectura Qwen2 (llama.cpp, Ollama, vLLM) siempre que soporte el modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card enlaza a la página de speed benchmark de Qwen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (este repo) | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens (según familia Qwen2.5) | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens (según familia Qwen2.5) | Apache 2.0 | Hugging Face |
| Qwen2-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face |

Los datos de rendimiento comparativo entre estas variantes no están disponibles en la información proporcionada; la model card remite al blog oficial de Qwen2.5 para evaluaciones detalladas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado con datos web a gran escala, es esperable que herede sesgos de esos datos.
- Riesgo de alucinación: como todo modelo de 1,5B parámetros, la capacidad de conocimiento factual es limitada y el riesgo de alucinación es mayor que en modelos de mayor tamaño.
- Limitaciones de contexto o idioma: aunque la model card declara más de 29 idiomas, los metadatos del Hub solo etiquetan inglés; el rendimiento en otros idiomas no está verificado en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información proporcionada.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y es un reempaquetado de un modelo oficial; para producción conviene verificar la integridad de los pesos frente al repositorio original `Qwen/Qwen2.5-1.5B-Instruct`. Requiere `transformers` 4.37.0 o superior.
- El tamaño de 1,54B limita tareas de razonamiento complejo y agentes multi-paso; no se documenta soporte explícito de tool calling en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/moltherm4/Qwen2.5-1.5B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Modelo oficial instruction-tuned: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmark de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Licencia: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/main/LICENSE
- Paper Qwen2: https://arxiv.org/abs/2407.10671
