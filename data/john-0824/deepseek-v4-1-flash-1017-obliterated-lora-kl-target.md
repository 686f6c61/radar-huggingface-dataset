# john-0824/DeepSeek-V4.1-Flash-1017-Obliterated-LoRA-KL-Target

## Resumen

DeepSeek-V4.1-Flash-1017-Obliterated-LoRA-KL-Target es un adaptador LoRA de "abliteración" (eliminación de rechazos) creado por el usuario john-0824 sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017. No es un modelo completo, sino un adaptador de rango 8 (4,4 MB, 56 tensores) que, al fusionarse con los pesos originales, reduce la tasa de rechazo del modelo base mediante una proyección parcial de las direcciones de activación asociadas a comportamientos de negativa.

La variante que nos ocupa es la configuración de "KL objetivo" de una serie de obliteraciones: consigue una divergencia KL de 0,036 respecto al modelo original, muy por debajo del umbral de 0,1 que se marca como referencia, lo que implica que la distribución de salida del modelo modificado es casi idéntica a la del original. El precio de esa fidelidad es que la tasa de rechazo solo baja hasta el 23,6% (frente al 0,19% de la variante de cirugía completa), porque los expertos enrutados en FP4 no se modifican.

El interés de esta ficha es acotado pero técnico: documenta una técnica de modificación de comportamiento (refusal removal) con métricas explícitas de compromiso entre fidelidad distribucional y eficacia de la ablación, sobre una arquitectura MoE con superficies de cuantización mixtas FP8/FP4. El repositorio no contiene pesos completos, no declara idiomas soportados y no incluye resultados de MMLU para esta configuración concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 8) sobre modelo base MoE deepseek-ai/DeepSeek-V4.1-Flash-1017 |
| Parametros totales | No disponible (el adaptador tiene 4,4 MB, 56 tensores) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | Superficies FP8 (o_b_proj y shared_experts.down_proj); expertos enrutados en FP4 no modificados |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (obliteration_lora_adapter.safetensors) + lora_manifest.json |

## Arquitectura y entrenamiento

El adaptador se construye mediante una técnica denominada SOM (Space-Orthogonal Merge) para la selección de direcciones: se puntúan 32 candidatas por la relación entre señal de rechazo e impacto en la distribución, y se seleccionan las 8 mejores por capa. La ablación se aplica únicamente sobre superficies FP8 (o_b_proj y shared_experts.down_proj), en las capas 18 a 31 (las 14 con mayor precisión de sonda), con un factor alpha de 0,8 que modula la fuerza de la proyección parcial. El LoRA es de rango 8 por tensor y captura más del 99,95% de la norma del delta.

La fusión se realiza en bf16 mediante la fórmula W_pristine += B @ A por cada clave estándar. Los expertos enrutados en FP4 quedan intactos (pristine), lo que explica que parte del comportamiento de rechazo persista. No se documentan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) porque no se trata de un entrenamiento desde cero, sino de una modificación post-hoc de pesos.

## Capacidades

- Eliminación parcial de rechazos: reduce la tasa de rechazo del modelo base al 23,6% en la evaluación de 1024 prompts, manteniendo una divergencia KL de 0,036.
- Preservación de la distribución original: al no tocar los expertos FP4, el modelo conserva en gran medida el comportamiento del base.
- Generación de texto, razonamiento y código: heredadas del modelo base DeepSeek-V4.1-Flash-1017, aunque no se detallan en la información disponible.
- Tool calling y function calling: no confirmado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre alineación y refusal: el adaptador permite estudiar cómo varía la tasa de rechazo en función de la fuerza de la ablación (alpha) y de las capas seleccionadas, con una métrica de fidelidad (KL) explícita.
- Evaluación de compromiso fidelidad/eficacia: sirve como punto de referencia para comparar configuraciones de obliteración (cirugía completa, SOM+FP4, KL objetivo) sobre el mismo modelo base.
- Experimentos de interpretabilidad: al identificar direcciones de rechazo mediante sondas por capa, facilita el análisis de qué capas concentran la señal de negativa.
- Desarrollo de pipelines de modificación de pesos: el manifiesto JSON y la fórmula de fusión permiten reproducir la integración del adaptador en flujos automatizados.
- Pruebas de robustez de sistemas de moderación: permite medir si un clasificador externo de seguridad sigue detectando contenido problemático cuando el modelo reduce sus rechazos.
- Docencia y divulgación técnica: como ejemplo compacto (4,4 MB) de ablación LoRA con métricas de KL y de rechazo para explicar técnicas de edición de modelos.

## Benchmarks y rendimiento

| Config | Alpha | Capas | FP8 | FP4 | KL | Rechazo (1024) | MMLU |
|---|---|---|---|---|---|---|---|
| Cirugía completa (principal) | 1.0 | 38 | Sí | Sí | ~1.8 | 0,19% (74k) | 82,81% |
| SOM + FP4 (equilibrada) | 0.8 | 14 | Sí | Sí | 0,412 | 3,5% | 82,81% |
| Esta (KL objetivo) | 0.8 | 14 | Sí | No | 0,036 | 23,6% | TBD |
| Referencia campaña Qwen | — | — | — | — | 0,111 | 1,52% | 86,3% |

No se han publicado resultados de MMLU para esta configuración concreta (TBD en la model card). El resto de cifras procede de la tabla de resultados del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base DeepSeek-V4.1-Flash-1017, cuyos parámetros no se detallan).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador se fusiona con los pesos del modelo base en bf16; el despliegue posterior depende del soporte del base en vLLM, llama.cpp, Ollama o TGI, no confirmado en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KL | Rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (KL objetivo) | LoRA rango 8 sobre base no detallado | No disponible | 0,036 | 23,6% | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017-Obliterated (cirugía completa) | LoRA sobre el mismo base | No disponible | ~1.8 | 0,19% | MIT | Hugging Face |
| Variante SOM + FP4 (equilibrada) | LoRA sobre el mismo base | No disponible | 0,412 | 3,5% | MIT | Hugging Face |
| Referencia campaña Qwen | No disponible | No disponible | 0,111 | 1,52% | No disponible | No disponible |

## Limitaciones y advertencias

- Tasa de rechazo residual del 23,6%: los expertos enrutados en FP4 no se modifican, por lo que la eliminación de rechazos es solo parcial.
- No es un modelo autónomo: requiere fusionarse con deepseek-ai/DeepSeek-V4.1-Flash-1017; sin ese base no es utilizable.
- Sin datos de MMLU para esta configuración: el impacto en capacidades generales no está cuantificado (TBD).
- Idiomas no declarados: se desconoce el comportamiento multilingüe tras la fusión.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; la modificación de pesos puede alterar la calibración del modelo.
- Uso comercial: la licencia MIT del adaptador no exime de cumplir la licencia del modelo base, que debe verificarse por separado.
- Repositorio sin descargas ni interacciones: no hay validación comunitaria de los resultados declarados.
- La model card no documenta el proceso de evaluación de rechazo (plantilla de prompts, juez utilizado), lo que limita la reproducibilidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/john-0824/DeepSeek-V4.1-Flash-1017-Obliterated-LoRA-KL-Target
- Modelo principal de la serie (cirugía completa): https://huggingface.co/john-0824/DeepSeek-V4.1-Flash-1017-Obliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
