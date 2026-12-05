# Harsha1412/hetren-qwen3-4b-diagnosis

## Resumen

Hetren diagnosis model es un ajuste fino QLoRA de Qwen3-4B-Instruct-2507, desarrollado por Harsha1412 (repositorio Hetren, autor del código DevaNuthakki), especializado en una tarea muy concreta: diagnosticar ejecuciones registradas de un agente sintético de atención al cliente. Dado el registro de una ejecución (evidencia estructurada de un `AgentRunRecord`), el modelo emite una única acción: una decisión (`no_intervention`, `insufficient_evidence` o `abstain`), una recuperación a proponer o una sonda que necesitaría para decidir. No es un diagnosticador general de trazas de agente: fuera de ese flujo de trabajo sintético sus salidas no son significativas.

El modelo parte de la arquitectura transformer densa de Qwen3-4B-Instruct-2507 (4.022.468.096 parámetros) y se distribuye como adaptador LoRA de rango 16 junto con dos GGUF fusionados y cuantizados (Q4_K_M por defecto y Q8_0 de mayor fidelidad), además del tokenizador y un manifiesto de exportación que fija todos los ficheros por sha256. La licencia es Apache 2.0 y el idioma declarado es inglés.

Su relevancia es metodológica: el interés no está en el modelo en sí, sino en el método de evaluación que lo acompaña. El autor publica el protocolo, los conjuntos de datos sintéticos (versiones v2 y v3), los registros de evaluación y el código en el repositorio de GitHub de Hetren. El modelo propone acciones pero nunca las aplica, y está declarado explícitamente para investigación y demostración, no para decisiones de producción sobre sistemas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino QLoRA sobre Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens en la ruta de validación (llama-server); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (por defecto) y Q8_0; adaptador LoRA en fp16 sobre base de 4 bits NF4 para entrenamiento |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (Q4_K_M y Q8_0) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino QLoRA sobre Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parámetros. El adaptador LoRA tiene rango 16, alpha 32 y dropout 0.05, y se aplica a las siete proyecciones de atención y MLP. El entrenamiento usó una base cuantizada a 4 bits NF4 con doble cuantización y cómputo en fp16, optimizador AdamW de 8 bits paginado, tasa de aprendizaje 1e-4 con decaimiento coseno, 3 % de warmup, batch efectivo de 16, longitud de secuencia 2.560 sin truncado ni empaquetado, semilla 2029 y una sola época de 1.055 pasos en GPUs Kaggle T4. La pérdida cubrió únicamente los tokens del asistente, con pesos para verbos raros por nivel limitados a 3.

Los datos de entrenamiento provienen de los splits de train de los conjuntos sintéticos v2 (fallo único, nivel 1) y v3 (hasta dos fallos, nivel 2) de Hetren, con los socios de contraste incluidos. Las etiquetas se obtuvieron ejecutando las recuperaciones de cada ejecución en el entorno simulado. Tras deduplicar y descartar 58 entradas conflictivas quedaron 17.082 ejemplos (32,6 millones de tokens); un presupuesto predeclarado de 14 horas conservó todos los ejemplos que no eran sondas y muestreó las sondas a una tasa de 0,9707, resultando 16.869 ejemplos. Se puntuaron cuatro checkpoints predeclarados (264, 528, 792 y 1.055) con la métrica S = ½(A₁ + A₂) − W, que combina las precisiones de decisión por nivel menos la tasa de intervenciones erróneas en ejecuciones sanas. El checkpoint 792 obtuvo S = 0,7322 frente a 0,1947 del modelo base sin entrenar, y ningún resultado de test influyó en la selección. La exportación fusionó el adaptador en la base fp16 con `merge_and_unload` de PEFT, se convirtió a GGUF y se cuantizó a Q8_0 y Q4_K_M sin matriz de importancia con llama.cpp `620d2225c` (build 11669); una comprobación de paridad de tokens confirmó que el tokenizador GGUF es idéntico al de Hugging Face, con 0 diferencias en la ida y vuelta de los 6.569 textos de validación distintos.

## Capacidades

