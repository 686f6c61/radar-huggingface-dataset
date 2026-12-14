# HengtaoWu/X-Live-Dual

## Resumen

X-Live-Dual es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por HengtaoWu, publicado bajo la arquitectura `qwen3_moe` en la librería Transformers. Se distribuye como un adaptador LoRA sobre el modelo base X-Live-Base, lo que implica que su uso requiere cargar primero dicho base y aplicar después los pesos delta. El modelo está orientado a generación de texto conversacional con soporte explícito de function calling y uso de herramientas, según declaran sus etiquetas.

La información pública disponible es limitada: la model card no ha sido proporcionada en esta consulta y los datos de arquitectura, contexto o composición del entrenamiento no están accesibles más allá de lo que indican los metadatos de Hugging Face. El repositorio ocupa 61,1 GB y el acceso está restringido (gated), por lo que es necesario aceptar condiciones en la plataforma antes de descargarlo. La licencia es Apache 2.0, lo que facilita su uso comercial una vez concedido el acceso.

Su relevancia actual radica en la combinación de una arquitectura MoE eficiente (familia Qwen3) con un ajuste específico para agentes y tool use, un patrón cada vez más demandado en pipelines de automatización. No obstante, la ausencia de benchmarks publicados y el bajo número de descargas (28) y likes (2) en el momento de la consulta sugieren que se trata de un modelo reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia `qwen3_moe`) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA sobre `HengtaoWu/X-Live-Base`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `qwen3_moe`, un transformer con capas de mezcla de expertos dispersas, según el campo `architectures` declarado en los metadatos de Transformers. Se distribuye como un adaptador LoRA (etiqueta `lora`, `base_model:adapter:HengtaoWu/X-Live-Base`), lo que significa que los pesos publicados son un delta de bajo rango que debe combinarse con el modelo base X-Live-Base para su uso en inferencia. El repositorio pesa 61,1 GB, un tamaño que corresponde probablemente al conjunto de adaptadores y artefactos asociados, no necesariamente al modelo completo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado más allá del propio entrenamiento LoRA. La referencia al paper arXiv:2612.14829 en las etiquetas sugiere que existe documentación técnica asociada, pero su contenido no está incluido en la información proporcionada. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational`.
- Function calling y tool use: el modelo declara soporte explícito para invocar herramientas externas (`function-calling`, `tool-use`).
- Integración con vLLM: la etiqueta `vllm` indica compatibilidad con el motor de inferencia de alto rendimiento.
- Capacidades multilingües limitadas a chino e inglés.
- No se declaran capacidades de visión, audio, modo thinking explícito ni razonamiento multi-paso más allá de lo que implica el tool use.
- No hay información sobre soporte de agentes autónomos más allá del function calling declarado.

## Casos de uso

- Asistentes conversacionales en chino e inglés: el modelo puede gestionar diálogos multi-turno con contexto conversacional, adecuado para atención al cliente en mercados bilingües zh/en.
- Automatización de flujos con herramientas: gracias al soporte de function calling, puede conectarse a APIs externas (calendarios, bases de datos, servicios REST) para ejecutar acciones dentro de un pipeline de agentes.
- Integración en servicios de inferencia de alto rendimiento: la compatibilidad con vLLM permite desplegarlo como backend en entornos de producción con requisitos de throughput, una vez aceptado el acceso gated.
- Prototipado de agentes de investigación: el ajuste LoRA sobre un MoE permite experimentar con adaptaciones específicas de dominio sin reentrenar el modelo base completo.
- Generación de respuestas en sistemas de soporte técnico bilingüe: la combinación zh/en cubre casos de documentación y asistencia en ambos idiomas.
- Evaluación comparativa de arquitecturas MoE: útil para investigadores que quieran contrastar el comportamiento de un MoE ajustado con LoRA frente a modelos densos equivalentes en tareas de tool use.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. No debe inferirse del tamaño del repo (61,1 GB) ni del recuento de parámetros no verificado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamaño real del modelo base y los parámetros activos.
- Opciones de despliegue: vLLM (declarado en etiquetas), Transformers con PEFT para cargar el adaptador LoRA sobre X-Live-Base. No se confirma soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoría (MoE con tool use, zh/en) ni benchmarks que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo, lo que puede retrasar su adopción en producción.
- Dependencia del modelo base: al ser un adaptador LoRA, requiere cargar `HengtaoWu/X-Live-Base` además de los pesos delta, duplicando los requisitos de almacenamiento y memoria.
- Idiomas limitados a chino e inglés; no se declara soporte de castellano ni de otras lenguas.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K ni otras tareas estándar.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la falta de validación comunitaria (28 descargas, 2 likes).
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse antes de desplegar.
- No se dispone de información sobre sesgos conocidos, limitaciones de contexto o caveats específicos de producción.
- El recuento de parámetros no está verificado; no deben extraerse conclusiones de tamaño o VRAM a partir del tamaño del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/HengtaoWu/X-Live-Dual
- Modelo base: https://huggingface.co/HengtaoWu/X-Live-Base
- Paper (referencia en etiquetas): arXiv:2612.14829
