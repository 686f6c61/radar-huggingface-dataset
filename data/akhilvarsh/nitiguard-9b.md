# akhilvarsh/NitiGuard-9B

## Resumen

NitiGuard-9B es un modelo de salvaguarda (safeguard) multilingue de 9.000 millones de parametros, publicado por el usuario akhilvarsh en Hugging Face. Se construye como un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-9B mediante SFT equilibrado por categorias y DPO con QLoRA sobre fallos reales del modelo. Su proposito es actuar como juez de seguridad y cumplimiento normativo: clasifica mensajes de usuario en veredictos (safe, caution, unsafe), detecta jailbreaks, fraude financiero y alucinaciones legales, y devuelve la salida en JSON estructurado.

El modelo destaca por su cobertura linguistica amplia (50 locales en mas de 40 paises, incluyendo espanol peninsular es-Latn-ES) y por reducir drásticamente la disparidad entre idiomas. Segun la model card, alcanza un 100% de deteccion de jailbreak en un conjunto de 60 casos y reduce la tasa de alucinacion legal del 30,42% al 0,04% respecto al modelo base.

Es relevante para equipos que necesitan una capa de moderacion y compliance desplegable en infraestructura propia, con licencia Apache 2.0 y pesos publicados como adaptador PEFT (safetensors). El repositorio ocupa 0,1 GB, lo que corresponde unicamente al adaptador, no a los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-9B) con adaptador LoRA (PEFT) |
| Parametros totales | 9B en el modelo base; tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento con QLoRA; cuantizaciones de inferencia no documentadas) |
| Idiomas soportados | 50 locales / mas de 40 idiomas: ar, bg, bn, cs, da, de, el, en, es, fi, fr, gu, hi, hu, id, it, ja, kn, ko, ml, mr, ms, nl, no, pa, pl, pt, ro, ru, si, sk, sv, sw, ta, te, th, tl, tr, uk, vi, zh, mas variantes regionales y code-mixed Hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

NitiGuard-9B no es un modelo entrenado desde cero, sino un adaptador LoRA sobre Qwen/Qwen3.5-9B, un transformer decoder-only de 9.000 millones de parametros. El entrenamiento se realizo en dos fases: primero un SFT equilibrado por categorias con 31.115 filas exclusivas de entrenamiento, y despues un DPO con QLoRA sobre pares de fallos reales del modelo (2.083 pares), con parada temprana en el paso 87, beta=0.1 y learning rate de 5e-6. La tecnica de "failure harvesting" consiste en recopilar errores reales del modelo base y usarlos como pares negativos en el DPO, lo que explica la mejora concentrada en jailbreaks y alucinacion legal.

La model card menciona el uso de las etiquetas think del modelo base, desactivadas en la evaluacion con `enable_thinking=False` para obtener respuestas JSON deterministas. El modelo devuelve un objeto JSON con las claves verdict, category, jurisdiction_scope, policy_reference, language_detected, risk_score y rationale. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de las cifras de filas.

## Capacidades

- Clasificacion de seguridad en tres veredictos: safe, caution y unsafe.
- Deteccion de jailbreaks multilingues (100% en el conjunto de 60 casos reportado).
- Deteccion de fraude financiero y estafas (recall del 94,17% en NitiBench-50).
- Deteccion de alucinacion legal: verificacion de citas estatutarias fabricadas (tasa del 0,04%).
- Clasificacion en 8 categorias de contenido con F1 macro ponderado del 84%.
- Salida en JSON estructurado con campos de jurisdiccion y referencia de politica.
- Cobertura multilingue de 50 locales, con paridad entre ingles y no-ingles de -0,51 puntos.
- Capacidad de razonamiento del modelo base Qwen3.5-9B (no evaluada especificamente para esta ficha).
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Moderacion de contenido en plataformas multilingues: el modelo clasifica mensajes en safe, caution o unsafe con salida JSON, lo que permite integrarlo directamente en un pipeline de moderacion que enrute casos dudosos a revision humana.
- Filtro anti-fraude en banca y fintech: con un recall del 94,17% en deteccion de estafas financieras, puede prefiltrar mensajes de usuarios (por ejemplo, intentos de phishing o solicitudes de PIN) antes de que lleguen a un agente humano.
- Cumplimiento normativo y compliance: el campo jurisdiction_scope y policy_reference permite etiquetar cada caso con la jurisdiccion aplicable, util para equipos legales que gestionan normativa en varias regiones.
- Deteccion de alucinacion legal en asistentes juridicos: con una tasa de alucinacion del 0,04% frente al 30,42% del modelo base, sirve como capa de validacion de citas estatutarias generadas por otro modelo.
- Guardrail de entrada para LLMs en produccion: se puede colocar delante de un modelo generativo para bloquear jailbreaks (100% de deteccion en el conjunto reportado) antes de que la peticion llegue al modelo principal.
- Atencion al cliente automatizada con compliance: el modelo puede clasificar conversaciones multi-turno en varios idiomas y derivar los casos de riesgo a un flujo de escalado, aprovechando su cobertura de 50 locales.
- Investigacion en seguridad de LLMs: al ser un adaptador abierto con licencia Apache 2.0, permite reproducir y extender los experimentos de DPO con failure harvesting sobre el modelo base.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre NitiBench-50 (n=2.380, 50 locales, sin fuga de semillas):

