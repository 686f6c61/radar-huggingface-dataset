# JoshMe1/zils-mini-r4

## Resumen

JoshMe1/zils-mini-r4 es un ajuste fino (fine-tune) del modelo base zils-ai/z3-mini-weekly, publicado por el usuario JoshMe1 en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de aproximadamente 4.540 millones de parametros (4,539.265.536 segun los metadatos del Hub) con un tamano de repositorio de 9,1 GB, lo que es consistente con pesos en precision de 16 bits. La model card lo describe como un merge de adaptadores LoRA con rango 64 y alpha 128 entrenados en FP32 sobre un dataset propio denominado "clean v12", con un profesor (teacher) MCPD K=2 de 9B derivado de zils-ai/z3-mini-weekly (semana 2026-w52), fusionado con scale=1.0 en la epoca ep1.0.

El modelo se etiqueta con el identificador de arquitectura qwen3_5, lo que sugiere que hereda la familia de arquitecturas Qwen 3.5, aunque no se detallan sus caracteristicas internas especificas. Es relevante como ejemplo de un pipeline de destilacion y ajuste LoRA sobre un modelo base pequeno, pero su informacion publica es extremadamente escasa: no hay datos de benchmarks, idiomas, contexto ni evaluaciones, y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (etiqueta del Hub); detalles internos no disponibles |
| Parametros totales | 4.539.265.536 (aprox. 4,54B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano de repo 9,1 GB) |

## Arquitectura y entrenamiento

La model card indica que el modelo parte de zils-ai/z3-mini-weekly (marca temporal 2026-w52) y se entrena mediante adaptadores LoRA con rango r=64, alpha=128 en FP32 sobre un dataset propio llamado "clean v12". El proceso utiliza un "9B MCPD K=2 teacher" derivado del mismo modelo base, lo que apunta a una destilacion interna con top-k=2 sobre una distribucion de profesor. Posteriormente los adaptadores se fusionan al modelo base con scale=1.0 en la epoca ep1.0. No se especifican numero de tokens de entrenamiento, composicion del dataset, ni si hubo etapas de RLHF o DPO.

La etiqueta qwen3_5 junto con la etiqueta custom_code indica que el modelo requiere codigo personalizado en la biblioteca transformers para cargarse, probablemente porque la arquitectura base no esta implementada por defecto. No hay informacion sobre atencion lineal, decodificacion especulativa ni otras innovaciones tecnicas asociadas a este ajuste.

## Capacidades

- Generacion de texto: capacidad esperable por herencia del modelo base, pero no documentada en la model card.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Multilingue: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

La unica capacidad documentada de forma explicita es la derivada de ser un merge LoRA de un modelo base alineado con la familia qwen3_5; no se han publicado evaluaciones ni descripciones funcionales.

## Casos de uso

Dada la ausencia de evaluaciones y de documentacion funcional, los casos de uso son escenarios plausibles condicionados a validar el modelo en cada entorno:

- Prototipado rapido en local: con ~4,54B parametros, el modelo puede cargarse en una GPU de consumo (RTX 4090 o superior) tras cuantizacion a 8 o 4 bits, lo que permite experimentar con ajustes LoRA de bajo coste antes de escalar a modelos mayores.
- Investigacion en destilacion LoRA: como ejemplo reproducible de adaptadores r=64/alpha=128 fusionados con scale=1.0, resulta util para estudiar como se comporta un merge frente al modelo base z3-mini-weekly.
- Comparacion de tecnicas de merge: permite evaluar empiricamente el impacto de fusionar adaptadores de un teacher de 9B en un alumnado de 4,5B con K=2.
- Evaluacion interna de calidad: serviria como candidato a evaluar con suites propias (MMLU, HumanEval, GSM8K) para ver si el destilado mejora respecto al base, aunque no hay resultados publicados.
- Despliegue experimental con llama.cpp o vLLM: al ser safetensors con codigo personalizado, primero habria que generar versiones GGUF o convertirlo a un formato compatible antes de servirlo en produccion.
- Docencia y formacion: util como caso de estudio de un pipeline completo de LoRA + merge + destilacion con teacher.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, ~9,1 GB solo para pesos (el repo ocupa 9,1 GB); en int8, ~4,6 GB; en int4, ~2,4 GB. A esto hay que sumar el espacio para cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: A100 40GB/80GB o H100 para servicio en FP16 con contexto largo; L40S o A10G para despliegues en 8 bits; RTX 4090 (24 GB) para FP16 con contexto moderado o para int8 con margen amplio.
- GPU de consumo: cabe en RTX 3090, 4080, 4090 y GPUs con 16 GB o mas en cuantizacion 8 bits; en 4 bits cabe en GPUs de 8-12 GB, siempre que la longitud de contexto se limite.
- Opciones de despliegue: transformers con trust_remote_code (necesario por la etiqueta custom_code); vLLM y TGI solo si la arquitectura qwen3_5 esta soportada; llama.cpp y Ollama requieren conversion previa a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| JoshMe1/zils-mini-r4 | ~4,54B | no disponible | Apache 2.0 | Hub (0 descargas) | Fine-tune LoRA de zils-ai/z3-mini-weekly |
| zils-ai/z3-mini-weekly | no disponible | no disponible | no disponible | Hub (modelo base) | Origen del merge |
| Qwen 3.5 (familia) | no disponible en esta ficha | no disponible | no disponible | Hub | Arquitectura referenciada por la etiqueta qwen3_5 |

No se dispone de datos publicos suficientes para una comparativa cuantitativa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Informacion publica minima: no hay evaluaciones, ni benchmarks, ni descripcion de capacidades; cualquier uso en produccion requiere una validacion interna previa.
- Riesgo de alucinacion: no cuantificado; al ser un modelo derivado de un ajuste LoRA sobre un base no documentado, se desconoce su tasa de alucinaciones.
- Sesgos: no documentados; dependen del dataset "clean v12" y del modelo base, ninguno de los cuales esta descrito en detalle.
- Idioma: los idiomas soportados figuran como "no disponibles" en el Hub; no se puede asumir cobertura multilingue.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base zils-ai/z3-mini-weekly, cuya licencia no aparece en la informacion proporcionada.
- Codigo personalizado: la etiqueta custom_code implica que la carga mediante transformers requiere trust_remote_code=True; auditar el codigo antes de ejecutarlo en entornos productivos.
- Actividad nula en el Hub: 0 descargas y 0 likes en la fecha de consulta, lo que sugiere un modelo experimental sin comunidad de validacion.
- Etiquetas think: la model card no las menciona, por lo que no se confirma modo de razonamiento explicito.

## Enlaces

- Hugging Face: https://huggingface.co/JoshMe1/zils-mini-r4
- Modelo base: https://huggingface.co/zils-ai/z3-mini-weekly
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
