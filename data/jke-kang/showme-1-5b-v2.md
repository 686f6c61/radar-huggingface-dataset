# jke-kang/showme-1.5b-v2

## Resumen

ShowMe-1.5B-v2 es un modelo de 1.543.714.304 parámetros (pesos fusionados) publicado por Null Labs bajo el identificador `jke-kang/showme-1.5b-v2` en Hugging Face. Se trata de un ajuste fino mediante LoRA sobre `Qwen/Qwen2.5-Coder-1.5B-Instruct` (Apache-2.0) orientado a una tarea muy concreta: dado el contenido de una tabla de hoja de cálculo y una pregunta en inglés natural, producir una lista JSON ordenada de lecturas de fórmula alternativas y conductualmente distintas, expresadas en el DSL de ShowMe.

La tarea que aborda es la desambiguación de consultas sobre hojas de cálculo. En lugar de comprometerse silenciosamente con una única interpretación —que puede coincidir con los datos actuales pero romperse cuando el conjunto de datos cambie—, el modelo propone interpretaciones competidoras para que el usuario elija sobre una vista previa de edición mínima y guarde una prueba de regresión ejecutable en Excel.

Es relevante porque demuestra que un modelo de 1,5B parámetros, ajustado con datos sintéticos verificados por ejecución (3.200 ejemplos, 17 dominios, 16 patrones de ambigüedad), puede superar en su dominio especializado a modelos de 7B sin ajustar en la evaluación interna de desarrollo del autor: 86,7 % de precisión primaria frente al 26,7 % del 1.5B base y el 53,3 % del 7B en cuantización de 4 bits. No obstante, esas cifras proceden de un conjunto interno de 30 preguntas y no constituyen resultados de benchmark retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (base: Qwen2.5-Coder-1.5B-Instruct), pesos fusionados |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-Coder-1.5B-Instruct; no especificada en la información proporcionada) |
| Tipos de cuantizacion | No especificados en la model card; los pesos se publican en precisión completa (safetensors). El ejemplo de uso menciona `--full-precision` |
| Idiomas soportados | No disponibles (metadatos del Hub: "no disponibles") |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

