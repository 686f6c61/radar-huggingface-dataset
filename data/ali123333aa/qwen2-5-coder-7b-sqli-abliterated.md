# ali123333aa/qwen2.5-coder-7b-sqli-abliterated

## Resumen

`ali123333aa/qwen2.5-coder-7b-sqli-abliterated` es un modelo derivado de Qwen2.5-Coder-7B-Instruct que ha sido sometido a un proceso de "abliteración" (eliminación de mecanismos de rechazo de contenido) y posteriormente ajustado de forma específica para tareas de SQL injection. Lo publica el usuario ali123333aa en Hugging Face, sobre el checkpoint base `Goekdeniz-Guelmez/Josiefied-Qwen2.5-Coder-7B-Instruct-abliterated-v1`, ya abliterado en un paso anterior.

Se trata de un modelo de 7B parámetros orientado a código y conversación, con soporte nativo de tool calling y formato GGUF para inferencia local mediante llama.cpp. Su relevancia radica en ser un caso extremadamente específico de fine-tuning de seguridad ofensiva: un modelo coder abliterado, reentrenado con Unsloth para generar y asistir en consultas de SQL injection. Es un modelo de nicho, con apenas 202 descargas y sin métricas publicadas, pensado para investigación en seguridad y red teaming, no para despliegue comercial general.

La model card es mínima y solo documenta el proceso de cuantización y conversión a GGUF con Unsloth, sin detalles sobre el dataset de fine-tuning ni evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder), no disponible el detalle exacto de capas |
| Parametros totales | 7B (según nombre del modelo; no disponible el desglose verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el base Qwen2.5-Coder-7B-Instruct soporta 32K, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | GGUF Q4_K_M disponible; posible conversión adicional con llama.cpp |
| Idiomas soportados | inglés (`en` según metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-Coder-7B-Instruct: un transformer decoder-only de aproximadamente 7.000 millones de parámetros con atención de tipo causal y RoPE. El checkpoint intermedio (`Josiefied-Qwen2.5-Coder-7B-Instruct-abliterated-v1`) aplica un procedimiento de abliteración que elimina la dirección de rechazo en el espacio de activaciones, permitiendo que el modelo responda a solicitudes que el modelo original rechazaría.

Sobre esa base, el autor ha realizado un fine-tuning adicional orientado a SQL injection y ha convertido los pesos a GGUF con Unsloth, que acelera el entrenamiento y la cuantización. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO. Tampoco se describe ninguna innovación técnica propia más allá del pipeline de Unsloth (que aplica optimizaciones de memoria tipo FlashAttention-2 y gradient checkpointing durante el entrenamiento).

## Capacidades

- Generación de texto y conversación multi-turno.
- Generación y asistencia en código, con foco declarado en SQL injection.
- Soporte de tool calling / function calling (heredado de Qwen2.5-Coder-Instruct).
- Capacidad de razonamiento paso a paso en tareas de programación.
- Multilingüe limitado: los metadatos solo declaran inglés.
- Al estar abliterado, responde a solicitudes que el modelo original rechazaría por contenido de seguridad.
- No dispone de visión, audio ni modalidades adicionales.

## Casos de uso

- Investigación en seguridad ofensiva: generación y análisis de payloads de SQL injection en entornos controlados de laboratorio, aprovechando el fine-tuning específico del autor.
- Red teaming y pentesting autorizado: asistencia en la identificación de vectores de inyección SQL sobre aplicaciones propias o con permiso explícito, usando el modelo como generador de hipótesis de ataque.
- Formación y concienciación en seguridad: construcción de ejemplos didácticos de ataques SQLi y sus contramedidas, siempre en entornos aislados.
- Auditoría de código legacy: revisión de consultas SQL concatenadas en aplicaciones heredadas para detectar patrones vulnerables, aprovechando la base coder del modelo.
- Automatización de generación de tests de seguridad: creación de casos de prueba que validen defensas contra inyección en pipelines de QA.
- Desarrollo de filtros defensivos: uso del modelo para generar cargas maliciosas que alimenten conjuntos de datos de entrenamiento de WAF o validadores de entrada.
- Experimentación con técnicas de abliteración: comparación del comportamiento del modelo frente a versiones no abliteradas para estudiar el efecto de la eliminación de rechazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada (inferencia): alrededor de 4,5-5 GB para la cuantización Q4_K_M en GGUF; en fp16 serían necesarios unos 14-15 GB.
- GPU recomendadas: para GGUF Q4_K_M, cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) funciona con holgura; en fp16 se recomienda A100 40GB, H100 80GB o RTX 4090 (24 GB).
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ali123333aa/qwen2.5-coder-7b-sqli-abliterated --jinja`), Ollama, vLLM (con el checkpoint safetensors), TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ali123333aa/qwen2.5-coder-7b-sqli-abliterated | 7B | no disponible en ficha | Apache 2.0 | HF, GGUF |
| Goekdeniz-Guelmez/Josiefied-Qwen2.5-Coder-7B-Instruct-abliterated-v1 | 7B | 32K (heredado, no confirmado aquí) | Apache 2.0 | HF |
| Qwen2.5-Coder-7B-Instruct (original) | 7B | 32K | Apache 2.0 | HF, oficial Qwen |
| Qwen2.5-Coder-7B-Instruct-abliterated (variantes de la comunidad) | 7B | 32K | Apache 2.0 | HF |

## Limitaciones y advertencias

- Riesgo alto de uso malicioso: el fine-tuning está orientado explícitamente a SQL injection; su uso contra sistemas sin autorización es ilegal en la mayoría de jurisdicciones.
- Alucinaciones: como modelo coder de 7B, puede inventar sintaxis SQL o vulnerabilidades inexistentes; requiere validación en laboratorio.
- Sesgos: no se documentan análisis de sesgo; hereda los del base Qwen2.5-Coder, sesgado hacia código y contenido en inglés.
- Idiomas: los metadatos solo declaran inglés; el rendimiento en castellano no está verificado.
- Licencia: Apache 2.0 permite uso comercial en teoría, pero la finalidad del modelo (abliterado + SQLi) puede entrar en conflicto con políticas de proveedores y legislación de ciberseguridad; revisar el marco legal antes de cualquier uso.
- Contexto: no confirmado en la ficha; no asumir 32K sin verificar el tokenizer y config del checkpoint.
- Producción: adecuado solo para entornos aislados de investigación; no recomendado como asistente general ni expuesto a usuarios sin filtros adicionales.
- Calidad de la model card muy baja: sin detalles de dataset ni evaluación, lo que impide reproducir el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ali123333aa/qwen2.5-coder-7b-sqli-abliterated
- Modelo base: https://huggingface.co/Goekdeniz-Guelmez/Josiefied-Qwen2.5-Coder-7B-Instruct-abliterated-v1
- Unsloth: https://github.com/unslothai/unsloth
- Qwen2.5-Coder (modelo original): https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
