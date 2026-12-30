# Matroid81/Qwen4-35B-A3B-ABAP-rus_eng

## Resumen
Qwen4-35B-A3B-ABAP-rus_eng es un ajuste fino (SFT con LoRA) del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario Matroid81 en Hugging Face. El modelo está especializado en desarrollo ABAP (el lenguaje de programación del ecosistema SAP), cubriendo generación de código, revisión y depuración de SQL, diagnóstico de errores de ejecución (ST22) y escritura de pruebas ABAP Unit.

La arquitectura del modelo base es de tipo MoE con 35B de parámetros totales y 3B activos, según indica el nombre del checkpoint, aunque el autor no publica ficha técnica propia más allá de la model card. El ajuste se realizó en dos idiomas, ruso e inglés, sobre un dataset sintético de pares tarea–solución. La relevancia de este lanzamiento es limitada por el momento: tiene 0 descargas y 0 likes, y no se published resultados de benchmarks, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada del modelo base Qwen/Qwen4-35B-A3B; detalles no disponibles) |
| Parametros totales | 35B (según el nombre del checkpoint; no confirmado en la model card) |
| Parametros activos | 3B (según el nombre del checkpoint; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | No disponible |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35B de parámetros totales y aproximadamente 3B activos por token según la nomenclatura del checkpoint. Sobre esa base se aplicó un ajuste fino supervisado (SFT) mediante LoRA, según indican las etiquetas `lora` y `sft` de la model card, orientado específicamente a tareas de programación ABAP.

El entrenamiento se realizó con un dataset sintético propio de pares tarea–solución, con selección del checkpoint sobre familias de tareas reservadas (held-out). La distribución documentada en la model card cubre temas como ABAP y POO (443 pares), ALV (175), CDS y DCL (69), RAP y EML (76), SQL y DDIC (75), SQL en SGBD y AMDP (51), BAPI y transacciones (54), intercambio de datos (52), autorizaciones (26), rendimiento (22) y BW (18). Además, 539 de 3.600 ejemplos (14,97 %) se destinan a redacción de especificaciones técnicas a partir de código, 433 (12,03 %) al análisis de errores ST22 y 478 (13,28 %) a pruebas ABAP Unit. No se menciona el uso de RLHF, DPO ni datos de entrenamiento adicionales más allá del corpus sintético descrito.

## Capacidades
- Generación de código ABAP a partir de requisitos o fragmentos de programa.
- Revisión y depuración de consultas ABAP SQL y SQL de base de datos (SQLScript, AMDP).
- Diagnóstico de errores de ejecución a partir de volcados ST22 (por ejemplo, `ITAB_LINE_NOT_FOUND`).
- Escritura de pruebas ABAP Unit y diseño/revue de estrategias de test.
- Análisis de rendimiento basado en trazas ST05 y SAT.
- Generación de especificaciones técnicas a partir de código ABAP existente.
- Cobertura de áreas funcionales SAP: SD, MM, FI, PP, CO, EWM, HCM, PM, LE, QM y TM.
- Soporte bilingüe ruso/inglés en las respuestas.
- No se menciona soporte de tool calling, uso de agentes, visión ni audio.

## Casos de uso
- Generación de código ABAP para desarrollo interno: el modelo puede recibir un requisito en inglés o ruso y producir una clase o report ABAP con la lógica solicitada, dada su especialización en la sintaxis y patrones del lenguaje y la cobertura de áreas funcionales SAP.
- Revisión de consultas SQL con problemas de duplicados o multiplicidad: útil para detectar errores de `JOIN` que duplican filas (como el ejemplo de la model card con posiciones de pedido y fechas de entrega), proponer una corrección y aportar un test que lo verifique.
- Diagnóstico de errores ST22 en producción: el modelo puede analizar un volcado dereferencia junto al código y los datos de entrada para explicar la causa del fallo, sugerir una corrección mínima y proponer un test de regresión.
- Escritura de pruebas ABAP Unit: dado que ~13 % del dataset de ajuste son tareas de tests, el modelo puede generar suites de pruebas unitarias para métodos o funciones ABAP concretos.
- Documentación de código legado: con 539 ejemplos de especificación sobre 3.600, el modelo puede redactar borradores de especificación técnica a partir de código ABAP sin documentación actualizada.
- Análisis de rendimiento en transacciones ST05/SAT: interpretación de trazas para identificar búsquedas costosas en bucles o ineficiencias de acceso a datos.
- Asistencia en migraciones y limpieza de código (Clean Core, ABAP Cloud): el modelo tiene cobertura del tema según la model card, aunque sin métricas publicadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM de inferencia: no disponible en la información proporcionada. Como referencia orientativa, un MoE de 35B totales y 3B activos requiere casa en función de la cuantización elegida, pero el autor no documenta cifras concretas.
- GPU recomendadas: no disponible. Un modelo de 35B en FP16 necesita aproximadamente 70 GB de VRAM, lo que implica A100 80 GB o H100 80 GB; en cuantizaciones de 4 bits podría caber en GPUs consumer de 24 GB (RTX 4090), pero no hay confirmación del autor.
- Cabida en GPU consumer: no disponible.
- Opciones de despliegue: no disponible (al no haber pesos GGUF ni formatos documentados, no se puede confirmar compatibilidad con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. No se conocen otros modelos comparables en la información proporcionada (no hay referencias a ajustes similares para ABAP ni a alternativas del mismo tamaño con especialización equivalente).

## Limitaciones y advertencias
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usar el modelo en producción.
- 0 descargas y 0 likes: el modelo no tiene validación de la comunidad y debe considerarse un lanzamiento experimental.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la calidad del ajuste.
- Sesgos conocidos: no se documentan sesgos en la model card; los datos de entrenamiento son sintéticos, lo que puede introducir patrones artificiales poco representativos de código ABAP real.
- Riesgo de alucinación: como cualquier LLM ajustado sobre datos sintéticos, puede generar código ABAP o SQL sintácticamente plausible pero semánticamente incorrecto; se recomienda validar siempre con el compilador ABAP y tests reales.
- Limitaciones de contexto: la longitud de contexto no está documentada, por lo que no se puede asumir ventana extendida.
- Alcance limitado: el modelo solo maneja ruso e inglés; no se documenta soporte de otros idiomas, ni de tool calling, agentes o visión.
- Cobertura parcial de temas: la model card advierte que ciertas áreas (CDC, configuración de CDC) no están representadas, y que la cobertura por tema no equivale a calidad evaluada.
- Modelo base de procedencia: Qwen4-35B-A3B es el punto de partida, pero sus métricas y limitaciones no se reiteran en la model card.

## Enlaces
- Hugging Face: https://huggingface.co/Matroid81/Qwen4-35B-A3B-ABAP-rus_eng
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
