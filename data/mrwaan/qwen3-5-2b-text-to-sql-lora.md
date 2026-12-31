# Mrwaan/qwen3.5-2b-text-to-sql-lora

## Resumen

Mrwaan/qwen3.5-2b-text-to-sql-lora es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-2B, entrenado para traducir preguntas en lenguaje natural y esquemas de tablas a consultas SQL ejecutables en SQLite. Lo publica el usuario Mrwaan en Hugging Face y el repositorio declara biblioteca `peft`, pesos en formato `safetensors` y licencia CC BY-SA 4.0.

El adaptador resuelve el problema concreto de la generación de SQL de dominio cerrado sin necesidad de entrenar un modelo completo: incorpora un LoRA de rango 16 sobre las proyecciones de atención y de las capas MLP del modelo base, entrenado con 2300 filas y 288 pasos mediante Unsloth. Según la model card, mejora la exactitud de coincidencia por ejecución en SQLite del 48,3% al 63,7% frente al modelo base, con una ganancia estadísticamente significativa (McNemar exacto pareado, p = 3,3e-07).

Es relevante porque demuestra que un adaptador pequeño puede ejecutarse en una GPU NVIDIA de 4 GB cargando la base en 4 bits (NF4), lo que reduce la barrera de entrada para construir asistentes de consulta sobre bases de datos SQLite en entornos de recursos limitados. El contexto máximo del modelo base no está indicado en la información disponible; la longitud de secuencia usada en entrenamiento fue de 1024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer causal Qwen/Qwen3.5-2B; r=16, alpha=16, target modules q/k/v/o/gate/up/down |
| Parametros totales | No disponible (adaptador LoRA sobre base de 2B; el repositorio declara 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenado con seq len 1024) |
| Tipos de cuantizacion | Base cargada en 4-bit NF4 con doble cuantizacion (bitsandbytes); pesos del adaptador en safetensors |
| Idiomas soportados | No disponible |
| Licencia | CC BY-SA 4.0 (modelo base Apache 2.0) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre el transformer causal Qwen/Qwen3.5-2B, entrenado con Unsloth manteniendo el modelo base en 4 bits NF4. El adaptador aplica r=16, alpha=16, dropout 0.0 y actualiza las proyecciones q/k/v/o y las proyecciones gate/up/down del bloque MLP.

El entrenamiento se realizó durante 288 pasos (1 epoch), con batch size 1, 8 pasos de acumulación de gradiente, longitud de secuencia 1024 sin empaquetado, optimizador AdamW de 8 bits, tasa de aprendizaje 2e-4 con planificación coseno y 10 pasos de calentamiento. El corpus consta de 2300 filas: 1500 de gretelai/synthetic_text_to_sql (dominio empresarial, Apache 2.0), 500 de b-mc2/sql-create-context (CC BY 4.0) y 300 del split de entrenamiento de BIRD (copia en xu3kev/BIRD-SQL-data-train). No se informa de RLHF ni DPO. El conjunto de evaluación es de 300 filas del split de test de gretelai/synthetic_text_to_sql. El adaptador se entrena para responder con una única consulta SQL y sin modo de razonamiento (`enable_thinking=False` en el ejemplo de uso).

## Capacidades

