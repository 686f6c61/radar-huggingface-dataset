# furqanahmadbasra/qalam-0.5b-sft

## Resumen

Qalam-0.5B es un modelo de lenguaje bilingüe urdu-inglés de 494 millones de parámetros (0,5B) desarrollado por el usuario furqanahmadbasra. Se trata de un ajuste fino del modelo base Qwen2.5-0.5B mediante un proceso en dos fases: un preentrenamiento continuado (continual pre-training, CPT) de 50 millones de tokens con predominio del urdu (75% urdu y 25% de inglés educativo de FineWeb-Edu) y, a continuación, un ajuste supervisado (SFT) sobre 28.500 conversaciones bilingües en formato ChatML. El objetivo es mejorar de forma sustancial la competencia del base Qwen2.5-0.5B en urdu sin degradar en exceso el inglés.

El modelo es relevante porque ataca un hueco habitual en los modelos abiertos pequeños: el soporte real de idiomas de bajos recursos como el urdu. Según la model card, el CPT reduce la perplejidad de validación en urdu de 12,602 a 4,412 (un 65% menos) manteniendo la de inglés prácticamente estable, y el SFT posterior mejora la calidad conversacional medida con una evaluación LLM-as-a-Judge sobre 60 instancias. Se distribuye con licencia Apache 2.0, pesos en safetensors y un tamaño de repositorio de 1,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (decoder-only), heredada de Qwen2.5-0.5B |
| Parametros totales | 494.032.768 (≈0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo publica pesos en safetensors; no se documentan variantes GGUF/cuantizadas) |
| Idiomas soportados | Urdu (ur), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Tamano del repositorio | 1,0 GB |
| Formato de prompt | ChatML (con tokens de frontera `\|im_start\|` y `\|im_end\|` entrenables) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only denso de la familia Qwen2 con 494 millones de parámetros. Sobre esa base se aplicó un ajuste en dos etapas usando LoRA (rango r=32, alpha=64):

- **Etapa 2 (CPT):** preentrenamiento continuado con 50 millones de tokens compuestos por 75% urdu y 25% de replay de inglés de FineWeb-Edu. Resultado reportado: perplejidad de validación en urdu de 12,602 a 4,412 (-65,0%) y perplejidad en inglés de validación de 13,453 a 13,702.
- **Etapa 3 (SFT):** ajuste supervisado sobre 28.500 conversaciones bilingües en formato ChatML, provenientes de `large-traversaal/urdu-instruct` y `yahma/alpaca-cleaned`, durante 2 épocas. Además del LoRA se entrenaron los tokens de frontera `|im_start|` y `|im_end|`, con lo que se reporta un 0% de terminaciones extraviadas.

Tras el SFT, las perplejidades reportadas son: urdu de validación 5,496, urdu de test 5,490 e inglés de validación 14,818 (frente a 9,999 en urdu de validación con un SFT directo sin CPT). La model card no detalla el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto y conversación multi-turno en urdu e inglés bajo formato ChatML.
- Instrucciones conversacionales generales (asistente bilingüe) tras el SFT.
- Traducción urdu-inglés evaluada en la batería LLM-as-a-Judge (puntuación de traducción 3,075).
- Modo chat con control de roles mediante tokens de frontera ChatML.
- Soporte de tool calling / function calling: no disponible (la model card no lo menciona).
- Capacidades de agente o razonamiento multi-paso explícitas: no disponible.
- Capacidades de visión, audio o modo "thinking": no disponibles.
- Multilingüismo limitado a urdu e inglés.

## Casos de uso

- Asistente de chat en urdu para usuarios finales: el modelo genera respuestas conversacionales en urdu con formato ChatML, con una mejora medida de calidad frente al base (2,675 frente a 2,908 de Direct SFT en la evaluación LLM-as-a-Judge en urdu).
- Traducción urdu-inglés e inglés-urdu: dadas las puntuaciones de traducción reportadas (3,075) y el entrenamiento bilingüe, sirve para tareas de traducción ligera que caben en hardware muy limitado, como clasificación y resumen de correos o mensajes.
- Mensajería y atención al cliente en urdu con presupuesto de cómputo mínimo: al ser un modelo de 0,5B, puede desplegarse en CPU o en GPU de gama baja para resúmenes, respuestas sugeridas y clasificación de peticiones en entornos con recursos restringidos.
- Preprocesado lingüístico para corpus en urdu: generación de paráfrasis, reformulación o normalización de texto en urdu para construir datos sintéticos o de entrenamiento.
- Prototipado de investigación sobre metodología CPT+SFT para idiomas de bajos recursos: el modelo va acompañado de cifras detalladas (perplejidad antes/después, ablaciones CPT frente a SFT directo) que sirven como punto de partida reproducible para experimentos bilingües con LoRA.
- Evaluación y baseline comparativo: al estar en Licencia Apache 2.0 y con un tamaño de 0,5B, puede usarse como baseline ligero frente a Qwen2.5-0.5B-Instruct o modelos multilingües mayores en tareas urdu-inglés.

