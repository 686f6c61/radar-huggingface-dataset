# ibrahima2222/mmbert-zeroshot-nli-base

## Resumen
mmbert-zeroshot-nli-base es un modelo de clasificación zero-shot y de inferencia de lenguaje natural (NLI) construido por el usuario ibrahima2222 sobre la base jhu-clsp/mmBERT-base. Se trata de un encoder ModernBERT multilingüe de 307,5 millones de parámetros con 1.024 tokens de contexto útil (8.192 nativos vía RoPE) que predice una de tres relaciones entre premisa e hipótesis: entailment (0), neutral (1) o contradiction (2). Su pipeline nativo es `zero-shot-classification`, lo que permite usarlo como clasificador de texto sin entrenamiento específico por tarea.

El modelo se ha entrenado de forma conjunta con 381.865 pares NLI procedentes de MNLI, XNLI (15 idiomas), ANLI (rondas R1-R3 adversarias) y WANLI, manteniendo los splits de test estrictamente fuera del entrenamiento. Está publicado bajo licencia Apache-2.0, incluye pesos en safetensors y exportaciones ONNX en FP32 y QUInt8, y cubre 15 idiomas: árabe, búlgaro, alemán, griego, inglés, español, francés, hindi, ruso, suajili, tailandés, turco, urdu, vietnamita y chino.

Su relevancia actual radica en que ofrece una alternativa ligera, abierta y desplegable en entornos con recursos limitados (incluido transformers.js) frente a modelos multilingües más grandes como XLM-R-Large-XNLI, con buen comportamiento en NLI adversaria y de razonamiento (ANLI y WANLI), donde supera a mDeBERTa-v3-XNLI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base jhu-clsp/mmBERT-base) |
| Parámetros totales | 307.532.547 (307,5 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (ventana nativa 8.192 con RoPE) |
| Tipos de cuantización | FP32 y QUInt8 (exportaciones ONNX) |
| Idiomas soportados | 15: en, ar, bg, de, el, es, fr, hi, ru, sw, th, tr, ur, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx, model_quantized.onnx) |

## Arquitectura y entrenamiento
El modelo es un encoder tipo transformer basado en ModernBERT, inicializado desde jhu-clsp/mmBERT-base. Aunque los pesos permiten 8.192 tokens de contexto nativo mediante embeddings rotatorios (RoPE), la model card indica una ventana operativa de 1.024 tokens. La cabeza de clasificación sigue el esquema NLI estándar con tres etiquetas mapeadas como 0=entailment, 1=neutral y 2=contradiction, compatible de forma directa con `pipeline("zero-shot-classification")` de Hugging Face.

El entrenamiento conjunto utilizó 381.865 pares NLI provenientes de MNLI, ANLI (R1-R3), WANLI y XNLI en sus 15 idiomas, con todos los splits de test estrictamente reservados. La model card no detalla hiperparámetros, número de épocas, uso de RLHF/DPO ni composición exacta por idioma. Existe un modelo hermano más pequeño, ibrahima2222/mmbert-zeroshot-nli-small (140,6 M), y el código reproducible de entrenamiento se publica en github.com/ibusnowden/cookbook.

## Capacidades
- Clasificación zero-shot de texto mediante hipótesis candidatas: el modelo puntúa cada etiqueta como entailment/neutral/contradiction frente a una premisa.
- Inferencia de lenguaje natural (NLI) multilingüe en 15 idiomas.
- Detección de relaciones de contradicción, implicación y neutralidad entre pares de oraciones.
- Razonamiento NLI en casos adversarios y de razonamiento (entrenado con ANLI y WANLI).
- Clasificación de textos hasta 1.024 tokens por muestra.
- Ejecución en CPU y en navegador mediante exportaciones ONNX y transformers.js.
- No dispone de tool calling, agentes ni modo de razonamiento explícito; no es un modelo generativo.
- No dispone de capacidades de visión ni audio.

