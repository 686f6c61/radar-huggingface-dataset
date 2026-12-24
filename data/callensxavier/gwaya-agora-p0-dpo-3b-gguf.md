# callensxavier/gwaya-agora-p0-dpo-3b-gguf

## Resumen
GWAYA Agora Dream v2.1.0 es un ajuste fino de Qwen/Qwen2.5-3B desarrollado por Xavier Callens (Project HiveMind / SocrateAI Scientific Agora). Se trata de un especialista entrenado mediante una técnica propietaria denominada P0-NullSpace-SFT seguida de Reference-Anchored Cascade-Repair-DPO, orientado a tareas de verificación y reranking en dominios científicos y de programación (Rust, Lean 4, física, biología, cuántica y seguridad).

El modelo cuenta con 3.085.938.688 parámetros y se distribuye en formato GGUF Q8_0 (3,06 GiB), lo que facilita su ejecución en hardware de consumo mediante Ollama. Su relevancia actual radica en que explora una metodología de post-entrenamiento que minimiza el desplazamiento de probabilidades durante DPO, manteniendo la distribución del modelo base mientras mejora la capacidad de discriminar respuestas correctas de trampas.

El autor advierte explícitamente de que este artefacto es una versión antigua (17 de diciembre de 2026) conservada por reproducibilidad, y que no fue evaluado en las confirmaciones HumanEval de GWAYA v3/v3b. Su uso previsto es como verificador o puntuador de preferencias, no como generador libre de código multi-turno.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (base Qwen/Qwen2.5-3B) con ajuste fino por LoRA null-space |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (gwaya-agora-dream-v2.1.0-3b-q8_0.gguf); LoRA checkpoint en .pt (gwaya_daily_p0_dpo.pt, 7,4 MiB) |

## Arquitectura y entrenamiento
El modelo parte del backbone base Qwen/Qwen2.5-3B (no Instruct). Sobre él se aplica un SFT en el espacio nulo ortogonal de prosa P0 = I - V0^T V0, calibrado con 36 pasajes de prosa disjuntos, max_k = 384 y varianza 0.999. Posteriormente se aplica DPO con anclaje a referencia y reparación en cascada sobre un corpus de 78 pares multi-dominio AgoraSwarmHermes (Rust, Lean 4, física, biología, cuántica y seguridad).

La innovación técnica principal es el uso de una pérdida hinge LLR simétrica con anclaje a referencia que elimina el desplazamiento de verosimilitud habitual en DPO: la NLL posterior al SFT mejora de 1,0124 a 0,8647. El ajuste se materializa en un LoRA (r=16, alpha=24,0) aplicado en las capas 32 a 35. La fuga máxima en el espacio nulo P0 es de 8,04e-08, y la deriva de NLL en prosa disjunta es de 0,001914.

## Capacidades
- Verificación y reranking de respuestas candidatas mediante puntuación LLR (AUROC de trampas de 0,8434).
- Puntuación de preferencias DPO (100 % de precisión en el corpus de 78 pares).
- Razonamiento y generación de texto en dominios especializados: Rust, Lean 4, física, biología, cuántica y seguridad.
- Modo conversacional con plantilla Qwen2.5 ChatML incluida en el Modelfile.
- Prompt de sistema científico con auditoría AST sin stubs (0 stubs).
- Integración con Ollama y con el ecosistema HiveMind.
- Capacidad de tool calling / function calling: no disponible en la información proporcionada.
- Capacidad multimodal, thinking mode o audio: no disponibles.

## Casos de uso
- Verificación de soluciones de código en pipelines de evaluación: el modelo puntúa candidatos y filtra respuestas trampa con AUROC 0,8434, integrándose como paso previo a la ejecución en sandbox.
- Reranking de salidas en sistemas de generación aumentada: ordena múltiples respuestas candidatas por preferencia usando la puntuación DPO con 100 % de precisión en el corpus de referencia.
- Auditoría de razonamiento científico: detecta razonamientos incorrectos en dominios de física, biología y cuántica gracias a su entrenamiento específico en esos campos.
- Verificación de pruebas o aserciones en Lean 4: valida fragmentos de código formal antes de su compilación, reduciendo el coste de ciclos fallidos.
- Filtrado de seguridad en revisión de código Rust: aplica el conocimiento específico del corpus de seguridad para señalar patrones problemáticos.
- Evaluación comparativa de modelos: su condición de checkpoint con métricas de gates (ratchet monotónico) permite reproducir experimentos de post-entrenamiento DPO con desplazamiento controlado.
- Despliegue local en estaciones de trabajo: con su cuantización Q8_0 y 3,06 GiB cabe en GPUs de consumo, permitiendo usar el verificador en entornos sin clúster.

## Benchmarks y rendimiento
Los resultados publicados corresponden a las métricas internas del propio corpus Dream (78 pares), no a benchmarks estándar como MMLU o HumanEval.

