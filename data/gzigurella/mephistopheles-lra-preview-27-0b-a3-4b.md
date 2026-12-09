# gzigurella/Mephistopheles-LRA-Preview-27.0B-A3.4B

## Resumen

Mephistopheles-LRA-Preview-27.0B-A3.4B es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por el usuario gzigurella en Hugging Face. El nombre comercial sugiere 27.0B parámetros totales con 3.4B activos, si bien los pesos reales en safetensors suman 15.065.617.776 parámetros, una discrepancia notable que conviene tener en cuenta. El modelo se construye sobre la arquitectura `qwen3_5_moe` (etiquetada como qwen3.5), lo que lo sitúa en la familia de modelos Qwen con mezcla de expertos.

Se distribuye bajo licencia Apache 2.0 con acceso restringido (gated), es decir, requiere aceptar condiciones en Hugging Face antes de descargarlo. El repositorio ocupa 17,4 GB y está orientado a generación de texto y conversación, con soporte declarado de tool calling. La fecha de creación indicada es diciembre de 2026, lo que lo convierte en una publicación muy reciente dentro del ecosistema.

La relevancia de este modelo radica en su propuesta de eficiencia: un MoE de gran tamaño nominal con pocos parámetros activos por token, pensado para despliegues con tool calling y uso conversacional. No obstante, la información pública disponible es muy limitada y muchos datos técnicos no están confirmados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre `qwen3_5_moe` / familia Qwen 3.5 |
| Parametros totales | 15.065.617.776 (según safetensors); el nombre indica 27.0B |
| Parametros activos | 3.4B (según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit, 8-bit (según tags); no se detallan variantes GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) basada en la familia Qwen 3.5, según los tags `qwen3_5_moe` y `qwen3.5`. En un MoE, cada token se enruta a un subconjunto de expertos, de modo que solo una fracción de los parámetros totales se activa por paso de inferencia; el nombre del modelo sugiere 3,4B parámetros activos sobre un total nominal de 27B. Los pesos reales reportados (15,07B) no coinciden con esa cifra nominal, por lo que la configuración exacta de expertos y el número de capas no pueden confirmarse con la información disponible.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia arquitectura MoE. Toda esta sección debe considerarse no confirmada hasta que el autor publique una model card detallada.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Soporte declarado de tool calling / function calling (tag `tool-calling`).
- Razonamiento y generación de código: capacidad esperable por su linaje Qwen, aunque no confirmada explícitamente.
- Capacidades multilingües: no confirmadas; los idiomas no están listados.
- Cuantización a 4-bit y 8-bit para reducir requisitos de memoria.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Asistentes conversacionales con tool calling: el modelo puede integrarse en agentes que invocan APIs externas, ya que el tag `tool-calling` así lo indica, aunque la ventana de contexto no esté confirmada.
- Automatización de soporte técnico: conversaciones multi-turno con cuantización 4-bit para abaratar el despliegue en infraestructura modesta.
- Generación de código asistida: por su ascendencia Qwen, es plausible su uso en autocompletado y revisión de código, previa validación empírica.
- Prototipado de agentes multi-paso: el bajo número de parámetros activos (3,4B) reduce el coste por token frente a modelos densos equivalentes.
- Investigación sobre arquitecturas MoE: útil para estudiar el enrutamiento de expertos y comparar eficiencia frente a modelos densos.
- Despliegue en entornos con VRAM limitada: las variantes 4-bit y 8-bit permiten ejecutarlo en GPUs de gama alta de consumo, si bien el tamaño real de pesos (15B) condiciona el margen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en FP16, ~30 GB para 15,07B parámetros; en 8-bit, ~15 GB; en 4-bit, ~8-9 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para FP16; RTX 4090 (24 GB) viable en 8-bit; GPUs de 12-16 GB solo en 4-bit.
- Cabe en GPU de consumo: sí, en cuantización 4-bit u 8-bit en RTX 4090/3090; en 4-bit podría caber en GPUs de 12 GB con margen ajustado.
- Opciones de despliegue: vLLM y TGI para safetensors; llama.cpp/Ollama solo si se generan pesos GGUF (no confirmados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mephistopheles-LRA-Preview-27.0B-A3.4B | 15,07B reales (27B nominal) | 3,4B | no disponible | Apache 2.0 | Gated |
| Qwen3 MoE (referencia de familia) | ~30B | ~3B | hasta 128K (según variante) | Apache 2.0 | Pública |
| Mixtral 8x7B | 46,7B | 12,9B | 32K | Apache 2.0 | Pública |

La comparativa con Qwen3 MoE y Mixtral es orientativa: no hay datos de rendimiento del modelo de gzigurella que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Discrepancia entre el nombre (27B) y los parámetros reales en safetensors (15,07B): verificar antes de planificar el despliegue.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad.
- Sin model card detallada: no hay información sobre datos de entrenamiento, sesgos, contexto máximo ni idiomas.
- Riesgo de alucinación no evaluado; sin benchmarks publicados.
- Licencia Apache 2.0 permite uso comercial, pero la falta de documentación dificulta la auditoría para producción.
- Descargas y likes a cero: modelo sin validación comunitaria, con riesgo de calidad incierta.

## Enlaces

- Hugging Face: https://huggingface.co/gzigurella/Mephistopheles-LRA-Preview-27.0B-A3.4B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