## Benchmarks y rendimiento

Evaluación LLM-as-a-Judge de 60 prompts con `openai/gpt-oss-120b` en escala 1–5:

| Modelo | Total | Urdu | Ingles | Traduccion |
|---|---|---|---|---|
| Qwen2.5-0.5B (base) | 1,821 | 1,333 | 2,308 | — |
| Qwen2.5-0.5B-Instruct | 2,762 | 1,442 | 4,083 | — |
| Direct SFT | 3,529 | 2,908 | 4,150 | — |
| Qalam-0.5B (CPT -> SFT) | 3,396 | 2,675 | 4,117 | 3,075 |

En traducción, la model card indica que el modelo supera a Qwen2.5-0.5B-Instruct con un balance de 39 victorias frente a 9.

| Metrica de perplejidad | Qalam-0.5B (CPT -> SFT) | Referencia Direct SFT |
|---|---|---|
| Urdu validacion | 5,496 | 9,999 |
| Urdu test | 5,490 | No disponible |
| Ingles validacion | 14,818 | No disponible |

La model card también reporta las perplejidades del CPT: urdu validación 12,602 -> 4,412 e inglés validación 13,453 -> 13,702. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 1 GB de pesos más overhead de activaciones y KV cache; en la práctica cabe con holgura en cualquier GPU moderna con 2 GB o más.
- GPU recomendadas: ninguna dedicada obligatoria; funciona bien en GPUs consumer como RTX 3060, RTX 4070, RTX 4090 o en GPUs de datacenter (A100, H100) si se busca agrupar muchas inferencias.
- Cabe en GPUs consumer de gama baja e incluso en CPU: al ser 0,5B, es viable en portátiles sin GPU usando cuantización (no se publican pesos cuantizados en el repositorio, pero son convertibles con herramientas estándar).
- Opciones de despliegue: transformers con los pesos safetensors; despliegue en servidores tipo vLLM/TGI si se convierte a los formatos admitidos; llama.cpp/Ollama mediante conversión manual a GGUF (no se ofrecen GGUF pregenerados).
- Latencia y throughput estimados: no disponibles (la model card no publica mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Soporte urdu | Notas |
|---|---|---|---|---|---|
| Qalam-0.5B (este) | 494M | No disponible | Apache-2.0 | Entrenado especificamente (CPT+SFT) | Mejora en urdu medida con LLM-as-a-Judge |
| Qwen2.5-0.5B (base) | 494M | No disponible | Apache-2.0 | Limitado | Puntuacion total 1,821 en la evaluacion reportada |
| Qwen2.5-0.5B-Instruct | 494M | No disponible | Apache-2.0 | Limitado | Puntuacion total 2,762; urdu 1,442 |
| Direct SFT (citado en la model card) | 494M | No disponible | No disponible | Si, via SFT sin CPT | Total 3,529 en urdu y EN, pero peor perplejidad en urdu (9,999) que Qalam (5,496) |

No se dispone de comparativas con otros modelos bilingües urdu-inglés de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Se trata de un modelo pequeño (0,5B) con conocimiento limitado; es esperable una calidad inferior a la de modelos de 3B o 7B incluso en inglés.
- La evaluación de calidad se basa en 60 prompts con un juez LLM (`gpt-oss-120b`), una muestra reducida; debe tomarse como orientativa y no como benchmark estandarizado.
- El modelo se ha entrenado únicamente para urdu e inglés; otros idiomas, incluido el español, no están cubiertos.
- La model card no documenta longitud de contexto efectiva ni variantes GGUF/cuantizadas, por lo que el despliegue en herramientas como Ollama o llama.cpp exige conversiones manuales.
- No se documenta soporte de tool calling ni razonamiento multi-paso, por lo que no es apto para flujos de agentes que requieran function calling.
- Riesgos de sesgo y alucinación no cuantificados; como todo modelo pequeño, la alucinación es más probable en tareas de conocimiento factual.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, sin restricciones por idioma o sector.
- El repositorio no publica datos de uso o descargas (0 descargas, 0 likes en el momento de la consulta) y el modelo es reciente (creado en diciembre de 2026), lo que implica menor validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/furqanahmadbasra/qalam-0.5b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset SFT (urdu): https://huggingface.co/datasets/large-traversaal/urdu-instruct
- Dataset SFT (inglés): https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset de replay de inglés (FineWeb-Edu): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