## Casos de uso
- Moderación de contenidos: clasificar afirmaciones de usuarios contra políticas de contenido como etiquetas candidatas (por ejemplo, "desinformación", "incitación al odio", "contenido legítimo") y usar la puntuación de entailment como señal de decisión.
- Enrutado de tickets de soporte: asignar cada mensaje a una categoría candidata (facturación, incidencias técnicas, cancelaciones) sin entrenar un clasificador específico, aprovechando el soporte en español, inglés, alemán, francés y otros idiomas.
- Verificación de afirmaciones en pipelines RAG: comprobar si la respuesta generada es implicada o contradicha por los fragmentos recuperados, filtrando respuestas antes de mostrarlas al usuario.
- Clasificación de reseñas y opiniones: etiquetar críticas de producto en varios idiomas (en, es, de, fr, zh) con etiquetas candidatas como "satisfacción", "queja", "devolución".
- Deduplicación semántica y detección de contradicciones en bases de conocimiento: detectar pares de documentos con afirmaciones contradictorias en corpus multilingües hasta 1.024 tokens.
- Clasificación en el navegador o en el borde: usar la exportación ONNX QUInt8 (641,1 MB) para etiquetar texto en clientes sin GPU y sin enviar datos a servidores.
- Anonimización y clasificación previa de datos en pipelines de ingesta multilingües, como filtrado de contenido sensible antes de almacenamiento.

## Benchmarks y rendimiento
La model card publica resultados en cuatro benchmarks estrictamente reservados:

| Benchmark (accuracy) | Este modelo base (307,5 M) | Ours small (140,6 M) | mDeBERTa-v3-XNLI (278,8 M) | XLM-R-Large-XNLI (559,9 M) | DeBERTa-v3-ANLI (184,4 M, EN) |
|---|---:|---:|---:|---:|---:|
| XNLI 15 idiomas test oficial (6.000) | 0,7618 | 0,7092 | 0,8143 | 0,9910 | 0,6195 |
| MNLI Mismatched (3.000) | 0,8317 | 0,8203 | 0,8720 | 0,8713 | 0,9007 |
| ANLI R1+R2+R3 (3.200) | 0,4238 | 0,4331 | 0,3125 | 0,3275 | 0,5781 |
| WANLI (3.000) | 0,6797 | 0,6693 | 0,6043 | 0,6030 | 0,6453 |
| Media macro (4 benchmarks) | 0,6742 | 0,6580 | 0,6508 | 0,6982 | 0,6859 |

Resultados por idioma en XNLI (test oficial):

| Idioma | Este modelo | mDeBERTa-v3-XNLI | XLM-R-Large-XNLI |
|---|---:|---:|---:|
| ar | 0,7500 | 0,8050 | 0,9950 |
| bg | 0,8025 | 0,8275 | 1,0000 |
| de | 0,7625 | 0,8375 | 0,9950 |
| el | 0,7600 | 0,8075 | 0,9975 |
| en | 0,8475 | 0,8900 | 1,0000 |
| es | 0,7900 | 0,8525 | 0,9975 |
| fr | 0,7700 | 0,8350 | 0,9925 |
| hi | 0,7425 | 0,7800 | 0,9900 |
| ru | 0,7775 | 0,8275 | 0,9900 |
| sw | 0,6800 | 0,7575 | 0,9800 |
| th | 0,7400 | 0,8100 | 0,9850 |
| tr | 0,7800 | 0,8450 | 0,9900 |
| ur | 0,6700 | 0,7125 | 0,9625 |
| vi | 0,7725 | 0,8150 | 1,0000 |
| zh | 0,7825 | 0,8125 | 0,9900 |

Latencia y exportaciones ONNX publicadas:

| Artefacto | Tamaño | Concordancia con PyTorch | Latencia CPU (128 tokens, 4 hilos) |
|---|---:|---:|---:|
| onnx/model.onnx (FP32) | 1.230,7 MB | 100,00 % | 114,8 ms |
| onnx/model_quantized.onnx (QUInt8) | 641,1 MB | 100,00 % | 116,23 ms |

