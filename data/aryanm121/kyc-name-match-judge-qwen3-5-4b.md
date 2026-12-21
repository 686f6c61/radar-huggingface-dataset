# AryanM121/kyc-name-match-judge-qwen3.5-4b

## Resumen

KYC name-mismatch judge v3 es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por AryanM121 (Aryan Mashalkar) y entrenado con AutoScientist de Adaption. Resuelve un problema concreto del cumplimiento normativo (KYC) en India: verificar si el nombre de una persona coincide entre documentos como la tarjeta PAN (en alfabeto latino) y Aadhaar o voter ID (en devanagari), donde la similitud de cadenas falla porque "सौरव जोशी" y "Sourav Joshi" no comparten caracteres, mientras que "Seema" y "Reema" difieren en una letra siendo personas distintas.

El modelo recibe dos nombres y devuelve una decisión estructurada en JSON con una de tres categorías (SAME, NEEDS_PROOF, DIFFERENT) y un motivo tipificado (EXACT, HONORIFIC, REORDERED, SPELLING_VARIANT, SCRIPT_VARIANT, INITIALS, MISSING_PART, SURNAME_MISMATCH, GIVEN_NAME_MISMATCH, MIDDLE_NAME_MISMATCH, INITIAL_CONFLICT). Está pensado como herramienta de triaje que deriva pares a revisión humana, no como aprobador automático de identidades.

Es relevante porque demuestra que un adaptador de 170 MB sobre un modelo de 4B puede ejecutarse en la propia red del banco (9,91 GiB en fp16 o 4,57 GiB en 4-bit sobre una T4), evitando enviar nombres de clientes a APIs externas, y alcanza 98,1 de macro-F1 en el conjunto test_v1 con una tasa de falsos positivos (FAR) del 0,0 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B, checkpoint Qwen3_5ForConditionalGeneration, vision-language) con adaptador LoRA de PEFT (128 capas LoRA) |
| Parametros totales | 4B (modelo base Qwen3.5-4B); adaptador LoRA de ~170 MB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, bf16 y 4-bit NF4 (con cómputo fp16); cuantizaciones GGUF no disponibles |
| Idiomas soportados | en, hi, mr (inglés, hindi, maratí; incluye transliteración devanagari-latino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere cargar el modelo base Qwen/Qwen3.5-4B) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT, 128 capas) montado sobre Qwen/Qwen3.5-4B, cuyo checkpoint es Qwen3_5ForConditionalGeneration, un modelo vision-language. El entrenamiento se realizó con AutoScientist de Adaption sobre el dataset AryanM121/indian-kyc-name-pairs, orientado a pares de nombres indios con variantes de transliteración, honoríficos, iniciales y reordenamientos.

La innovación técnica destacable es el formato de salida restringido a JSON con decisión y motivo tipificados, que permite integrar el modelo en pipelines deterministas de cumplimiento. El autor documenta un detalle crítico de integración: cargar el checkpoint con AutoModelForCausalLM descarta silenciosamente las 128 capas LoRA, por lo que es necesario usar la clase correcta (Qwen3_5ForConditionalGeneration) para que el adaptador quede efectivamente adjunto. El autor indica que todas las capas LoRA se verifican mediante aserción en el notebook público.

## Capacidades

