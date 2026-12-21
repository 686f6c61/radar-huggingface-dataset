# A3Pz0/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-Basalt

## Resumen

DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-Basalt es un empaquetado en formato Basalt del modelo DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF, publicado por el usuario A3Pz0 y derivado del trabajo de IST-DASLab sobre compresión de modelos MoE. El modelo de partida es un mixture-of-experts de 763.200 millones de parámetros (551.900 millones en el transformer) que ha sido sometido a una doble compresión: poda de expertos (se eliminan 192 de los 384 expertos enrutados por capa, es decir, el 50 %) y cuantización GSQ-RCO con un régimen efectivo de 1,05 bits por parámetro medido sobre el transformer original.

El resultado almacena el transformer en 72,1 GB frente a los 138,2 GB de la variante IQ2_XXS sin podar, manteniendo el 94,8 % del rendimiento en SWE-bench Verified y el 98,7 % en LiveCodeBench v6 respecto al modelo base. La compresión está dirigida específicamente a código, uso agéntico de herramientas, contexto largo y visión, de modo que la degradación fuera de esos dominios es un coste aceptado del método. Es relevante porque demuestra que es posible servir un modelo de más de 700.000 millones de parámetros en hardware muy restringido sin perder capacidades críticas de programación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer con tablas Engram de búsqueda |
| Parametros totales | 763,2 B (551,9 B en el transformer; 196,6 B en tablas Engram) |
| Parametros activos | 6 expertos enrutados activos por token (de 192 tras la poda; 384 en el original) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO con tipos por tensor heredados de IQ2_XXS; 1,05 bpw efectivos en el transformer (2,06 bpw sobre los 280,1 B retenidos); Engram a 4,50 bpw fijos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Basalt (empaquetado de GGUF); GGUF en el modelo base |
| Tamano en disco | 72,1 GB de pesos del transformer (110,6 GB adicionales de tablas Engram, que pueden permanecer en disco) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 384 expertos enrutados por capa y 6 activos por token, al que se añaden dos tablas de búsqueda Engram de 110,6 GB que se leen una fila por token y pueden residir en disco sin cargarse en memoria. Sobre esa arquitectura, el proceso de compresión combina dos técnicas complementarias: la poda de expertos, que elimina parámetros de forma definitiva (192 de 384 expertos por capa, el 50 % de los parámetros de expertos enrutados) y restringe el router a un conjunto menor de candidatos; y la cuantización GSQ-RCO, que conserva la precisión por tensor de la build IQ2_XXS (2,00 bpw) en los expertos supervivientes y mantiene los tensores densos a mayor precisión.

La selección de qué expertos eliminar se realizó con el método RCO (arXiv:2605.00649), que define la importancia de un experto de forma relativa a una distribución de entradas proporcionada por datos de calibración. Esa distribución determina qué capacidades sobreviven: en esta release la calibración se orientó a código, uso agéntico de herramientas, contexto largo y visión. La cuantización GSQ se describe en arXiv:2604.18556. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento configurable (las métricas de la model card se midieron con "reasoning effort 50").
- Generación y edición de código de alta calidad: 88,57 en LiveCodeBench v6 y 77,00 en SWE-bench Verified.
- Resolución de tareas agénticas de varios pasos sobre repositorios reales (SWE-bench Verified evalúa trayectorias extendidas).
- Uso de herramientas y flujos agénticos, según la orientación declarada de la calibración.
- Capacidades de visión: el pipeline declarado es image-text-to-text y el modelo incluye el tag `vision`.
- Contexto largo, según la orientación declarada de la calibración (longitud exacta no disponible).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de function calling: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Generación de código en producción: el modelo mantiene el 98,7 % del rendimiento del base en LiveCodeBench v6 con 72,1 GB de pesos, lo que permite integrarlo en pipelines de CI/CD o asistentes de autocompletado en entornos con VRAM limitada.
- Agentes de resolución de issues sobre repositorios: con 77,00 en SWE-bench Verified, puede ejecutar trayectorias multi-turno que leen ficheros, editan código y verifican resultados, aunque con una pérdida del 5,2 % respecto al base que conviene tener en cuenta en tareas largas.
- Asistente de revisión de código con entrada visual: el pipeline image-text-to-text permite pasar capturas de interfaces, diagramas de arquitectura o errores de consola junto con el código para diagnóstico.
- Análisis de documentación técnica extensa: la orientación a contexto largo permite resumir y consultar repositorios o especificaciones completas, siempre que la ventana real del modelo base lo permita (dato no disponible).
- Despliegue en hardware de gama alta para consumo: los 72,1 GB del transformer caben en una GPU de 80 GB (A100/H100) o en dos GPUs de 48 GB, con las tablas Engram en disco, lo que habilita servir un MoE de 763 B en infraestructura modesta.
- Prototipado de agentes con tool calling en investigación: al ser una release experimental con licencia MIT, es adecuado para experimentar con poda de expertos y cuantización extrema sin restricciones comerciales.
- Evaluación de métodos de compresión: sirve como referencia reproducible para comparar RCO y GSQ frente a builds sin podar (IQ2_XXS) en tareas de código.