## Requisitos de hardware
- Inferencia en FP32: pesos de aproximadamente 1,23 GB; cabe en GPU consumer con 4 GB o más (RTX 3060, RTX 4060, RTX 4090) y en CPU con unos 115 ms por muestra de 128 tokens a 4 hilos.
- Inferencia cuantizada QUInt8 ONNX: 641,1 MB, apta para entornos con poca memoria y para ejecución en navegador con transformers.js.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con 4 GB o más es suficiente. Para lotes grandes en producción se puede usar A100, H100 o L4, pero no hay datos de throughput publicados.
- Despliegue: transformers (`pipeline("zero-shot-classification")`), ONNX Runtime, transformers.js; no se documenta soporte de vLLM, TGI, Ollama ni llama.cpp (no es un modelo generativo).
- Latencia conocida: 114,8 ms (FP32) y 116,23 ms (QUInt8) por muestra de 128 tokens en CPU con 4 hilos. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | XNLI 15 idiomas | MNLI Mismatched | ANLI R1-R3 | WANLI | Licencia |
|---|---:|---|---:|---:|---:|---:|---|
| mmbert-zeroshot-nli-base | 307,5 M | 1.024 (8.192 nativos) | 0,7618 | 0,8317 | 0,4238 | 0,6797 | Apache-2.0 |
| mDeBERTa-v3-XNLI | 278,8 M | no disponible | 0,8143 | 0,8720 | 0,3125 | 0,6043 | no disponible |
| XLM-R-Large-XNLI | 559,9 M | no disponible | 0,9910 | 0,8713 | 0,3275 | 0,6030 | no disponible |
| DeBERTa-v3-ANLI (solo inglés) | 184,4 M | no disponible | 0,6195 | 0,9007 | 0,5781 | 0,6453 | no disponible |

El modelo destaca en ANLI y WANLI frente a mDeBERTa-v3-XNLI y XLM-R-Large-XNLI, pero queda por debajo de ambos en XNLI multilingüe y de DeBERTa-v3-ANLI en MNLI.

## Limitaciones y advertencias
- Rendimiento multilingüe inferior a mDeBERTa-v3-XNLI y muy inferior a XLM-R-Large-XNLI en XNLI; los idiomas de bajos recursos (suajili 0,68, urdu 0,67) son los más débiles.
- La precisión en NLI adversaria (ANLI 0,4238) es baja en términos absolutos; no es fiable como verificación estricta de hechos sin umbrales de confianza y revisión humana.
- Es un encoder de clasificación: no genera texto, no razona en varios pasos y no soporta tool calling ni agentes.
- Ventana efectiva de 1.024 tokens, pese al contexto nativo de 8.192; los documentos largos deben trocearse.
- Riesgo de alucinación no aplica directamente a la generación, pero sí de falsos positivos o negativos en la etiqueta entailment/contradiction.
- Los metadatos del Hub indican 0 descargas y 0 likes, y la model card no documenta evaluación independiente ni sesgos por idioma; conviene validar en el caso de uso concreto.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base jhu-clsp/mmBERT-base tiene su propia licencia que conviene verificar antes de producción.
- No hay datos de sesgos demográficos, de género ni culturales publicados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ibrahima2222/mmbert-zeroshot-nli-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo hermano small: https://huggingface.co/ibrahima2222/mmbert-zeroshot-nli-small
- Código de entrenamiento: https://github.com/ibusnowden/cookbook
- Dataset MNLI: https://huggingface.co/datasets/nyu-mll/multi_nli
- Dataset XNLI: https://huggingface.co/datasets/facebook/xnli
- Dataset ANLI: https://huggingface.co/datasets/facebook/anli
- Dataset WANLI: https://huggingface.co/datasets/alisawuffles/WANLI
