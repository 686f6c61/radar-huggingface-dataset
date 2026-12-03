# Elchikibaby/NEXUS-3.6-2B-GGUF

## Resumen

NEXUS-3.6-2B-GGUF es un modelo de lenguaje especializado en programación publicado por el usuario Elchikibaby bajo la marca ZYVORA. Se trata de un ajuste fino mediante LoRA (con la librería Unsloth) sobre el modelo base unsloth/Qwen3.5-2B, que a su vez deriva de la familia Qwen3.5 de Alibaba. El resultado se distribuye exclusivamente en formato GGUF, cuantizado, pensado para inferencia local en dispositivos de recursos limitados, incluidos teléfonos móviles.

El modelo resuelve el problema de disponer de un asistente de código ligero y ejecutable en local: con 1.942.653.248 parámetros totales (aproximadamente 1,94 mil millones) y un repositorio de 2,0 GB, está diseñado para caber en cuantizaciones Q4_K_M y similares. Su enfoque declarado es escribir, explicar y corregir código en Python, Lua/Luau, JavaScript, Java, C++, SQL y otros lenguajes, con soporte bilingüe castellano-inglés.

Es relevante ahora por su naturaleza práctica: combina una licencia permisiva (Apache 2.0), un tamaño que permite despliegue en consumer hardware y un formato GGUF listo para usar en herramientas como PocketPal AI en iPhone. No obstante, la información pública disponible es muy escasa: no se detallan hiperparámetros de entrenamiento, resultados de benchmarks ni configuración de contexto, por lo que muchas especificaciones deben considerarse no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 1.942.653.248 (aprox. 1,94 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; se menciona explícitamente Q4_K_M, otras variantes no disponibles |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo base original probablemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo se basa en unsloth/Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5. El ajuste se realizó con LoRA empleando la librería Unsloth, técnica que permite entrenar adaptadores de bajo rango sobre los pesos congelados del modelo base, reduciendo el coste computacional y el uso de memoria. No se especifican el rango de LoRA, la tasa de aprendizaje, el número de épocas ni la configuración de hardware empleada.

El dataset de ajuste consta de aproximadamente 10.069 conversaciones, compuestas por CodeFeedback, Luaucoder, Magicoder OSS/Evol-Instruct y OpenHermes-2.5-Spanish. Esta combinación sugiere un énfasis en instrucciones de código (CodeFeedback, Magicoder), especialización en Lua/Luau (Luaucoder) y conversación en castellano (OpenHermes-2.5-Spanish). No se documenta si hubo RLHF, DPO ni ninguna fase de alineación posterior al ajuste supervisado. Tampoco se detalla el número de tokens de entrenamiento ni innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de código en Python, Lua/Luau, JavaScript, Java, C++, SQL y otros lenguajes, según la model card.
- Explicación de código y corrección de errores (el autor indica que "escribe, explica y arregla código").
- Conversación multi-turno en castellano e inglés, gracias al dataset OpenHermes-2.5-Spanish.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades de visión o audio: no disponibles.
- Modo thinking explícito: no disponible en la información proporcionada.
- Ejecución local en dispositivos móviles mediante GGUF (PocketPal AI en iPhone).

## Casos de uso

- Asistente de código en el móvil: cargar el archivo GGUF Q4_K_M en PocketPal AI permite consultar dudas de programación y generar fragmentos de código sin conexión, aprovechando el tamaño reducido del modelo (2,0 GB de repositorio).
- Autocompletado y generación de scripts en Lua/Luau: el dataset Luaucoder sugiere un ajuste específico para este ecosistema, útil en desarrollo de mods o scripting de videojuegos.
- Corrección de errores en Python: el modelo puede recibir un fragmento de código y una descripción del fallo para proponer una versión corregida, adecuado para prototipado rápido en local.
- Traducción y explicación de código en castellano: gracias al componente OpenHermes-2.5-Spanish, puede explicar qué hace una función o un bloque SQL en español para equipos hispanohablantes.
- Docencia y aprendizaje: un modelo ligero y local sirve para entornos educativos donde no se desea enviar código a servicios en la nube, con la ventaja de la licencia Apache 2.0.
- Integración en pipelines de CI/CD ligeros: para tareas de generación de documentación de código o resúmenes de diffs, siempre que se valide la salida, dado el reducido coste de inferencia de un modelo de 2B.
- Prototipado de chatbots técnicos: desplegar un asistente de soporte para consultas de programación en local con llama.cpp u Ollama, sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en cuantización Q4_K_M, un modelo de ~1,94B parámetros ocupa aproximadamente 1,2-1,5 GB de memoria; en Q8_0, alrededor de 2,0-2,2 GB; en FP16, unos 3,9 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor comodidad; A100/H100 no son necesarias para este tamaño.
- Cabe en consumer GPU: sí, en la mayoría de tarjetas modernas con 4-8 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, PocketPal AI (móvil); vLLM y TGI son compatibles con GGUF de forma limitada, por lo que se recomienda llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles (no publicados por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NEXUS-3.6-2B-GGUF | ~1,94B | no disponible | Apache 2.0 | GGUF | Ajuste LoRA especializado en código |
| Qwen2.5-Coder-1.5B | 1,5B | 32K (tipico) | Apache 2.0 | safetensors, GGUF | Especializado en código, benchmarks publicados |
| Qwen2.5-Coder-3B | 3B | 32K (tipico) | Apache 2.0 | safetensors, GGUF | Mayor tamaño y rendimiento documentado |
| StarCoder2-3B | 3B | 16K (tipico) | BigCode OpenRAIL-M | safetensors, GGUF | Especializado en código, licencia con restricciones |

La comparación con Qwen2.5-Coder y StarCoder2 es orientativa: no se dispone de benchmarks del modelo NEXUS que permitan una comparación cuantitativa. El modelo base Qwen3.5-2B no está ampliamente documentado en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3.5 y de datasets como OpenHermes, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: elevado en un modelo de ~2B parámetros, especialmente en generación de código con APIs poco comunes o en explicaciones técnicas detalladas.
- Limitaciones de contexto e idioma: solo se declaran es y en; la longitud de contexto no está especificada, lo que impide garantizar conversaciones largas o archivos de código extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de ajuste (CodeFeedback, Magicoder, OpenHermes) por posibles obligaciones de atribución.
- Caveats para producción: no hay benchmarks ni evaluación independiente; el autor no documenta hiperparámetros ni proceso de validación; el modelo se distribuye solo en GGUF, lo que limita su uso con frameworks que requieren safetensors.
- El nombre "NEXUS 3.6" y la marca ZYVORA no corresponden a un proyecto ampliamente reconocido; la trazabilidad del ajuste es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Elchikibaby/NEXUS-3.6-2B-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Unsloth: https://github.com/unslothai/unsloth
- PocketPal AI: no disponible (enlace no proporcionado en la información)
- Paper o blog del modelo: no disponible
- Repositorio de código: no disponible