| Metrica | Valor | Umbral | Estado |
|---|---:|---:|---|
| Trap AUROC (LLR) | 0,8434 (base 0,7051) | >= 0,80 | PASS |
| Precision de preferencia DPO | 100,0 % (78/78, margen +2,81) | > 0,50 | PASS |
| SFT NLL (desplazamiento cero) | 0,8647 (base 1,0124) | < base | PASS |
| Deriva de NLL en prosa disjunta | 0,001914 | <= 0,002 | PASS |
| Fuga máxima en P0 (||BAV0^T||_F) | 8,04e-08 | < 1e-5 | PASS |
| Latent RankMe | 48,30 | >= 20,0 | PASS |
| Candidato frente a control barajado | 0,9138 frente a 0,5353 (+0,3785) | >= +0,08 | PASS |
| Auditoría AST sin stubs | PASS (0 stubs) | 0 stubs | PASS |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este checkpoint en la información disponible. El autor indica que no fue evaluado en las confirmaciones HumanEval de GWAYA v3/v3b.

## Requisitos de hardware
- VRAM estimada para inferencia en Q8_0: aproximadamente 3,3-3,6 GB, dado que el archivo GGUF pesa 3,06 GiB más el estado del contexto.
- GPU recomendadas: Tesla T4 (16 GB), RTX 3060 12 GB, RTX 4090 o superiores. El autor cita que el verificador estable de 9b corre íntegramente en una Tesla T4.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 6 GB de VRAM al ejecutar en Q8_0 (por ejemplo, RTX 2060 6 GB, RTX 3050 8 GB, RTX 3060).
- Opciones de despliegue: Ollama (comando `ollama run hf.co/callensxavier/gwaya-agora-p0-dpo-3b-gguf`, o mediante `Modelfile` con `ollama create hivemind-gwaya-dream:v2.1.0 -f Modelfile`), llama.cpp (por el formato GGUF) y el stack HiveMind del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GWAYA Agora Dream v2.1.0 (este) | 3,09 B | No disponible | AUROC trampas 0,8434; DPO 100 % | AGPL-3.0 | HF + Ollama |
| Qwen/Qwen2.5-3B (base) | 3,09 B | No disponible | Modelo base; AUROC trampas 0,7051 en el corpus Dream | Apache 2.0 | HF |
| qwen2.5-coder:3b (verificador) | 3 B | No disponible | Falso VERIFIED 12,5 % en HumanEval | No disponible | Ollama |
| qwen2.5-coder:7b-instruct (referencia científica) | 7 B | No disponible | Falso VERIFIED 5,3 % en HumanEval | No disponible | Ollama |

## Limitaciones y advertencias
- El autor declara que es un artefacto antiguo conservado por reproducibilidad y que no fue evaluado en las confirmaciones HumanEval de GWAYA v3/v3b; no debe tratarse como el verificador estable actual.
- Al estar construido sobre un backbone base (no Instruct), la generación libre multi-turno de código en ChatML puede mostrar degeneración repetitiva de imports. Está previsto cambiar a un backbone Instruct en la versión Dream v2.2.0.
- La licencia AGPL-3.0 impone obligaciones copyleft sobre el código que se distribuya o exponga por red; es necesario revisar las implicaciones antes de usarlo en producción comercial cerrada.
- Las métricas publicadas provienen del propio corpus Dream de 78 pares y no son comparables con benchmarks estándar como HumanEval o MMLU.
- No hay información sobre sesgos conocidos, idiomas soportados ni riesgo de alucinación medido en esta versión; se recomienda validar en el dominio de uso antes de desplegarlo.
- Sin datos de contexto máximos publicados en la model card; hay que consultar la configuración de Qwen2.5-3B para el límite real.
- No se debe interpretar la etiqueta "endpoints_compatible" como prueba de cumplimiento de estándares de API; es solo una etiqueta del Hub.

## Enlaces
- Hugging Face: https://huggingface.co/callensxavier/gwaya-agora-p0-dpo-3b-gguf
- DOI de la release Zenodo: https://doi.org/10.5281/zenodo.25317082
- DOI de concepto Zenodo (GWAYA): https://doi.org/10.5281/zenodo.24794365
- Repositorio AgoraSwarmHermes: https://github.com/xaviercallens/AgoraSwarmHermes
- Repositorio GWAYA-GwenLayaOpenModel: https://github.com/xaviercallens/GWAYA-GwenLayaOpenModel
- Repositorio HiveMind (código de verificación): https://github.com/xaviercallens/HiveMind
- Datase de informes v3: https://huggingface.co/datasets/callensxavier/gwaya-v3-verified-report
- Verificador GWAYA en Zenodo (concept 10.5281/zenodo.23120119, versión 3.2.0): https://doi.org/10.5281/zenodo.23120119
