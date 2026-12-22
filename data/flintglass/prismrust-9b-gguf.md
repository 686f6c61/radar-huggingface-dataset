# flintglass/PrismRust-9B-GGUF

## Resumen

PrismRust-9B-GGUF es la version cuantizada en formato GGUF (Q4_K_M) del modelo flintglass/PrismRust-9B, un ajuste fino con PEFT LoRA sobre Qwen/Qwen3.5-9B orientado especificamente a programacion en Rust: generacion de codigo que compila con rustc, cumplimiento del borrow checker y eliminacion de avisos del compilador. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache 2.0, con 8.953.803.264 parametros en el checkpoint base y un repositorio de 5,7 GB que contiene el archivo PrismRust-9B-Q4_K_M.gguf de 5,68 GB.

El modelo resuelve un problema concreto: los LLM generalistas fallan de forma sistematica al producir Rust idiomatico que pase el compilador, especialmente en tareas que exigen gestion de prestamos y lifetimes. Segun la model card, el ajuste eleva el Pass@1 en Rust del 1,60 % del modelo base al 27,00 % en la misma evaluacion, con una reduccion del 48,3 % en tokens generados.

La relevancia practica es que el modelo cabe en GPU de consumo y se ejecuta con llama.cpp, Ollama o LM Studio, lo que permite asistencia de codigo Rust en local sin depender de APIs externas. La informacion disponible no detalla la longitud de contexto, los tipos de cuantizacion disponibles ni la composicion exacta del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B; detalles de atencion no disponibles) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa -c 8192) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repo) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (PrismRust-9B-Q4_K_M.gguf, 5,68 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se adapta mediante un adaptador PEFT LoRA, que posteriormente se fusiona en un checkpoint BF16 antes de cuantizarse a Q4_K_M. No se proporcionan detalles sobre el numero de capas, la configuracion de atencion, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

El entrenamiento se realizo sobre el dataset flintglass/PrismRust-Hard-Corpus, orientado a tareas dificiles de Rust. La model card indica que la evaluacion se hizo con rustc 1.84.0 sobre el checkpoint BF16 fusionado, verificando compilacion real, ausencia de avisos con -D warnings y tests visibles y ocultos. La cuantizacion Q4_K_M se aplica despues, y el autor afirma que retiene aproximadamente el 98-99 % de la precision del BF16 con una reduccion de memoria de alrededor del 70 %, aunque no se publican mediciones post-cuantizacion.

## Capacidades

- Generacion de codigo Rust verificado contra rustc 1.84.0, con enfasis en que compile sin errores.
- Cumplimiento del borrow checker y gestion de lifetimes en codigo Rust.
- Produccion de bibliotecas sin avisos del compilador (evaluado con -D warnings).
- Generacion de tests visibles y ocultos que pasan en la evaluacion del autor.
- Reduccion de la verbosidad: 673,6 tokens de media frente a 1304,0 del modelo base.
- Conversacional, segun los tags del Hub (conversational).
- Compatible con endpoints (tag endpoints_compatible).
- No se mencionan tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada al ingles segun el campo language.

## Casos de uso

- Asistencia de codigo Rust en local: ejecutando el GGUF con llama.cpp u Ollama en una estacion de trabajo, el modelo sugiere funciones y modulos Rust que compilan, util para equipos que no pueden enviar codigo propietario a APIs en la nube.
- Migracion de codigo a Rust: el modelo puede reescribir fragmentos de otros lenguajes a Rust teniendo en cuenta las reglas de propiedad y prestamos, reduciendo el ciclo de correccion manual con rustc.
- Generacion de bibliotecas sin avisos: para proyectos con politicas estrictas de -D warnings en CI, el modelo ha sido entrenado y evaluado especificamente para producir codigo que pase esa comprobacion.
- Creacion de tests unitarios en Rust: el modelo puede generar pruebas que cubran funciones existentes, aprovechando su entrenamiento en tareas con tests visibles y ocultos.
- Integracion en pipelines de revision de codigo: desplegado con llama.cpp en un servidor interno, puede pre-revisar pull requests de Rust y proponer correcciones de lifetimes o de uso de referencias antes de la revision humana.
- Prototipado rapido de utilidades de sistemas: para scripts y herramientas de linea de comandos en Rust, el modelo ofrece una alternativa local con latencia baja y sin coste por token.
- Entornos de desarrollo con GPU de consumo: al ocupar 5,68 GB en Q4_K_M, puede ejecutarse en portatiles o equipos con una GPU de 8 GB, adecuado para desarrolladores individuales que trabajan sin conexion.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre el checkpoint BF16 fusionado antes de la cuantizacion, con rustc 1.84.0 y n=500:

| Modelo | All-Rust Pass@1 | Lib sin avisos (-D warnings) | Tests visibles | Tests ocultos | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismRust-9B (ajustado) | 27,00 % | 46,0 % | 36,4 % | 27,0 % | 673,6 |
| Qwen/Qwen3.5-9B (base) | 1,60 % | 3,8 % | 2,2 % | 1,6 % | 1304,0 |
| Gemma-4-31B-IT (zero-shot) | 59,20 % | 78,2 % | 71,2 % | 59,2 % | 1093 |
| GPT-OSS-120B (zero-shot) | 53,20 % | 70,2 % | 64,8 % | 53,2 % | 1971 |
| Qwen3.8-27B (zero-shot) | 31,60 % | 45,6 % | 38,6 % | 31,6 % | 1488 |
| Qwen3.6-35B-A3B (zero-shot) | 30,00 % | 51,0 % | 42,0 % | 30,0 % | 1406 |
| DeepSeek-V3.2 (zero-shot) | 5,00 % | 9,4 % | 7,0 % | 5,0 % | 1970 |

No se han publicado resultados de benchmarks medidos directamente sobre el archivo GGUF Q4_K_M; la nota del autor indica que la cuantizacion retiene aproximadamente el 98-99 % de la precision BF16, sin datos verificables en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,7 GB para los pesos en Q4_K_M, mas el espacio de la cache KV; con contexto de 8192 tokens se recomienda reservar entre 7 y 8 GB en total.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM, como RTX 3060 Ti, RTX 4060 Ti, RTX 4070 o superiores; para mayor velocidad, RTX 4090, A100 o H100, aunque el modelo no aprovecha el ancho de banda de las GPU de datacenter.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-cli con -hf flintglass/PrismRust-9B-GGUF:PrismRust-9B-Q4_K_M.gguf), Ollama, LM Studio y cualquier runtime compatible con GGUF. No se menciona soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; no se publican mediciones de velocidad de generacion ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 Rust | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismRust-9B-GGUF | 8,95 B | no disponible | 27,00 % (BF16) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | 1,60 % | no disponible en esta ficha | HF |
| Qwen3.8-27B | no disponible | no disponible | 31,60 % | no disponible en esta ficha | cero-shot |
| Gemma-4-31B-IT | no disponible | no disponible | 59,20 % | no disponible en esta ficha | cero-shot |

La comparativa debe interpretarse con cautela: los modelos frontier se evaluaron en modo zero-shot, mientras que PrismRust-9B fue ajustado especificamente sobre el corpus de Rust. A igualdad de parametros, el ajuste supone una mejora de 25,40 puntos frente a su modelo base. No hay datos publicados de otros modelos de 9 B ajustados a Rust para comparar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al estar entrenado solo en ingles y en un corpus de Rust, el rendimiento fuera de ese dominio sera inferior al del modelo base.
- Riesgo de alucinacion: el modelo puede generar APIs o funciones de la biblioteca estandar de Rust que no existen; la evaluacion del autor verifica compilacion con rustc, pero no se garantiza correccion semantica.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no se especifica en la model card, aunque el ejemplo de ejecucion usa 8192 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-9B, no detalladas en esta ficha.
- Caveat de cuantizacion: los resultados de benchmarks son de BF16; el rendimiento real del archivo Q4_K_M puede ser ligeramente inferior y no se ha medido publicamente.
- Madurez del proyecto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Evaluacion limitada: los benchmarks provienen del propio autor y no han sido replicados de forma independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismRust-9B-GGUF
- Modelo base ajustado (LoRA): https://huggingface.co/flintglass/PrismRust-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
