# banyohavlusu23/Qwen4-35B-A3B-DeepSeek-V4.1-Flash-Coding-Distilled-GGUF

## Resumen

Qwen4-35B-A3B-DeepSeek-V4.1-Flash-Coding-Distilled-GGUF es un ajuste fino por destilación del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario banyohavlusu23. El objetivo es transferir capacidades de codificación competitiva y razonamiento de tipo chain-of-thought crudo desde un modelo profesor (DeepSeek-V4.1-Flash) hacia una arquitectura MoE de 35.900 millones de parámetros totales con 3.000 millones activos por token. Se distribuye exclusivamente en formato GGUF para su uso con llama.cpp.

El ajuste se realizó mediante un LoRA nativo en BF16 de una sola época (rango 32) sobre 400 trayectorias curadas del dataset Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill, con enmascaramiento de pérdida solo sobre tokens del asistente y routers MoE congelados. El adaptador se fusionó en FP32 por fragmentos en safetensors BF16 y se exportó a tres cuantizaciones (Q4_K_M, IQ4_XS, Q3_K_M) más el adaptador LoRA original.

La relevancia de esta ficha es doble: por un lado, ilustra el patrón de destilación comunitaria sobre arquitecturas MoE modernas con capas híbridas (GatedDeltaNet); por otro, introduce una dependencia operativa poco habitual, la tabla de embeddings por capa (PLE) exportada como shard separado, que debe descargarse aparte y pasarse con el flag `--ple`. No se han publicado resultados de benchmarks independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas GatedDeltaNet y tabla PLE (per-layer embeddings) |
| Parametros totales | 35.896.231.808 (35,9 B) |
| Parametros activos | 3 B (aproximado, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de llama-server del autor); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS, Q3_K_M (backbone); PLE en Q8_0 o IQ4_NL |
| Idiomas soportados | No disponible (heredados del modelo base Qwen4-35B-A3B) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (backbone y PLE) y safetensors BF16 (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35,9 B de parámetros totales y aproximadamente 3 B activos por token. Incorpora capas de atención lineal GatedDeltaNet junto con atención estándar y una tabla de embeddings por capa (PLE, también llamada Engram) de 20,5 B de parámetros en la capa 2. Esa tabla no se modifica durante el ajuste, por lo que los GGUFs del backbone se exportan con `--no-ple` y requieren un shard PLE independiente reutilizable entre modelos.

El entrenamiento consistió en un LoRA BF16 de una época con rango 32, alpha 32, learning rate 5e-5, decaimiento coseno, batch efectivo 8 y `max_seq=4096`. Los objetivos del adaptador fueron atención, GatedDeltaNet y el experto compartido (`shared_expert`), manteniendo congelados los routers MoE. Se usaron 400 trayectorias del dataset de destilación de codificación competitiva de DeepSeek-V4.1-Flash con enmascaramiento de pérdida restringido a tokens del asistente. La pérdida pasó de 1,0468 a 0,9951 en 50 pasos de optimizador. La fusión se realizó fragmento a fragmento con acumulación en FP32 y volcado a safetensors BF16. No se aplicó RLHF ni DPO posterior.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con cadenas de pensamiento crudas destiladas del profesor.
- Codificación competitiva y resolución de problemas algorítmicos, foco principal del dataset de destilación.
- Tool calling nativo mediante XML `<tool_call><function=...>` del modelo base, que requiere `--jinja` en llama.cpp para funcionar correctamente.
- Uso como agente de codificación en entornos como OpenCode, Cline o Roo, con soporte de turnos multi-paso.
- Modo de razonamiento configurable mediante `reasoning_effort` (por ejemplo `low` para reducir latencia y VRAM).
- Capacidades multilingües heredadas del modelo base (no documentadas explícitamente en esta ficha).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Asistente de codificación en IDE: integrado vía llama-server con `--jinja`, el modelo puede resolver tareas de edición multi-archivo y llamar a herramientas del entorno (lectura de ficheros, ejecución de tests) aprovechando el tool calling XML nativo.
- Resolución de problemas algorítmicos y entrevistas técnicas: el ajuste sobre trayectorias de codificación competitiva lo hace adecuado para generar soluciones razonadas a problemas tipo LeetCode o Codeforces con explicación del enfoque.
- Agente autónomo de refactorización: con 65.536 tokens de contexto configurados, puede procesar módulos completos y proponer cambios coherentes en varias iteraciones.
- Generación de tests unitarios: a partir de una función o módulo, el modelo produce casos de prueba y razona sobre los bordes, apoyándose en el modo de razonamiento destilado.
- Despliegue local en estación de trabajo: al ser GGUF y caber en GPUs de consumo con cuantización Q4_K_M más PLE Q8_0, sirve para entornos sin conexión o con requisitos de privacidad.
- Enseñanza de programación: puede explicar paso a paso la resolución de ejercicios, mostrando el razonamiento intermedio gracias a las cadenas de pensamiento crudas del dataset.
- Automatización de revisión de código en CI: combinado con scripts de llama.cpp, puede generar comentarios de revisión sobre diffs en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el modelo no ha sido evaluado de forma independiente en leaderboards públicos y que solo se ha verificado mediante pruebas de humo con `llama-server`. La única métrica reportada es la evolución de la pérdida de entrenamiento (1,0468 → 0,9951 en 50 pasos).

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone Q4_K_M más el shard PLE Q8_0 (~20,8 GB) suma en torno a 40-42 GB en total; con PLE IQ4_NL (~11,5 GB) baja a unos 30-32 GB. La cuantización Q3_K_M reduce el backbone pero exige igualmente el shard PLE.
- GPU recomendadas: A100 80 GB, H100, L40S 48 GB o RTX 6000 Ada para una ejecución holgada con contexto completo. Con PLE IQ4_NL podría intentarse en RTX 4090 24 GB solo con contexto reducido y cuantización Q3_K_M, aunque el margen es muy ajustado.
- Cabe en GPU de consumo: únicamente en configuraciones con mucha VRAM unificada (por ejemplo, Apple Silicon de 64 GB o más) o con offloading parcial a CPU. En RTX 4090 no cabe con contexto largo.
- Opciones de despliegue: llama.cpp / llama-server (soporte verificado por el autor), y por extensión cualquier frontend compatible con GGUF (Ollama, LM Studio, KoboldCpp) siempre que permita pasar el flag `--ple`. vLLM y TGI no soportan este formato directamente.
- Latencia y throughput: no disponibles. El autor sugiere `reasoning_effort: low` o `--no-reasoning-preserve` para acelerar turnos en VRAM limitada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B destilado) | 35,9 B totales / 3 B activos | 65.536 (config.) | Apache 2.0 | GGUF + LoRA BF16 | Requiere shard PLE separado |
| Qwen/Qwen4-35B-A3B (base) | 35,9 B totales / 3 B activos | No disponible | Apache 2.0 | safetensors, GGUF | Sin destilación de codificación; incluye PLE integrado |
| DeepSeek-V4.1-Flash (profesor) | No disponible | No disponible | No disponible | No disponible | Modelo profesor del dataset de destilación |
| Alternativas MoE de codificación de tamano similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo no ha sido evaluado en benchmarks públicos; el autor lo declara explícitamente. Cualquier afirmación de rendimiento en producción debe validarse con evaluaciones propias.
- El ajuste se hizo con solo 400 trayectorias y 50 pasos de optimizador; el riesgo de sobreajuste al estilo del profesor y de degradación de capacidades generales del modelo base es real.
- Requiere descargar y pasar manualmente el shard PLE (`--ple`); olvidarlo produce errores o salidas incoherentes. Es una dependencia operativa adicional frente a un GGUF convencional.
- El tool calling depende de la plantilla Jinja del modelo base y de `--jinja`; sin ese flag, las llamadas a funciones fallan silenciosamente.
- Riesgo de alucinación en código y en explicaciones de razonamiento, especialmente fuera del dominio de codificación competitiva.
- Sesgos heredados del modelo base y del dataset de destilación; no documentados.
- Idiomas soportados no documentados en esta ficha; el rendimiento fuera de inglés y chino podría ser inferior.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de destilación antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; es un artefacto comunitario sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-DeepSeek-V4.1-Flash-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de destilación: https://huggingface.co/datasets/Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill
- Shard PLE Q8_0 recomendado: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
