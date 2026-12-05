# KSTRLAI/Colossus-2.2-Code-UC

## Resumen

Colossus 2.2 Code UC (Ultra Code) es un modelo de lenguaje especializado en generación y revisión de código, desarrollado por KSTRL (publicado en Hugging Face bajo el identificador KSTRLAI). Cuenta con 4.022 millones de parámetros (aproximadamente 4.020 millones, según los pesos en safetensors) y está construido sobre la arquitectura Qwen3, según los tags del repositorio. Su propósito es actuar como asistente de programación generalista en un amplio abanico de lenguajes, con énfasis en producir archivos completos y funcionales, depurar código existente y ofrecer revisiones concisas.

El modelo destaca por combinar un tamaño contenido (4B) con una ventana de contexto declarada de hasta 262.144 tokens, lo que lo sitúa en una franja poco habitual: la de modelos pequeños con contexto muy largo, orientados a despliegue local. El repositorio incluye pesos fusionados en bf16 (8,0 GB) y dos cuantizaciones GGUF (Q4_K_M de 2,5 GB y Q8_0 de 4,3 GB), ambas aptas para GPU de 8 GB de VRAM.

Es relevante ahora porque ofrece una alternativa Apache 2.0, ligera y desplegable en hardware de consumo para tareas de codificación, con soporte de razonamiento por pasos mediante etiquetas think y cobertura de más de quince lenguajes de programación, incluidos Luau y Roblox, lo que amplía su nicho frente a asistentes de código más genéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags del repositorio) |
| Parametros totales | 4.022.468.096 (≈4,02 B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | hasta 262.144 tokens (config); se recomienda ≥16K para archivos largos |
| Tipos de cuantizacion | bf16 (16-bit), GGUF Q4_K_M, GGUF Q8_0 |
| Idiomas soportados | no disponible (la model card no declara idiomas naturales; los tags listan lenguajes de programación) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q4_K_M, Q8_0) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se basa en la arquitectura Qwen3 (tag `qwen3`), un transformer decoder-only con pesos fusionados en bf16. El repositorio contiene dos archivos safetensors (`model-00001-of-00002.safetensors` y `model-00002-of-00002.safetensors`) que suman 8,0 GB, junto con tokenizer y plantilla de chat (`chat_template.jinja`). No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO o ajuste supervisado específico.

Sí se documenta una innovación funcional relevante: el modelo emplea razonamiento por pasos mediante etiquetas think. En problemas complejos genera un bloque de razonamiento antes de la respuesta final; en mensajes simples responde directamente. En llama.cpp es necesario pasar `--jinja` para que esa separación se muestre correctamente. La temperatura recomendada para código es 0,3 con top_p 0,95. No se han publicado detalles sobre decodificación especulativa, atención lineal u otras optimizaciones de inferencia.

## Capacidades

- Generación de código en Python, JavaScript, TypeScript, Java, C#, C++, C, Go, Rust, PHP, Kotlin, Swift, SQL, Bash, PowerShell, HTML, CSS y Roblox Luau.
- Producción de archivos completos y funcionales, no solo fragmentos.
- Depuración de código existente y explicación breve de las correcciones.
- Revisión de código concisa.
- Razonamiento por pasos en problemas difíciles mediante etiquetas think.
- Conversación multi-turno con roles system, user y assistant a través de la plantilla de chat incluida.
- Manejo de contexto largo (hasta 262.144 tokens según configuración) para trabajar con archivos extensos.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Asistente de programación local: con la cuantización Q4_K_M (2,5 GB) el modelo cabe en una GPU de 8 GB y permite autocompletar y generar funciones completas en el portátil del desarrollador sin conexión.
- Generación de archivos completos en producción: adecuado para crear módulos, scripts y utilidades en cualquiera de los lenguajes soportados, con temperatura 0,3 para maximizar consistencia.
- Depuración asistida: el modelo puede recibir un archivo con errores y devolver una explicación breve de la corrección, útil en revisiones rápidas dentro del editor.
- Revisión de código en pipelines: integrable vía llama-server o Transformers para pre-revisar pull requests y señalar patrones problemáticos antes de la revisión humana.
- Trabajo con archivos largos: gracias a la ventana de hasta 262.144 tokens (recomendado ≥16K en la práctica) puede analizar módulos extensos o varios archivos relacionados en una sola pasada.
- Desarrollo en Roblox y Luau: su soporte específico de Luau y Roblox lo hace útil para equipos de desarrollo de experiencias en esa plataforma, un nicho poco cubierto por otros asistentes.
- Despliegue en LM Studio u Ollama: gracias a los GGUF incluidos, equipos sin infraestructura GPU dedicada pueden ejecutarlo con contextos de 16K para tareas de codificación cotidianas.
- Generación de consultas SQL y scripts de automatización (Bash, PowerShell) en entornos de administración de sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ≈ 2,5 GB de pesos; Q8_0 ≈ 4,3 GB; bf16 ≈ 8,0 GB. A estas cifras hay que sumar la memoria para el contexto (KV cache), que crece con la ventana utilizada.
- GPU recomendadas: cualquier GPU con ≥8 GB de VRAM para las cuantizaciones GGUF (RTX 3060 8 GB, RTX 4060 Ti, RTX 4070, etc.). Para bf16 conviene disponer de 12-16 GB (RTX 4080, RTX 4090, A100, H100) si se quiere contexto amplio.
- Cabe en GPU de consumo: sí, con Q4_K_M y Q8_0 en 8 GB; bf16 es ajustado en 8 GB y suele requerir offload o más memoria para contextos largos.
- Opciones de despliegue: Transformers, llama.cpp (llama-cli y llama-server con `--jinja`), Ollama (Modelfile con num_ctx 16384), LM Studio, y text-generation-inference (tag `text-generation-inference` en el repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Colossus 2.2 Code UC | ≈4,02 B | hasta 262.144 tokens | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Alternativas de 4B especializadas en código | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El código generado puede contener errores, APIs obsoletas o patrones inseguros; hay que revisarlo y probarlo antes de llevarlo a producción.
- El bloque de razonamiento (etiquetas think) es un borrador de razonamiento, no una garantía de solución correcta.
- La model card no declara idiomas naturales soportados; no hay evidencia de capacidades multilingües más allá del inglés técnico habitual en código.
- No se documenta soporte de tool calling, agentes o multimodalidad; no debe asumirse su disponibilidad.
- Riesgo de alucinación en APIs, librerías y firmas de funciones, especialmente en lenguajes menos representados.
- El contexto declarado de 262.144 tokens requiere memoria considerable; en GPU de 8 GB conviene limitarse a 16K o menos.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de licencia y verificar las obligaciones de atribución.
- El modelo tiene pocas descargas (416) y ningún like en el momento de la consulta, lo que sugiere escasa validación comunitaria; conviene evaluarlo con casos propios antes de adoptarlo.
- No se publican detalles de entrenamiento ni evaluaciones de sesgo; el comportamiento en dominios sensibles es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/KSTRLAI/Colossus-2.2-Code-UC
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
