# emretheus/callmedoe-pii

## Resumen

CallMeDoe PII es un modelo de clasificación de tokens (token classification) especializado en la detección y redacción de datos personales (PII) en 23 idiomas europeos, desarrollado por el usuario emretheus y publicado bajo licencia Apache 2.0. Está construido sobre Horizon-Labs/pii-redactor-small, un modelo de la familia ModernBERT (etiquetado como mmbert, es decir, multilingüe), con 140.646.156 parámetros y un tamaño de repositorio de 0,5 GB. Su propósito es identificar nombres, direcciones, teléfonos, correos, números de identificación, fechas de nacimiento y secretos antes de que un texto se entregue a un LLM como Claude, de forma que el modelo de lenguaje nunca llegue a ver los datos sensibles.

El modelo resuelve un problema concreto de privacidad y cumplimiento normativo (RGPD/DSGVO): permite enmascarar datos personales en el propio equipo del usuario, sin depender de servicios en la nube. Incluye una librería complementaria, `callmedoe`, que enmascara y desenmascara el texto y añade reglas fijas para correos, IBAN, tarjetas y números de teléfono, además de un plugin para Claude Code. Según los datos del autor, el modelo solo alcanza un F2 de 0,926 en el benchmark PIIMB (media de seis tareas, medida en caracteres), comparable a bards.ai v3 y por encima de Horizon small (0,797) y OpenAI Privacy Filter (0,662).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (mmbert, multilingüe) |
| Parametros totales | 140.646.156 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX (fichero de 141 MB para procesadores convencionales); otros tipos no disponibles |
| Idiomas soportados | 23: búlgaro, croata, checo, danés, neerlandés, inglés, estonio, finés, francés, alemán, griego, húngaro, italiano, letón, lituano, polaco, portugués, rumano, serbio, eslovaco, esloveno, español y sueco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de encoder tipo ModernBERT (denominada mmbert en la model card) orientada a clasificación de tokens, con salida al nivel de palabra o subtoken para etiquetado de entidades. Los pesos se distribuyen en safetensors y en formato ONNX optimizado para inferencia en CPU. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de ajuste con RLHF o DPO; sí lista los conjuntos de datos empleados: gretelai/synthetic_pii_finance_multilingual, nvidia/Nemotron-PII, gretelai/gretel-pii-masking-en-v1, ai4privacy/pii-masking-openpii-1m, DFKI-SLT/few-nerd, HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb.

Como innovación práctica destacable, el modelo incorpora un fichero `decide.json` con umbrales de confianza: a partir del umbral «hide» la palabra se oculta, y a partir de «ask» se oculta marcándola como dudosa. El autor indica que el plan de pruebas se redactó antes del entrenamiento y que las métricas se midieron el 27 de diciembre de 2026, lo que aporta trazabilidad metodológica. El modelo se complementa con reglas deterministas en la librería `callmedoe` para correos, IBAN, tarjetas y teléfonos, que mejoran la cobertura en esos tipos de entidad.

## Capacidades

- Detección de entidades PII: `person`, `address`, `contact` (correo y teléfono), `id` (cuentas, cliente, pasaporte y similares), `birthday` y `secret` (contraseñas, claves), siempre ocultas.
- Detección opcional, si se solicita: `place`, `company`, `date`, `link` y `trait` (profesión, salud, creencias, etc.).
- Clasificación de tokens con puntuaciones de confianza y umbrales configurables (`hide` / `ask`).
- Distinción de homónimos y falsos positivos: el modelo diferencia nombres propios de palabras comunes («Mrs. Baker» frente a «her baker»; «Frau Koch» frente a «Koch» como cocinero, y equivalentes en francés, español, neerlandés e italiano).
- Soporte multilingüe en 23 idiomas europeos en un único modelo.
- Integración con la librería `callmedoe` para enmascarado y desenmascarado reversible.
- Exportación ONNX para ejecución local en CPU.
- Compatible con `transformers` como pipeline de token-classification y con endpoints.
- Plugin y código para Claude Code (github.com/emretheus/callmedoe).

## Casos de uso

- **Pasarela de privacidad antes de un LLM**: el modelo enmascara nombres, correos, teléfonos y números de identificación en el texto del usuario antes de enviarlo a Claude u otro LLM, y la librería `callmedoe` restaura los valores originales en la respuesta («Dear Mrs. HIDDEN_PERSON_1» → «Dear Mrs. Baker»), de modo que el proveedor nunca ve datos personales.
- **Atención al cliente en entornos regulados**: en un servicio multilingüe europeo, el modelo oculta datos de clientes en transcripciones y correos antes de que se registren o se procesen analíticamente, útil para cumplir RGPD/DSGVO con 23 idiomas cubiertos por un solo modelo.
- **Redacción de documentos jurídicos**: procesado de sentencias y textos de juzgados de la UE (el benchmark PIIMB incluye este dominio) para anonimizar nombres de partes, direcciones y fechas de nacimiento antes de publicarlos o compartirlos.
- **Guardrails en pipelines de agentes**: integrado como paso previo a un agente de código o asistente basado en LLM (incluido Claude Code), el modelo evita que credenciales y secretos salgan del entorno local.
- **Cumplimiento en datos financieros y de RR. HH.**: detección de IBAN, números de cuenta, pasaportes y fechas de nacimiento en informes de nóminas o expedientes, apoyándose en las reglas fijas de la librería para los patrones numéricos.
- **Ejecución en portátil sin GPU**: con el fichero ONNX de 141 MB, el modelo procesa 500 palabras en 0,28 segundos en 4 núcleos de CPU de un Apple M1 Pro, lo que permite anonimizar localmente sin coste de GPU en máquinas de desarrollo.
- **Pseudonimización consistente**: al sustituir entidades por marcadores numerados (`HIDDEN_PERSON_1`, …), se puede mantener la coherencia entre menciones dentro de un mismo documento.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor y medidos el 27 de diciembre de 2026; la métrica F2 es sobre caracteres, media de seis tareas del benchmark PIIMB.