- Generación de consultas SQLite a partir de una pregunta en lenguaje natural y un esquema textual (`CREATE TABLE ...`).
- Responde con una única consulta SQL cuando se aplica el prompt de sistema y el formato `Schema:` / `Question:` con el que fue entrenado.
- Manejo de SQL básico, joins simples y compuestos, agregaciones, subconsultas y funciones de ventana (con rendimiento desigual según categoría).
- Integración mediante bibliotecas estándar de PEFT (`transformers`, `peft`, `accelerate`, `bitsandbytes`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de pensar en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de consulta sobre bases de datos SQLite internas: el adaptador genera consultas SELECT a partir de preguntas en lenguaje natural sobre un esquema dado, útil en paneles analíticos embebidos o herramientas de administración locales.
- Autocompletado de consultas en herramientas BI o notebooks: permite convertir preguntas en borradores de SQL que el analista revisa antes de ejecutar.
- Traducción de solicitudes para bases de datos educativas: con rendimiento aceptable en SQL básico (73,6%) y joins simples (62,5%), es adecuado en contextos formativos o de demostración con datos sintéticos.
- Automatización de informes descriptivos: consultas de agregación como promedios o recuentos sobre tablas pequeñas, siempre con revisión humana previa.
- Prototipado de interfaces conversacionales para datos: el modelo cabe en una GPU de 4 GB, lo que permite desplegarlo en equipos modestos para pruebas de concepto y validar la viabilidad de un asistente SQL antes de invertir en modelos mayores.
- Componente de un pipeline de generación de consultas con verificación posterior: el modelo produce SQL y un paso separado lo valida o ejecuta en modo de solo lectura, mitigando errores en subconsultas y funciones de ventana.

## Benchmarks y rendimiento

Evaluación sobre 300 preguntas de test de gretelai/synthetic_text_to_sql, métrica de coincidencia por ejecución en SQLite contra el SQL de referencia, base en 4-bit NF4 y decodificación voraz:

| Modelo | Exactitud (IC 95%) |
|---|---|
| Base (Qwen3.5-2B) | 48,3% [42,7; 54,0] |
| Adaptador | 63,7% [58,1; 68,9] |

McNemar exacto pareado: p = 3,3e-07.

Desglose por categoría:

| Categoría | n | Base | Adaptador |
|---|---|---|---|
| SQL básico | 140 | 68,6% | 73,6% |
| Join simple | 40 | 42,5% | 62,5% |
| Agregación | 83 | 33,7% | 55,4% |
| Subconsultas | 21 | 4,8% | 47,6% |
| Funciones de ventana | 10 | 20,0% | 40,0% |
| Múltiples joins | 6 | 16,7% | 50,0% |

No se han publicado resultados en benchmarks estándar como BIRD o Spider en la información disponible.

## Requisitos de hardware

- VRAM estimada: el ejemplo de la model card indica que el modelo base en 4-bit NF4 con el adaptador cabe en una GPU NVIDIA de 4 GB.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB para la configuración cuantizada mostrada; no se han publicado mediciones en A100, H100 u otras GPU de centro de datos.
- GPU de consumo: sí, con cuantización 4-bit; adecuado para tarjetas de gama de entrada con 4 GB o más.
- Opciones de despliegue: inferencia con `transformers` + `peft` + `bitsandbytes` (configuración documentada). También `vLLM` o `TGI` previa fusión del adaptador al modelo base, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles.
- Dependencias indicadas: `torch`, `transformers>=5.17`, `peft`, `accelerate`, `bitsandbytes`.

## Comparativa con modelos similares

No se dispone de datos comparativos frente a otros modelos text-to-SQL en la información proporcionada. La única comparación publicada es contra su modelo base:

| Modelo | Parametros | Contexto | Exactitud SQLite (test sintético) | Licencia |
|---|---|---|---|---|
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 48,3% | Apache 2.0 |
| Mrwaan/qwen3.5-2b-text-to-sql-lora | Base 2B + adaptador LoRA r=16 | No disponible (entrenado con 1024) | 63,7% | CC BY-SA 4.0 |
| Alternativas de text-to-SQL especializadas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las métricas se midieron con la base en 4-bit NF4 y decodificación voraz; no se ha evaluado en precisión completa.
- Entrenado y evaluado en dialecto SQLite; otros dialectos pueden no funcionar correctamente.
- Las puntuaciones son altas en SQL básico y joins simples, pero bajas en subconsultas (47,6%, n=21), funciones de ventana (40,0%, n=10) y múltiples joins (50,0%, n=6); las categorías pequeñas son indicativas y tienen alta incertidumbre.
- La evaluación se hizo sobre preguntas y tablas sintéticas; no se ha medido en BIRD ni en Spider ni en bases de datos reales.
- El modelo genera únicamente texto de consulta: conviene revisar la consulta o ejecutarla en modo de solo lectura antes de aplicarla a datos reales.
- Riesgo de alucinación de columnas o tablas no presentes en el esquema: no se documenta validación automática del esquema.
- Licencia CC BY-SA 4.0 elegida por precaución por las 300 filas de BIRD (origen CC BY-SA 4.0); aplicar ShareAlike a los pesos puede condicionar el uso comercial.
- El repositorio no especifica el pipeline ni los idiomas soportados; el ejemplo de uso exige mantener el prompt de sistema concreto y la estructura `Schema:` / `Question:`.
- No hay datos de sesgos conocidos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Mrwaan/qwen3.5-2b-text-to-sql-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset gretelai/synthetic_text_to_sql: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Dataset b-mc2/sql-create-context: https://huggingface.co/datasets/b-mc2/sql-create-context
- Copia de entrenamiento de BIRD: https://huggingface.co/datasets/xu3kev/BIRD-SQL-data-train
- Benchmark BIRD: https://bird-bench.github.io
