# Charlie320/zils-mini-hjos1

## Resumen

zils-mini-hjos1 es un fine-tune del modelo Qwen/Qwen3.5-4B publicado por el usuario Charlie320 en Hugging Face. Se presenta como un "body" (cuerpo de pesos) destinado al pool de modelos "soup" denominado Zils `d3-mini`, asociado a la subred 127 de Bittensor. El modelo parte de la media aritmetica uniforme de los pesos de dos cuerpos Apache-2.0 (vllm-sr/d3-mini y torchcast-ai/torchcast-decision-4b) y aplica sobre esa base un unico entrenamiento LoRA de rango 64 con tasa de aprendizaje 5e-5, fusionado posteriormente en los pesos base.

El modelo tiene 4.539.265.536 parametros (aproximadamente 4,54 mil millones) en precision BF16, con un tamano de repositorio de 9,1 GB. La model card lo describe como un modelo orientado a la toma de decisiones ("decision-model") en formato de examen, entrenado con datos de decisiones tipadas y resultados conocidos de eventos reales (revisiones de codigo, ediciones de Wikipedia, revisiones de articulos, etiquetas de arXiv). Mantiene la torre de vision del modelo padre y los pesos de lenguaje entrenados.

La relevancia de este modelo es acotada y muy especifica: no es un modelo de proposito general publicado por un laboratorio, sino un artefacto de un ecosistema de evaluacion descentralizada (Bittensor) con cero descargas y cero likes en el momento de la consulta. Su interes tecnico radica en la receta de entrenamiento (mezcla de datos sinteticos de examen, decisiones tipadas y resultados reales) y en su naturaleza de "pesos unicamente" sin model card de rendimiento publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; no se detalla en la model card) |
| Parametros totales | 4.539.265.536 (aprox. 4,54 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponibles (la model card no los declara) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna, mas alla de indicar que es un fine-tune de Qwen/Qwen3.5-4B "en el diseno de chasis" (chassis layout) con la torre de vision heredada del padre y los pesos de lenguaje entrenados. El punto de partida no es el modelo base original, sino la media uniforme de pesos de dos cuerpos de la casa Apache-2.0: vllm-sr/d3-mini y torchcast-ai/torchcast-decision-4b. Sobre esa media se ejecuta un unico LoRA de rango 64 con lr 5e-5, que se fusiona en el start.

Los datos de entrenamiento suman aproximadamente 133.000 filas, de las cuales 120.000 se vieron en una sola pasada barajada. Se componen de tres bloques: (1) items de decision en formato de examen generados con la receta publica de autoria de Zils (scripts/author_exam.py) por Claude Opus y por un modelo abierto local, a partir de filas de datasets publicos (splits de entrenamiento de las familias de tareas conocidas y pools de tareas de nuevo dominio, excluyendo tareas de BIG-bench usadas en los examenes semilla publicos), mas respuestas del profesor de relevo publico de Zils; (2) 63.840 decisiones tipadas del split de entrenamiento de tasksource/tasksource-jev-typed-decisions, filtradas a filas con license_use: commercial, texto mayoritariamente ASCII y maximo 200 filas por dataset fuente (413 fuentes); (3) unos 24.500 registros publicos de decisiones con resultados conocidos, recogidos con el constructor publico Zils Outcomes (zils.current sin modificar) de eventos liquidados antes del 28 de octubre de 2026: resultados de revision de codigo (fusionado o abandonado) de los hosts Gerrit publicos de Android (AOSP), Wikimedia y OpenStack (OpenDev); resultados de reversiones de edicion en Wikipedia (9 idiomas) y Wikidata; resultados de revision de Articles for Creation de Wikipedia en ingles; y etiquetas de categoria primaria de arXiv. La model card declara que no se usaron items de examenes de validadores, ni items de examenes semilla publicos, ni datos de clientes.

## Capacidades

- Generacion de texto y toma de decisiones en formato de examen: el modelo esta entrenado especificamente para producir decisiones tipadas sobre items con formato de examen.
- Capacidades de vision heredadas de la torre del modelo padre Qwen/Qwen3.5-4B (la model card indica que la torre de vision procede del padre, aunque no detalla su alcance).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: los datos de entrenamiento incluyen Wikipedia en 9 idiomas, pero la model card no declara un conjunto de idiomas soportados.
- Capacidades especiales (thinking mode, audio, etc.): no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion en pools de modelos descentralizados: el modelo esta disenado como cuerpo para el pool `d3-mini` de la subred 127 de Bittensor, de modo que su uso principal es ser puntuado en examenes de decision de ese ecosistema.
- Clasificacion de resultados de revision de codigo: dado que se entreno con resultados de Gerrit (Android, Wikimedia, OpenStack), puede emplearse para predecir si un cambio sera fusionado o abandonado a partir de su descripcion y metadatos.
- Prediccion de reversiones de edicion en Wikipedia y Wikidata: el modelo ha visto resultados de reversiones en 9 idiomas, por lo que puede usarse para estimar la probabilidad de que una edicion sea revertida.
- Revision de articulos (Articles for Creation): entrenado con resultados de revision de AfC de Wikipedia en ingles, puede apoyar la triage de borradores.
- Etiquetado de categoria primaria de arXiv: puede usarse para asignar categorias primarias a preprints a partir de su texto.
- Investigacion sobre recetas de fine-tune: su receta (media de pesos + LoRA rango 64 fusionado, mezcla de datos sinteticos y reales) es un caso de estudio reproducible para quienes investigan soups de modelos y entrenamiento con datos de resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,1 GB solo para pesos; con overhead de activaciones y cache KV, se recomienda al menos 12-16 GB para contexto corto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4,5-5 GB de pesos; en 4 bits, aproximadamente 2,3-2,8 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en BF16 para contexto corto, y en tarjetas de 8 GB con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversion a GGUF, no disponible en el repositorio). El repositorio solo contiene safetensors en BF16.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-mini-hjos1 | 4,54 B | no disponible | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (padre) | no disponible | no disponible | no disponible | Hugging Face |
| vllm-sr/d3-mini (componente) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| torchcast-ai/torchcast-decision-4b (componente) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el entrenamiento con decisiones de resultados reales (revisiones de codigo, ediciones de Wikipedia) puede heredar sesgos de esas comunidades.
- Riesgo de alucinacion: no evaluado ni documentado; al ser un fine-tune pequeno sobre una base de 4 B, el riesgo persiste y no hay benchmarks que lo cuantifiquen.
- Limitaciones de contexto o idioma: la longitud de contexto no se declara; los idiomas soportados no se declaran, aunque los datos incluyen Wikipedia en 9 idiomas.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento conservan sus licencias de origen (Wikipedia y Wikidata CC BY-SA 4.0, tasksource-jev-typed-decisions con licencias por fuente); la model card advierte de revisar los terminos de los datasets antes de reutilizar.
- El repositorio contiene solo pesos; no incluye codigo de inferencia ni configuracion de tokenizador mas alla de lo estandar de safetensors.
- Modelo con cero descargas y cero likes: sin validacion comunitaria ni evidencia de calidad fuera de la propia model card.
- La model card no documenta el pipeline de inferencia ni la configuracion de generacion recomendada.

## Enlaces

- [Hugging Face: Charlie320/zils-mini-hjos1](https://huggingface.co/Charlie320/zils-mini-hjos1)
- [Modelo base: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Componente: vllm-sr/d3-mini](https://huggingface.co/vllm-sr/d3-mini)
- [Componente: torchcast-ai/torchcast-decision-4b](https://huggingface.co/torchcast-ai/torchcast-decision-4b)
- [Dataset: tasksource/tasksource-jev-typed-decisions](https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions)
