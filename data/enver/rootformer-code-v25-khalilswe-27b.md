# enver/rootformer-code-v25-khalilswe-27b

## Resumen

Rootformer-Code v25 (denominado internamente "Stage 25.2") es un ajuste fino del modelo base Qwen/Qwen3.8-27B, desarrollado por el autor enver, orientado a ingeniería de software y generación de código bilingüe inglés-árabe. El modelo parte de un backbone transformer de 27.781.427.952 parámetros (unos 27,8 mil millones) y añade un ajuste específico sobre las capas superiores L48..63 con rango 32, entrenado con trayectorias de repositorios reales (RFT) y una etapa de Diff-DPO. Se distribuye en pesos nativos BF16 con licencia Apache 2.0.

El modelo se presenta junto a un stack de agentes denominado KhalilSWE v3.6, un agente autónomo de corrección de bugs sobre repositorios reales que incorpora heurísticas inspiradas en textos clásicos de gramática y jurisprudencia árabes (al-Jawharī, al-Azharī, al-Mubarrad, Ibn Jinnī, al-Zajjājī, al-Ghazālī, al-Shāṭibī). El conjunto incluye una puerta de calibración ("Shāṭibī v2") basada en márgenes de logprobs y comprobaciones AST/ejecución, además de inyección de firmas en tiempo de ejecución y sondas de verificación para Python científico.

