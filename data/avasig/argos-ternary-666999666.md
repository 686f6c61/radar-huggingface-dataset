# AvaSiG/ARGOS-Ternary-666999666

## Resumen

ARGOS-Ternary es un checkpoint de investigación de un modelo de lenguaje ternario desarrollado por el usuario independiente AvaSiG. El modelo entrenado y publicado en este repositorio tiene 949.416 parámetros reales, muy lejos de la cifra de 666.999.666 parámetros que aparece en el nombre del repositorio y que corresponde únicamente a un objetivo de arquitectura documentado en `spec.json`, no a los pesos descargables. Se trata, por tanto, de un experimento de laboratorio en etapa temprana, no de un modelo listo para producción.

Técnicamente, el modelo utiliza pesos y activaciones ternarios intrínsecos (trits con signo almacenados como `int8`, todavía sin empaquetar) sobre una arquitectura de bloques causales denominada "cube blocks", con cinco bloques, dimensión oculta de 192 y tokenizador BPE a nivel de byte de 1.024 tokens. La longitud de contexto es muy corta (96 tokens) y el entrenamiento se realizó desde cero en una GPU Tesla T4 de Kaggle, sin fine-tuning de RLHF ni DPO indicado.

Su relevancia actual es puramente investigadora: explora la viabilidad de redes ternarias y de un futuro MoE de gran escala bajo el proyecto ARGOS, pero los propios resultados publicados (6,60 bits/token y 14,4 % de acierto top-1 en predicción de siguiente token) indican un modelo en fase exploratoria que puede generar texto incoherente y que no alcanza competencia conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal de bloques "cube", 5 bloques, H=192; pesos y activaciones ternarios intrínsecos (trits con signo en int8 sin empaquetar) |
| Parámetros totales | 949.416 (checkpoint publicado en `model.pt`) |
| Parámetros activos | no disponible (el objetivo de 666.999.666 parámetros no corresponde a los pesos publicados) |
| Longitud de contexto | 96 tokens |
| Tipos de cuantizacion | Ternario nativo (trits con signo almacenados como int8); no se ofrecen variantes GGUF/Q4/Q8 |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | no disponible (la model card indica que el código y los pesos se suministran para investigación, sin licencia de redistribución de datos de terceros) |
| Formato de pesos | `model.pt` (PyTorch, formato personalizado; no compatible con `AutoModel` de Transformers). SHA-256: `1d692bded93f3a0f182dfbf569cc6f2ec7332ec808c3d0aafeceef1e5797e282` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Transformer causal con cinco bloques denominados "cube blocks" y una dimensión oculta de 192. La innovación principal es el uso de pesos y activaciones ternarios intrínsecos (trits con signo, almacenados como enteros de 8 bits en el checkpoint y aún sin empaquetar de forma bit a bit). El tokenizador es un BPE a nivel de byte con 1.024 tokens, y la ventana de contexto es de solo 96 tokens. El formato del checkpoint es personalizado y no sigue las convenciones de un `AutoModel` estándar de Hugging Face.

El entrenamiento se realizó desde cero en una GPU Tesla T4 de Kaggle sobre el dataset público `AvaSiG/argos-canonical`, con 316 documentos de entrenamiento y 125 de validación, disjuntos por fuente y saneados. La fase V1 realizó 400 actualizaciones adicionales y alcanzó 6,8908 bits/token y un 12,31 % de acierto top-1 en 49.152 predicciones reservadas; la fase V2 añadió 2.400 actualizaciones y alcanzó 6,60375 bits/token y un 14,43 % de top-1 (6,86014 bits/token con el bloque "cube" desactivado). Por encima de la GPU T4, la model card describe una rama de laboratorio separada de aproximadamente 10,52B pesos ternarios (experimentos V120 → V121) que no forma parte de los pesos descargables, así como un MoE de cuatro expertos de 1.296.044 parámetros (top-1 32/96, OR 29/96) que fue rechazado y no se incluye. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto autorregresiva básica en ruso e inglés, con resultados limitados (14,4 % de acierto top-1 en predicción de siguiente token).
- Razonamiento y matemáticas: no hay evidencia de capacidad funcional; la model card indica explícitamente que no se reclama competencia conversacional.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el guion de acción (action controller) fue rechazado para control en vivo.
- Multilingüismo: ruso e inglés únicamente (según las etiquetas de idioma del repositorio).
- Capacidad especial: uso de pesos y activaciones ternarios como experimento de eficiencia; no hay modo de razonamiento ("thinking") ni soporte de visión o audio.
- El repositorio incluye `test_logic.py` para probar la lógica de turnos y un guard de acción, que deben mantenerse en su sitio.

## Casos de uso

- Investigación sobre redes neuronales ternarias: el checkpoint sirve como banco de pruebas reproducible para estudiar la viabilidad de pesos ternarios en modelos de lenguaje a escala reducida, validando el SHA-256 y reproduciendo la inferencia local.
- Validación metodológica de evaluaciones: permite poner a prueba protocolos de evaluación independiente (conjuntos disjuntos por fuente, métricas de pérdida y exactitud separadas) aplicados a un modelo experimental con resultados negativos conocidos.
- Enseñanza y divulgación técnica: útil para ilustrar el funcionamiento de tokenizadores BPE de 1.024 tokens, contextos de 96 tokens y arquitecturas causales de bloques, sin requisitos de hardware elevados.
- Reproducción de experimentos de laboratorio: sirve para verificar las cifras publicadas (6,60375 bits/token, 14,4267 % top-1) en un entorno controlado y comparar baselines como el control ordinario.
- Desarrollo de arquitecturas MoE en miniatura: aunque el MoE de 1.296.044 parámetros fue rechazado y no está en los pesos, el repositorio documenta el proceso y puede replicarse como ejemplo de ingeniería experimental.
- Ejercicio de auditoría de datos: los avisos sobre posibles solapamientos y problemas de construcción de holdout lo convierten en un caso de estudio para prácticas de evaluación rigurosa.

## Benchmarks y rendimiento

| Fase | Métrica | Resultado | Baseline / control |
|---|---|---|---|
| GPU V1 (400 updates) | Bits/token | 6,8908 | Control ordinario: 7,7187 bits/token (LR distintos, sin afirmación de ventaja universal) |
| GPU V1 (400 updates) | Top-1 next-token | 12,3067 % (49.152 predicciones reservadas) | — |
| GPU V2 (+2.400 updates) | Bits/token | 6,60375 (mejor) | 6,86014 bits/token con bloque "cube" desactivado |
| GPU V2 (+2.400 updates) | Top-1 next-token | 14,4267 % | — |
| Action test | Aciertos | 38/96 (shared-head) | 92/96 (controlador compuesto previo); rechazado para control en vivo |
| MoE cuatro expertos (no incluido) | Top-1 / OR | 32/96 / 29/96 | Rechazado |
| Rama lab V120 → V121 (no descargable) | Respuestas correctas | 355 → 388 (nuevo), 727 → 742 (ruso), 1550 → 1580 (código) | Recuentos internos de laboratorio, no replicación independiente |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en CPU/GPU, dado que el checkpoint tiene 949.416 parámetros en int8 (aproximadamente 1 MB de pesos más el tokenizador; el repositorio completo ocupa 2,8 GB según Hugging Face).
- GPU recomendadas: el propio autor entrenó en una Tesla T4 de Kaggle; para inferencia basta CPU o cualquier GPU consumer.
- Cabe en GPU consumer: sí, en cualquier RTX o incluso en CPU.
- Opciones de despliegue: inferencia local con PyTorch y `tokenizers` mediante `python model.py --device cpu --prompt '...' --tokens 64`. El checkpoint es de formato personalizado y no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables publicados con estas características (pesos ternarios intrínsecos, 949.416 parámetros, contexto de 96 tokens, ruso e inglés) en la información proporcionada. Como referencia del proyecto, el autor menciona ARGOS-MUKHTAR y la rama de laboratorio de 10,52B pesos ternarios, pero no son modelos equivalentes ni están publicados como pesos descargables comparables.

## Limitaciones y advertencias

- Escala real muy inferior a la sugerida por el nombre del repositorio: 949.416 parámetros frente a los 666.999.666 del objetivo de arquitectura; cualquier evaluación debe basarse en los pesos publicados, no en el objetivo.
- Calidad muy limitada: 14,4 % de acierto top-1 y 6,60 bits/token indican un modelo en fase exploratoria que puede producir texto incoherente; la model card no reclama competencia conversacional.
- Contexto muy corto (96 tokens): limita tareas de conversación multi-turno, resumen o razonamiento de cadena larga.
- Idiomas restringidos a ruso e inglés; sin datos de rendimiento multilingüe más allá de estos dos.
- Licencia no disponible: no hay licencia explícita de uso comercial; el texto indica que el código y los pesos se suministran para investigación y que no se implica licencia para redistribuir datos de terceros. Antes de cualquier uso comercial habría que contactar con el autor.
- Riesgo de alucinación elevado por el tamaño y la etapa de entrenamiento; los resultados de la rama de laboratorio (V120 → V121) son recuentos internos sin replicación independiente, y los audits posteriores detectaron posibles solapamientos y problemas de holdout.
- Advertencia operativa: el checkpoint usa formato personalizado y el guion de control de acciones fue rechazado; deben mantenerse activos el guard de acción y las comprobaciones externas de permisos.
- La tasa de aprendizaje del control ordinario difiere de la del modelo, por lo que no puede afirmarse ventaja universal del enfoque ternario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AvaSiG/ARGOS-Ternary-666999666
- Modelo relacionado ARGOS-MUKHTAR: https://huggingface.co/AvaSiG/ARGOS-MUKHTAR
- Dataset relacionado MUKHTAR-Bench: https://huggingface.co/datasets/AvaSiG/MUKHTAR-Bench
