# DarioSynAbdula/qwen2.5-1.5b-maze-base

## Resumen

`DarioSynAbdula/qwen2.5-1.5b-maze-base` es una copia sin modificar de `Qwen/Qwen2.5-1.5B-Instruct`, publicada como linea base de una tesis de ingenieria de la Universidad Politecnica de Varsovia titulada *Analiza wewnętrznych reprezentacji modeli w zadaniach nawigacji przestrzennej*. El autor lo mantiene junto a sus versiones fine-tuneadas para comparar como los datos de entrenamiento y el alcance de la tarea moldean las representaciones internas de modelos de lenguaje pequenos.

Los pesos son identicos byte a byte a los del modelo original; solo se han reguardado los ficheros de configuracion y tokenizer con `transformers`. El modelo **no ha sido entrenado con laberintos**: su interes es exclusivamente metodologico, como referencia para sondas lineales (linear probes) entrenadas sobre sus estados ocultos, publicadas en el repositorio `latent-maze-probes`.

Se trata de un transformer decoder-only de 1.543.714.304 parametros (aproximadamente 1,5 mil millones), con ventana de contexto de 32.768 tokens en la familia Qwen2.5, licencia Apache 2.0 y pesos en safetensors. Su relevancia es acotada: no es un modelo nuevo ni mejorado, sino un artefacto de reproducibilidad para investigacion en interpretabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), con RoPE, GQA y SwiGLU |
| Parametros totales | 1.543.714.304 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la familia Qwen2.5-1.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (los pesos se distribuyen en safetensors; al ser un Qwen2.5 estandar son aplicables las cuantizaciones habituales de la familia) |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 3,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con normalizacion RMSNorm, atencion con query/key/value agrupadas (GQA), embeddings rotatorios (RoPE) y capas feed-forward con activacion SwiGLU. Al ser una copia exacta de `Qwen/Qwen2.5-1.5B-Instruct`, hereda integramente la arquitectura y el entrenamiento del modelo original de Alibaba Qwen: preentrenamiento sobre un corpus multilingue de gran escala seguido de ajuste supervisado y optimizacion por preferencias para comportamiento conversacional e instrucciones.

No hay entrenamiento adicional ni fine-tuning en este repositorio. La unica intervencion del autor ha sido reguardar `config.json` y los ficheros del tokenizer con `transformers`, manteniendo el contenido. El valor tecnico del artefacto reside en servir de punto de comparacion controlado frente a las variantes fine-tuneadas en tareas de navegacion espacial (laberintos), de modo que cualquier diferencia observada en las sondas lineales pueda atribuirse al fine-tuning y no a variaciones en los pesos base.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento de proposito general y resolucion de problemas sencillos de matematicas y logica.
- Generacion y explicacion de codigo en lenguajes habituales.
- Soporte de instrucciones y seguimiento de formato conversacional (chat template de Qwen2.5).
- Capacidad de tool calling / function calling heredada del modelo instruct original.
- Razonamiento multi-paso y uso en pipelines de agentes sencillos, limitado por el tamano de 1,5B.
- Capacidades multilingues limitadas: la model card declara unicamente ingles.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).
- No ha sido entrenado ni evaluado especificamente en tareas de laberintos: es la linea base sin fine-tuning.

## Casos de uso

- Reproducibilidad de investigacion en interpretabilidad: usar este checkpoint como control frente a las variantes fine-tuneadas del mismo autor y comparar las activaciones de las sondas lineales publicadas en `latent-maze-probes`.
- Estudio de representaciones internas: extraer estados ocultos de las capas del transformer para entrenar sondas lineales sobre tareas de navegacion espacial y medir que informacion es linealmente decodificable.
- Docencia y experimentacion academica: servir de ejemplo minimo de un modelo de 1,5B con licencia Apache 2.0 para practicas de probing, analisis de activaciones y comparativas de fine-tuning.
- Prototipado de asistentes conversacionales ligeros en ingles: generar respuestas de chat en entornos con recursos limitados gracias a sus 1,5B de parametros.
- Generacion asistida de codigo en herramientas de desarrollo locales: integrar el modelo en editores o scripts para autocompletado y explicacion de fragmentos, con latencia baja en GPU de consumo.
- Evaluacion de tecnicas de cuantizacion: al ser un Qwen2.5 estandar, permite medir el impacto de cuantizaciones en un modelo de referencia conocido antes de aplicar las mismas recetas a los checkpoints fine-tuneados.
- Base para fine-tuning propio: partir de un checkpoint identico al oficial con licencia permisiva para adaptar el modelo a dominios concretos sin depender del repo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de evaluacion; al tratarse de una copia byte a byte de `Qwen/Qwen2.5-1.5B-Instruct`, su rendimiento coincide con el del modelo original, cuyos resultados publicados por Qwen no se recogen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para inferencia con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 1,6-2 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 0,9-1,2 GB de pesos.
- GPU recomendadas para produccion: A100 40 GB, H100, L40S o A10G para despliegues con concurrencia; para uso individual, cualquier GPU consumer con 6 GB o mas.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090 o incluso GPUs integradas con 8 GB en cuantizacion de 4 bits.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp/GGUF y Ollama mediante conversion desde safetensors; tambien es compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `DarioSynAbdula/qwen2.5-1.5b-maze-base` | 1,54B | no disponible (heredado de Qwen2.5-1.5B) | Apache 2.0 | Hugging Face, 0 descargas | Copia sin cambios de Qwen2.5-1.5B-Instruct; linea base de tesis |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1,54B | 32.768 tokens (familia Qwen2.5) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo original; mismo rendimiento que el anterior |
| `Qwen/Qwen2.5-1.5B` (base) | 1,54B | 32.768 tokens (familia Qwen2.5) | Apache 2.0 | Hugging Face | Version no instruct; util para fine-tuning desde cero |
| Otros modelos de ~1,5B (p. ej. familias Llama o Gemma) | ~1-2B | variable | variable | Hugging Face | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa con alternativas de otros fabricantes no puede detallarse con cifras porque la informacion proporcionada no incluye benchmarks ni especificaciones de esos modelos.

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos son identicos a `Qwen/Qwen2.5-1.5B-Instruct`; cualquier expectativa de mejora en tareas de laberintos es infundada.
- No ha sido entrenado en tareas de navegacion espacial; su uso en ese dominio es exclusivamente como control experimental.
- Idiomas: la model card declara solo ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion propio de un modelo de 1,5B: puede inventar hechos, citas o codigo incorrecto, especialmente en tareas de razonamiento complejo.
- Sesgos: al heredar el entrenamiento de Qwen2.5, arrastra los sesgos del corpus original; no se documentan analisis de sesgo en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion; no obstante, el autor no ofrece garantias ni soporte.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion externa del artefacto.
- El contexto maximo no se explicita en la model card; conviene verificar `config.json` antes de asumir 32.768 tokens en produccion.
- Para despliegue en produccion se recomienda usar directamente el checkpoint oficial de Qwen, que recibe mantenimiento y actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/DarioSynAbdula/qwen2.5-1.5b-maze-base
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de sondas lineales citado en la model card: `latent-maze-probes` (referenciado por el autor; no se proporciona URL en la informacion disponible)
- Tesis de referencia: *Analiza wewnętrznych reprezentacji modeli w zadaniach nawigacji przestrzennej*, Warsaw University of Technology (sin URL en la informacion disponible)