La relevancia actual del modelo radica en su enfoque en SWE-bench Verified con resultados declarados de hasta el 60-62% en la configuración completa, así como en su doble orientación al código y al árabe clásico. El repositorio ocupa 55,7 GB y se ofrece también una cuantización GGUF Q4_K_M de 16,2 GiB para su uso en GPU de 24 GB o Mac de 32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen/Qwen3.8-27B), ajuste fino en capas superiores L48..63 con rango 32 |
| Parametros totales | 27.781.427.952 (27,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; GGUF Q4_K_M (16,2 GiB) + mmproj-BF16.gguf |
| Idiomas soportados | en, ar |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF para llama.cpp/Ollama/LM Studio |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone Qwen/Qwen3.8-27B y aplica un ajuste fino selectivo sobre las capas superiores L48..63 con rango 32 (adaptación de bajo rango). El entrenamiento combina tres componentes según la model card: "real-repo purified RFT" (rejection fine-tuning sobre trayectorias de repositorios reales), una etapa "SK-01 Diff-DPO" y "clean single-file replay anchors" para preservar capacidades previas. La model card menciona que se usaron 60 trayectorias de repositorios reales disjuntas frente a la etapa anterior (Stage 24), lo que habría aportado una mejora de +10,8 puntos en la métrica de repositorios reales.

El stack asociado KhalilSWE v3.6 incorpora componentes de ingeniería de agentes: recuperación de raíces de superclase/importación (MB-03), localización de stems en prosa (FM-05), spans de código testificados con auditoría previa al cierre (AZ-01) y un guardián estricto de inmutabilidad del conjunto de tests. La puerta de calibración Shāṭibī v2 es un modelo logístico de incertidumbre con validación cruzada estratificada de 5 folds sobre márgenes de logprobs (logprobs=5) de vLLM más comprobaciones AST y de ejecución, con ECE = 0,0413 y AUROC = 0,8364. También se describe NWP-v4.6 CodeT con inyección de firmas en tiempo de ejecución mediante inspect.signature y sondas de prohibición de De Morgan (AK-02) para Python científico multi-librería.

## Capacidades

- Generación de texto y código en inglés y árabe.
- Razonamiento orientado a ingeniería de software y corrección de bugs sobre repositorios reales (agente autónomo multi-turno).
- Soporte de agentes y razonamiento multi-paso mediante el stack KhalilSWE v3.6 (recuperación de imports, localización de stems, auditoría de spans).
- Capacidades de código científico multi-librería con inyección de firmas en tiempo de ejecución.
- Procesamiento de árabe clásico (gramática y jurisprudencia) según los benchmarks Turāth-40.
- Capacidad de imagen-texto a texto (tag image-text-to-text en Hugging Face).
- Compatibilidad con vLLM (tag vllm) y con endpoints compatibles.
- Modo de calibración de incertidumbre mediante márgenes de logprobs (Shāṭibī v2).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Corrección autónoma de bugs en repositorios reales: el agente KhalilSWE v3.6 puede recibir un issue y un repositorio, localizar el fallo y proponer un parche ejecutable, con resultados declarados de hasta el 60% en SWE-bench Verified 100 en configuración single-shot.
- Integración en pipelines de CI/CD para resolución de issues: el modelo puede generar parches que se validan contra los tests oficiales (FAIL_TO_PASS + PASS_TO_PASS) antes de fusionarse, aprovechando el guardián de inmutabilidad del conjunto de tests.
- Asistencia a desarrolladores en Python científico: la inyección de firmas en tiempo de ejecución y las sondas de De Morgan permiten generar código correcto para librerías como NumPy, SciPy o similares, con una tasa declarada de 37,78% en BCB-Hard 45.
- Procesamiento de árabe clásico: el modelo obtiene un 75,0% en el conjunto Turāth-40 de textos clásicos, útil para tareas de análisis gramatical o jurídico en corpus históricos.
- Generación de código bilingüe inglés-árabe: adecuado para equipos que trabajan con documentación y código en ambos idiomas, con soporte nativo de los dos idiomas declarados.
- Despliegue en hardware de consumo: la versión GGUF Q4_K_M (16,2 GiB) permite ejecutar el modelo en una GPU de 24 GB o en un Mac de 32 GB mediante Ollama o LM Studio, lo que facilita prototipado local sin infraestructura de datacenter.
- Evaluación de agentes con calibración de incertidumbre: la puerta Shāṭibī v2 permite filtrar predicciones de baja confianza (ECE = 0,0413, AUROC = 0,8364) antes de aplicar un parche en producción.
- Comparación de stacks de agentes: útil como referencia para investigar la contribución del andamiaje (scaffolding) frente a los pesos del modelo, dado que la model card reporta que Qwen3.8-27B base con KhalilSWE v3.6 alcanza 60/100 frente a 49/100 con los pesos ajustados y ReAct estándar.

## Benchmarks y rendimiento

Resultados declarados en la model card (SWE-bench Verified 100, 24 dev + 76 unseen held-out):

| Configuracion | Todos 100 | Unseen 76 | Dev 24 | Django 66 | SymPy 34 |
|---|---|---|---|---|---|
| Qwen3.8-27B + ReAct (K=1) | 10/100 (10,0%) | 7/76 (9,2%) | 3/24 (12,5%) | 4/66 (6,1%) | 6/34 (17,6%) |
| Stage 25.2 + KhalilSWE v3.6 (K=1) | 49/100 (49,0%) | 35/76 (46,1%) | 14/24 (58,3%) | 31/66 (47,0%) | 18/34 (52,9%) |
| Qwen3.8-27B + KhalilSWE v3.6 (single-shot) | 60/100 (60,0%) | 47/76 (61,8%) | 13/24 (54,2%) | 38/66 (57,6%) | 22/34 (64,7%) |
| GH-03 Istiṣḥāb stack (Base -> Stage 25.2) | 62/100 (62,0%) | 48/76 (63,2%) | 14/24 (58,3%) | 39/66 (59,1%) | 23/34 (67,6%) |

Resultados en conjuntos de un solo archivo y árabe clásico:

| Checkpoint | Dev-615 Pure Fast | Dev-615 Shāṭibī v2 | ECE / AUROC | Turāth-40 | BCB-Hard 45 |
|---|---|---|---|---|---|
| Qwen3.8-27B Base | 460/615 (74,80%) | 498/615 (80,98%) | 0,0461 / 0,8092 | 27/40 (67,5%) | 16/45 (35,56%) |
| Rootformer Stage 25.2 | 469/615 (76,26%) | 502/615 (81,63%) | 0,0413 / 0,8364 | 30/40 (75,0%) | 17/45 (37,78%) |

Nota: la model card indica que los tests McNemar pareados reportan +39 y +50 frente a ReAct con p < 10^-10 y p < 10^-12 respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 55,6 GB solo para pesos (27,78 mil millones de parámetros x 2 bytes), más overhead de activaciones y caché KV; se recomienda GPU de 80 GB para BF16 sin cuantizar.
- Cuantización GGUF Q4_K_M: 16,2 GiB, apta para GPU de 24 GB (por ejemplo, RTX 4090 o A10G) o Mac de 32 GB de memoria unificada.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (usada en la evaluación head-to-head de la model card), H100 para BF16, RTX 4090 para la versión Q4_K_M.
- Cabe en GPU de consumo: sí, en formato Q4_K_M (16,2 GiB) en tarjetas de 24 GB; en BF16 no cabe en GPU de consumo.
- Opciones de despliegue: vLLM (soportado, con logprobs=5 para la puerta de calibración), llama.cpp, Ollama (ollama run hf.co/enver/rootformer-code-v25-khalilswe-27b-GGUF:Q4_K_M), LM Studio, transformers.
- Latencia y throughput: la model card indica que la configuración Stage 25.2 con KhalilSWE v3.6 es 1,5x más rápida que la configuración ReAct estándar; no se proporcionan valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified 100 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rootformer-Code v25 + KhalilSWE v3.6 | 27,8 B | no disponible | 60/100 (62/100 con GH-03) | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3.8-27B (base) + ReAct | 27 B (aprox.) | no disponible | 10/100 | según modelo base | Hugging Face |
| Qwen3.8-27B (base) + KhalilSWE v3.6 | 27 B (aprox.) | no disponible | 60/100 | según modelo base | Hugging Face |
| Qwen4-35B-A3B + ReAct | 35 B (MoE, activos no disponibles) | no disponible | comparación parcial en la model card (6 issues) | no disponible | no disponible |

La model card incluye una comparación head-to-head parcial con Qwen4-35B-A3B en una porción de 6 issues, pero los resultados completos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks presentados son autoinformados por el autor en la model card; no se ha verificado de forma independiente en la información disponible.
- El conjunto de evaluación SWE-bench Verified 100 emplea 24 dev + 76 unseen held-out, no el conjunto completo de 500 issues; los porcentajes no son directamente comparables con las cifras oficiales de SWE-bench Verified.
- La comparación head-to-head con Qwen4-35B-A3B se limita a 6 issues, lo que reduce la significación estadística.
- Riesgo de alucinación inherente a los modelos de lenguaje; la puerta Shāṭibī v2 mitiga parcialmente este riesgo (ECE = 0,0413) pero no lo elimina.
- Sesgos conocidos: no disponible en la información proporcionada.
- Cobertura de idiomas limitada a inglés y árabe; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para repositorios de gran tamaño.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B puede tener condiciones adicionales que deben verificarse.
- El stack KhalilSWE v3.6 y la calibración Shāṭibī v2 son componentes externos al modelo; su rendimiento depende de la implementación del agente y del entorno de ejecución.
- La evaluación se realizó en modo zero-Docker contra parches de test ocultos; el comportamiento en entornos reales con dependencias complejas puede diferir.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/enver/rootformer-code-v25-khalilswe-27b
- GGUF Q4_K_M: https://huggingface.co/enver/rootformer-code-v25-khalilswe-27b-GGUF
- Repositorio GitHub KhalilSWE v3.6: https://github.com/ihyatafsir/rootformer-code-v25
- Demos interactivas: https://huggingface.co/spaces/enver/rootformer-code-v25-showcase
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
