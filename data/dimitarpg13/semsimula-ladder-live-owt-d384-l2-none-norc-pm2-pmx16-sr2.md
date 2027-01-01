# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2` es un modelo de lenguaje de investigación desarrollado por el usuario `dimitarpg13` dentro de la familia "Semantic Simulation" (SemSimula), una línea experimental de modelos conservativos basados en energía y mecánica lagrangiana, sin bloques de atención. El modelo pertenece a la Generación 3 de la escalera experimental sobre OpenWebText y su propósito es responder a una pregunta de ablación pre-registrada: si el núcleo conservativo necesita dinámica de segundo orden (velocidad e inercia) o si un gemelo de primer orden entrenado de la misma forma obtiene resultados equivalentes.

En esta variante concreta, la arquitectura PMX (Poisson-mode registers) se configura con 2 pozos de modo de Poisson en lugar de 64, manteniendo integración exacta de los modos rígidos y del potencial universal como un resorte amortiguado con transferencia de velocidad capa a capa. El entrenamiento utiliza OpenWebText (~532,5 millones de tokens) y reporta una perplejidad de validación de 54,71 en bloques de 512 tokens.

Su relevancia es fundamentalmente científica: forma parte de un corpus sistemático de pares experimentales (primer vs. segundo orden, distinto número de pozos, distintos presupuestos de tokens) que permite a investigadores en modelos no-transformer y energy-based models evaluar hipótesis con comparaciones "paired by step".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SemSimula/no-transformer; núcleo conservativo lagrangiano con potencial escalar, modos rigidos integrados exactamente como resorte amortiguado (integrador BAOAB); sin bloques de atención |
| Parametros totales | No disponible (dimensión de modelo d=384, capas L=2, según nomenclatura del ID) |
| Parametros activos | No disponible (no es MoE; "PM2" se refiere a pozos de modo de Poisson, no a expertos) |
| Longitud de contexto | No disponible (evaluado a bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (no se especifica formato de pesos: safetensors/GGUF no indicados); tamaño del repositorio 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un "conservative language model" (CLM) de segundo orden basado en dinámica tipo Lagrangiana y un potencial escalar `V_θ`. En lugar de una torre de atención, cada capa aplica un resorte amortiguado con los modos rígidos integrados exactamente y transmite la velocidad entre capas, implementado con el integrador BAOAB. Esta variante "PM2-PMX16" añade 2 pozos de modo de Poisson (registros de modos) con geometría riemanniana y métrica de Jacobi.

El entrenamiento se realizó sobre OpenWebText con ~532,5 millones de tokens, en esquema de "matched-token-budget" con gradientes vivos (live gradients). No se indica uso de RLHF ni DPO. No se detalla la composición del dataset ni el régimen de entrenamiento exacto más allá del presupuesto de tokens.

## Capacidades

- Generación de texto autorregresiva en inglés.
- Modelo de investigación con objetivos de ablación mecanística; diseñado para estudiar dinámica conservativa.
- Evaluación de perplejidad en validación sobre OpenWebText.
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (solo inglés).
- Capacidades especiales: modelo de segundo orden con modos de Poisson; no hay modo thinking, visión ni audio documentados.

## Casos de uso

- Investigación reproducible en modelos no-transformer: sirve como punto de comparación controlado frente a su gemelo de primer orden (`...-sr2-fob`) en estudios de primer vs. segundo orden.
- Ablaciones de mecanismos (Poisson-mode wells): permite cuantificar el efecto de reducir de 64 a 16 o 2 pozos manteniendo el resto constantes.
- Estudio de geometría riemanniana en LM: útil para validar la métrica de Jacobi y la formulación de geodésicas riemannianas en modelos de lenguaje.
- Benchmark de perplejidad con presupuestos de tokens igualados: modelo apto para tablas comparativas de matched-token-budget en validación OpenWebText.
- Línea base para modelos energy-based y conservativos en la literatura de física e IA.
- Prototipado experimental de generación de texto sin atención para laboratorios que evalúan integradores (BAOAB, CfC) frente a alternativas.

## Benchmarks y rendimiento

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Text generation | OpenWebText (validation, block 512) | Perplexity (settled, media de las tres últimas evaluaciones de 500 pasos a bloque 512) | 54,71 |

Según la model card, la comparativa "paired by step" frente a su gemelo de primer orden FO-b-PM2-PMX16 da 53,81 frente a 54,71 (−1,6 %, −1,63 % paired by step), lo que indica que el gemelo de primer orden va por delante. Otras referencias de la tabla del autor (mismo tamaño, OpenWebText, 532,5 M tokens): 58,32 sin pozos (segundo orden), 54,63 con 64 pozos y 54,24 con 16 pozos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 0,3 GB de pesos en PyTorch, debe caber en GPUs de consumo modestas en FP16/FP32, aunque no hay cifras oficiales.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio, pero no está documentado.
- Opciones de despliegue: librería `pytorch`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no es un transformer estándar).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Params | Contexto | Licencia | PPL (OWT, 512) |
|---|---|---|---|---|---|
| PM2-PMX16 (este) | SemSimula segundo orden, 2 pozos | No disponible (d=384, L=2) | No disponible | CC-BY-4.0 | 54,71 |
| FO-b-PM2-PMX16 | SemSimula primer orden, 2 pozos | No disponible | No disponible | CC-BY-4.0 | 53,81 |
| PM16-PMX16 | SemSimula segundo orden, 16 pozos | No disponible | No disponible | CC-BY-4.0 | 54,24 |
| PM64-PMX16 | SemSimula segundo orden, 64 pozos | No disponible | No disponible | CC-BY-4.0 | 54,63 |
| SR2 (sin pozos) | SemSimula segundo orden | No disponible | No disponible | CC-BY-4.0 | 58,32 |

Modelos comparables fuera de la familia SemSimula: no disponible.

## Limitaciones y advertencias

- Modelo de investigación; no está destinado a producción ni a uso comercial en contextos reales pese a licencia CC-BY-4.0 (que sí permite uso comercial con atribución).
- Solo inglés; sin capacidades multilingües documentadas.
- Perplejidad 54,71 en OpenWebText, superior a su gemelo de primer orden; el propio autor concluye que el primer orden es preferible en esta configuración.
- Sin datos de sesgos, alucinación u otras métricas de seguridad.
- No se han publicado resultados de benchmarks específicos de tareas (MMLU, HumanEval, GSM8K); solo perplejidad.
- Contexto de evaluación limitado a bloques de 512 tokens; no hay información sobre ventanas más largas.
- Formato de pesos en PyTorch y ausencia de documentación sobre cuantización o despliegue en motores de inferencia habituales.
- Al ser un modelo pre-registrado de ablación, su uso fuera del marco experimental de SemSimula puede no aportar valor práctico.

## Enlaces

- Modelo (Hugging Face): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- Gemelo de primer orden: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Colección primer vs. segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Referencia PMX 64 pozos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