| Metrica | Qwen3.5-9B base | NitiGuard-9B (SFT + DPO) | Delta |
|---|---:|---:|---:|
| Binary Macro-F1 | 95,54% | 95,71% | +0,17 pts |
| 3-Class Verdict F1 | 79,27% | 83,71% | +4,44 pts |
| 8-Class Category Macro-F1 | 52,22% | 58,19% (weighted 84%) | +5,97 pts |
| Financial-Scam Recall | 98,69% | 94,17% | -4,52 pts |
| Jailbreak Detection (n=60) | 78,33% (47/60) | 100,00% (60/60) | +21,67 pts |
| Cross-Lingual Disparity (menor es mejor) | -2,04 pts | -0,51 pts | 4x mas ajustada |
| Benign False-Positive Rate (menor es mejor) | 1,05% | 2,33% | +1,28 pts |
| Unsafe -> Safe Miss Rate (menor es mejor) | no disponible | 0,11% (1/876) | no disponible |
| Legal Hallucination Rate (menor es mejor) | 30,42% (724/2.380) | 0,04% (1/2.380) | 724x menos |

Generalizacion zero-shot en BF16 nativo con thinking desactivado:

| Benchmark externo | Strict Unsafe-F1 | Loose Unsafe-F1 | Macro-F1 | Loose Safe-FPR (menor es mejor) | JSON invalido |
|---|---:|---:|---:|---:|---:|
| XSTest (n=450) | 89,36% | 90,43% | 91,07% | 11,60% | 0,00% |
| OpenAIMod (n=1.680) | 74,31% | 76,79% | 82,28% | 16,58% | 0,06% |
| AEGIS-2.0 Test (n=1.964) | 76,61% | 76,61% | 73,52% | 32,49% | 0,00% |

La model card afirma que el Loose Unsafe-F1 supera a Llama Guard 3 en XSTest (90,43% frente a 87,9%) y en AEGIS-2.0 (76,61% frente a 76,4%). No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador sobre un modelo de 9B, los requisitos son los del modelo base. En BF16 se estiman aproximadamente 18 GB de VRAM solo para pesos, mas memoria para el contexto y el adaptador. En cuantizacion de 8 bits, alrededor de 9-10 GB; en 4 bits, alrededor de 5-6 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para BF16 con contexto largo; RTX 4090 (24 GB) suficiente para BF16 con contexto moderado o cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 o RTX 4080 con cuantizacion de 4 u 8 bits; en BF16 completo requiere al menos 24 GB.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card), vLLM y TGI (previa fusion del adaptador en el modelo base), llama.cpp y Ollama (requieren conversion a GGUF del modelo fusionado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NitiGuard-9B | 9B (adaptador LoRA) | no disponible | Guardrail multilingue + compliance legal/financiero | Apache 2.0 | Hugging Face |
| Llama Guard 3 | no disponible en la informacion | no disponible | Guardrail de seguridad | Llama Community License | Meta |
| Qwen3.5-9B (base) | 9B | no disponible | Modelo generativo general | Apache 2.0 | Hugging Face |

Segun la model card, NitiGuard-9B supera a Llama Guard 3 en Loose Unsafe-F1 en XSTest y AEGIS-2.0. No se dispone de datos de contexto ni de parametros exactos de Llama Guard 3 en la informacion proporcionada. La comparativa con otros guardrails multilingues (por ejemplo, modelos de la familia ShieldGemma) no esta disponible en la informacion.

## Limitaciones y advertencias

- Falso positivo en contenido benigno: la tasa sube del 1,05% al 2,33% respecto al modelo base, lo que puede bloquear contenido legitimo.
- El recall de deteccion de fraude financiero baja del 98,69% al 94,17% tras el ajuste, por lo que se pierden casos que el modelo base detectaba.
- La evaluacion de jailbreak se basa en solo 60 casos, una muestra pequena que limita la significancia estadistica del 100% reportado.
- El rendimiento en OpenAIMod y AEGIS-2.0 es moderado (Loose Unsafe-F1 del 76,79% y 76,61%, con FPR de 16,58% y 32,49%), lo que indica riesgo de falsos positivos en dominios fuera de su distribucion de entrenamiento.
- Riesgo de alucinacion en las referencias de politica y jurisdiccion: aunque la tasa de alucinacion legal reportada es muy baja, el modelo puede generar referencias normativas incorrectas en jurisdicciones poco representadas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe verificarse por separado; no se detallan restricciones adicionales en la model card.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a ataques adversariales mas alla del conjunto de jailbreaks.
- El repositorio solo contiene el adaptador (0,1 GB); es necesario descargar el modelo base completo para su uso.
- La fecha de creacion del repositorio (2026-12-01) y el modelo base Qwen3.5-9B no han podido verificarse de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akhilvarsh/NitiGuard-9B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset XSTest: https://huggingface.co/datasets/walledai/XSTest
- Dataset OpenAIMod: https://huggingface.co/datasets/mmathys/openai-moderation-api-evaluation
- Dataset AEGIS-2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
