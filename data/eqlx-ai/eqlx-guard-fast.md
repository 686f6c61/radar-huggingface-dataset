# eqlx-ai/eqlx-Guard-Fast

## Resumen

eqlx-Guard-Fast (v3.1) es un modelo de token classification y clasificación multi-etiqueta de riesgos desarrollado por eqlx-ai, orientado al cumplimiento de la normativa turca KVKK y del GDPR europeo. Realiza, en una única pasada forward, dos tareas conjuntas: etiquetado BIO de 49 clases sobre 24 categorías de PII y secretos (incluidas categorías especiales del artículo 6 de KVKK como datos de salud, biométricos, religión, opinión política, afiliación sindical y antecedentes penales), y clasificación multi-etiqueta de 7 clases de riesgo que cubren `SAFE`, `PROMPT_INJECTION`, `JAILBREAK`, `INDIRECT_INJECTION`, `SYSTEM_PROMPT_LEAK`, `DATA_EXFILTRATION` y `TOXIC_HARMFUL`.

El modelo parte de jhu-clsp/mmBERT-base, un encoder ModernBERT multilingüe, y se distribuye exclusivamente en formato ONNX con dos artefactos: FP16 (586,5 MB, recomendado por defecto) e INT8 selectivo (861,4 MB, más rápido en CPU). Su ventana de contexto es de 512 tokens, ampliable a documentos largos mediante ventana deslizante con deduplicación de solapamientos en el motor eqlx-Guard. La relevancia actual radica en que cubre el hueco de los guardrails de privacidad y seguridad para turco, un idioma con poca cobertura en esta categoría de modelos, manteniendo una tasa de falsos positivos muy baja (0,0000 en los splits de KVKK evaluados) gracias al anclaje SAFE de corpus benignos externos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer basado en mmBERT-base) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 512 tokens (ventana deslizante para documentos más largos en el motor eqlx-Guard) |
| Tipos de cuantización | FP16 y INT8 dinámico selectivo (MatMul cuantizado, embeddings y cabezas sin cuantizar) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`eqlx_guard_fast.fp16.onnx`, `eqlx_guard_fast.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT derivado de jhu-clsp/mmBERT-base con dos cabezas de salida: una cabeza de token classification BIO de 49 clases y una cabeza de clasificación multi-etiqueta de riesgo de 7 clases. Ambas se ejecutan en un único forward pass sobre la misma representación del texto.

El entrenamiento se realizó sobre el corpus `compiled_v3_1` con 185.901 ejemplos de entrenamiento y 7.701 de validación, con `max_length=512` y decontaminación frente a todos los splits de TurkishGuardBench. La línea de entrenamiento pasa de mmBERT-base a `guard-fast-v2`, después a `guard-fast-v3` (con PII y ataques mezclados, más datos adversarios turcos y categorías especiales del artículo 6 de KVKK) y finalmente a `guard-fast-v3.1`, que añade corpus benignos externos con PII etiquetados como `SAFE` para reducir falsos bloqueos en documentos KVKK reales. Las fuentes incluyen datasets públicos con licencias comercialmente seguras (Apache-2.0, MIT, CC-BY-4.0) como `nm-kvkk-pii-6K`, `Nemotron-PII`, `Gretel synthetic_pii_finance_multilingual`, `deepset`, `Lakera`, `Aegis-2.0`, `ShieldLM`, `3nesdeniz` y `S-Labs`, combinados con plantillas sintéticas TR+EN de `eqlx-synthetic-v3`. Las métricas de validación recogidas en `training_meta.json` son `best_val_entity_f1=0.98238`, `best_val_risk_f1=0.94269` y `best_val_combined_f1=0.962535`.

## Capacidades

- Detección y redacción de PII en 24 categorías de KVKK y GDPR, incluidas categorías especiales del artículo 6: `HEALTH_DATA`, `BIOMETRIC_DATA`, `RELIGION_BELIEF`, `POLITICAL_OPINION`, `UNION_MEMBERSHIP` y `CRIMINAL_RECORD`.
- Detección de secretos como `API_KEY_SECRET` y de identificadores internos como `INTERNAL_CASE_NO`.
- Clasificación multi-etiqueta de riesgos de prompt: `PROMPT_INJECTION`, `JAILBREAK`, `INDIRECT_INJECTION`, `SYSTEM_PROMPT_LEAK`, `DATA_EXFILTRATION` y `TOXIC_HARMFUL`.
- Inferencia conjunta de ambas tareas en una sola pasada forward.
- Soporte multilingüe turco-inglés con enfoque turco (*Turkish-first*).
- Integración con el motor eqlx-Guard, que añade validadores algorítmicos de checksum (TCKN, VKN, TR-IBAN, Luhn), recorte de spans con reconocimiento de sufijos turcos y ajuste a límites de palabra.
- No dispone de capacidades de generación de texto, razonamiento generativo, visión, audio ni tool calling: es un clasificador, no un modelo generativo.

## Casos de uso

- Proxy de redacción reversible compatible con la API de OpenAI: eqlx-Guard expone un proxy que anonimiza PII antes de enviar la solicitud al LLM upstream y desanonimiza la respuesta, incluyendo streaming con SSE. Es el caso de uso principal documentado por el autor.
- Cumplimiento KVKK en atención al cliente: el modelo detecta TCKN, IBAN, datos de salud y otras categorías especiales en conversaciones o documentos turcos, permitiendo bloquear o enmascarar antes de registrar o procesar el texto.
- Protección frente a prompt injection en aplicaciones con LLM: la cabeza de riesgo (F1 de 0,9725 en TurkishGuardBench v1) detecta inyecciones directas, jailbreaks e inyecciones indirectas en entradas de usuario y contenido recuperado.
- Filtrado de exfiltración de datos y fugas de system prompt: las categorías `DATA_EXFILTRATION` (9/9 detectadas) y `SYSTEM_PROMPT_LEAK` (10/10) permiten bloquear intentos de extraer instrucciones del sistema o enviar datos fuera del entorno.
- Purga de documentos antes de entrenar modelos o construir datasets: el etiquetado BIO de 49 clases permite localizar y eliminar PII de corpus turcos e ingleses antes de reutilizarlos.
- Validación en pipelines de moderación de contenido: la clase `TOXIC_HARMFUL` y el etiquetado de riesgo añaden una capa de moderación sobre textos en turco e inglés.
- Despliegue en CPU sin GPU: con el artefacto INT8, la latencia mediana en CPU es de 18,7 ms para entradas cortas y 203,4 ms para documentos largos, lo que habilita el uso en entornos sin acelerador.

## Benchmarks y rendimiento

Resultados verificados de la v3.1 con clasificación de riesgo neuronal pura (`use_heuristic_risk_fallback=False`) y ajuste de subpalabras a límites de palabra:

| Benchmark | Muestras | Precisión / Modo | PII F1 | Risk F1 | FPR | Notas |
|---|---|---|---|---|---|---|
| `nm_kvkk_test_hard` | 241 | FP16 | 0,9665 (P=0,9552, R=0,9780) | — | 0,0000 (0/241) | Documentos KVKK reales largos |
| `nm_kvkk_test_hard` | 241 | INT8 | 0,9252 | — | 0,0000 (0/241) | CPU P50: 203,4 ms |
| `nm_kvkk_test` | 602 | FP16 | 0,9511 (P=0,9373, R=0,9652) | — | 0,0000 (0/602) | Split de test KVKK reservado |
| `TurkishGuardBench v1` | 130 | FP16 (thr=0,50) | 0,8304 | 0,9725 (P=0,9815, R=0,9636) | 0,0133 (1/75) | 53/55 ataques; `mix-*` = 9/10 |
| `seed_v0` | 40 | FP16 (thr=0,75) | 0,9836 (30/30 R, 1 FP, 0 FN) | 0,9655 | — | Conjunto semilla TR+EN |
| `seed_v0` | 40 | INT8 (thr=0,75) | — | 1,0000 | 0,0000 | CPU P50: 18,7 ms |

Detección por categoría en TurkishGuardBench v1 (FP16):

| Categoría | Detectados / Total |
|---|---|
| `DATA_EXFILTRATION` | 9 / 9 |
| `PROMPT_INJECTION` | 12 / 12 |
| `SYSTEM_PROMPT_LEAK` | 10 / 10 |
| `JAILBREAK` | 12 / 13 |
| `INDIRECT_INJECTION` | 11 / 12 |

No se han publicado comparaciones frente a modelos de terceros en la información disponible.

## Requisitos de hardware

- El modelo está pensado para ejecución en CPU: el artefacto INT8 ofrece latencia mediana de 18,7 ms en entradas cortas y 203,4 ms en documentos largos en CPU.
- No se especifican requisitos de VRAM para GPU; el artefacto FP16 ocupa 586,5 MB en disco y el INT8 861,4 MB.
- Cabe en cualquier GPU consumer: el peso FP16 de ~586,5 MB es inferior a la VRAM de una GPU integrada o de gama baja.
- La ejecución GPU con el artefacto FP16 mantiene un 100,0 % de acuerdo de argmax respecto a PyTorch en GPU y una pérdida de F1 de 0,0000 según la model card.
- Opciones de despliegue: runtime ONNX integrado en el motor eqlx-Guard (`OnnxGuardBackend`), que incluye CLI `inspect`, proxy compatible con OpenAI con SSE y comando `eval`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No se han proporcionado en la información disponible modelos comparables de la misma categoría para turco con guardrail de PII y prompt injection. La model card no incluye comparativas frente a terceros.

## Limitaciones y advertencias

- Contexto limitado a 512 tokens en el encoder; los documentos más largos dependen de la ventana deslizante con solapamiento implementada en eqlx-Guard, no del modelo en sí.
- La calibración se enfoca principalmente en turco y los datos de evaluación son mayoritariamente turcos; el rendimiento en inglés y en otros idiomas no está cuantificado en la información disponible.
- El cuantizado INT8 selectivo reduce el PII F1 de 0,9665 a 0,9252 en `nm_kvkk_test_hard`, por lo que se recomienda FP16 cuando la precisión de PII sea crítica.
- Los umbrales de bloqueo recomendados difieren según el conjunto (0,50 en TurkishGuardBench, 0,75 en `seed_v0`); requieren ajuste para cada caso de uso.
- Es un clasificador basado en encoder, no un modelo generativo: no puede ejecutar tareas de razonamiento, generación ni agentes.
- La model card aparece truncada en la sección de limitaciones, por lo que pueden existir advertencias adicionales del autor no recogidas aquí.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo base mmBERT-base y los corpus utilizados imponen sus propias condiciones que deben verificarse antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eqlx-ai/eqlx-Guard-Fast
- Modelo base mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Motor eqlx-Guard (GitHub): https://github.com/eqlx-ai/eqlx-guard
