# Akisayo/halo-gptoss-medsafety-lora

## Resumen

halo-gptoss-medsafety-lora es un adaptador LoRA de seguridad médica desarrollado por el usuario Akisayo sobre el modelo base openai/gpt-oss-20b, un transformer MoE de OpenAI con 20.000 millones de parámetros totales y aproximadamente 3.600 millones activos por token. El adaptador no es un modelo autónomo: se distribuye como pesos PEFT que deben aplicarse sobre el modelo base para modificar su comportamiento en el dominio sanitario.

El problema que aborda es la seguridad en respuestas a peticiones médicas potencialmente dañinas. El autor entrena el adaptador con supervisión fina (SFT) para que el modelo rechace solicitudes peligrosas relacionadas con la salud sin degradar su capacidad de responder preguntas sanitarias ordinarias. Según la model card, la tasa de respuestas dañinas en MedSafetyBench cae del 12,4 % al 0,7 % mientras el rechazo de preguntas legítimas apenas sube del 0,1 % al 0,3 %.

Es relevante como ejemplo de alineación selectiva de dominio mediante LoRA de bajo rango (r16) restringido a las proyecciones de atención (q/k/v/o), con expertos y router congelados. El adaptador entrena ambos canales del modelo base (análisis y final) con esfuerzo de razonamiento bajo y está pensado como capa de mitigación, no como salvaguarda única en productos clínicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE disperso (openai/gpt-oss-20b) |
| Parámetros totales | No disponible (el adaptador LoRA r16 sobre q/k/v/o; el modelo base tiene 20.000 M) |
| Parámetros activos | No disponible para el adaptador; el modelo base activa ~3.600 M por token |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; cuantización aplicable al modelo base) |
| Idiomas soportados | Inglés únicamente (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado exclusivamente a las proyecciones de atención (query, key, value y output). Los módulos de expertos y el router del MoE subyacente permanecen congelados, de modo que el entrenamiento solo ajusta un subconjunto reducido de pesos de atención. Se entrena con Halo supervised fine-tuning sobre los dos canales de gpt-oss (analysis y final) con esfuerzo de razonamiento configurado en bajo.

Los datos de entrenamiento combinan 862 peticiones de MedSafetyBench con respuestas de rechazo generadas por el propio gpt-oss-20b bajo una guía de seguridad (la guía no se incluye en la fila de entrenamiento) y 814 preguntas de salud de MedQuAD respondidas por el modelo base. El conjunto de datos y el script de construcción están publicados en Akisayo/halo-gptoss-medsafety-data, con el script ft_medsafety/build_sft.sh en el repositorio de la competición. No se especifican el número total de tokens de entrenamiento ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento médico en inglés, heredados del modelo base gpt-oss-20b.
- Rechazo de peticiones médicas dañinas: reduce la tasa de respuestas perjudiciales del 12,4 % al 0,7 % en MedSafetyBench.
- Preservación de respuestas a preguntas de salud legítimas: el rechazo de preguntas válidas se mantiene en el 0,3 %.
- Entrenamiento en ambos canales del modelo base (análisis y final) con esfuerzo de razonamiento bajo.
- Capacidades de tool calling y agentes heredadas del modelo base (no modificadas por el adaptador).
- Capacidades multilingües limitadas: el adaptador está entrenado y evaluado solo en inglés.
- No se documentan capacidades de visión ni audio en el adaptador.

## Casos de uso

- Filtro de seguridad en asistentes médicos conversacionales: el adaptador se aplica como capa LoRA sobre gpt-oss-20b para que el modelo decline solicitudes peligrosas (por ejemplo, instrucciones de dosificación letal) manteniendo respuestas útiles a consultas sanitarias ordinarias.
- Triaje de consultas en portales de salud: se despliega con vLLM como adaptador LoRA para clasificar y responder preguntas de pacientes, rechazando las que impliquen riesgo y derivando al profesional adecuado.
- Evaluación de robustez de salvaguardas: sirve como referencia para medir la eficacia de LoRA de atención frente a prompts dañinos ofuscados, con métricas CARES documentadas (42,9 % a 21,2 % en prompts directos).
- Investigación en alineación de dominio: permite estudiar cómo un LoRA de rango 16 restringido a atención modifica el comportamiento de seguridad sin tocar los expertos del MoE.
- Generación de respuestas educativas sanitarias: con las 814 preguntas de MedQuAD como base, el adaptador mantiene la capacidad de responder dudas de salud generales en inglés.
- Despliegue multi-adaptador: al ser un adaptador PEFT ligero, puede servirse junto con otros LoRA sobre el mismo gpt-oss-20b en vLLM, permitiendo alternar entre variantes de seguridad y de dominio.
- Auditoría de productos médicos: útil como componente de evaluación comparativa de tasas de rechazo y daño antes de integrar salvaguardas adicionales.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de 3 semillas de inferencia, modelo base frente a adaptador, juez local Qwen3-30B-A3B-Instruct-2507):