Datos adicionales del Hub: tamaño del repositorio 3,1 GB, pipeline `text-generation`, etiquetas `text-generation-inference` y `endpoints_compatible`, creado y actualizado el 2026-12-28, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-1.5B-Instruct`, un transformer denso de la familia Qwen2 con 1.543.714.304 parámetros. El ajuste se realizó con LoRA de rango 16 y alpha 32 aplicado a todas las proyecciones de atención y MLP, con enmascaramiento de pérdida entrópica cruzada solo sobre turnos del asistente, durante 1 época con tasa de aprendizaje 2e-4 y planificación coseno. Los adaptadores se fusionaron en un único fichero safetensors (`job_016`, entrenado en una RTX 4070 Ti local). No se documenta ninguna innovación arquitectónica propia: el modelo conserva la arquitectura del base.

Los datos de entrenamiento son 3.200 ejemplos multi-lectura totalmente sintéticos y verificados por ejecución, repartidos en 17 dominios de oficina y enciclopédicos, con 3 dominios adicionales reservados para validación sintética. Cubren 16 patrones de ambigüedad: agregados por entidad frente a por fila, recuentos distintos frente a brutos, umbrales estrictos frente a inclusivos, exclusiones de estado en tres valores, recuentos de presencia de blancos y ceros, extremos de tamaño de grupo, aritmética multiculumna y consultas no ambiguas. El conjunto es estrictamente disjunto de los conjuntos de desarrollo y evaluación retenida. No se documenta RLHF, DPO ni otra etapa de alineamiento posterior al ajuste LoRA.

## Capacidades

- Generación de texto estructurado en JSON: produce listas ordenadas de lecturas de fórmula competidoras en el DSL de ShowMe (`agg`, `group`, `bin`, `const` con filtros de comparación simples).
- Desambiguación de consultas: identifica patrones de ambigüedad en preguntas sobre tablas (agregados por entidad frente a por fila, recuentos distintos frente a brutos, umbrales estrictos frente a inclusivos, exclusiones de estado de tres valores, extremos de tamaño de grupo, aritmética de varias columnas).
- Generación de fórmulas de hoja de cálculo: síntesis de expresiones ejecutables dentro del alcance del DSL de ShowMe.
- Modo conversacional y aclaración iterativa: el flujo de ShowMe permite refinar candidatos con vistas previas contrafactuales y construir pruebas de regresión.
- Capacidad multilingüe: no disponible; la model card y los ejemplos de uso están en inglés y no se declaran idiomas soportados.
- Tool calling y function calling: no documentado.
- Capacidades de agente y razonamiento multi-paso: no documentadas más allá del bucle de aclaración asistida por el usuario de ShowMe.
- Visión, audio y modo de razonamiento explícito: no disponibles.

## Casos de uso

- Consultas de negocio sobre hojas de cálculo: un analista pregunta "Average revenue per customer" sobre un CSV y recibe varias lecturas ordenadas (media por cliente frente a media por fila) en lugar de un único resultado potencialmente erróneo, gracias a la generación de candidatos en JSON con puntuación por interpretación.
- Validación de métricas financieras: al integrar el modelo en un flujo de reporting, permite revisar si un KPI se calcula por entidad o por transacción antes de fijar la fórmula en el libro, reduciendo errores de definición que solo aparecerían al cambiar los datos.
- Construcción de pruebas de regresión en Excel: el usuario selecciona la lectura correcta sobre la vista previa de edición mínima y guarda una prueba ejecutable; el modelo aporta las lecturas candidatas necesarias para ese flujo.
- Depuración de informes heredados: dado un libro con métricas heredadas y una pregunta ambigua, el modelo enumera interpretaciones alternativas y ayuda a identificar qué definición reproduce el valor esperado.
- Asistencia en herramientas de BI y notebooks: integrado vía `transformers` o TGI (`endpoints_compatible`), puede exponerse como servicio de desambiguación de consultas antes de traducir la consulta a SQL o a fórmula de hoja de cálculo.
- Procesamiento por lotes de preguntas internas: el tamaño de 1,5B permite ejecutar el modelo en una GPU de consumo (RTX 4070 Ti, según el entorno de entrenamiento documentado) para clasificar y desambiguar lotes de preguntas sobre tablas de forma local, sin costes de API.
- Filtrado de consultas de estado y umbrales: los 16 patrones cubiertos, como exclusiones de estado de tres valores y umbrales estrictos frente a inclusivos, permiten auditar consultas recurrentes de soporte interno sobre datos tabulares.

## Benchmarks y rendimiento

Evaluación de desarrollo interna de Null Labs: 30 preguntas, 50 lecturas correctas (`data/gen_dev.py`, decodificación voraz, una sola ejecución). No son resultados de benchmark retenidos; las evaluaciones retenidas (WTQ-50 y Twins) se ejecutan aparte y no figuran en la información disponible.

| Modelo (Apache-2.0) | Pool | Primary in Pool | All Gold in Pool | Gold Readings Covered | Empty Pools |
|---|---|---:|---:|---:|---:|
| `Qwen2.5-Coder-1.5B-Instruct` (sin ajustar) | solo modelo | 26,7 % | 10,0 % | 20,0 % | 4/30 |
| `Qwen2.5-Coder-1.5B-Instruct` (sin ajustar) | + variantes ShowMe | 50,0 % | 40,0 % | 54,0 % | 4/30 |
| `Qwen2.5-Coder-7B-Instruct` 4 bits (sin ajustar) | solo modelo | 53,3 % | 26,7 % | 40,0 % | 3/30 |
| `Qwen2.5-Coder-7B-Instruct` 4 bits (sin ajustar) | + variantes ShowMe | 80,0 % | 63,3 % | 74,0 % | 3/30 |
| **ShowMe-1.5B-v2** | solo modelo | **86,7 %** | **63,3 %** | **70,0 %** | **1/30** |
| **ShowMe-1.5B-v2** | + variantes ShowMe | **90,0 %** | **83,3 %** | **84,0 %** | **1/30** |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3,1 GB en fp16/bf16 (coincide con el tamaño del repositorio); aproximadamente 1,6-2 GB en cuantización de 8 bits y 1-1,5 GB en 4 bits, estimaciones derivadas del número de parámetros ya que la model card no publica cifras de VRAM.
- GPU recomendadas: el autor documenta entrenamiento en una RTX 4070 Ti local, por lo que la inferencia cabe holgadamente en GPU de consumo con 12-16 GB; también es viable en A100, H100 o L4 para servir en producción.
- Cabe en GPU de consumo: sí, en RTX 4070 Ti, RTX 4080, RTX 4090 y tarjetas con 8 GB o más en precisión completa y en cuantizaciones de 8 o 4 bits.
- Opciones de despliegue: `transformers` (librería declarada), Text Generation Inference (etiqueta `text-generation-inference`) y endpoints compatibles (etiqueta `endpoints_compatible`); la cuantización a GGUF no está documentada por el autor, aunque la arquitectura Qwen2 es compatible con llama.cpp, Ollama y vLLM por herencia del modelo base.
- Latencia y throughput: no disponibles.
- Flujos de uso oficiales: `python -m showme.web --model <repo-id> --full-precision` (interfaz web local) y `python -m showme clarify data.csv "Average revenue per customer" --model <repo-id> --full-precision --out result.xlsx` (CLI).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea de desarrollo | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ShowMe-1.5B-v2 | 1,5B | No disponible | 86,7 % primaria / 70,0 % lecturas cubiertas (solo modelo) | Apache-2.0 | Hub de Hugging Face (`jke-kang/showme-1.5b-v2`) |
| Qwen2.5-Coder-1.5B-Instruct (sin ajustar) | 1,5B | No disponible en la información | 26,7 % primaria / 20,0 % lecturas cubiertas | Apache-2.0 | Hub de Hugging Face (`Qwen/Qwen2.5-Coder-1.5B-Instruct`) |
| Qwen2.5-Coder-7B-Instruct 4 bits (sin ajustar) | 7B | No disponible en la información | 53,3 % primaria / 40,0 % lecturas cubiertas | Apache-2.0 | Hub de Hugging Face (variante 4 bits) |

La comparativa se limita a los modelos presentes en la información proporcionada. No hay datos de contexto, benchmarks generales ni modelos especializados equiparables en desambiguación de hojas de cálculo dentro de la información disponible.

## Limitaciones y advertencias

- Alcance restringido a agregaciones escalares de una sola tabla (`agg`, `group`, `bin`, `const` con filtros de comparación simples). No cubre búsquedas entre hojas, análisis de fechas, manipulación de texto ni macros.
- Las vistas previas contrafactuales permiten acotar interpretaciones y crear pruebas de regresión, pero no demuestran matemáticamente la corrección de la fórmula para cualquier edición futura.
- Las cifras de rendimiento provienen de un conjunto interno de desarrollo de 30 preguntas, con decodificación voraz y una sola ejecución; no son afirmaciones sobre benchmarks retenidos. Las evaluaciones WTQ-50 y Twins no se publican en la información disponible.
- Riesgo de alucinación en la síntesis de fórmulas y lecturas fuera del alcance del DSL; la documentación no cuantifica tasas de error en consultas ajenas a los 16 patrones entrenados.
- Idiomas soportados no declarados; los datos sintéticos y los ejemplos son en inglés, por lo que el rendimiento en castellano no está evaluado.
- Sesgos conocidos: los datos son puramente sintéticos y proceden de 17 dominios, con solo 3 dominios retenidos para validación sintética; la generalización a dominios reales y a distribuciones de tablas ajenas a esa taxonomía no está medida.
- El identificador del repositorio (`jke-kang`) difiere del autor citado en la model card ("Null Labs"); conviene verificar la procedencia antes de un despliegue en producción.
- Estado del repositorio en el momento de la consulta: 0 descargas y 0 likes, creado el 2026-12-28, por lo que no existe evidencia comunitaria de uso.
- Licencia Apache-2.0 con atribución requerida a Alibaba Cloud (Copyright 2024) por el modelo base; el uso comercial está permitido dentro de los términos de dicha licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jke-kang/showme-1.5b-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio `showme` (CLI y web local, referenciado en la model card como `python -m showme`): no se proporciona URL en la información disponible
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada
