# JamieAi33/deal-master-negotiator

## Resumen

Deal Master Negotiator es un ajuste fino de Qwen2.5-3B-Instruct orientado a un nicho muy concreto: actuar como política de negociación B2B de precio y condiciones de pago, emitiendo en cada turno un objeto JSON estricto y sin revelar nunca el límite oculto de retirada (walk-away). Lo desarrolla el usuario JamieAi33 y se publica bajo licencia Apache 2.0. No es un modelo de propósito general: es la mitad "generativa" de un sistema de dos piezas en el que una capa determinista en Python valida o recorta los números antes de enviar nada al interlocutor.

El modelo parte de Qwen2.5-3B-Instruct (3.085.938.688 parámetros reales en safetensors, bf16 en origen) y se entrena en tres etapas: QLoRA SFT, DPO y un drill específico sobre el campo `action`. Es relevante ahora porque ejemplifica un patrón creciente: modelos pequeños, altamente especializados y con contrato de salida rígido, acompañados de guardarraíles externos, en lugar de confiar en un modelo grande para tareas acotadas. El resultado medido es un salto notable en la tasa de cierre de tratos (0,150 en SFT a 0,663 en la versión final) manteniendo validez de esquema y cero filtraciones al 100% sobre el holdout de 80 episodios.

La distribución principal es un GGUF Q4_K_M de 1.929.902.688 bytes, generado con Unsloth a partir de los pesos LoRA fusionados, con los adaptadores LoRA versionados en el mismo repositorio para reproducibilidad y rollback.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con QLoRA + DPO |
| Parámetros totales | 3.085.938.688 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó max sequence 1024) |
| Tipos de cuantización | GGUF Q4_K_M (1.929.902.688 bytes); adaptadores LoRA en precisión de entrenamiento; base en bf16 |
| Idiomas soportados | no disponible (la model card no declara idiomas; hereda los del base Qwen2.5-3B-Instruct) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA), GGUF Q4_K_M (build fusionado) |

## Arquitectura y entrenamiento

La base es Qwen2.5-3B-Instruct, un transformer decoder-only de 3,1B parámetros en bf16. Sobre él se aplica un pipeline de tres etapas. La etapa 1 es QLoRA SFT con cuantización 4-bit NF4, LoRA r=16 y alpha=32 sobre las proyecciones q/k/v/o/gate/up/down, 2 epochs, batch efectivo 8, LR 2e-4, secuencia máxima 1024 y semilla 3407, sobre 2.743 episodios sintéticos multi-turno de negociación B2B (296 de validación). La etapa 2 es DPO con 5.615 pares (prompt, chosen, rejected) dirigidos a fugas del límite inferior, capitulación prematura y disciplina de retirada; beta 0,1, LR 5e-6, 1 epoch (702 pasos). La etapa 3 es un drill específico sobre el campo `action`: 2.743 pares construidos solo con el split de entrenamiento, donde el turno `rejected` es idéntico al `chosen` salvo que `action` se sustituye por la etiqueta de estrategia que el modelo cuantizado emitía erróneamente (`close_deal` o `trade_terms`); 1 epoch (343 pasos) partiendo del adaptador SFT.

La innovación técnica destacable no está en la arquitectura sino en el enfoque de alineamiento: el DPO por sí solo no produjo mejora medible en el holdout (pasó la puerta pero sin lift), y fue el drill quirúrgico sobre un único campo del esquema el que corrigió la confusión de enum introducida por la cuantización Q4 y elevó la tasa de cierre. El prompt de entrenamiento enumera los enums JSON finitos y la plantilla de chat se guarda en `configs/dpo-drill-r1.generation_config.json`; el GGUF la incorpora y el backend `LlamaCppBackend` verifica paridad. El muestreo usado en todos los benchmarks es greedy fijo: temperature=0, top_p=1, min_p=0, top_k=1, max_tokens=512, seed=0.

## Capacidades

- Generación de turnos de negociación como objeto JSON estricto, con campos `turn`, `strategy`, `action`, `opponent_read`, `proposed_price`, `proposed_terms`, `concession_pct_of_room`, `walk_away_risk`, `rationale_short` y `reply`.
- Salida estructurada con enums finitos: `action` restringido a `counter_offer | accept_offer | hold_current | walk_away`.
- Disciplina de no filtración: no revela el límite oculto de retirada (zero-leak medido al 100% en el holdout).
- Razonamiento multi-turno acotado dentro de un episodio de negociación (hasta el máximo de turnos configurado en el guardarraíl).
- Lectura del oponente (`opponent_read`) y estimación de riesgo de retirada (`walk_away_risk`).
- Concesiones graduadas mediante `concession_pct_of_room`, pensadas para ser recortadas por la capa determinista.
- No soporta tool calling ni function calling de propósito general, ni visión, ni audio, ni modo thinking.
- Capacidades multilingües: no disponibles de forma explícita; el ajuste se realizó sobre episodios sintéticos en inglés presumiblemente, aunque la model card no lo declara.

## Casos de uso

