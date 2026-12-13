# emirhan0312/Angel-27b

## Resumen

Angel-27b es un ajuste fino (finetune) publicado por el usuario emirhan0312 en Hugging Face, derivado del modelo base `unsloth/Qwen3.8-27B-unsloth-bnb-4bit`. Se trata, por tanto, de una variante de la familia Qwen3.5 (etiquetada como `qwen3_5` en los tags del repositorio) con aproximadamente 27 mil millones de parametros, entrenada mediante la libreria Unsloth y el framework TRL. El autor no documenta el proposito concreto del ajuste ni el dataset empleado, mas alla de indicar que se entreno "2x faster with Unsloth".

La relevancia de este modelo es limitada en terminos de documentacion: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, el tamano del repo es de solo 1.0 GB (lo que sugiere pesos en cuantizacion de 4 bits o un subconjunto parcial de los mismos) y la model card no incluye informacion sobre datos de entrenamiento, hiperparametros, benchmarks ni casos de uso previstos. La licencia declarada es Apache 2.0, heredada del modelo base.

Dado que la ficha se basa unicamente en la informacion disponible en Hugging Face, muchos campos tecnicos se marcan como "no disponible". Se recomienda tratar este modelo como un experimento de ajuste fino comunitario y validar su comportamiento antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tag `qwen3_5`); detalles no disponibles |
| Parametros totales | ~27B (segun el nombre del modelo y el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El modelo base esta en bnb-4bit; el repo ocupa 1.0 GB, lo que sugiere pesos cuantizados o parciales |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es un finetune de `unsloth/Qwen3.8-27B-unsloth-bnb-4bit`, un modelo de la familia Qwen3.5 con unos 27B parametros. El tag `qwen3_5` confirma la familia arquitectonica, pero no se especifica si se trata de un transformer denso o de una variante MoE, ni el numero de capas, dimensiones ocultas o cabezas de atencion. El modelo base ya venia cuantizado en 4 bits (bnb-4bit), lo que reduce el coste de entrenamiento y de inferencia a costa de cierta perdida de precision.

El entrenamiento se realizo con Unsloth (que acelera el finetune aproximadamente 2x segun el autor) y con TRL, segun los tags. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF, DPO u otra fase de alineamiento, ni los hiperparametros utilizados. Tampoco se indica si el ajuste fue supervisado (SFT) o con tecnicas de preferencia. No hay informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen3.5.
- Generacion de codigo y matematicas: presumiblemente soportado por el modelo base, aunque no se documenta explicitamente en la model card.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no; solo se declara ingles.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

Dado que la model card no detalla las capacidades del finetune, estas deben inferirse del modelo base Qwen3.5, sin garantia de que el ajuste las preserve.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo puede emplearse como base para experimentar con generacion de texto multi-turno, aunque sin garantias de calidad por la falta de benchmarks publicados.
- Experimentacion academica con finetunes comunitarios: util para estudiar el efecto de ajustes finos sobre un modelo base cuantizado en 4 bits.
- Generacion de codigo en entornos controlados: si el modelo base conserva sus capacidades, podria integrarse en asistentes de programacion, previa validacion.
- Investigacion sobre cuantizacion: al derivar de un modelo bnb-4bit, sirve para comparar el impacto de la cuantizacion en tareas de generacion.
- Base para nuevos finetunes: el repositorio puede servir como punto de partida para ajustes especificos por parte de la comunidad.
- Evaluacion comparativa de pipelines Unsloth + TRL: util para medir el rendimiento del flujo de entrenamiento acelerado en modelos de ~27B.

En todos los casos, la ausencia de documentacion sobre datos y evaluacion obliga a realizar pruebas propias antes de cualquier despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~27B en 4 bits se estiman del orden de 14-16 GB de VRAM, aunque es una estimacion no confirmada por el autor.
- GPU recomendadas: no disponibles; por tamano, cabria esperar GPUs con 24 GB o mas (RTX 3090/4090, A100, H100) para cuantizaciones de 4 bits.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 con cuantizacion de 4 bits, sin confirmacion oficial.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan documentados para este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Angel-27b | ~27B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Modelo base `unsloth/Qwen3.8-27B-unsloth-bnb-4bit` | ~27B | no disponible | no disponible | Hugging Face |
| Qwen3.5 (familia oficial) | variable | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: no hay datos de entrenamiento, evaluacion ni casos de uso validados.
- Riesgo elevado de alucinacion y de comportamiento impredecible al no haber benchmarks publicados.
- Solo soporta ingles segun la model card; el uso en castellano no esta garantizado.
- El modelo base esta cuantizado en 4 bits, lo que puede degradar la calidad respecto al modelo original en precision completa.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del finetune.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso ni validacion por parte de la comunidad.
- El tamano del repo (1.0 GB) es inferior al esperado para un modelo de 27B en 4 bits, lo que sugiere que los pesos pueden estar incompletos o parcialmente subidos; verificar antes de usar.
- No se documenta soporte de tool calling, agentes ni modo thinking, por lo que no deben asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emirhan0312/Angel-27b
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
