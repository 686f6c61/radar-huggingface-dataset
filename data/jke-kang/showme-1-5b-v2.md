# jke-kang/showme-1.5b-v2

## Resumen

ShowMe-1.5B-v2 es un modelo de lenguaje compacto de 1.5B parámetros (1.543.714.304 pesos, según los metadatos del Hub) desarrollado por Null Labs y publicado por el usuario jke-kang en Hugging Face. Se trata de un ajuste fino con LoRA de `Qwen/Qwen2.5-Coder-1.5B-Instruct` (Apache-2.0), fusionado en pesos safetensors independientes, especializado en la tarea ShowMe: convertir una tabla de hoja de cálculo y una pregunta en inglés en una lista JSON ordenada de lecturas de fórmula competidoras y conductualmente distintas en el DSL de ShowMe.

El problema que resuelve es la desambiguación de consultas sobre tablas: en lugar de comprometerse silenciosamente con una única interpretación que puede coincidir por accidente con los datos actuales y romperse cuando estos cambien, el modelo propone varias interpretaciones alternativas para que el usuario elija la correcta mediante una previsualización mínima y guarde una prueba de regresión ejecutable en Excel. Es relevante porque demuestra que un modelo de 1.5B parámetros, con datos sintéticos verificados por ejecución, puede superar en esta tarea concreta a modelos mucho mayores sin ajustar, como Qwen2.5-Coder-7B-Instruct en cuantización de 4 bits.

