# Jimmiejames/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF es un espejo (mirror) de un archivo GGUF cuantizado publicado originalmente por mradermacher en Hugging Face. Se trata de una conversion a formato GGUF de un modelo de 9B parametros cuyo checkpoint base es Qwen/Qwen3.5-9B, segun los metadatos declarados. El repositorio ha sido creado por el usuario Jimmiejames el 1 de enero de 2027 con el unico proposito declarado de preservar el enlace al archivo cuantizado Q4_K_M.

El nombre del repositorio combina referencias a "DeepSeek-V4-Pro" y a "Qwen3.5-9B", lo que indica que se trata de un modelo derivado o renombrado sobre la base de Qwen3.5-9B; la model card de este espejo no documenta ninguna modificacion de pesos respecto al repositorio original de mradermacher. La etiqueta "UNCENSORED-heretic" sugiere que el modelo base original fue sometido a un proceso de "abliteration" o fine-tuning para reducir rechazos, pero no se aporta informacion tecnica sobre ese proceso en la documentacion disponible.

El repositorio es relevante unicamente como copia de seguridad de un archivo GGUF de aproximadamente 85,1 GB de tamano total (el archivo Q4_K_M individual) para su uso con inferencia local en llama.cpp y derivados. No hay informacion publicada sobre arquitectura, entrenamiento, idiomas, benchmarks ni rendimiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen/Qwen3.5-9B) |
| Parametros totales | 9.197.093.888 (aprox. 9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido en el espejo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card disponible. Los metadatos del Hub indican que el modelo base es Qwen/Qwen3.5-9B con 9.197.093.888 parametros totales en los pesos. Se desconoce si el modelo es un transformer denso, una mezcla de expertos, un modelo hibrido o si emplea alguna innovacion concreta (atencion lineal, decodificacion especulativa, thinking mode, etc.).

Respecto al entrenamiento, no hay datos sobre numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning adicional. El sufijo "UNCENSORED-heretic" del nombre sugiere que el checkpoint original paso por un proceso de abliteration o un tuneo orientado a eliminar filtros de seguridad, pero la model card no documenta metodologia, datos ni autor de ese proceso. El espejo declara explicitamente: "no changes to weights" respecto al repositorio de mradermacher.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` del Hub y el pipeline declarado como `endpoints_compatible` indican que el autor lo publicita como modelo de chat.
- Compatibilidad con magnetos (maquinaria) de inferencia de GGUF: derivados de llama.cpp, Ollama, LM Studio, Jan y similares.
- Capacidades concretas de razonamiento, codigo, matematicas, vision, audio, tool calling o agentes: no disponibles en la documentacion proporcionada.
- Capacidades multilingues: no disponibles (el campo `language` no esta informado).
- Capacidades especiales (thinking mode, etc.): no disponibles.

## Casos de uso

- **Inferencia local en portatiles o equipos de sobremesa**: el archivo Q4_K_M de un modelo de 9B cabe en GPU de consumo (por ejemplo, una RTX 4070 Ti de 12 GB o una RTX 4090 de 24 GB) y permite experimentar con un modelo conversacional de un solo archivo sin necesidad de infraestructura en la nube.
- **Prototipado rapido de chatbots con llama.cpp o Ollama**: al estar en formato GGUF, se puede cargar con una sola linea en Ollama o `llama-cli` para validar flujos conversacionales antes de invertir en despliegues mas serios.
- **Pruebas de seguridad y red-teaming de modelos sin filtros**: el sufijo "UNCENSORED-heretic" sugiere que el modelo tiene mitigaciones de seguridad reducidas; util como objeto de estudio para investigacion en alineacion, sesgos o tecnicas de abliteration comparadas con el Qwen3.5-9B original.
- **Educacion en cuantizacion e inferencia en local**: el repositorio sirve como ejemplo practico de un archivo Q4_K_M de ~5 GB individual (dentro de un repo de 85,1 GB que incluye artefactos adicionales) para ilustrar el equilibrio entre calidad y uso de memoria.
- **Generacion de texto sin conexion en entornos aislados**: al ser un artefacto descargable, se puede desplegar en entornos air-gapped donde no se permite el acceso a APIs externas.
- **Espejo de respaldo para cadena de suministro**: el proposito declarado del repositorio es la permanencia del enlace frente a la posible retirada del repo original de mradermacher, util como archivo de copia para pipelines que dependen de un hash concreto de GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia con Q4_K_M**: 9.197.093.888 parametros x ~4,85 bits/peso dan aproximadamente 5,6 GB de pesos; con overhead de contexto (KV cache) se recomienda reservar entre 6 y 8 GB de VRAM para ventanas moderadas.
- **GPU recomendadas (no oficiales)**: cualquier GPU consumer con al menos 8 GB de VRAM es suficiente para el Q4_K_M con contexto corto; RTX 4060 Ti 16 GB, RTX 4070 Ti, RTX 4080, RTX 4090 y GPUs de datacenter como A100, H100 o L40S funcionan holgadamente. No hay requisitos publicados por el autor.
- **Cabe en GPU consumer**: si, en modelos con 8 GB o mas de VRAM. Tambien se puede ejecutar en CPU con llama.cpp usando RAM del sistema (>= 8 GB recomendados).
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, llama-cpp-python; hay runtime compatible con OpenAI API (`endpoints_compatible`). No hay informacion sobre soporte de vLLM o TGI para este GGUF concreto.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este repo (espejo GGUF de Qwen3.5-9B "uncensored") | 9,2B | no disponible | Apache-2.0 | Hugging Face, espejo sin descargas | Solo Q4_K_M; autor del repo con 0 descargas y 0 likes |
| Qwen/Qwen3.5-9B (modelo base) | 9B | no disponible en esta ficha | Apache-2.0 | Hugging Face oficial | Referencia oficial; sin sufijo "uncensored" |
| mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF | 9,2B | no disponible | Apache-2.0 | Hugging Face | Repositorio original del que este es copia |
| Otros modelos 9B GGUF (p. ej. Llama-3-8B Instruct, Mistral-7B) | 7-9B | distinto segun modelo | distinta licencia segun modelo | amplia | No disponibles datos comparativos especificos en esta ficha |

## Limitaciones y advertencias

- **Sin documentacion tecnica**: la model card unicamente declara metadatos; no hay informacion sobre arquitectura, contexto, idiomas, entrenamiento ni benchmarks.
- **El nombre del repositorio es enganoso**: mezcla "DeepSeek-V4-Pro" con "Qwen3.5-9B"; los metadatos solo citan Qwen/Qwen3.5-9B como base, y no hay evidencia de que provenga de DeepSeek.
- **Sufijo "UNCENSORED-heretic"**: sugiere filtros de seguridad reducidos o eliminados; alto riesgo de generar contenido perjudicial, sesgado o inadecuado para produccion sin moderacion adicional.
- **Riesgo de alucinacion**: no cuantificado; no hay evaluaciones publicadas.
- **Licencia Apache-2.0**: permite uso comercial, pero el autor del proceso de abliteration no esta documentado en la documentacion; conviene verificar la procedencia del checkpoint antes de usarlo en productos.
- **Reproducibilidad**: el espejo no incluye hashes ni firma de los pesos; el riesgo de manipulacion o de copia defectuosa no puede descartarse sin verificar contra el repo original.
- **Cero validacion social**: 0 descargas, 0 likes, dos minutos de diferencia entre creacion y actualizacion; no hay historial de uso ni issues.
- **Tono del espejo**: declara no haber modificado pesos; aun asi, cualquier dependencia en produccion de este artefacto deberia fijar una revision concreta y compararla con mradermacher.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jimmiejames/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Repositorio original (mradermacher): https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Modelo base declarado (Qwen3.5-9B): https://huggingface.co/Qwen/Qwen3.5-9B
- Otros enlaces (paper, blog, demo): no disponibles
