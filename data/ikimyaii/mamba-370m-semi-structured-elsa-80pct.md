# ikimyaii/Mamba-370M-semi-structured-ELSA-80pct

## Resumen

Mamba-370M-semi-structured-ELSA-80pct es una versión podada del modelo base state-spaces/mamba-370m-hf, un modelo de espacio de estados (SSM) de la familia Mamba desarrollado originalmente por el equipo de Albert Gu y Tri Dao. Esta variante concreta la publica el usuario ikimyaii y aplica una poda semi-estructurada del 80% mediante el código oficial de ELSA (paper arXiv:2510.01650), un método basado en ADMM que proyecta las matrices de pesos para conservar únicamente el 20% de los pesos más relevantes en cada fila de las capas lineales podadas.

El objetivo del modelo es servir como línea base de referencia para comparar otras variantes del mismo autor dentro de su cuenta, no como un modelo de producción. La poda afecta a las proyecciones internas de cada bloque (`in_proj`, `x_proj`, `out_proj`), dejando densos `dt_proj`, `conv1d`, `A_log`, `D`, los embeddings y el `lm_head`. El resultado medido de dispersión es de 0,7840 sobre los pesos finales.

El modelo conserva la arquitectura Mamba original (SSM selectivo con complejidad lineal en la longitud de secuencia) pero con una calidad claramente degradada: la perplejidad en WikiText-2 sube de 14,33 a 78,97 y la precisión media zero-shot cae de 0,4390 a 0,3723. Es relevante principalmente como referencia metodológica para investigaciones sobre poda de modelos SSM, no para uso práctico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (SSM selectivo, state space model) |
| Parametros totales | 423.003.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Mamba-370M soporta hasta 2048 tokens en entrenamiento; no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en bf16; el autor advierte que Mamba desborda en fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es Mamba, un modelo de espacio de estados selectivo que sustituye la atención por una recurrencia con parámetros dependientes de la entrada, logrando complejidad lineal en la longitud de secuencia. El modelo base state-spaces/mamba-370m-hf tiene 370 millones de parámetros nominales (423 millones reales según el recuento de safetensors). Sobre él se aplica una poda semi-estructurada del 80% mediante ELSA: cada fila de cada capa lineal podada conserva el mismo número de pesos (el 20% superior), usando la proyección por filas (`--admm_comparison_group=row`) del código oficial de ELSA.

El procedimiento de poda sigue la configuración del run HGRN-1.3B @80% del paper ELSA, sin cambios: 4096 pasos ADMM, paso z cada 32 pasos, batch 1 con acumulación de 8, learning rate 2e-4, lambda 0,01, precisión bf16, 32.768 secuencias de C4 de 2.048 tokens tokenizadas con el tokenizador del propio modelo y semilla 0. El run completo tardó 2,88 horas en una A100 de 40 GB. No hay fine-tuning posterior a la poda ni etapa de recuperación (recovery) documentada.

## Capacidades

- Generación de texto autoregresiva básica, aunque con calidad muy degradada respecto al modelo denso.
- Razonamiento y conocimiento factual limitados: la poda al 80% reduce la precisión zero-shot media de 0,4390 a 0,3723.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no documentadas; el entrenamiento de poda usa C4 (predominantemente inglés).
- No dispone de modo thinking, visión ni audio.
- Carga estándar con `AutoModelForCausalLM.from_pretrained(...)` en `transformers`.

## Casos de uso

- Línea base para investigación en poda de SSM: sirve como referencia cuantitativa (perplejidad y zero-shot) contra la que comparar variantes EHWS del mismo autor y otros métodos de poda.
- Estudio de métodos ADMM aplicados a Mamba: permite reproducir y analizar el efecto de la proyección por filas en capas SSM concretas.
- Experimentos de eficiencia en inferencia: al tener el 80% de los pesos podados en las proyecciones internas, es útil para medir ganancias teóricas de kernels dispersos, aunque el formato de almacenamiento no sea disperso nativo.
- Docencia y divulgación sobre dispersión semi-estructurada: ejemplo reproducible de cómo la poda agresiva sin recuperación degrada la calidad en modelos pequeños.
- Validación de pipelines de evaluación: útil para comprobar que un harness (lm-evaluation-harness, protocolo de perplejidad de ELSA) detecta degradaciones esperadas.
- Ablaciones controladas: al mantener densos `dt_proj`, `conv1d`, `A_log`, `D`, embeddings y `lm_head`, permite aislar el impacto de podar solo las proyecciones lineales internas.

## Benchmarks y rendimiento

Perplejidad según el protocolo de evaluación de ELSA (WikiText-2 y C4), en bf16:

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 14,33 | 19,40 |
| Este modelo | 78,97 | 58,80 |

Precisión zero-shot (lm-evaluation-harness):

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2517 | 0,2201 |
| arc_easy | 0,5484 | 0,3620 |
| boolq | 0,6150 | 0,5709 |
| hellaswag | 0,3722 | 0,2804 |
| openbookqa | 0,1960 | 0,1220 |
| rte | 0,5307 | 0,5271 |
| winogrande | 0,5588 | 0,5233 |
| Media | 0,4390 | 0,3723 |

Dispersión medida en las capas podadas: 0,7840. Ejecución única, sin intervalos de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 1 GB para los pesos (423 M de parámetros × 2 bytes), más overhead de activaciones y caché; cómodo en GPUs consumer de 8 GB o menos.
- GPU recomendadas: cualquier GPU con soporte bf16 (A100, H100, RTX 30xx/40xx, L4, T4 no soporta bf16 de forma eficiente). El autor usó una A100 40 GB solo para el proceso de poda, no para inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4-8 GB de VRAM en bf16; en fp16 el modelo desborda según advierte el autor.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta variante; los kernels de Mamba en esos frameworks pueden no estar disponibles o no soportar la estructura podada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (media zero-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Mamba-370M ELSA 80%) | 423 M | no disponible | 0,3723 | no disponible | Hugging Face |
| state-spaces/mamba-370m-hf (denso) | 370 M nominales | 2048 (entrenamiento) | 0,4390 | Apache 2.0 (según el modelo base original) | Hugging Face |
| Otros EHWS del mismo autor | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Degradación severa de calidad: la perplejidad en WikiText-2 se multiplica por más de 5 (14,33 a 78,97) y la media zero-shot cae unos 6,7 puntos.
- Poda sin etapa de recuperación: no se documenta fine-tuning posterior, lo que explica en parte la pérdida de calidad.
- Sesgos conocidos: no documentados; el entrenamiento de poda usa C4, con los sesgos propios de ese corpus.
- Riesgo de alucinación: elevado por la degradación del modelado del lenguaje; no recomendado para aplicaciones factuales.
- Limitaciones de idioma: no se documentan capacidades multilingües; el uso de C4 sugiere dominio predominantemente inglés.
- Licencia no disponible: no se puede confirmar el uso comercial; además, la licencia del modelo base debe verificarse por separado.
- Precisión: usar bf16, no fp16, porque Mamba desborda en fp16.
- Ejecución única de benchmarks: sin intervalos de confianza ni repeticiones, lo que limita la comparabilidad fina.
- No es un modelo de producción: el propio autor lo describe como línea base para sus variantes EHWS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/Mamba-370M-semi-structured-ELSA-80pct
- Modelo base: https://huggingface.co/state-spaces/mamba-370m-hf
- Paper de ELSA: https://arxiv.org/abs/2510.01650
