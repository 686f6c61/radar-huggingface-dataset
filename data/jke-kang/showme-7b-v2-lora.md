# jke-kang/showme-7b-v2-lora

## Resumen
ShowMe-7B-v2-LoRA es un adaptador LoRA de aproximadamente 155 MB desarrollado por Null Labs, entrenado sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct (7.000 millones de parámetros, licencia Apache 2.0). Su función es convertir una tabla de hoja de cálculo junto con una pregunta en lenguaje natural en una lista JSON ordenada de interpretaciones alternativas y conductualmente distintas de la fórmula, expresadas en el DSL de ShowMe. Resuelve el problema de la ambigüedad en la síntesis de fórmulas de hoja de cálculo, ofreciendo lecturas competidoras en lugar de una única fórmula opaca.

El adaptador es ligero y se distribuye en formato PEFT/safetensors, cargándose rápidamente sobre GPUs de consumo, incluyendo carga del modelo base en 4 bits en tarjetas de 12 GB. Los datos de entrenamiento son 3.200 ejemplos sintéticos verificados mediante ejecución, cubriendo 17 dominios de oficina y enciclopédicos y 16 patrones de ambigüedad. Su relevancia radica en abordar la desambiguación explícita y auditable de fórmulas, un caso poco cubierto por los modelos generalistas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-7B-Instruct |
| Parámetros totales | ~7 mil millones en el modelo base; adaptador LoRA de ~155 MB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no especificados en la ficha; se menciona carga del base en 4 bits y en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento
El adaptador se construye sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros. El ajuste LoRA utiliza rango r=16 y alpha=32, aplicado a todas las proyecciones de atención y MLP, con enmascaramiento de pérdida cross-entropy solo sobre tokens del asistente, una época de entrenamiento, tasa de aprendizaje 1e-4 y programación coseno. El checkpoint seleccionado es el de mejor pérdida de validación (job_017), entrenado en una A100-80GB en precisión bf16.

Los datos de entrenamiento consisten en 3.200 ejemplos multi-lectura, puramente sintéticos y verificados por ejecución, distribuidos en 17 dominios de oficina y enciclopédicos (con 3 dominios adicionales reservados para validación sintética) y cubriendo 16 patrones de ambigüedad. El conjunto es estrictamente disjunto de los conjuntos de desarrollo y de evaluación retenida.

## Capacidades
- Generación de listas JSON ordenadas de lecturas de fórmula competidoras en el DSL de ShowMe a partir de una tabla y una pregunta en inglés.
- Desambiguación explícita de patrones de ambigüedad en fórmulas de hoja de cálculo.
- Síntesis de fórmulas restringida a agregaciones escalares sobre una sola tabla (agg, group, bin, const con filtros de comparación simples).
- Razonamiento guiado por estructura de tabla y pregunta en lenguaje natural.
- Integración mediante la librería PEFT sobre el modelo base Qwen2.5-Coder-7B-Instruct.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso
- Asistencia en hojas de cálculo para analistas: dado un rango de tabla y una pregunta como "¿cuánto supuso el total de ventas del segundo trimestre?", el modelo devuelve varias interpretaciones posibles de la fórmula, permitiendo al usuario elegir la lectura correcta según la intención real.
- Auditoría y trazabilidad de fórmulas: en entornos financieros o regulatorios, exponer lecturas competidoras con comportamiento distinto facilita revisar por qué una fórmula agregada podría ser incorrecta antes de fijarla en producción.
- Generación de pruebas de regresión de fórmulas: las interpretaciones alternativas sirven como casos contrafactuales para validar que los cambios futuros en la hoja mantienen el comportamiento esperado.
- Educación y formación: mostrar distintas lecturas de una pregunta ambigua ayuda a enseñar a usuarios no técnicos cómo se traducen las preguntas en fórmulas y por qué ciertas formulaciones son ambiguas.
- Integración en pipelines de BI: el adaptador puede incorporarse en un servicio que reciba tablas exportadas y preguntas de negocio para preprocesar consultas sobre agregaciones escalares antes de construir informes.
- Prototipado de asistentes de oficina en GPUs de consumo: su reducido tamaño (~155 MB) y la carga en 4 bits del base permiten experimentar en tarjetas de 12 GB sin infraestructura dedicada.
- Investigación en desambiguación semántica: el DSL y el formato JSON ordenado hacen del modelo una base útil para estudios comparativos sobre síntesis de programas con múltiples interpretaciones.