- Diagnóstico de ejecuciones de agente: recibe la evidencia de una ejecución registrada y devuelve una decisión (`no_intervention`, `insufficient_evidence` o `abstain`), una recuperación propuesta o una sonda solicitada.
- Razonamiento sobre trazas estructuradas limitado al flujo sintético de soporte de Hetren, con las herramientas `read_ticket`, `lookup_account` y `route_ticket` y sus familias de fallos.
- Manejo de fallos únicos (nivel 1) y de hasta dos fallos (nivel 2); el nivel 2 se validó pero ninguna herramienta publicada lo soporta.
- Salida restringida a propuestas: nunca aplica acciones.
- Soporte de cuantización GGUF para ejecución con llama.cpp.
- No dispone de tool calling general, capacidades de agente multi-paso fuera del flujo, visión, audio ni modo de razonamiento extendido más allá de la tarea entrenada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación del método de evaluación: replicar el protocolo de puntuación S = ½(A₁ + A₂) − W con los conjuntos publicados para estudiar cómo se comporta un diagnosticador de trazas entrenado con etiquetas de ejecución en un entorno simulado.
- Demostración de diagnóstico de fallos en agentes de soporte: alimentar el modelo con un `AgentRunRecord` de una ejecución sintética y comparar su decisión con la etiqueta ejecutada en el simulador.
- Estudio de calibración de abstención: analizar cuándo el modelo elige `insufficient_evidence` o `abstain` frente a proponer una recuperación, usando las sondas que solicita como señal de incertidumbre.
- Evaluación de robustez ante fallos compuestos: probar el checkpoint en los escenarios de nivel 2 (hasta dos fallos) del conjunto v3, aunque la CLI y la API solo gestionen recuperaciones de nivel 1.
- Docencia y formación sobre agentes: usar el flujo `hetren` con el contenedor fijado por digest para mostrar el ciclo completo de registro, diagnóstico y verificación de integridad por sha256 en un entorno sin red.
- Comparación de cuantizaciones: medir la diferencia de comportamiento entre Q4_K_M (2,5 GB) y Q8_0 (4,3 GB) en las mismas ejecuciones, dado que el autor declara Q8_0 como alternativa de mayor fidelidad.
- Reproducibilidad de artefactos: verificar el manifiesto de exportación y la paridad de tokenizadores como caso práctico de empaquetado auditable de un modelo ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta la métrica propia de selección de checkpoints:

| Metrica | Checkpoint 792 | Base sin entrenar |
|---|---|---|
| S = ½(A₁ + A₂) − W (subconjunto de validación) | 0,7322 | 0,1947 |

Los resultados del modelo fp16 sobre los conjuntos de test aparecen truncados en la información proporcionada, por lo que no se recogen cifras de test.

## Requisitos de hardware

- VRAM estimada: unos 2,5 GB para el GGUF Q4_K_M (2.497.278.880 bytes) y unos 4,3 GB para el Q8_0 (4.280.403.360 bytes), más el overhead del runtime.
- El adaptador LoRA (132.187.888 bytes) requiere cargar la base fp16 de Qwen3-4B, lo que eleva el requisito a aproximadamente 8-9 GB en fp16.
- Cabe en GPUs de consumo: el Q4_K_M es apto para tarjetas de 6-8 GB y el Q8_0 para 8 GB o más; también puede ejecutarse en CPU con llama.cpp.
- El autor entrenó en GPUs Kaggle T4, lo que confirma que el ajuste es viable en hardware de gama media.
- Despliegue: la ruta soportada es la CLI o API `hetren` (imagen `ghcr.io/devanuthakki/hetren-cli:v1.0.0`, linux/amd64, requiere AVX2, FMA y F16C). El uso directo con llama.cpp (`llama-server`) funciona pero no es la ruta validada.
- La validación usó decodificación greedy: top_k 1, temperatura 0, sin penalizaciones, máximo 128 tokens nuevos y contexto de 4.096 tokens.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables publicados para este modelo ni de alternativas de la misma categoría (diagnosticadores de trazas de agente ajustados) en la información proporcionada. Como referencia de la familia base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hetren diagnosis (Qwen3-4B, ckpt 792) | 4,02 B | 4.096 (validación) | Apache 2.0 | Hugging Face, GGUF y LoRA |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de diagnóstico de agentes | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ámbito estrictamente cerrado: entrenado solo con el flujo sintético de soporte de Hetren y sus familias de fallos; fuera de él las salidas no son significativas.
- Solo propone, nunca aplica acciones; la CLI y la API solo gestionan recuperaciones de nivel 1, aunque el modelo se validó también en nivel 2 sin herramienta publicada que lo soporte.
- Uso previsto exclusivamente para investigación y demostración del método de evaluación, no para decisiones de producción sobre sistemas reales.
- El adaptador aplica a la base en la revisión `cdbee75f17c01a7cc42f958dc650907174af0554`; su `adapter_config.json` no fija revisión, por lo que hay que pasar `revision=` al cargar la base.
- La ruta validada exige la plantilla de chat del repositorio (versión 2 del prompt), envío de IDs de token y decodificación greedy; otra plantilla, sampler o prompt cambia las salidas y queda fuera de las cifras reportadas.
- El uso directo del GGUF en llama.cpp no está cubierto por la validación.
- Riesgo de alucinación: no cuantificado en la información disponible; la tarea admite abstención explícita, pero no se reportan tasas de error fuera de la métrica S.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas: solo inglés; no se reporta soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el autor restringe el uso previsto a investigación y demostración.
- El contenedor de referencia es solo linux/amd64 y requiere AVX2, FMA y F16C.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha1412/hetren-qwen3-4b-diagnosis
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de Hetren (protocolo de evaluación, código y registros): https://github.com/DevaNuthakki/Hetren
- Conjuntos de datos sintéticos: https://huggingface.co/datasets/Harsha1412/hetren-support-runs
- Imagen de la CLI: ghcr.io/devanuthakki/hetren-cli:v1.0.0 (digest sha256:efafa907ab9cd6c87965fc8c00d8818c70e49faa869ee3e15f6f9d21f60e2bc0)