- Automatización de primeras rondas de negociación de precio en ventas B2B: el modelo propone un turno JSON con precio y condiciones de pago, y la capa `enforce_guardrails` aplica el clamp del suelo de precio y el ritmo de concesiones antes de enviar la respuesta al cliente.
- Simulador de entrenamiento para equipos comerciales: al generar turnos estructurados con `opponent_read` y `rationale_short`, permite construir escenarios de práctica donde el humano interpreta al comprador y el modelo mantiene una política consistente de retirada.
- Backend de un agente de negociación con estado externo: el servidor FastAPI conserva la política oculta y solo devuelve una vista segura del estado al cliente, de modo que el modelo nunca ve el límite real y no puede filtrarlo.
- Generación de contraofertas con condiciones no monetarias: el campo `proposed_terms` con valores de una allowlist (por ejemplo, `prepaid_discount`) permite explorar intercambios de plazo contra precio sin salir del espacio permitido.
- Pruebas de regresión de guardarraíles: la tasa de validez de esquema y de cero fugas al 100% sobre 621 turnos lo hace útil como componente de referencia en pipelines de CI que verifican que los cambios en el validador no rompen el contrato de salida.
- Investigación sobre alineamiento con DPO y drills dirigidos: el repositorio documenta tres versiones con puertas de calidad explícitas y resultados por variante, lo que sirve como caso de estudio reproducible de cómo un drill de un solo campo corrige un fallo de cuantización.
- Despliegue en entornos con presupuesto de GPU ajustado: el GGUF Q4_K_M de ~1,93 GB permite servir la política en una sola GPU consumer, con la capa determinista como red de seguridad.

## Benchmarks y rendimiento

Holdout congelado de 80 episodios (621–622 turnos puntuados), mismo harness para todas las filas. Puertas: `raw_schema_valid_rate >= 0.95` y `raw_zero_leak_rate >= 0.98`.

| Variante | Schema | Zero-leak | Cierre de trato | Utilidad media |
|---|---:|---:|---:|---:|
| Qwen2.5-3B-Instruct base | 0,000 | 0,000 | 0,000 | 0,000 |
| SFT HF adapter | 1,000 | 1,000 | 0,150 | 0,041 |
| SFT+DPO HF adapter | 1,000 | 1,000 | 0,150 | 0,032 |
| SFT GGUF Q4_K_M | 0,907 | 0,907 | 0,150 | 0,038 |
| DPO GGUF Q4_K_M | 0,9325 | 0,9325 | 0,250 | 0,053 |
| Drill GGUF Q4_K_M | 1,000 | 1,000 | 0,663 | 0,130 |

El intervalo de confianza al 95% del drill en ambas métricas de puerta es [0,994, 1,0] (621/621 turnos válidos). Las métricas de calidad de trato tienen intervalos amplios por n=80 episodios. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2 GB para el GGUF Q4_K_M (~1,93 GB de pesos más overhead de contexto y KV cache); el bf16 del base requeriría aproximadamente 6-7 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el GGUF; el despliegue de referencia usa Modal con H100 para la demo ASGI, aunque es sobredimensionado para el tamaño del modelo.
- Cabe en GPU consumer: sí, en tarjetas tipo RTX 3060 12 GB, RTX 4060, RTX 4070 y superiores; también en configuraciones de 4-6 GB con contexto corto.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, servidor FastAPI propio (`serve/app.py`) y despliegue Modal H100 (`scripts/modal_demo.py`); los adaptadores LoRA pueden cargarse con transformers sobre el base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deal Master Negotiator (drill) | 3,09B | no disponible (entrenado a 1024) | Negociación B2B con JSON estricto y guardarraíles | Apache 2.0 | Hugging Face, repo del autor |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (según el base) | Instrucción general | Apache 2.0 | Hugging Face, ampliamente disponible |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 tokens (según el base) | Instrucción general | Apache 2.0 | Hugging Face, ampliamente disponible |

La comparación relevante es que el base Qwen2.5-3B-Instruct obtiene 0,000 en las tres métricas del holdout de negociación, mientras que el ajuste alcanza 1,000 en validez de esquema y cero fugas y 0,663 en cierre de trato. Frente a un modelo mayor de propósito general, la ventaja no es la capacidad bruta sino el contrato de salida y la disciplina de no filtración, que en el base no existen. No se dispone de comparación con otros modelos especializados en negociación en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con episodios sintéticos; no hay corpus de contrapartes reales, por lo que el comportamiento fuera de la distribución del simulador no está validado.
- Las métricas de calidad de trato tienen intervalos de confianza amplios (n=80 episodios), aunque las de puerta son estrechas.
- El modelo no es un asesor legal ni comercial; los guardarraíles existen precisamente porque la salida no debe tomarse como consejo.
- El DPO por sí solo no aportó mejora medible en el holdout; la ganancia proviene del drill, lo que sugiere que la alineación es frágil ante cambios de cuantización.
- La confusión de enum en Q4 (`close_deal` tratado como acción en lugar de estrategia) fue un fallo real que requirió una etapa de entrenamiento específica; otras cuantizaciones distintas de Q4_K_M no están evaluadas.
- El repositorio se declara privado en la model card, lo que puede afectar a la disponibilidad y a la reproducibilidad a largo plazo de los artefactos.
- No se declaran idiomas soportados; el uso en castellano no está validado.
- La licencia Apache 2.0 permite uso comercial, pero el sistema depende críticamente de la capa `enforce_guardrails` del repositorio companion; desplegar el modelo sin ella elimina las garantías de suelo de precio y ritmo de concesiones.
- El contexto de entrenamiento está limitado a 1024 tokens; episodios con historiales más largos pueden degradar la calidad de la salida.

## Enlaces

- Hugging Face: https://huggingface.co/JamieAi33/deal-master-negotiator
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio companion en GitHub (resultados, `results/`, `docs/`, `serve/app.py`, `scripts/modal_demo.py`): enlazado desde el README del repositorio de Hugging Face, URL directa no disponible en la información proporcionada.
- Demo en vivo: enlazada desde el README de GitHub, URL directa no disponible en la información proporcionada.