## Benchmarks y rendimiento
Evaluación en el conjunto de desarrollo interno de Null Labs (30 preguntas, 50 lecturas de referencia, decodificación greedy, bf16 fusionado, una sola ejecución). No son métricas de benchmark retenidas.

| Modelo (Apache 2.0) | Pool | Primaria en pool | Todas las gold en pool | Lecturas gold cubiertas | Pools vacíos | Programas inválidos |
|---|---|---:|---:|---:|---:|---:|
| Qwen2.5-Coder-7B-Instruct 4-bit (sin ajustar) | solo modelo | 53,3% | 26,7% | 40,0% | 3/30 | 6/47 |
| Qwen2.5-Coder-7B-Instruct 4-bit (sin ajustar) | + variantes ShowMe | 80,0% | 63,3% | 74,0% | 3/30 | — |
| ShowMe-7B-v2-LoRA | solo modelo | 86,7% | 76,7% | 82,0% | 0/30 | 0/64 |
| ShowMe-7B-v2-LoRA | + variantes ShowMe | 90,0% | 83,3% | 88,0% | 0/30 | — |

No se presentan resultados en benchmarks externos retenidos (WTQ-50 y Twins se evalúan por separado según la ficha).

## Requisitos de hardware
- VRAM estimada: ~14-15 GB en bf16 para el modelo base completo con el adaptador; en cuantización de 4 bits cabe cómodamente en GPUs de 12 GB según la ficha.
- GPU recomendadas: A100-80GB para entrenamiento o evaluación en bf16; H100, A10G, L40S y RTX 4090 para inferencia en bf16; RTX 3060 12GB, RTX 4070 12GB y similares con carga 4-bit del base.
- Opciones de despliegue: PEFT + Transformers (carga directa del adaptador), fusión del adaptador al modelo base para servir con vLLM, TGI u otros motores; llama.cpp o Ollama exigirían conversión previa a GGUF del modelo fusionado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Tamaño reducido del adaptador (~155 MB) implica tiempos de carga rápidos e intercambio sencillo entre experimentos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ShowMe-7B-v2-LoRA | Base de 7B + adaptador de ~155 MB | no disponible | Apache 2.0 | Desambiguación de fórmulas de hoja de cálculo en DSL ShowMe |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | no disponible | Apache 2.0 | Generación de código y lenguajes de programación general |
| Qwen2.5-Coder-7B-Instruct 4-bit (sin ajustar) | 7B | no disponible | Apache 2.0 | Misma base sin adaptación a ShowMe |

No se dispone de comparativas frente a adaptadores equivalentes específicos de desambiguación de fórmulas en la información proporcionada.

## Limitaciones y advertencias
- Alcance restringido a agregaciones escalares sobre una sola tabla (agg, group, bin, const con filtros de comparación simples); no cubre búsquedas entre hojas, análisis de fechas, manipulación de texto ni macros.
- Las vistas previas contrafactuales reducen las interpretaciones candidatas y sirven como pruebas de regresión, pero no demuestran matemáticamente la corrección de la fórmula frente a todos los cambios futuros.
- Depende del modelo base Qwen2.5-Coder-7B-Instruct, por lo que hereda sus sesgos y riesgos de alucinación.
- La evaluación disponible procede de un conjunto de desarrollo interno (30 preguntas), no de un benchmark retenido; los números deben interpretarse con cautela.
- Idiomas soportados no disponibles en la ficha; el entrenamiento se describe como orientado a preguntas en inglés.
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta, lo que indica ausencia de validación por la comunidad.
- Licencia Apache 2.0 en el adaptador y en el modelo base; debe conservarse la atribución a Alibaba Cloud para Qwen y a Null Labs para el adaptador (véase LICENSE y NOTICE).
- Longitud de contexto no disponible; no se debe asumir la ventana del modelo base sin verificarla.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/jke-kang/showme-7b-v2-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- No se han encontrado en la información disponible papers, blogs, repositorios adicionales ni demos del adaptador.