- Emparejamiento de nombres entre alfabetos: compara nombres en latino y en devanagari (hindi y maratí), incluyendo transliteraciones.
- Clasificación en tres clases: SAME, NEEDS_PROOF y DIFFERENT.
- Motivo tipificado en JSON: EXACT, HONORIFIC, REORDERED, SPELLING_VARIANT, SCRIPT_VARIANT (para SAME); INITIALS, MISSING_PART, SURNAME_MISMATCH (para NEEDS_PROOF); GIVEN_NAME_MISMATCH, MIDDLE_NAME_MISMATCH, INITIAL_CONFLICT (para DIFFERENT).
- Salida JSON válida en el 100 % de los casos evaluados.
- Generación de texto conversacional (pipeline text-generation) heredada del modelo base.
- Capacidades vision-language potenciales heredadas de Qwen3.5-4B, no evaluadas en esta ficha.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Triaje de onboarding bancario en India: el modelo recibe el nombre de la tarjeta PAN y el del Aadhaar o voter ID y devuelve SAME, NEEDS_PROOF o DIFFERENT con motivo; los pares NEEDS_PROOF se enrutan a un revisor humano con la documentación de soporte solicitada.
- Verificación de nombres entre formularios de cuenta y documentos de identidad: detecta variantes de transliteración (SCRIPT_VARIANT) y errores ortográficos (SPELLING_VARIANT) sin depender de similitud de cadenas, que falla entre alfabetos.
- Detección de suplantación por iniciales: distingue pares con iniciales coincidentes pero nombres completos distintos (INITIAL_CONFLICT) de variantes legítimas (INITIALS), reduciendo falsos positivos.
- Despliegue on-premise en entidades reguladas: al ejecutarse sobre una T4 con 9,91 GiB en fp16 o 4,57 GiB en 4-bit, permite procesar nombres de clientes sin salir de la red del banco, requisito habitual en normativa de protección de datos.
- Auditoría y trazabilidad de decisiones KYC: la salida JSON con motivo tipificado permite registrar la justificación de cada decisión y alimentar sistemas de cumplimiento y reporting regulatorio.
- Procesamiento por lotes de carteras históricas: con un throughput de 2,48 pares/s en fp16 y 1,81 pares/s en 4-bit NF4 a batch 8 sobre T4, puede revisarse un volumen alto de pares en una sola GPU de gama media.
- Integración en pipelines de CI/CD de reglas de cumplimiento: el formato JSON estricto y el 100 % de validez permiten tests automatizados de regresión sobre conjuntos de pares etiquetados.

## Benchmarks y rendimiento

Resultados publicados en la model card (FAR = tasa de falsos positivos, porcentaje de pares no-SAME clasificados como SAME):

| Metodo | Ejecucion | test_v1 F1 / FAR | test_v2 F1 / FAR | Cross-script F1 / FAR | JSON valido | VRAM pico | Latencia 1 par |
|---|---|---|---|---|---|---|---|
| Fuzzy clasico | CPU, bf16 | 54,3 / 11,2 % | 54,2 / 13,3 % | 16,4 / 0,0 % | n/a | n/a | n/a |
| Qwen3.5-4B sin entrenar (few-shot) | CPU, bf16 | 75,7 / 5,8 % | 72,7 / 7,1 % | 43,9 / 32,4 % | 100 % | n/a | n/a |
| Tuned 2B v1 | CPU, bf16 | 70,5 / 6,7 % | 68,5 / 8,3 % | 51,7 / 43,4 % | 100 % | n/a | n/a |
| Tuned 4B v2 | CPU, bf16 | 96,2 / 0,4 % | 95,7 / 1,2 % | 91,7 / 2,3 % | 100 % | n/a | n/a |
| Tuned 4B v3 | CPU, bf16 | 98,1 / 0,0 % | 97,9 / 1,2 % | 94,5 / 2,3 % | 100 % | n/a | n/a |
| Tuned 4B v3 | Kaggle T4, fp16 | 97,8 / 0,0 % | 97,9 / 1,2 % | 94,2 / 2,3 % | 100 % | 9,91 GiB | 1806 ms (p50) |
| Tuned 4B v3, 4-bit NF4 | Kaggle T4, NF4 + fp16 | 93,6 / 0,0 % | 94,0 / 1,7 % | 89,5 / 1,8 % | 100 % | 4,57 GiB | 2479 ms (p50) |

Throughput a batch 8 sobre T4: 2,48 pares/s en fp16 y 1,81 pares/s en 4-bit NF4. Latencia p95 para un par: 1924 ms en fp16 y 2666 ms en NF4. El autor señala que el paso a NF4 reduce la memoria a la mitad (9,91 a 4,57 GiB) a costa de unos 4 puntos de macro-F1, con la mayoría de errores adicionales en pares INITIALS clasificados como INITIAL_CONFLICT (de NEEDS_PROOF a DIFFERENT), dirección segura para KYC porque deriva a revisión manual.

