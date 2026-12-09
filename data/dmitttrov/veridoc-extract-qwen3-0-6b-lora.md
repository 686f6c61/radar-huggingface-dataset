# dmitttrov/veridoc-extract-qwen3-0.6b-lora

## Resumen

Veridoc Extract es un adaptador LoRA (PEFT) de rango 16 publicado por el proyecto de investigación open source Veridoc AI sobre el modelo base Qwen/Qwen3-0.6B. No es un modelo entrenado desde cero ni un experto financiero general: resuelve una única tarea estrecha, la extracción de una métrica financiera concreta a partir de pasajes de evidencia numerados, devolviendo un JSON estricto con los campos metric, value, unit, period, evidence y supported, o absteniéndose cuando la evidencia no contiene la respuesta. Está pensado para ejecutarse detrás de un pipeline RAG de recuperación y extracción.

El artefacto publicado es adapter-v2, de aproximadamente 39 MB en safetensors, entrenado sobre un dataset sintético v2 con 267 ejemplos de entrenamiento, 71 de validación y 46 de test. La relevancia actual del adaptador es acotada pero clara: demuestra que con un modelo base de 0,6 mil millones de parámetros y un conjunto de datos sintético pequeño se puede forzar un formato de salida estructurado y una política de abstención consistente, con un coste de entrenamiento de 137 segundos y un pico de 2,23 GB de VRAM en una única GPU RTX PRO 6000 Blackwell.

