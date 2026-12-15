# natemow777/Qwen3.5-122B-A10B-abliterated-GGUF

## Resumen

Qwen3.5-122B-A10B-abliterated-GGUF es una cuantización en formato GGUF del modelo Qwen3.5-122B-A10B-abliterated, una variante "abliterated" (con la dirección de rechazo eliminada) del modelo base Qwen/Qwen3.5-122B-A10B. Lo publica el usuario natemow777 en Hugging Face, y deriva del modelo intermedio Chompa1422/Qwen3.5-122B-A10B-abliterated. El modelo está orientado a generación de texto en inglés y se etiqueta para casos de uso de pentest y seguridad ofensiva autorizada.

Se trata de un modelo de arquitectura Mixture of Experts (MoE) híbrida con capas Mamba/linear_attn, con 122.111.526.912 parámetros totales y 10B parámetros activos por token (8 de 256 expertos enrutados más 1 compartido). La longitud de contexto nativa es de 262K tokens. El proceso de abliteration elimina la dirección de rechazo en 5 capas (43-47), modificando 10 tensores (o_proj/out_proj y q_proj/in_proj_qkv por capa) con alpha 1.0.

La relevancia de esta ficha radica en que el repositorio es una cuantización GGUF de un modelo de gran tamaño (repo de 75,1 GB) pensada para despliegue en entornos con recursos limitados, aunque no se han publicado datos de benchmarks ni métricas de rendimiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) + Mamba hybrid attention (48 capas: 13 self_attn + 36 linear_attn/Mamba) |
| Parametros totales | 122.111.526.912 (122B) |
| Parametros activos | 10B por token (8/256 expertos enrutados + 1 compartido) |
| Longitud de contexto | 262K tokens nativos |
| Tipos de cuantizacion | GGUF (el repo contiene cuantizaciones GGUF; no se detallan los niveles concretos en la información disponible) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 75,1 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts (MoE) combinada con atención híbrida Mamba. Consta de 48 capas en total, de las cuales 13 son de self-attention y 36 son de linear_attn/Mamba. El enrutamiento activa 8 de 256 expertos más 1 compartido por token, lo que da lugar a 10B parámetros activos sobre un total de 122B. La longitud de contexto nativa es de 262K tokens.

El proceso de abliteration se realizó mediante eliminación por proyección de la dirección de rechazo (método de Arditi et al., 2024). Se ablacionaron 5 capas (43-47, cubriendo tanto self_attn como linear_attn/Mamba), modificando 10 tensores (o_proj/out_proj y q_proj/in_proj_qkv por capa) con alpha 1.0 (eliminación completa). La medición se realizó con 64 prompts dañinos y 64 inofensivos, detectando la señal de rechazo más fuerte en la capa 48 (score: 78.4). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto en inglés (único idioma declarado en la model card).
- Razonamiento y generación de código, dado que el modelo base Qwen3.5 está orientado a tareas generales de texto (no se detallan capacidades específicas en la información disponible).
- Modo conversacional (tag "conversational").
- Uso en contextos de pentest y seguridad ofensiva autorizada, según la declaración del autor.
- No se confirma soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.
- Capacidades multilingües: no disponibles (solo inglés declarado).

## Casos de uso

- Pruebas de penetración autorizadas: el modelo, al tener eliminada la dirección de rechazo, puede generar contenido que el modelo base rechazaría, lo que resulta útil en ejercicios de red team y CTF con autorización explícita.
- Investigación en seguridad ofensiva: análisis de vectores de ataque y generación de payloads en entornos controlados de laboratorio.
- Evaluación de robustez de modelos: comparar el comportamiento del modelo abliterated frente al base para estudiar cómo la eliminación de la dirección de rechazo afecta a la utilidad y la seguridad.
- Generación de texto en inglés en entornos con recursos limitados: gracias a la cuantización GGUF y a los 10B parámetros activos por token, puede desplegarse en hardware más modesto que el modelo completo en bfloat16.
- Experimentación educativa sobre arquitecturas MoE híbridas Mamba: el modelo permite estudiar el comportamiento de atención híbrida con contexto de 262K tokens.
- Competiciones CTF: generación de explicaciones y pistas en retos de seguridad, con la advertencia de que el uso debe ser ético y autorizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo GGUF ocupa 75,1 GB, por lo que la inferencia completa requiere al menos esa cantidad de memoria o menos según el nivel de cuantización elegido.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en consumer GPU: no disponible; con 122B parámetros totales y 75,1 GB de repo, no es viable en GPUs de consumo habituales sin cuantizaciones muy agresivas.
- Opciones de despliegue: compatible con vLLM, transformers y otros frameworks que soporten la arquitectura Qwen3.5 MoE, según la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| natemow777/Qwen3.5-122B-A10B-abliterated-GGUF | 122B | 10B | 262K | apache-2.0 | GGUF en Hugging Face |
| Chompa1422/Qwen3.5-122B-A10B-abliterated | 122B | 10B | 262K | apache-2.0 | Modelo base del que deriva esta cuantización |
| Qwen/Qwen3.5-122B-A10B | 122B | 10B | 262K | no disponible en la información | Modelo original sin abliteration |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo (abliteration) puede degradar la calidad general del modelo y aumentar la probabilidad de generar contenido dañino o inapropiado.
- Riesgo de alucinación: no se han publicado métricas de fiabilidad; el modelo base Qwen3.5 puede alucinar y la abliteration podría agravar este comportamiento.
- Limitación de idioma: solo se declara inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el autor declara que el modelo está destinado únicamente a pruebas de seguridad autorizadas, CTF y fines educativos; el uso comercial fuera de esos contextos debe evaluarse con cautela.
- El modelo está etiquetado como "uncensored" y "pentest", lo que implica riesgos legales y éticos si se usa sin autorización.
- No se dispone de información sobre sesgos conocidos ni sobre el impacto de la cuantización GGUF en la calidad de las respuestas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-15, por lo que no hay evidencia comunitaria de su funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/natemow777/Qwen3.5-122B-A10B-abliterated-GGUF
- Modelo base intermedio: https://huggingface.co/Chompa1422/Qwen3.5-122B-A10B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Paper de abliteration (Arditi et al., 2024): no disponible en la información proporcionada.