## Requisitos de hardware

- VRAM para inferencia: 9,91 GiB en fp16 y 4,57 GiB en 4-bit NF4 (medido en Tesla T4).
- GPU recomendadas: una Tesla T4 (16 GB) es suficiente en ambas precisiones; el autor recomienda fp16/bf16 en una GPU de 16 GB y NF4 para hardware restringido.
- Cabe en GPU consumer: sí, en GPUs con 16 GB o más (por ejemplo, RTX 4060 Ti 16 GB, RTX 4080, RTX 4090); en GPUs de 8 GB solo cabría en 4-bit NF4 con margen ajustado.
- Opciones de despliegue: PEFT sobre transformers cargando Qwen3_5ForConditionalGeneration (no AutoModelForCausalLM, que descarta las capas LoRA); despliegue en Kaggle con notebook público; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: p50 de 1806 ms por par en fp16 y 2479 ms en NF4; p95 de 1924 ms y 2666 ms respectivamente; 2,48 pares/s (fp16) y 1,81 pares/s (NF4) a batch 8 en T4.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento KYC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KYC name-mismatch judge v3 (este) | LoRA sobre Qwen3.5-4B | 4B + adaptador 170 MB | no disponible | 98,1 macro-F1 en test_v1; FAR 0,0 % | Apache 2.0 | Hugging Face, Kaggle, GitHub |
| Qwen/Qwen3.5-4B sin entrenar (few-shot) | Modelo base | 4B | no disponible | 75,7 F1 en test_v1; FAR 5,8 % | no disponible | Hugging Face |
| Fuzzy matching clásico | Algoritmo de similitud de cadenas | n/a | n/a | 54,3 F1 en test_v1; 16,4 en cross-script | n/a | Librerías estándar |
| Tuned 2B v1 | Modelo afinado de 2B | 2B | no disponible | 70,5 F1 en test_v1; FAR 6,7 % | no disponible | no disponible |

## Limitaciones y advertencias

- Es una herramienta de triaje: no aprueba identidades por sí sola; los pares NEEDS_PROOF requieren revisión humana con documentación de soporte.
- Riesgo de alucinación: aunque el 100 % de las salidas son JSON válido, la decisión puede ser incorrecta; el autor recomienda fp16/bf16 en lugar de NF4 para minimizar errores.
- La cuantización 4-bit NF4 degrada unos 4 puntos de macro-F1 y aumenta errores en pares INITIALS, aunque en dirección conservadora (DIFFERENT en lugar de SAME).
- Alcance lingüístico limitado a inglés, hindi y maratí; no se documenta soporte de otras lenguas indias ni de otros alfabetos.
- Sesgos conocidos: no se documentan análisis de sesgo en la información disponible.
- Restricción de integración crítica: cargar con AutoModelForCausalLM descarta silenciosamente las 128 capas LoRA; es obligatorio usar Qwen3_5ForConditionalGeneration.
- Licencia Apache 2.0 en el adaptador; el autor no documenta la licencia del modelo base en la información disponible, por lo que conviene verificarla antes de uso comercial.
- Longitud de contexto no documentada; los pares de nombres son entradas cortas, pero no hay especificación oficial.
- Repositorio con 50 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AryanM121/kyc-name-match-judge-qwen3.5-4b
- Dataset en Hugging Face: https://huggingface.co/datasets/AryanM121/indian-kyc-name-pairs
- Modelo en Kaggle: https://www.kaggle.com/models/aryanmashalkar/kyc-name-match-judge
- Dataset en Kaggle: https://www.kaggle.com/datasets/aryanmashalkar/indian-kyc-name-pairs
- Notebook de verificación en T4: https://www.kaggle.com/code/aryanmashalkar/kyc-name-match-judge-verify-scores-on-t4
- Repositorio GitHub: https://github.com/AryanMashalkar/kyc-name-match-judge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
