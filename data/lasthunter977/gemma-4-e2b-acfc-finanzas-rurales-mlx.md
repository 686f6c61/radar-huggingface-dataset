# lasthunter977/gemma-4-e2b-acfc-finanzas-rurales-mlx

## Resumen

El modelo `lasthunter977/gemma-4-e2b-acfc-finanzas-rurales-mlx` es un adaptador LoRA/QLoRA publicado por el usuario lasthunter977 sobre la base `mlx-community/gemma-4-e2b-it-4bit`, una versión cuantizada a 4 bits del modelo Gemma 4 E2B instructiva de Google, optimizada para el framework MLX de Apple. El adaptador está especializado en finanzas rurales y en el contexto de la Asociación de Crédito y Fomento Comunal (ACFC) en la región colombiana de Montes de María, con capacidad de generar salidas estructuradas y operar en entornos sin conexión.

El modelo resuelve el problema de aplicar un modelo de lenguaje generalista a un dominio muy específico (crédito comunal, finanzas rurales, terminología local colombiana) sin necesidad de reentrenar desde cero, manteniendo el tamaño reducido de la base cuantizada. Su relevancia actual radica en el enfoque offline-first y en el uso de MLX, que permite ejecución en hardware Apple Silicon con requisitos de memoria modestos.

La información pública disponible es escasa: no se detallan los datos de entrenamiento del adaptador más allá del dataset referenciado, ni se publican resultados de benchmarks. El acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E2B) con adaptador LoRA/QLoRA |
| Parametros totales | No disponible (base E2B; adaptador LoRA de bajo rango) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (it-4bit); adaptador LoRA/QLoRA |
| Idiomas soportados | Espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador LoRA sobre base MLX 4-bit) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Gemma 4 E2B instructiva en su variante cuantizada a 4 bits para MLX, un framework de Apple para ejecución eficiente en chips de la serie M. El ajuste se realiza mediante LoRA o QLoRA, técnica que congela los pesos base e introduce matrices de bajo rango entrenables, reduciendo drásticamente el coste de entrenamiento y el tamaño del artefacto (el repositorio ocupa 0,1 GB, coherente con un adaptador de bajo rango más metadatos).

El dataset de entrenamiento referenciado es `lasthunter977/acfc-finanzas-rurales-montes-de-maria`, orientado a finanzas rurales y a la ACFC en Montes de María (Colombia). No se especifican el número de tokens, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales sobre el adaptador. Tampoco se documentan innovaciones técnicas propias más allá del uso de salidas estructuradas y del enfoque offline-first.

## Capacidades

- Generación de texto en español e inglés, con especialización en terminología de finanzas rurales y crédito comunal.
- Producción de salidas estructuradas (structured output), útil para formularios, registros contables o respuestas con formato fijo.
- Operación offline-first, pensada para entornos con conectividad limitada.
- Ajuste de dominio sobre la ACFC y el contexto de Montes de María.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso agéntico.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) propias del adaptador.
- Capacidades multilingües limitadas a es/en según los tags del repositorio.

## Casos de uso

- Atención a socios de la ACFC: el adaptador puede responder consultas sobre productos de crédito comunal y procedimientos internos usando la terminología local, gracias al ajuste de dominio sobre el dataset específico.
- Generación de formularios y registros estructurados: la capacidad de structured output permite rellenar plantillas de solicitudes de crédito o actas con campos predefinidos.
- Asistencia en campo sin conectividad: al ejecutarse sobre MLX en hardware Apple, puede desplegarse en portátiles para consultas offline en zonas rurales con cobertura limitada.
- Apoyo a la educación financiera: explicar conceptos de ahorro, crédito y fomento comunal a socios con distintos niveles de alfabetización financiera.
- Redacción de comunicaciones internas: borradores de circulares, actas o resúmenes de reuniones adaptados al registro y vocabulario de la asociación.
- Clasificación y resumen de documentación: síntesis de expedientes o normativa interna en español, apoyándose en el ajuste de dominio para reducir errores terminológicos.
- Prototipado rápido en investigación: servir como base para experimentar con adaptadores LoRA de dominio sobre Gemma 4 en MLX sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: al tratarse de una base E2B cuantizada a 4 bits más un adaptador LoRA de bajo rango, el requisito es modesto; no se publica una cifra oficial.
- Hardware recomendado: equipos Apple Silicon (series M1/M2/M3/M4) por el uso del framework MLX; no está pensado para GPUs NVIDIA de forma nativa.
- Cabe en hardware de consumo: sí, previsiblemente en equipos Apple con memoria unificada moderada, aunque no se especifica el mínimo exacto.
- Opciones de despliegue: MLX (librería `mlx`), con posible conversión a otros formatos no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gemma-4-e2b-acfc-finanzas-rurales-mlx | Base E2B + LoRA (no disponible) | No disponible | Apache 2.0 | Gated en HF |
| mlx-community/gemma-4-e2b-it-4bit (base) | E2B | No disponible | Apache 2.0 | Publico en HF |
| Gemma 4 E2B instructiva (original) | E2B | No disponible | Apache 2.0 | Publico en HF |

La comparativa se limita a la base y al modelo original por falta de datos públicos sobre alternativas especializadas equivalentes en finanzas rurales con MLX.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Especialización estrecha: el ajuste a la ACFC y Montes de María puede degradar el rendimiento en dominios generales respecto a la base.
- Riesgo de alucinación en cifras, normativa o procedimientos financieros; requiere validación humana en contextos de crédito real.
- Sesgos potenciales derivados del dataset de dominio, no documentados.
- Idiomas limitados a español e inglés; no se garantiza calidad en otras lenguas.
- Sin benchmarks publicados: imposible evaluar cuantitativamente su calidad frente a alternativas.
- Dependencia de MLX y hardware Apple para su ejecución óptima; no es portable directamente a stacks CUDA sin conversión.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de la base Gemma 4 y del acceso gated.

## Enlaces

- Hugging Face: https://huggingface.co/lasthunter977/gemma-4-e2b-acfc-finanzas-rurales-mlx
- Modelo base: https://huggingface.co/mlx-community/gemma-4-e2b-it-4bit
- Dataset referenciado: https://huggingface.co/datasets/lasthunter977/acfc-finanzas-rurales-montes-de-maria
- Framework MLX: https://github.com/ml-explore/mlx