## Benchmarks y rendimiento

| Benchmark | Base (FP8 / FP4) | GSQ-RCO Coder (72,1 GB, 1 bit) | Retenido |
|---|---|---|---|
| SWE-bench Verified | 81,20 | 77,00 | 94,8 % |
| LiveCodeBench v6 | 89,71 | 88,57 | 98,7 % |

Todas las cifras se midieron con "reasoning effort 50". La diferencia entre ambos benchmarks (94,8 % frente a 98,7 %) es coherente con la expectativa de que las tareas multi-paso sostenidas acumulan error entre turnos y toleran peor la reducción de capacidad que la generación de código de un solo problema. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 72,1 GB para los pesos del transformer; las tablas Engram (110,6 GB) se leen una fila por token y pueden permanecer en disco, por lo que no exigen residencia completa en VRAM.
- GPU recomendadas: una A100 o H100 de 80 GB para el transformer completo; dos GPU de 48 GB (por ejemplo, L40S o A6000) mediante reparto de capas; en consumer, no cabe en una sola RTX 4090 (24 GB) ni en una RTX 5090 (32 GB) sin descarga de capas a RAM/disco.
- Opciones de despliegue: el formato es Basalt (empaquetado de GGUF), por lo que el ecosistema GGUF (llama.cpp y derivados) es la vía natural; el modelo base está publicado en GGUF. vLLM, TGI u Ollama no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Codigo (LiveCodeBench v6) | SWE-bench Verified | Licencia |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (base FP8/FP4) | 763,2 B | FP8/FP4 | 89,71 | 81,20 | no disponible en esta ficha |
| DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF (IQ2_XXS sin podar) | 763,2 B | GGUF, 138,2 GB transformer | no disponible | no disponible | MIT (según la release citada) |
| DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder (esta release) | 763,2 B (280,1 B retenidos) | Basalt/GGUF, 72,1 GB transformer | 88,57 | 77,00 | MIT |

La comparativa directa disponible es frente al modelo base y a la build IQ2_XXS sin podar del mismo proyecto; no se han proporcionado resultados de modelos de terceros de la misma categoría.

## Limitaciones y advertencias

- La poda del 50 % de los expertos reduce capacidades fuera del conjunto objetivo (código, agentes, contexto largo, visión); para uso general se recomienda la release sin podar.
- Pérdida del 5,2 % en SWE-bench Verified respecto al base: las tareas agénticas largas acumulan error entre turnos.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad o alucinación en la información disponible.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto no disponible; conviene verificarla antes de diseñar flujos que dependan de ventanas largas.
- Es una release experimental: el autor solicita feedback, especialmente sobre capacidades no representadas en los datos de calibración.
- El repo de Hugging Face tiene 0,0 GB y 0 descargas en el momento de la consulta; el empaquetado Basalt puede no estar soportado por las herramientas de inferencia más comunes.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo base del que deriva podría tener condiciones propias no reflejadas en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/A3Pz0/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-Basalt
- Modelo base GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF
- Release sin podar (IQ2_XXS): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- Organización IST-DASLab: https://github.com/IST-DASLab
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
