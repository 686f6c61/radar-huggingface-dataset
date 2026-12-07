# nassimjp/Chatak-Bassarki-X2.6-4B

## Resumen

Chatak-Bassarki-X2.6-4B es un modelo de generacion de texto de 4.112.079.360 parametros (~4,1 mil millones) publicado por el usuario nassimjp en Hugging Face. Se trata de un ajuste fino (finetune) en precision FP16 del modelo nassimjp/Bassarki-X2.6-4B, entrenado con la libreria Unsloth y TRL de Hugging Face, lo que segun el autor permitio un entrenamiento aproximadamente dos veces mas rapido. La model card es extremadamente escueta y no aporta informacion sobre arquitectura interna, datos de entrenamiento ni capacidades especificas.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y declara soporte unicamente para el idioma ingles. La etiqueta "spark2_5" y la presencia de codigo personalizado (custom_code) en los tags sugieren una arquitectura derivada o adaptada, aunque no se documenta publicamente. El repositorio ocupa 8,2 GB, coherente con un modelo de ~4B parametros en FP16 (aproximadamente 8 GB de pesos).

La relevancia de este modelo es limitada en el momento de redactar esta ficha: cuenta con cero descargas y cero likes, no se han publicado benchmarks y la documentacion es practicamente inexistente. Debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "spark2_5", con custom_code) |
| Parametros totales | 4.112.079.360 (~4,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna. La model card unicamente indica que es un ajuste fino en FP16 del modelo nassimjp/Bassarki-X2.6-4B, realizado con Unsloth y la libreria TRL de Hugging Face. La etiqueta "spark2_5" y la presencia de codigo personalizado (custom_code) apuntan a una implementacion no estandar, pero el autor no documenta la estructura (transformer denso, MoE, hibrida u otra), ni el numero de tokens de entrenamiento, ni la composicion del dataset.

Tampoco se especifica si se aplicaron tecnicas de alineacion como RLHF o DPO, ni innovaciones como decodificacion especulativa o atencion lineal. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y los tags incluyen "conversational".
- Ajuste fino orientado a conversacion: al ser un finetune del modelo base, se espera que herede las capacidades de este, aunque no se detallan.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado de chatbots conversacionales en ingles: el modelo puede emplearse para generar respuestas multi-turno en entornos de prueba, dado su pipeline de text-generation y su naturaleza conversacional, aunque la falta de documentacion obliga a validar su calidad empiricamente.
- Experimentacion academica con finetunes de bajo coste: su tamano de ~4B parametros y licencia Apache 2.0 lo hacen adecuado para investigar el efecto de ajustes finos con Unsloth en modelos pequenos.
- Generacion de texto asistida en ingles: redaccion de borradores o resumenes en ingles en flujos internos donde no se requiera garantia de calidad.
- Despliegue en hardware modesto: al caber en GPUs de consumo tras cuantizacion (ver seccion de hardware), puede usarse para demos locales de generacion de texto.
- Base para nuevos ajustes finos: al estar bajo Apache 2.0 y en formato safetensors, sirve como punto de partida para experimentos de fine-tuning supervisado.
- Evaluacion comparativa de modelos pequenos: util como referencia en estudios que comparen finetunes de ~4B parametros, siempre que se documenten sus limitaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8-9 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada tras cuantizacion a 8 bits: en torno a 4-5 GB; a 4 bits: en torno a 2,5-3 GB (estimaciones teoricas basadas en el numero de parametros, no verificadas).
- GPUs recomendadas: A100 o H100 para despliegue en FP16 con throughput alto; RTX 4090 o RTX 3090 para FP16 en una sola GPU.
- GPU de consumo: cabe en GPUs con 12-24 GB de VRAM en FP16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) y en GPUs de 8 GB tras cuantizacion a 4 u 8 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp/Ollama tras conversion a GGUF (no se proporcionan pesos GGUF oficiales), vLLM (requiere verificar compatibilidad con el custom_code).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chatak-Bassarki-X2.6-4B | ~4,1B | no disponible | Apache 2.0 | Hugging Face, sin descargas ni benchmarks |
| Qwen2.5-3B / 7B | 3B / 7B | 32K (Qwen2.5) | Apache 2.0 (mayoria de variantes) | Ampliamente documentado y con benchmarks |
| Llama 3.2 3B | 3B | 128K | Llama 3.2 Community License | Ampliamente documentado y con benchmarks |
| Phi-3.5-mini | 3,8B | 128K | MIT | Ampliamente documentado y con benchmarks |

La comparativa se ofrece como referencia de categoria (modelos densos de ~3-4B parametros); no se dispone de datos de rendimiento del modelo evaluado para comparar metricas.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: no hay informacion sobre arquitectura, datos de entrenamiento ni evaluacion.
- Riesgo elevado de alucinacion y respuestas de baja calidad no cuantificadas.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no pueden evaluarse sesgos.
- Idioma limitado al ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Longitud de contexto no especificada, lo que impide planificar su uso en tareas de contexto largo.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- La presencia de custom_code puede complicar el despliegue en frameworks estandar (vLLM, TGI) y requerir revision del codigo antes de ejecutarlo.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de evaluacion hace recomendable una validacion exhaustiva antes de cualquier despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/nassimjp/Chatak-Bassarki-X2.6-4B
- Modelo base: https://huggingface.co/nassimjp/Bassarki-X2.6-4B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
