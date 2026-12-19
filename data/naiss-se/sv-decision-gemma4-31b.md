# naiss-se/sv-decision-gemma4-31b

## Resumen

`sv-decision-gemma4-31b` es un adaptador LoRA publicado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) sobre el modelo base `google/gemma-4-31B-it`. Está especializado en la toma de decisiones administrativas en sueco: clasificación de casos en expedientes de la administración pública sueca con salida calibrada (probabilidades fiables) y capacidad de abstención conformal cuando la confianza es insuficiente.

El modelo se presenta como el "Tier-2" de una cascada de tres niveles (embedding head, Qwen3.5-4B y este Gemma-4-31B) orientada a soporte de decisiones en el sector público. Su relevancia radica en que combina un ajuste fino con pérdida conjunta de entropía cruzada y Brier para calibrar probabilidades, seguido de temperature scaling y umbral conformal, lo que permite desplegar el modelo en flujos donde la abstención controlada y la trazabilidad son requisitos regulatorios.

Según la model card, ocupa el puesto #2 global y #1 en Macro-F1 en el benchmark `SwedishDecisionBench v1` (20 modelos evaluados), con una precisión held-out del 93,55 % frente al 64,85 % del modelo base sin ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma-4-31B-it) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base de 31B; adaptador LoRA de 122,4M parámetros entrenables, 0,39 % en 410 capas `nn.Linear`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; el ejemplo de inferencia trunca el texto del caso a 5.000 caracteres |
| Tipos de cuantizacion | No disponible en la model card; el adaptador se entrenó en BF16 |
| Idiomas soportados | Sueco (`sv`) |
| Licencia | Gemma (licencia del modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA; repo de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango bajo montado sobre `google/gemma-4-31B-it`. El entrenamiento se realizó en el supercomputador Berzelius (Universidad de Linköping, financiado por la Knut and Alice Wallenberg Foundation y operado por NAISS) con LoRA en BF16, límite de 8.000 filas por agencia, 20.632 filas totales y 122,4M parámetros entrenables repartidos en 410 capas lineales de texto. La pérdida combina entropía cruzada y calibración de Brier, lo que empuja al modelo a producir distribuciones de probabilidad bien calibradas además de predicciones correctas.

Tras el ajuste se aplicó temperature scaling sobre el conjunto de desarrollo (`T = 1.35`) y se fijó un umbral de abstención conformal (`tau_97 = 0.82`) mediante split-conformal. El resultado es un clasificador de opción múltiple (letras A-J) que en un único forward pass devuelve una distribución calibrada sobre las alternativas, permitiendo decidir automáticamente o derivar a un caso humano según la confianza. El entrenamiento y la evaluación usaron datos de administración pública sueca filtrados por cumplimiento, excluyendo `jo_tillsyn`, `COURTS` y datos personales.

## Capacidades

- Clasificación de decisiones administrativas en sueco con salida de opción múltiple (letras A-J) en un único forward pass.
- Calibración de probabilidades (ECE 0,0174) apta para umbrales de confianza y abstención conformal.
- Abstención selectiva: con umbral `tau_97 = 0.82` deriva casos ambiguos a revisión humana.
- Razonamiento jurídico-administrativo en el dominio de agencias suecas (CSN, Förvaltning Nästa Steg, ÖKS, ÖNH, Skolinspektionen).
- Evaluación de contrafactuales (`WhatIf`, 91,0 % de acierto según la model card).
- Actúa como juez de recompensa calibrado (`CascadeRLJudge`) para post-entrenamiento de LLMs en sueco, con puerta de calibración `ECE <= 0.05`.
- Enrutamiento determinista en flujos agénticos: sustituye el enrutamiento JSON frágil por probabilidades calibradas.
- No se documentan capacidades de visión, audio, tool calling genérico ni generación libre de texto; el uso previsto es la clasificación estructurada.

## Casos de uso

- Soporte de decisiones en administración pública: el modelo evalúa expedientes y devuelve una alternativa con probabilidad calibrada; si la confianza queda por debajo del umbral conformal, el caso se deriva a un funcionario. Es adecuado porque la calibración y la abstención son requisitos de auditoría en el sector público.
- Triaje en cascada con abstención humana: integrado como Tier-2 en la cascada de NAISS, atiende el 6,02 % de casos más difíciles (apelaciones) y contribuye a una precisión automatizada del 96,58 % con cobertura del 97,88 % y latencia media de 111,1 ms.
- Juez de recompensa en RLVR para LLMs suecos: su ECE bajo permite usarlo como evaluador calibrado en pipelines de post-entrenamiento con una puerta de calibración obligatoria (`ECE <= 0.05`).
- Enrutamiento agéntico determinista: en lugar de pedir al modelo que emita JSON con una herramienta, se obtiene una distribución calibrada sobre rutas o acciones y se decide por umbral, reduciendo fallos de formato.
- Revisión de casos de apelación (ÖKS, ÖNH, Skolinspektionen): es el nivel escalado para los expedientes de mayor dificultad, donde el modelo base sin ajuste rinde mucho peor (64,85 % zero-shot frente a 93,55 % ajustado).
- Despliegue en infraestructura propia (on-premise): al ser un adaptador LoRA sobre un modelo abierto, puede ejecutarse sin exponer datos a APIs externas, algo exigido en expedientes con datos sensibles.
- Generación de precedentes citables: combinado con `sv-embed-saga-v2` y un kNN de precedentes, el sistema asocia casos similares (praxis) para explicar la decisión a revisores humanos.

## Benchmarks y rendimiento

Datos publicados en la model card sobre `SwedishDecisionBench v1` (conjunto held-out de 5.949 casos):

| Metrica | sv-decision-gemma4-31b | google/gemma-4-31B-it (zero-shot) |
|---|---|---|
| Precisión held-out | 93,55 % | 64,85 % |
| Expected Calibration Error (ECE) | 0,0174 | 0,2136 |
| Macro-F1 | 85,88 % | No disponible |
| Selective accuracy @ 90 % cobertura | 97,29 % | No disponible |
| WhatIf (contrafactuales) | 91,0 % | No disponible |
| SDB Score | 93,21 (#2 global, #1 Macro-F1 de 20 modelos) | No disponible |

Precisión por agencia (held-out, n = 5.949):

| CSN Studiemedel | Förvaltning Nästa Steg | ÖKS Överklagande | ÖNH Överklagande | Skolinspektionen Tillsyn |
|---|---|---|---|---|
| 95,2 % | 96,7 % | 89,6 % | 61,8 % | 88,8 % |

Resultados de la cascada completa (Tier-0 + Tier-1 + Tier-2 + abstención humana): precisión automatizada 96,58 %, cobertura 97,88 % (36,59 % Tier-0, 55,27 % Tier-1, 6,02 % Tier-2, 2,12 % abstención humana), latencia media 111,1 ms.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Al ser un adaptador LoRA sobre un modelo base de 31B, los requisitos son los del modelo base en BF16 (del orden de 62 GB de pesos más KV cache; estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamaño del base, encajan A100 80 GB, H100 80 GB o configuraciones multi-GPU con `device_map="auto"`.
- GPU de consumo: no cabe en una GPU de consumo individual en BF16; sería necesario cuantizar el modelo base, extremo no documentado en la model card.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` (`PeftModel.from_pretrained`) con `device_map="auto"`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card reporta ~650 ms para el Tier-2 en la cascada, sin detallar el hardware empleado. No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SDB v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sv-decision-gemma4-31b | Base 31B + LoRA 122,4M | No disponible | SDB 93,21; Macro-F1 85,88 %; ECE 0,0174 | Gemma | Hugging Face (adaptador PEFT) |
| sv-decision-qwen35-4b | Base 4B + LoRA (82 MB) | No disponible | 95,16 % standalone; ECE 0,0104 (Tier-1 de la cascada) | No disponible | Hugging Face (NAISS) |
| google/gemma-4-31B-it (zero-shot) | 31B | No disponible | 64,85 % precisión; ECE 0,2136 | Gemma | Hugging Face (modelo base) |

No se dispone de datos de otros modelos comparables de la misma categoría (clasificadores administrativos en sueco) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en un dominio muy acotado (decisiones administrativas suecas); su uso fuera de ese dominio no está evaluado.
- El rendimiento en ÖNH Överklagande es notablemente inferior (61,8 %) que en el resto de agencias, lo que sugiere dificultad específica en ese tipo de apelaciones.
- Riesgo de alucinación en generación libre: el uso previsto es la clasificación con salida restringida a letras; no se recomienda como generador de texto abierto.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de integrarlo en productos.
- El umbral conformal (`tau_97 = 0.82`) y la temperatura (`T = 1.35`) están calibrados para un dominio y una distribución concretos; recalibrar si cambia la población de casos.
- Solo soporta sueco; no se documenta multilingüismo.
- El adaptador requiere cargar el modelo base de 31B, con el coste de infraestructura asociado; no hay versión cuantizada publicada.
- Los datos de entrenamiento excluyen `jo_tillsyn`, `COURTS` y PII por cumplimiento, por lo que el modelo no cubre esos ámbitos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/sv-decision-gemma4-31b
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de evaluación: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Encoder de embeddings: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Modelo Tier-1 de la cascada: https://huggingface.co/naiss-se/sv-decision-qwen35-4b
- Paper técnico (PDF en el repo): `paper/paper.pdf` — *Calibrated Swedish Administrative Decision Models, Conformal Cascades, and Precedent-Augmented Retrieval*
