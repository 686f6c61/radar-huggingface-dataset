# ENGINxa/Cento2.2-4B-023-Qwen

## Resumen

Cento 2.2-4B-023 (Qwen) es un modelo de generacion de texto de 4.000 millones de parametros publicado en GGUF, derivado de Qwen/Qwen3.5-4B mediante el ajuste fino con el adaptador LoRA `adapter_v6_tr_cot_fix`, orientado al razonamiento de cadena de pensamiento (chain-of-thought) y al turco. Lo distribuye el usuario ENGINxa en Hugging Face bajo licencia Apache 2.0, con cuantizacion Q4_K_M y un peso de 2.741.248.992 bytes.

Su relevancia hoy es practica: ofrece un checkpoint de 4B listo para inferencia local en llama.cpp, con foco declarado en CoT y en turco, dentro de la familia Qwen 3.5. Se trata de una publicacion reciente (creada y actualizada el 26 de diciembre de 2026) sin descargas ni valoraciones registradas, lo que indica que no existe aun validacion comunitaria.

La informacion disponible no incluye detalles sobre el dataset de entrenamiento, la longitud de contexto efectiva ni resultados de benchmarks; esta ficha refleja solo los datos verificables en el repositorio y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (no se detallan mas especificidades) |
| Parametros totales | 4B (segun el nombre del modelo y el modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se publican otras variantes |
| Idiomas soportados | en, tr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo unico `Qwen.GGUF`, ~2,74 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B como base y se obtiene mediante el ajuste fino con un adaptador LoRA denominado `adapter_v6_tr_cot_fix`, posteriormente fusionado con los pesos base y convertido a GGUF en cuantizacion Q4_K_M. La nomenclatura del adaptador sugiere enfasis en turco (`_tr`) y en correccion de razonamiento en cadena de pensamiento (`_cot_fix`), aunque la model card no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

Los archivos del repositorio sugieren un flujo de publicacion ligero: el GGUF principal, un `gguf_meta.json` con metadatos de conversion, un `gguf_report.md` con el informe de conversion y `gguf_test_results.json` con salidas de un test de aceptacion greedy (`--temp 0 --top-k 1`). No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal ni modos de pensamiento explicitos), aunque la etiqueta `cot` indica soporte esperado de razonamiento paso a paso.

## Capacidades

- Generacion de texto en ingles y turco, con enfasis por el adaptador `adapter_v6_tr_cot_fix` en turco.
- Razonamiento en cadena de pensamiento (chain-of-thought), segun las etiquetas `cot` y el test de aceptacion greedy documentado.
- Hereda las capacidades del modelo base Qwen/Qwen3.5-4B, pero la model card no las enumera de forma explicita, por lo que el detalle concreto sobre codigo, matematicas, agentes o tool calling no esta disponible.
- Ejecucion local mediante llama.cpp (`llama-completion`) en formato GGUF Q4_K_M.
- No se documenta soporte de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Inferencia local en estacion de trabajo: el archivo GGUF Q4_K_M de ~2,74 GB permite ejecutar el modelo en CPU o GPU consumer con llama.cpp, lo que lo hace apto para experimentacion sin dependencia de la nube.
- Procesamiento de texto en turco: dado el adaptador orientado a `_tr` y el soporte declarado de `tr`, es util para tareas de generacion y resumen en turco cuando la latencia y el coste en nube son limitantes.
- Prototipado de razonamiento paso a paso: la etiqueta `cot` sugiere su uso como base para prompts de razonamiento estructurado en investigacion, verificando la calidad con el mismo test greedy que documenta el autor.
- Integracion en pipelines offline: el formato GGUF permite su despliegue en entornos aislados que requieren un unico fichero con hash SHA-256 verificable (`3f2641069eacb261f47f0b7c80808f1a985b32e2409310cf107fae5c2ba1e614`) para control de integridad.
- Educacion y demos: el tamano de 4B en Q4_K_M lo hace adecuado para demostraciones de inferencia en hardware modesto dentro de cursos o talleres.
- Evaluacion comparativa de adaptadores LoRA: el repositorio incluye metadatos e informe de conversion (`gguf_meta.json`, `gguf_report.md`, `gguf_test_results.json`) que facilitan reproducir el proceso de fusion y cuantizacion como referencia metodologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo menciona un test de aceptacion greedy (`--temp 0 --top-k 1`) en `gguf_test_results.json`, sin cifras ni metricas comparativas publicadas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa ~2,74 GB (`2.741.248.992` bytes); en inferencia real se anade memoria para contexto y capas KV, pero el valor concreto no esta disponible en la informacion proporcionada.
- GPU recomendadas: no se indican en la informacion disponible; por tamano del fichero, encaja en GPU consumer con al menos 4 GB de VRAM, aunque no hay validacion publicada.
- Cabe en GPU consumer: si, el fichero Q4_K_M de ~2,74 GB es compatible con GPU de 4 GB o mas, asi como con ejecucion en CPU.
- Opciones de despliegue: llama.cpp (`llama-completion`), documentado explicitamente en la model card; no se han confirmado otros motores como vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cento 2.2-4B-023 (Qwen) | 4B | no disponible | no disponible | apache-2.0 | GGUF Q4_K_M en Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | 4B | no disponible en la informacion recibida | no disponible | no indicada en la informacion recibida | publico en Hugging Face |

No hay datos suficientes para incluir otras alternativas comparables (por ejemplo, otros modelos de 4B en GGUF) con cifras verificables de la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de validacion publica: 0 descargas y 0 likes en el momento de la consulta; no hay testimonios externos ni benchmarks que respalden el rendimiento.
- Riesgo de alucinacion: herencia del modelo base (Qwen 3.5-4B), no cuantificada por el autor; no hay evidencia de evaluaciones de fidelidad factual.
- Sesgos: no se documentan sesgos conocidos; el ajuste con un adaptador especifico en turco puede favorecer ese idioma en detrimento del ingles.
- Alcance linguistico limitado: solo se declaran `en` y `tr`; no se garantiza calidad en castellano ni en otras lenguas.
- Datos de entrenamiento desconocidos: la composicion del dataset, el numero de tokens y el uso de RLHF/DPO no se indican, lo que dificulta auditar el origen de los comportamientos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se detalla si el modelo base Qwen/Qwen3.5-4B impone condiciones adicionales que deban heredarse.
- Contexto maximo desconocido: se debe verificar en metadatos del GGUF antes de desplegarlo en produccion.
- Caveat de produccion: el autor solo documenta test greedy (`--temp 0`); la calidad con muestreo estocastico no esta evaluada en la informacion disponible.

## Enlaces

- Hugging Face (repositorio del modelo): https://huggingface.co/ENGINxa/Cento2.2-4B-023-Qwen
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp (motor de inferencia sugerido por el autor): https://github.com/ggml-org/llama.cpp
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados al modelo.
