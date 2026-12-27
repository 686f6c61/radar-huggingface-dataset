# Chargezen/Chargezen-PRISMA-CiteAudit-4B-GGUF

## Resumen

Chargezen-PRISMA-CiteAudit-4B-GGUF es un modelo de generacion de texto de 4.205.751.296 parametros derivado de Qwen/Qwen3.5-4B y especializado en auditoria de citas cientificas: comprueba si una afirmacion de un manuscrito esta respaldada por el resumen citado y emite un JSON estructurado con la clasificacion y las acciones de revision. Lo desarrolla Chargezen y se distribuye en formato GGUF cuantizado (Q4_K_M y Q8_0) para ejecutarse con Ollama o llama.cpp sin enviar manuscritos bajo embargo a APIs externas.

El modelo se obtiene a partir de un adaptador LoRA entrenado sobre 480 dialogos de auditoria de citas agrupados por documento, extraidos de Chargezen/PrismaCiteAuditBench-2027. Segun la model card, el post-entrenamiento combinado con el bloque determinista `[COMPUTED_PRISMA_AND_GRIM_FACTS]` eleva la precision conjunta de clase, accion y GRIM del 5,00% (modelo base sin adaptar) al 76,67% en un conjunto de prueba disjunto de 60 elementos (McNemar p = 2,274e-13).

Su relevancia inmediata es practica: permite lanzar un auditor de citas en un solo comando en macOS, Linux o Windows con pesos verificados mediante SHA-256 y un pipeline de conversion documentado que invierte las convenciones de `mlx_lm` en 81 tensores RMSNorm y 24 pesos `conv1d` antes de convertir a GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivado de Qwen/Qwen3.5-4B, con RMSNorm y capas convolucionales `conv1d` segun la model card) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (recomendada) y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se especializa mediante un adaptador LoRA (Chargezen/Chargezen-PRISMA-CiteAudit-4B-LoRA) entrenado con 480 dialogos de auditoria de citas agrupados de forma disjunta por documento, procedentes del dataset Chargezen/PrismaCiteAuditBench-2027. Ese dataset se construye a partir de SciFact (CC-BY-4.0, 559 filas), PeerReview-Bench (CC-BY-4.0, 207 filas) y PubMedQA (MIT, 1080 filas), con modificaciones que incluyen emparejamiento de afirmaciones y resumenes citados en prompts `[MANUSCRIPT_CLAIM]` / `[CITED_ABSTRACT]`, controles de sobreafirmacion traslacional, redaccion determinista de PII y anotaciones expertas de correccion y auditorias GRIM de muestra pequena.

Tras el entrenamiento, el adaptador en `bfloat16` se fusiona y se deconvierte a un checkpoint completo en `bfloat16`. Antes de ejecutar `convert_hf_to_gguf.py`, el exportador invierte las convenciones de `TextModel.sanitize` de `mlx_lm` sobre 81 tensores RMSNorm (desplazamiento de peso de -1,0) y 24 pesos `conv1d` causales (transposicion de eje), de modo que los kernels de `llama.cpp` lean la semantica exacta de los tensores de Hugging Face. Finalmente, `llama-quantize` genera los ficheros Q4_K_M y Q8_0, y `llama-simple` ejecuta una doble puerta de coherencia que verifica recuperacion factual general y generacion de JSON de dominio. No se documentan detalles como el numero de tokens de entrenamiento, la composicion exacta del dataset de post-entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional orientada a auditoria de citas cientificas.
- Emision de JSON estructurado con esquema de clase, accion y verificacion GRIM; la model card reporta un 100,00% de validez de esquema en el conjunto de prueba.
- Razonamiento de dominio sobre afirmaciones de manuscritos frente a resumenes citados, incluidos controles de sobreafirmacion traslacional preclinico-clinico.
- Integracion con un hook determinista `[COMPUTED_PRISMA_AND_GRIM_FACTS]` (facts_hook.py) para calculos exactos de division en estadistica GRIM de muestra pequena (N <= 100).
- Uso en modo conversacional (`conversational` en los metadatos del Hub).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Revision editorial de manuscritos: un comite de revista puede pasar cada afirmacion y su resumen citado al modelo y obtener un JSON con la clase de auditoria, la accion recomendada y el resultado GRIM, gracias a su salida estructurada validada al 100% en el conjunto de prueba.
- Auditoria de citas en laboratorios academicos con material bajo embargo: el despliegue local via Ollama o llama.cpp evita enviar manuscritos no publicados a APIs externas, un requisito habitual en revisiones confidenciales.
- Deteccion de sobreafirmaciones traslacionales en articulos biomedicos: el entrenamiento incluye controles preclinico-clinico agrupados por `doc_id`, lo que permite revisar conclusiones clinicas respaldadas solo por evidencia en modelos animales.
- Comprobacion de estadistica GRIM en estudios de muestra pequena: con el hook determinista `facts_hook.py` alimentando `[COMPUTED_PRISMA_AND_GRIM_FACTS]`, el modelo integra la verificacion numerica exacta en la respuesta JSON, algo que el muestreo de tokens cuantizado no puede garantizar.
- Revision sistematica con flujo PRISMA: el modelo puede actuar como componente de cribado en un pipeline de revision sistematica que clasifique articulos y documente decisiones con campos JSON trazables.
- Integracion en portales de verificacion cientifica: el modelo cabe en un portatil o estacion de trabajo y puede colgarse detras de un portapapeles (por ejemplo, la Space Chargezen/PRISMA-Screener-and-GRIM-Citation-Auditor) para que cualquier universidad ofrezca una pasarela de auditoria de citas en un comando.
- Pruebas de regresion de calidad editorial: dado que el repositorio documenta SHA-256 de cada GGUF y una puerta de coherencia, un equipo puede fijar una version concreta del modelo y reproducir auditorias deterministas con `temp = 0.0` en su CI.