| Modelo | PIIMB, F2 | REDACT alemán: dejado visible / oculto sin motivo | REDACT inglés: dejado visible / oculto sin motivo |
|---|---|---|---|
| CallMeDoe, solo modelo | 0,926 | 18,4 % / 1,8 % | 21,0 % / 1,6 % |
| CallMeDoe, modelo + reglas | no ejecutado | 12,3 % / 2,6 % | 15,0 % / 2,6 % |
| bards.ai v3 | 0,926 | 22,6 % / 1,1 % | 22,8 % / 1,2 % |
| nyralabs | no ejecutado | 23,8 % / 2,5 % | 22,8 % / 3,2 % |
| Horizon small | 0,797 | 29,8 % / 1,6 % | 25,0 % / 1,8 % |
| OpenAI Privacy Filter | 0,662 (tabla pública) | 13,2 % / 6,8 % | 16,0 % / 5,9 % |

Desglose por fuente del benchmark PIIMB: Ai4Privacy inglés 0,992, Ai4Privacy otros idiomas 0,992, Gretel 0,991, textos de tribunales de la UE 0,636, Nemotron 0,957 y Privy 0,990. El autor indica que ejecutó PIIMB con el programa oficial del benchmark (versión 0.3.0).

## Requisitos de hardware

- Inferencia en CPU viable: 500 palabras en 0,28 segundos en 4 núcleos de Apple M1 Pro, lo que desplaza claramente el modelo a máquinas de desarrollo convencionales.
- Fichero ONNX de 141 MB para procesadores normales; el repositorio completo ocupa 0,5 GB.
- Con 140,6 millones de parámetros, cabe holgadamente en cualquier GPU de consumo actual con VRAM media (por ejemplo, GPUs de 8 GB o superiores); el autor no indica cifras de VRAM específicas, que consideramos no disponibles en términos medidos.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo no requiere A100/H100 y no se reportan datos de rendimiento en GPU.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), ONNX Runtime, endpoints compatibles del Hub y la librería `callmedoe` con el plugin para Claude Code. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificación de tokens.
- Latencia y throughput: 0,28 s para 500 palabras en 4 núcleos de CPU (M1 Pro); no se publican medias de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | PIIMB F2 | REDACT alemán (visible/oculto sin motivo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CallMeDoe PII | 140,6 M | 23 europeos | 0,926 | 18,4 % / 1,8 % (modelo); 12,3 % / 2,6 % (modelo + reglas) | Apache 2.0 | Hugging Face y GitHub |
| bards.ai v3 | no disponible | no disponible | 0,926 | 22,6 % / 1,1 % | no disponible | no disponible |
| Horizon-Labs/pii-redactor-small | no disponible (modelo base) | no disponible | 0,797 | 29,8 % / 1,6 % | no disponible | Hugging Face |
| OpenAI Privacy Filter | no disponible | no disponible | 0,662 | 13,2 % / 6,8 % | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de fuga de datos en las métricas REDACT: el modelo solo deja visible el 18,4 % de las entidades en alemán y el 21,0 % en inglés, y con reglas baja al 12,3 % y 15,0 %; no debe usarse como única barrera de privacidad en escenarios de alto riesgo.
- Por el otro lado, oculta sin motivo (falsos positivos) un 1,8 % en alemán y un 1,6 % en inglés como modelo solo, y un 2,6 % con reglas, lo que puede degradar la utilidad del texto anonimizado.
- Rendimiento desigual por dominio: en textos de tribunales de la UE la puntuación PIIMB cae a 0,636 frente a 0,99 en dominios como Ai4Privacy o Gretel; conviene validar con datos propios en dominios legales.
- Las métricas son automedidas por el autor y marcadas como no verificadas en el `model-index`; no consta validación independiente.
- Sesgos específicos, contexto máximo y comportamiento fuera de los 23 idiomas listados no están documentados («no disponible»).
- La licencia Apache 2.0 permite uso comercial sin restricciones de redistribución, pero no se declara nada sobre garantías ni sobre modelos terceros en los datos de entrenamiento.
- Para producción, la recomendación lógica es combinar el modelo con las reglas deterministas de `callmedoe` y con una auditoría humana en flujos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emretheus/callmedoe-pii
- Repositorio y plugin para Claude Code: https://github.com/emretheus/callmedoe
- Plan de pruebas de entrenamiento: https://github.com/emretheus/callmedoe/blob/main/training/PLAN.md
- Leaderboard de PIIMB: https://huggingface.co/spaces/piimb/pii-masking-benchmark-leaderboard
- Modelo base: Horizon-Labs/pii-redactor-small (en Hugging Face)
- Datasets citados: gretelai/synthetic_pii_finance_multilingual, nvidia/Nemotron-PII, gretelai/gretel-pii-masking-en-v1, ai4privacy/pii-masking-openpii-1m, DFKI-SLT/few-nerd, HuggingFaceFW/fineweb-2, HuggingFaceFW/fineweb
