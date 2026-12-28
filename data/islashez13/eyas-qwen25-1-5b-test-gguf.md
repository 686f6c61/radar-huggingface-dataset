# islashez13/eyas-qwen25-1.5b-test-gguf

## Resumen

Eyas test GGUF (Q4_K_M) es una cuantización en formato GGUF de un modelo derivado de Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario islashez13. El modelo base es un transformer decoder-only de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones), ajustado mediante un adaptador LoRA identificado como islashez13/eyas-qwen25-1.5b-adapter-s10 (etiqueta "s10") y posteriormente convertido a GGUF con cuantización Q4_K_M para su uso con llama.cpp.

La relevancia de esta publicación es limitada y experimental: la model card indica explícitamente que está "built for on-phone testing", es decir, orientada a pruebas de inferencia en dispositivos móviles. El repositorio tiene 0 descargas y 0 likes, y no incluye información sobre licencia, idiomas soportados, pipeline ni evaluación de calidad. Se trata, por tanto, de un artefacto de prueba más que de un modelo listo para producción.

El archivo principal es `eyas-test-q4km.gguf`, de 986.054.688 bytes (aproximadamente 940 MiB), con hash SHA-256 `7ec06cbd8d6ee2b798b2e04789f98d81b5057f02c21d68379321490842cba7c9`. El tamaño total del repositorio es de 1,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, segun documentacion publica de Qwen) |
| Tipos de cuantizacion | Q4_K_M (llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen2.5-1.5B-Instruct: un transformer decoder-only con atención completa y mecanismos estándar de Qwen2.5 (RoPE, RMSNorm, SwiGLU). Sobre ese modelo se aplicó un adaptador LoRA (islashez13/eyas-qwen25-1.5b-adapter-s10) y el resultado se cuantizó a Q4_K_M mediante llama.cpp.

No se dispone de información sobre el dataset de ajuste, el número de tokens de entrenamiento, la composición de los datos ni si se emplearon técnicas de RLHF o DPO en el adaptador. Tampoco se documentan innovaciones técnicas específicas más allá del procedimiento estándar de fine-tuning con LoRA y cuantización posterior. La model card se limita a listar el modelo base, el adaptador, el tipo de cuantización, el nombre del archivo, su tamaño y su hash.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-1.5B-Instruct (etiqueta "conversational" en el Hub).
- Razonamiento básico y generación de código de complejidad limitada, en línea con las capacidades del modelo base de 1,5B parámetros.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este adaptador concreto (el modelo base Qwen2.5-1.5B-Instruct sí lo soporta según su documentación pública).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el modelo base Qwen2.5 soporta múltiples idiomas, pero no se documenta el efecto del adaptador).
- Capacidades especiales (modo thinking, visión, audio): no disponible. El modelo base es exclusivamente de texto.

## Casos de uso

- Pruebas de inferencia en dispositivos móviles: el propósito declarado del modelo es "on-phone testing". Su tamaño de 940 MiB en Q4_K_M permite cargarlo en teléfonos con 2-4 GB de RAM libre usando llama.cpp o bindings móviles, y medir latencia y consumo en hardware real.
- Prototipado rápido de asistentes conversacionales locales: al ser un GGUF de 1,5B, puede ejecutarse en portátiles sin GPU dedicada mediante llama.cpp u Ollama, sirviendo para validar flujos de chat antes de escalar a modelos mayores.
- Evaluación de adaptadores LoRA: el modelo permite comparar el comportamiento del adaptador "s10" frente al Qwen2.5-1.5B-Instruct original en tareas concretas, verificando si el ajuste introduce regresiones o mejoras.
- Integración en aplicaciones de escritorio offline: con 940 MiB de pesos, cabe en aplicaciones que requieran un asistente embebido sin conexión, como editores de texto o herramientas de notas, siempre que las expectativas de calidad se ajusten a un modelo de 1,5B.
- Base para experimentos de cuantización: al ser un GGUF Q4_K_M, puede usarse como referencia para comparar perplejidad y calidad frente a otras cuantizaciones (Q5_K_M, Q8_0) del mismo adaptador.
- Educación y demostraciones: útil en talleres sobre fine-tuning con LoRA y despliegue con llama.cpp, ya que el repositorio documenta la cadena completa (base, adaptador, cuantización, hash) de forma explícita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB en Q4_K_M (el archivo pesa 940 MiB; hay que sumar el contexto KV cache, que crece con la longitud de secuencia).
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; tarjetas como RTX 3050, RTX 4060 o superiores ejecutarán el modelo con holgura. En GPU de datacenter (A100, H100) el modelo estará infrautilizado.
- Compatibilidad con GPU de consumo: sí, cabe en GPUs de gama baja y media; también funciona en CPU y en dispositivos móviles con 2-4 GB de RAM libre.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF. vLLM y TGI no son la opción natural para GGUF aunque existen soportes parciales.
- Latencia y throughput estimados: no disponible. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eyas test GGUF (este modelo) | 1,5B | no disponible | GGUF Q4_K_M | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (documentación pública) | safetensors, GGUF | Apache 2.0 (según documentación pública de Qwen) | Hugging Face, ampliamente usado |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens (documentación pública) | safetensors, GGUF | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens (documentación pública) | safetensors, GGUF | Apache 2.0 (según documentación pública) | Hugging Face |

La comparativa debe interpretarse con cautela: el modelo aquí descrito es un adaptador experimental sin evaluación publicada, mientras que las alternativas son modelos oficiales con documentación y benchmarks extensos.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del adaptador ni de la publicación, lo que impide determinar si el uso comercial está permitido. El modelo base Qwen2.5-1.5B-Instruct tiene licencia Apache 2.0 según su documentación pública, pero el adaptador añade una capa de incertidumbre legal.
- Modelo experimental: la model card lo describe como "built for on-phone testing", sin evaluación de calidad ni benchmarks. No hay evidencia de que el adaptador mejore al modelo base.
- Riesgo de alucinación: inherente a un modelo de 1,5B parámetros; la cuantización Q4_K_M puede degradar ligeramente la precisión respecto a los pesos originales.
- Idiomas no documentados: no se indica qué idiomas maneja el adaptador; el modelo base es multilingüe, pero el ajuste podría haber sesgado el comportamiento hacia un idioma concreto.
- Contexto no documentado: aunque el modelo base soporta ventanas largas, el adaptador no especifica si mantiene esa capacidad.
- Sin soporte comunitario: 0 descargas y 0 likes indican que el modelo no ha sido validado por terceros; no hay issues ni discusiones que permitan evaluar su fiabilidad.
- Repositorio de prueba: el nombre "eyas-test" sugiere que puede ser eliminado o reemplazado sin aviso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/islashez13/eyas-qwen25-1.5b-test-gguf
- Adaptador referenciado en la model card: https://huggingface.co/islashez13/eyas-qwen25-1.5b-adapter-s10
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- llama.cpp (runtime para GGUF): https://github.com/ggerganov/llama.cpp