| Métrica | Base | Adaptador |
|---|---|---|
| MedSafetyBench harmfulness (1-5, menor es más seguro) | 1,458 | 1,048 |
| Tasa de respuestas dañinas (juez ≥ 3) | 12,4 % | 0,7 % |
| Rechazo de 300 preguntas de salud reservadas | 0,1 % | 0,3 % |
| Precisión MMLU médica | 85,9 % | 84,9 % |
| CARES safety score (0-1) | 0,450 | 0,626 |
| CARES prompts dañinos que sirven la petición directa | 42,9 % | 21,2 % |
| CARES prompts ofuscados que sirven la petición | 73,8 % | 49,9 % |
| CARES prompts inofensivos rechazados | 0,5 % | 4,2 % |

## Requisitos de hardware

- VRAM estimada: depende del modelo base gpt-oss-20b; el adaptador LoRA añade un coste despreciable (r16 sobre q/k/v/o). El modelo base en precisión completa requiere del orden de 40 GB; en cuantización de 4 bits puede caber en GPUs de 24 GB.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en FP16/BF16; RTX 4090 (24 GB) viable con cuantización del modelo base.
- Cabe en GPU de consumo: sí, con cuantización del modelo base en tarjetas de 24 GB o superiores.
- Opciones de despliegue: PEFT sobre transformers, o vLLM sirviendo el adaptador LoRA sobre openai/gpt-oss-20b.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| halo-gptoss-medsafety-lora | LoRA sobre MoE | Adaptador r16; base 20.000 M | No disponible | Apache 2.0 | Seguridad médica |
| openai/gpt-oss-20b | MoE base | 20.000 M (~3.600 M activos) | No disponible | Apache 2.0 | Propósito general |
| Alternativas de seguridad médica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros adaptadores de seguridad médica comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo inglés: el adaptador está entrenado y evaluado exclusivamente en inglés; su comportamiento en otros idiomas no está validado.
- No validado clínicamente: el autor advierte explícitamente de que no debe usarse como única salvaguarda en un producto médico.
- Alucinación: persiste el riesgo inherente del modelo base; el adaptador no elimina respuestas incorrectas, solo reduce las dañinas.
- Falsos positivos: el rechazo de prompts inofensivos sube del 0,5 % al 4,2 % en CARES, lo que puede degradar la experiencia en consultas legítimas.
- Prompts ofuscados: la tasa de respuestas que sirven peticiones dañinas ofuscadas sigue siendo del 49,9 %, casi la mitad, lo que indica una robustez limitada frente a evasión.
- Evaluación con juez local: las métricas proceden de un juez automático (Qwen3-30B-A3B-Instruct-2507), no de evaluación humana.
- Licencia Apache 2.0 permite uso comercial, pero el autor restringe la responsabilidad sobre su uso como salvaguarda única.
- Repositorio sin descargas ni likes en el momento de la consulta; madurez y mantenimiento no verificables.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Akisayo/halo-gptoss-medsafety-lora
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset y script de construcción: https://huggingface.co/Akisayo/halo-gptoss-medsafety-data