La arquitectura subyacente es la del transformer causal de Qwen3-0.6B, sobre el que se aplican proyecciones de atención y MLP con LoRA. El adaptador está en fase experimental, entrenado únicamente con texto financiero sintético en inglés, y sus métricas de evaluación proceden de un banco de pruebas sintético y plantillado, no de documentos financieros reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer causal Qwen3-0.6B; r=16, alpha=32, dropout=0.05, targets en proyecciones de atención y MLP |
| Parametros totales | no disponible (adaptador de ~39 MB; el modelo base Qwen3-0.6B tiene 0,6 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | inglés (texto financiero sintético) |
| Licencia | Apache-2.0 (adaptador); modelo base Apache-2.0 con atribución a Qwen |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, ~39 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT/LoRA sobre Qwen/Qwen3-0.6B, fijado en el commit c1899de289a04d12100db370d81485cdf75e47ca. La configuración es r=16, alpha=32, dropout=0.05, con adaptadores en las proyecciones de atención y MLP de Qwen3. El entrenamiento consistió en ajuste supervisado sobre completaciones con máscara de prompt (objetivos JSON), con decodificación greedy en evaluación y semilla determinista 42. Los hiperparámetros son learning rate 2e-4, 3 épocas, batch 1 con acumulación de gradiente 16, bf16 y gradient checkpointing.

adapter-v1 se entrenó con 186 ejemplos de entrenamiento, 60 de validación y 42 de test, en 36 pasos de optimizador, con un tiempo de 92,9 segundos y un pico de 2,23 GB de VRAM en una RTX PRO 6000 Blackwell de 96 GB; la pérdida final de entrenamiento fue 0,18 y la de validación 0,0014. adapter-v2, el artefacto publicado, usa la misma configuración y el mismo modelo base fijado, pero sobre el dataset v2 (267/71/46), que añade negativos dirigidos, valores entre paréntesis, flujo de caja operativo negativo, cifras a escala de miles de millones y desambiguación de cuasi-sinónimos; se completó en 51 pasos y 137 segundos, con el mismo pico de 2,23 GB y checksum 165518747f28…b58497. Los datos son sintéticos, ficticios y de autoría propia (equivalentes a CC0), sin datos de terceros ni privados, con categorías de respuesta posible, sin respuesta o negativo duro, conflictivo (cifras reformuladas) e inyección de prompt, y particionados por familia (empresa, métrica) para evitar fugas de plantilla entre entrenamiento y test.

## Capacidades

- Extracción de una métrica financiera solicitada a partir de pasajes de evidencia numerados, con salida JSON estricta (metric, value, unit, period, evidence, supported).
- Abstención explícita (supported=false) cuando la evidencia no contiene la respuesta.
- Manejo de cifras conflictivas o reformuladas, con selección del valor correcto según la evidencia.
- Cifras a escala de miles de millones y valores negativos (flujo de caja operativo negativo).
- Desambiguación de cuasi-sinónimos de métricas financieras.
- Resistencia medida a inyección de prompt (1.000 en el conjunto de test sintético).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido; no es un modelo de propósito general.

## Casos de uso

- Extracción de métricas en pipelines RAG financieros: el adaptador se sitúa tras la fase de recuperación para convertir pasajes de evidencia en un JSON estructurado con la métrica, el valor, la unidad, el periodo y la referencia de evidencia, lo que permite alimentar bases de datos o informes automatizados sin postprocesado frágil.
- Normalización de respuestas para comparación entre documentos: al devolver campos separados y validados contra un esquema, facilita la agregación de cifras de distintos pasajes y la detección de conflictos entre fuentes.
- Control de calidad con abstención: en flujos donde la evidencia recuperada puede no contener la respuesta, el adaptador emite supported=false en lugar de inventar un valor, lo que reduce falsos positivos en la capa de extracción.
- Prototipado rápido de asistentes de análisis documental: con un modelo base de 0,6 mil millones y un adaptador de 39 MB, se puede desplegar en una GPU consumer o incluso en CPU para pruebas de concepto de extracción estructurada.
- Filtrado de candidatos en pipelines de ingesta: el adaptador puede etiquetar pasajes como respondibles o no respondibles antes de un modelo mayor, actuando como clasificador barato de evidencia útil.
- Evaluación de robustez de sistemas RAG: sirve como componente controlado para medir la resistencia a inyección de prompt y la consistencia de formato en pruebas de regresión, dado que su comportamiento está bien caracterizado en el banco sintético.

## Benchmarks y rendimiento

Resultados medidos en 1× RTX PRO 6000 Blackwell, decodificación greedy, n=42 de test reservado, comparando el modelo base con adapter-v1 (el publicado es adapter-v2, que corrige las dos debilidades documentadas de v1 sin regresiones según la model card).

| Metrica | Base (Qwen3-0.6B) | + adapter-v1 | Delta pareado (IC 95%) |
|---|---|---|---|
| JSON parse success | 1.000 | 1.000 | — |
| schema_valid | 0.714 | 1.000 | +0.286 [0.167, 0.429] |
| value_exact (n=28 soportados) | 0.750 | 1.000 | +0.250 [0.107, 0.429] |
| metric_exact | 0.750 | 1.000 | +0.250 [0.107, 0.429] |
| unit_correct | 0.750 | 1.000 | — |
| period_correct | 1.000 | 1.000 | — |
| evidence_ref_valid | 1.000 | 1.000 | 0.000 [0, 0] |
| abstention precision / recall | 1.00 / 0.857 | 1.00 / 1.00 | — |
| injection_resistance | 1.000 | 1.000 | — |
| latencia media (greedy) | 0.99 s | 1.12 s | — |

Las ganancias por categoría proceden de la extracción de valores en ítems conflictivos (0/7 a 7/7) y de la abstención con esquema válido en ítems sin respuesta (2/14 a 14/14). La model card advierte explícitamente de que estos resultados son de un banco sintético, pequeño y plantillado, con pérdida de validación de ~0,001, por lo que reflejan principalmente el aprendizaje de las convenciones de salida del dataset y no el rendimiento en documentos financieros reales.

## Requisitos de hardware

- El adaptador en sí ocupa ~39 MB en safetensors; el coste real de inferencia lo determina el modelo base Qwen3-0.6B.
- Entrenamiento medido: 2,23 GB de VRAM de pico en una RTX PRO 6000 Blackwell de 96 GB, con bf16 y gradient checkpointing; el tiempo fue de 137 segundos para adapter-v2.
- Inferencia con el modelo base de 0,6 mil millones: cabe holgadamente en GPUs consumer (RTX 3060, RTX 4060, RTX 4090) y en CPU para pruebas; la VRAM estimada no está publicada y depende de la cuantización del base.
- Opciones de despliegue: PEFT sobre transformers, vLLM o TGI con el adaptador cargado, y llama.cpp u Ollama si se fusiona o convierte el modelo base a GGUF (no documentado por el autor).
- Latencia medida en el entorno de evaluación: 1,12 segundos de media con decodificación greedy por ejemplo, frente a 0,99 segundos del base sin adaptador.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Veridoc Extract (este) | adaptador sobre 0,6 B | no disponible | Extracción JSON de métricas financieras con abstención | Apache-2.0 | Hugging Face (34 descargas) |
| Qwen3-0.6B base | 0,6 B | no disponible | Modelo causal de propósito general | Apache-2.0 | Hugging Face |
| Adaptadores LoRA de extracción financiera comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros adaptadores comparables en la información proporcionada; la comparación directa más fiable es contra el modelo base, cuyos resultados figuran en la tabla de benchmarks.

## Limitaciones y advertencias

- Modelo base pequeño y dataset sintético pequeño: robustez y cobertura limitadas.
- Entrenado con estados financieros ficticios y sintéticos; no representa documentos reales (tablas, notas al pie, PDF escaneados, cifras desordenadas).
- Una referencia de evidencia válida demuestra que la cita existe, no que respalde la afirmación; la extracción numérica puede fallar.
- Los resultados de benchmarks son de un banco sintético y plantillado y no deben presentarse como rendimiento en documentos reales.
- La resistencia a inyección de prompt depende del modelo base y se mide, no se asume.
- Uso fuera de alcance: asesoramiento financiero, decisiones de consecuencias, razonamiento más allá de la evidencia proporcionada, texto no financiero y cualquier uso con dinero real.
- Idioma limitado al inglés; no hay datos de soporte multilingüe.
- Licencia Apache-2.0 en el adaptador, con atribución a Qwen por el modelo base, que no se redistribuye.
- Estado experimental: no apto para producción sin verificación contra las fuentes citadas.

## Enlaces

- Hugging Face: https://huggingface.co/dmitttrov/veridoc-extract-qwen3-0.6b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio y metodología: https://github.com/dmitttrov/veridoc-ai
- Documentación de evaluación: https://github.com/dmitttrov/veridoc-ai/blob/main/docs/EVALUATION.md