## Benchmarks y rendimiento

Ablacion en conjunto de prueba disjunto de n = 60 elementos, `temp = 0.0`:

| Brazo | Esquema JSON valido | Precision conjunta clase + accion + GRIM | Incremento vs. A (IC 95% bootstrap) | McNemar exacto p |
|---|---:|---:|---:|---:|
| A: Qwen/Qwen3.5-4B sin adaptar (afirmacion + resumen, sin hook) | 100,00% | 5,00% | — | — |
| B: Qwen/Qwen3.5-4B sin adaptar + `[COMPUTED_PRISMA_AND_GRIM_FACTS]` | 100,00% | 8,33% | +3,33 pp | — |
| C: Chargezen-PRISMA-CiteAudit-4B LoRA + `[COMPUTED_PRISMA_AND_GRIM_FACTS]` | 100,00% | 76,67% | +71,67 pp ([+60,00%, +81,67%]) | 2,274e-13 |

- Diferencia B vs. C (efecto del post-entrenamiento LoRA sobre el hook determinista): +68,33 puntos porcentuales (IC 95%: [+55,00%, +80,00%], McNemar exacto p = 9,095e-13).
- No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB de huella para el fichero Q4_K_M (2.614,3 MB) y aproximadamente 4,3 GB para Q8_0 (4.274,8 MB); el consumo total en memoria depende del contexto activado y del runtime.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cabe en GPU de consumo como RTX 3060 de 12 GB, RTX 4070 de 12 GB o RTX 4090 de 24 GB, y tambien en portatiles con GPU integrada de Apple (macOS) gracias al flujo de exportacion desde MLX documentado.
- Cabe en GPU de consumo: si, al menos con RV y workstations estandar; la model card enfatiza estaciones Linux, portatiles Windows y terminales macOS.
- Opciones de despliegue: Ollama (`ollama run hf.co/Chargezen/Chargezen-PRISMA-CiteAudit-4B-GGUF:Q4_K_M`), llama.cpp (`llama-cli`, `llama-simple` para la puerta de coherencia) y cualquier runtime GGUF compatible.
- Latencia y throughput estimados: no disponibles. La evaluacion de la model card se realizo con `temp = 0.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-PRISMA-CiteAudit-4B-GGUF | 4.205.751.296 | no disponible | 76,67% precision conjunta (n = 60) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base sin adaptar) | no disponible | no disponible | 5,00% (brazo A); 8,33% con hook (brazo B) | no disponible en la informacion proporcionada | Hugging Face |
| Chargezen-PRISMA-CiteAudit-4B-LoRA (adaptador) | no disponible (adaptador sobre base de 4B) | no disponible | 76,67% con hook (brazo C) | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de otros modelos comparables especializados en auditoria de citas + GRIM en la informacion proporcionada.

## Limitaciones y advertencias

- El idioma soportado es unicamente ingles (`en`), lo que restringe su uso en manuscritos en castellano y otros idiomas.
- La tarea evaluada se restringe a 60 elementos de prueba disjuntos; las tasas reportadas (76,67%) implican un margen de error considerable y no garantizan el rendimiento en corpus distintos.
- Para estadistica GRIM con muestra pequena (N <= 100) en escala entera es necesario alimentar `[COMPUTED_PRISMA_AND_GRIM_FACTS]` desde `facts_hook.py` o la Space de auditoria; la division flotante exacta no debe delegarse en el muestreo cuantizado del modelo.
- El modelo es de 4B parametros con post-entrenamiento LoRA: puede conservar sesgos del corpus original (SciFact, PeerReview-Bench, PubMedQA) y del modelo base Qwen/Qwen3.5-4B.
- Riesgo de alucinacion: al ser un modelo generativo, puede emitir clasificaciones o acciones plausibles pero incorrectas, especialmente fuera de la distribucion de afirmaciones y resumenes cientificos de los datasets de entrenamiento.
- Verificar los SHA-256 de los GGUF descargados es recomendable antes de desplegarlos en produccion dada la sensibilidad de los procesos de conversion documentados.
- La cuantizacion Q4_K_M introduce perdidas frente a Q8_0; la model card recomienda Q4_K_M para uso general, pero el contexto de auditoria de alta exigencia deberia usar Q8_0 o validar con la puerta de coherencia.
- No se documentan restricciones adicionales de la licencia Apache 2.0 para uso comercial, aunque las atribuciones de los datasets de origen (SciFact y PeerReview-Bench CC-BY-4.0, PubMedQA MIT) deben conservarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-PRISMA-CiteAudit-4B-GGUF
- Adaptador LoRA base: https://huggingface.co/Chargezen/Chargezen-PRISMA-CiteAudit-4B-LoRA
- Dataset de auditoria: https://huggingface.co/datasets/Chargezen/PrismaCiteAuditBench-2027
- Space de auditoria PRISMA y GRIM: https://huggingface.co/spaces/Chargezen/PRISMA-Screener-and-GRIM-Citation-Auditor
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Walkthrough de ingenieria: https://chargezen.com/blog/prisma-screener-misquoted-citation-grim-macbook-mlx
- Portal Bellwether: https://chargezen.com/bellwether
- SciFact: https://huggingface.co/datasets/allenai/scifact
- PeerReview-Bench: https://huggingface.co/datasets/prometheus-eval/peerreview-bench
- PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA
