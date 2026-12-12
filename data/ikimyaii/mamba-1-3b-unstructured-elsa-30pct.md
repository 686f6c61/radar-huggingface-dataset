# ikimyaii/Mamba-1.3B-unstructured-ELSA-30pct

## Resumen

Mamba-1.3B-unstructured-ELSA-30pct es una variante podada del modelo base fla-hub/mamba-1.3B-100B, un transformer de estado (SSM) de tipo Mamba con 1.334.740.992 parámetros. Lo publica el usuario ikimyaii en Hugging Face como implementación de referencia (baseline) del método de poda ELSA descrito en el artículo arXiv:2510.01650. El objetivo es ofrecer un punto de comparación reproducible frente a los modelos EHWS del mismo autor, aplicando una dispersión no estructurada del 30 % sobre las capas lineales internas de los bloques.

La relevancia de esta ficha es doble: por un lado, demuestra que es posible reducir aproximadamente un 30 % de los pesos de un Mamba de 1.3B con un coste de calidad medible en perplejidad (de 10,03 a 13,49 en WikiText-2 y de 14,12 a 15,86 en C4); por otro, documenta con precisión el protocolo de poda (ADMM con 4096 pasos, umbral único por capa) y las limitaciones estructurales del resultado (filas desbalanceadas, capas densas preservadas). No es un modelo listo para producción: es un artefacto de investigación con fines de reproducibilidad.

El modelo conserva la arquitectura Mamba original y requiere la librería flash-linear-attention para cargarse. No se han publicado datos sobre licencia, idiomas soportados ni pipeline de inferencia en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mamba (SSM selectivo, transformer de estado) |
| Parámetros totales | 1.334.740.992 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en bf16 según el entrenamiento; repo en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 5,3 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Mamba, un modelo de espacio de estados selectivo que sustituye la atención por recurrencias lineales con parámetros dependientes de la entrada. El modelo base fla-hub/mamba-1.3B-100B fue entrenado sobre 100B tokens; esta variante no se reentrena, sino que se poda mediante el método ELSA. La poda se aplica con dispersión no estructurada: un único umbral de magnitud por capa, de modo que las filas resultantes tienen distinto número de ceros. Se podan las capas lineales internas de cada bloque (`in_proj`, `x_proj`, `out_proj`), mientras que `dt_proj` (aproximadamente el 2 % de los pesos lineales de cada bloque), `conv1d`, `A_log`, `D`, los embeddings y `lm_head` permanecen densos.

El procedimiento de poda usa el `main.py` oficial de ELSA con los ajustes del run HGRN-1.3B al 80 %: 4096 pasos ADMM, paso z cada 32 pasos, batch 1 con acumulación de 8, learning rate 2e-4, lambda 0,01, precisión bf16, 32.768 secuencias de C4 de 2.048 tokens tokenizadas con el tokenizador del propio modelo y semilla 0. El run completo tardó 6,10 horas en una A100 de 40 GB. La dispersión medida sobre los pesos finales es 0,2940 en las capas podadas. Las filas no están balanceadas: entre las 192 capas podadas, la fila más densa tiene de media 1,18 veces los no-ceros de la fila media, y la peor capa alcanza 1,40 veces.

## Capacidades

- Generación de texto autorregresiva propia de un modelo de lenguaje Mamba de 1.3B parámetros.
- Modelado de secuencias largas potencial, aunque la longitud de contexto efectiva no está documentada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe específica.
- No dispone de visión, audio ni modo de razonamiento explícito (thinking).
- Su función principal es servir de baseline de investigación para comparar métodos de poda, no como asistente de propósito general.

## Casos de uso

- Reproducción de experimentos de poda: sirve como referencia exacta para validar implementaciones de ELSA y comparar perplejidad frente a los modelos EHWS del mismo autor.
- Investigación sobre dispersión no estructurada en SSM: permite estudiar cómo afecta un umbral único por capa al desbalanceo de filas y a la calidad final.
- Estudio de eficiencia de inferencia en Mamba: al reducir los no-ceros en las capas lineales, es útil para medir el impacto real de la dispersión no estructurada en kernels y aceleradores.
- Docencia y divulgación: ejemplo tangible de pipeline ADMM de poda con hiperparámetros documentados y tiempos de ejecución medidos.
- Benchmarking de herramientas de análisis de pesos: la estructura desbalanceada de las filas permite probar utilidades de inspección y visualización de sparsity.
- Base para experimentos de recuperación (fine-tuning tras poda): punto de partida para evaluar si un ajuste posterior recupera la perplejidad del modelo denso.

## Benchmarks y rendimiento

Perplejidad medida con el protocolo de evaluación de ELSA (conjuntos de test WikiText-2 y C4, fórmula propia, fp16), ejecución única:

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 10,03 | 14,12 |
| Este modelo (30 % sparsity) | 13,49 | 15,86 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 2,7 GB solo para pesos (1,33B parámetros × 2 bytes), más memoria para activaciones y caché de estado.
- El repo ocupa 5,3 GB en safetensors, lo que sugiere que puede incluir pesos en mayor precisión o copias adicionales; conviene verificar el tamaño real de los ficheros antes de desplegar.
- Cabe en GPU de consumo: RTX 3060 de 12 GB, RTX 4070, RTX 4090 y superiores.
- GPU de centro de datos recomendadas para experimentación: A100 40 GB (la usada en el run de poda), H100.
- Despliegue: requiere `flash-linear-attention` instalado (`import fla`) y `AutoModelForCausalLM.from_pretrained(...)`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La dispersión no estructurada no garantiza aceleración en hardware estándar sin kernels específicos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Mamba-1.3B-unstructured-ELSA-30pct | 1,33B | no disponible | no disponible | Podado, 30 % sparsity |
| fla-hub/mamba-1.3B-100B (base) | 1,3B | no disponible | no disponible | Denso, referencia |
| Modelos EHWS del mismo autor | no disponible | no disponible | no disponible | No disponibles en la información |

La comparación cuantitativa solo es posible frente al modelo base: la poda degrada la perplejidad en 3,46 puntos en WikiText-2 y 1,74 puntos en C4. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Degradación de calidad medible: la perplejidad aumenta de forma notable respecto al modelo denso, especialmente en WikiText-2.
- Dispersión no estructurada: un umbral único por capa genera filas con distinto número de no-ceros (hasta 1,40 veces la media en la peor capa), lo que complica la optimización y puede provocar desequilibrios de rendimiento.
- Licencia no especificada: no se puede confirmar el uso comercial; hay que consultar la licencia del modelo base fla-hub/mamba-1.3B-100B antes de cualquier despliegue.
- Idiomas no documentados: se desconoce la cobertura lingüística real.
- Riesgo de alucinación: inherente a un modelo de lenguaje de 1,3B parámetros sin ajuste de alineamiento documentado.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en secuencias largas.
- Artefacto de investigación: ejecución única de poda, sin validación estadística; no está pensado para producción.
- Dependencia de `flash-linear-attention`: sin esa librería el modelo no se carga correctamente.
- Sin datos de sesgos, seguridad ni evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/Mamba-1.3B-unstructured-ELSA-30pct
- Modelo base: https://huggingface.co/fla-hub/mamba-1.3B-100B
- Artículo ELSA: https://arxiv.org/abs/2510.01650
- Librería flash-linear-attention: no disponible en la información proporcionada
- Repositorio de código de ELSA: no disponible en la información proporcionada