El modelo se apoya en la arquitectura Qwen2 (transformer decoder-only) del modelo base, con una ventana de contexto que no se detalla en la información disponible. Su licencia Apache-2.0 permite uso comercial y modificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino LoRA fusionado sobre Qwen2.5-Coder-1.5B-Instruct |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo distribuye pesos safetensors en precisión completa, 3.1 GB) |
| Idiomas soportados | No disponibles (la model card está en inglés y las preguntas de ejemplo son en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (transformers); compatible con text-generation-inference y endpoints compatibles |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-1.5B-Instruct`, un transformer decoder-only de la familia Qwen2. El ajuste fino se realizó con LoRA de rango 16 y alpha 32 aplicado a todas las proyecciones de atención y MLP, con enmascaramiento de la pérdida de entropía cruzada solo sobre los tokens del asistente, durante 1 época con tasa de aprendizaje 2e-4 y planificación coseno. Los adaptadores se fusionaron en safetensors independientes (trabajo `job_016`, ejecutado en una RTX 4070 Ti local). No se menciona RLHF ni DPO; el entrenamiento es supervisado con pérdida de entropía cruzada.

Los datos de entrenamiento son 3.200 ejemplos sintéticos multi-lectura verificados por ejecución, repartidos en 17 dominios de oficina y enciclopédicos (con 3 dominios adicionales reservados para validación sintética) y 16 patrones de ambigüedad: agregados por entidad frente a por fila, recuentos distintos frente a brutos, umbrales estrictos frente a inclusivos, exclusiones de estado de tres valores, recuentos de presencia en blanco/cero, extremos de tamaño de grupo, aritmética multiclumna y consultas no ambiguas. La model card afirma que ninguna pregunta ni tabla de desarrollo o de evaluación se incluyó en el entrenamiento y que las suites reservadas (WTQ-50 y Twins) no se inspeccionaron durante el diseño del modelo; sin embargo, los patrones de la v2 se eligieron tras el análisis de errores del conjunto de desarrollo de 30 preguntas, por lo que las puntuaciones de desarrollo son diagnósticos optimistas, no generalización.

## Capacidades

- Generación de texto y de estructuras JSON ordenadas con lecturas alternativas de fórmulas en el DSL de ShowMe.
- Desambiguación de consultas sobre tablas mediante candidatos competidores y conductualmente distintos.
- Síntesis de fórmulas para agregaciones escalares de una sola tabla: operadores `agg`, `group`, `bin` y `const` con filtros de comparación simples.
- Reconocimiento de 16 patrones de ambigüedad (agregados por entidad frente a por fila, recuentos distintos frente a brutos, umbrales, exclusiones de estado, aritmética multiclumna, etc.).
- Comprensión de consultas con columnas en blanco o con ceros y recuentos de presencia.
- Soporte de tool calling / function calling: no disponible (no se menciona en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no se menciona si bien el flujo ShowMe implica una fase de previsualización contrastiva posterior a la generación de candidatos.
- Capacidades multilingües: no disponibles.
- Capacidad especial: generación de lecturas alternativas para construir pruebas de regresión ejecutables en Excel a partir de previsualizaciones contrafactuales.

## Casos de uso

- Limpieza de informes financieros en hojas de cálculo: el modelo recibe la tabla y una pregunta como "ingresos medios por cliente" y devuelve varias interpretaciones (media bruta frente a media ignorando ceros, agregado por entidad frente a por fila) para que el analista elija la que corresponde a la definición interna de la empresa.
- Pruebas de regresión de fórmulas en Excel: al guardar las lecturas alternativas como pruebas ejecutables, cualquier cambio futuro en los datos que haga que la fórmula seleccionada deje de coincidir con la intención detectada dispara una alerta en el pipeline de validación.
- Auditoría de KPIs en cuadros de mando: cuando un KPI depende de filtros de estado (por ejemplo, "excluir cancelados" con tres estados), ShowMe expone las interpretaciones inclusiva y exclusiva para revisar cuál se aplicó realmente.
- Migración de hojas de cálculo heredadas: al documentar hojas sin especificación de negocio, el modelo propone las lecturas candidatas y el usuario confirma con una previsualización mínima antes de fijar la fórmula definitiva.
- Asistentes de análisis conversacional sobre tablas CSV: integrado mediante `python -m showme clarify data.csv "..."`, permite que un analista formule preguntas en inglés y obtenga una salida JSON estructurada con la fórmula y sus alternativas.
- Validación sintética de consultas ambiguas: los equipos de datos pueden generar tablas con patrones de ambigüedad conocidos y usar el modelo para comprobar que su herramienta genera las preguntas de aclaración adecuadas.
- Enseñanza de semántica de agregaciones: en formación a analistas, el modelo muestra de forma explícita por qué "contar filas" y "contar clientes distintos" producen resultados diferentes sobre los mismos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente diagnósticos internos sobre un conjunto de desarrollo de 30 preguntas y 50 lecturas de referencia, medidos con decodificación voraz en una sola pasada y calculados antes de la corrección de `showme.generate.probe_tables` (que separa `count(*)` de `count(col)` en tablas no vacías). La propia model card advierte que estos números son optimistas porque los patrones de entrenamiento de la v2 se diseñaron tras analizar los errores de este conjunto; los resultados sobre las suites reservadas (WTQ-50 y Twins) se publican por separado y no están disponibles en la información proporcionada.

| Modelo (Apache-2.0) | Conjunto de candidatos | Interpretación primaria en el pool | Todas las lecturas de referencia en el pool | Lecturas de referencia cubiertas | Pools vacíos |
|---|---|---:|---:|---:|---:|
| Qwen2.5-Coder-1.5B-Instruct (sin ajustar) | solo modelo | 26,7 % | 10,0 % | 20,0 % | 4/30 |
| Qwen2.5-Coder-1.5B-Instruct (sin ajustar) | + variantes ShowMe | 50,0 % | 40,0 % | 54,0 % | 4/30 |
| Qwen2.5-Coder-7B-Instruct 4 bits (sin ajustar) | solo modelo | 53,3 % | 26,7 % | 40,0 % | 3/30 |
| Qwen2.5-Coder-7B-Instruct 4 bits (sin ajustar) | + variantes ShowMe | 80,0 % | 63,3 % | 74,0 % | 3/30 |
| ShowMe-1.5B-v2 (voraz, 1 pasada) | solo modelo | 86,7 % | 63,3 % | 70,0 % | 1/30 |
| ShowMe-1.5B-v2 (voraz, 1 pasada) | + variantes ShowMe | 90,0 % | 83,3 % | 84,0 % | 1/30 |

Ninguno de estos datos debe leerse como resultado de generalización; son diagnósticos de desarrollo.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona una cifra explícita. Con 1.543.714.304 parámetros y pesos safetensors de aproximadamente 3,1 GB, la inferencia en precisión completa (bf16/fp16) requiere alrededor de 3 GB de VRAM para los pesos, más el espacio de la caché KV. Si se cuantiza a 8 bits o 4 bits (opciones no documentadas en la model card), el consumo de pesos bajaría aproximadamente a 1,5 GB y 0,8 GB respectivamente.
- GPU recomendadas: el autor entrenó el ajuste en una RTX 4070 Ti. Por el tamaño del modelo, cabe en GPU de consumo como RTX 3060, RTX 4060 Ti o superiores, además de RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, con 1.5B parámetros y pesos de 3,1 GB es compatible con cualquier GPU con al menos 4-6 GB de VRAM, lo que incluye RTX 3060, 4060, 4070 y 4090.
- Opciones de despliegue: la model card indica compatibilidad con `text-generation-inference` (TGI) y endpoints compatibles, además de `transformers`. El flujo ShowMe se usa con `python -m showme.web --model jke-kang/showme-1.5b-v2 --full-precision` (interfaz web local) y `python -m showme clarify data.csv "..." --model jke-kang/showme-1.5b-v2 --full-precision --out result.xlsx` (CLI). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles. El autor indica que el entrenamiento se realizó en una RTX 4070 Ti local, pero no se reporta latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en ShowMe (solo modelo, dev-30) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShowMe-1.5B-v2 | 1,54 B | no disponible | 86,7 % primaria / 63,3 % todas (greedy, 1 pasada) | Apache-2.0 | Hugging Face (jke-kang/showme-1.5b-v2) |
| Qwen2.5-Coder-1.5B-Instruct (base sin ajustar) | 1,54 B | no disponible | 26,7 % primaria / 10,0 % todas | Apache-2.0 | Hugging Face (Qwen/Qwen2.5-Coder-1.5B-Instruct) |
| Qwen2.5-Coder-7B-Instruct 4 bits (sin ajustar) | 7 B | no disponible | 53,3 % primaria / 26,7 % todas | Apache-2.0 | Hugging Face (Qwen/Qwen2.5-Coder-7B-Instruct) |

La comparativa se limita a los modelos con los que el autor evalúa en la información proporcionada. Modelos alternativos genéricos de análisis de tablas o desambiguación de fórmulas no están disponibles en los datos.

## Limitaciones y advertencias

- Ámbito restringido: solo cubre agregaciones escalares de una sola tabla con los operadores `agg`, `group`, `bin` y `const` con filtros de comparación simples. No maneja búsquedas entre hojas, análisis de fechas, manipulación de texto ni macros.
- Las previsualizaciones contrafactuales reducen las interpretaciones candidatas y permiten construir pruebas de regresión, pero no demuestran matemáticamente que la fórmula sea correcta para cualquier edición futura de los datos.
- Riesgo de alucinación: al ser un modelo de lenguaje generativo, puede producir lecturas JSON mal formadas o candidatos que no correspondan al DSL; la model card no cuantifica la tasa de fallos de formato.
- Los diagnósticos de desarrollo (86,7 %/63,3 % y 90,0 %/83,3 %) son optimistas: los patrones de la v2 se diseñaron a partir del análisis de errores de ese mismo conjunto, y hay un aviso adicional sobre `probe_tables` (la corrección que separa `count(*)` de `count(col)` se aplicó después de calcular la tabla).
- Los resultados de las suites reservadas (WTQ-50 y Twins) no están incluidos en la información disponible; no se puede validar la generalización a dominios no vistos.
- La cuantización del modelo no está documentada: no hay instrucciones ni ficheros GGUF/4-bit publicados, lo que limita el despliegue en entornos de baja memoria.
- Idiomas no documentados; la model card y los ejemplos están en inglés. Los patrones de consulta y las salidas están concebidos para el DSL ShowMe, no para texto libre.
- Uso comercial: la licencia Apache-2.0 lo permite explícitamente, siempre que se mantenga el `LICENSE` y el `NOTICE` y la atribución a Alibaba Cloud (Copyright 2024, Qwen/Qwen2.5-Coder-1.5B-Instruct).
- Caveat de producción: el modelo requiere integrarse con el marco ShowMe (CLI o UI web) para la fase de previsualización y la generación del libro `.xlsx`; los pesos por sí solos no ejecutan la lógica de muestreo contrastivo.
- Advertencia de licencia del modelo base: Qwen2.5-Coder-1.5B-Instruct es Apache-2.0, por lo que no hay restricciones adicionales; no obstante, conviene revisar el `NOTICE` del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jke-kang/showme-1.5b-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Documentación de transformers (librería usada): https://huggingface.co/docs/transformers/
- Modelo base alternativo usado en la comparativa de la model card: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios de código (ShowMe CLI/UI) ni demos; la referencia al paquete `showme` y a las notas de lanzamiento de Null Labs no incluye URL.
