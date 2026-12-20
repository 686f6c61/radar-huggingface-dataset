# EEU/EEU-AIGC-Detector-mmBERT-v1

## Resumen

EEU-AIGC-Detector-mmBERT-v1 es un clasificador de texto en tres clases (`human`, `ai_generated`, `ai_revised`) desarrollado por EEU y afinado a partir de `jhu-clsp/mmBERT-base`. Su tarea es distinguir texto escrito por personas de texto generado por IA y, de forma diferenciada, de texto humano revisado, pulido o parafraseado por IA. Está entrenado para chino e inglés (etiquetado como multilingüe) y se publica con 307.532.547 parámetros totales, ventana de 512 tokens y pesos en formato safetensors.

El modelo resulta relevante porque aborda un problema práctico de moderación y verificación de contenido: la detección de texto AIGC en escenarios reales, incluidos generadores no vistos durante el entrenamiento, dominios fuera de distribución, ataques adversarios (homoglifos, espacios de ancho cero, traducción inversa) y "humanizadores" comerciales. Además, incorpora calibración explícita con umbrales a 1 % y 0,1 % de FPR, lo que permite fijar tasas de falsos positivos controladas en producción.

La model card reporta métricas muy altas en validación y test internos (AUROC 0,9995 y 0,9991) y mantiene rendimiento sólido en OOD de generadores no vistos (AUROC 0,9971), aunque cae de forma notable en diálogo corto en chino y en texto pasado por humanizadores comerciales. Es un modelo de clasificación, no generativo, pensado para integrarse en pipelines de detección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (base: `jhu-clsp/mmBERT-base`) |
| Parametros totales | 307.532.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max_length = 512`) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión completa; la etiqueta "ternary" se refiere a la tarea de 3 clases, no a cuantización) |
| Idiomas soportados | chino (zh), inglés (en), multilingüe |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde `jhu-clsp/mmBERT-base` y adaptado como cabeza de clasificación de secuencias con tres etiquetas: `human` (0), `ai_generated` (1) y `ai_revised` (2). La decisión binaria se obtiene como `P(non_human) = 1 - softmax(logits / T)[0]`, con temperatura de calibración `T` ajustada sobre validación (`T = 0.6231` en el protocolo primario y `T = 0.7224` en el combinado). Se publican umbrales calibrados a 1 % y 0,1 % de FPR (`thr@1%FPR = 0.18074` y `thr@0.1%FPR = 0.9734` en el protocolo primario).

El entrenamiento se realizó sobre el conjunto `aigc-v0.1` (v3.1.1) más datos de aumento de Hugging Face sometidos a un proceso de "lavado" para evitar fuga de datos, con `n = 78.635` muestras de entrenamiento, 1 época, tasa de aprendizaje `5e-05` y `label_smoothing = 0.03`. El conjunto base de 56.694 filas ternarias proviene de fuentes como `WUJUNCHAO/DetectRL-X`, `anyangsong/MAGA` / `MAGA-cn`, `WUJUNCHAO/DetectRL-X-Ternary`, `OpAI-Bench1/OpAI-Bench` y `jialinyyzz/humanizer-data`. La model card menciona una auditoría de cero fuga con 0 solapamiento SHA-256 y 0 solapamiento de huellas normalizadas frente a los splits de evaluación, con la salvedad de que `coai/ai-text-detection-training` aporta resúmenes de arXiv parafraseados en el dominio académico OOD.

## Capacidades

- Clasificación de texto en tres clases: humano, generado por IA y revisado/parafraseado por IA.
- Detección binaria de texto no humano con probabilidad calibrada y umbrales ajustables por tasa de falsos positivos (1 % y 0,1 %).
- Soporte bilingüe chino-inglés y etiquetado multilingüe.
- Robustez evaluada frente a ataques adversarios de superficie (homoglifos, espacios de ancho cero, manipulación de espacios y puntuación) y neuronales (traducción inversa, parafraseo con decoder).
- Evaluación específica frente a generadores frontera de 2026 y frente a humanizadores comerciales.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.

## Casos de uso

- Moderación de contenido en plataformas educativas: el clasificador permite marcar trabajos o ensayos con probabilidad de generación por IA usando el umbral calibrado a 1 % de FPR, reduciendo falsos positivos sobre texto humano legítimo (FPR reportado de 0,0710 a 0,5 en el split ESL).
- Control de calidad en medios y editoriales: distingue entre texto íntegramente generado y texto humano retocado por IA (`ai_revised`), lo que permite aplicar políticas editoriales diferenciadas en lugar de un simple veto binario.
- Detección en pipelines de contenido generado por usuarios: con 512 tokens de contexto y modelo de 307 M de parámetros, puede ejecutarse en CPU o GPU modesta para filtrar comentarios, reseñas y publicaciones antes de su publicación.
- Verificación de originalidad en entornos académicos bilingües (chino-inglés): útil para detectar resúmenes o secciones parafraseadas por modelos como DeepSeek-V3 o GPT-5.6, con AUROC de 0,9977 y 0,9980 en los splits OOD de revisión por IA reportados.
- Auditoría de proveedores de "humanización" de texto: la model card incluye métricas específicas frente a CleverHumanizer, Rephrasy, StealthGPT, UndetectableGPT, WalterWrites y WriteHuman, lo que permite dimensionar el riesgo residual de evasión en un flujo de compliance.
- Filtrado previo en datasets de entrenamiento: integrar el detector como etapa de limpieza para retirar muestras generadas por IA antes de entrenar otros modelos, aprovechando su capacidad de generalizar a generadores no vistos (AUROC 0,9971 en OOD Unseen Generators).
- Monitorización de tráfico en foros o comunidades: clasificación por lotes con umbrales a 0,1 % de FPR para alertas de alta confianza y revisión humana posterior.

## Benchmarks y rendimiento

| Split | n | Baseline AUROC | Model AUROC | Baseline TPR@1%FPR | Model TPR@1%FPR | Bin Macro-F1@0.5 | Ternary Macro-F1 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| ID Val (0/1) | 5592 | 0,9891 | 0,9995 | 0,8802 | 0,9964 | 0,9952 | 0,6639 |
| ID Test (0/1) | 5578 | 0,9885 | 0,9991 | 0,8688 | 0,9932 | 0,9916 | 0,6613 |
| OOD Unseen Generators (0/1) | 6400 | 0,9773 | 0,9971 | 0,7622 | 0,9794 | 0,9842 | 0,6544 |
| OOD Unseen Domains (0/1) | 6840 | 0,9680 | 0,9952 | 0,5921 | 0,9462 | 0,9748 | 0,6287 |
| Adversarial (surface+neural, 0/1) | 2292 | 0,9703 | 0,9711 | 0,7522 | 0,9023 | 0,9445 | 0,6073 |
| 2026 Frontier OOD (0/1) | 987 | 0,8152 | 0,9388 | 0,3948 | 0,7110 | 0,7642 | 0,3739 |
| 2026 ZH Short Dialogue (0/1) | 442 | 0,5645 | 0,4221 | 0,0136 | 0,0000 | 0,3816 | 0,3816 |
| 2026 Commercial Humanizer (0/1) | 633 | 0,6950 | 0,6525 | 0,1805 | 0,1639 | 0,4312 | 0,2516 |
| 2026 ESL Control (0/1) | 700 | 0,9054 | 0,9884 | 0,3750 | 0,8929 | 0,6855 | 0,4710 |
| 2026 ESL Length-Matched 1:1 (0/1) | 112 | 0,9251 | 0,9853 | 0,5000 | 0,8750 | 0,8916 | 0,4790 |
| AI-Revised Val (0/2) | 1848 | 0,9342 | 0,9956 | 0,5087 | 0,9470 | 0,9588 | 0,6384 |
| AI-Revised Test (0/2) | 2128 | 0,9484 | 0,9947 | 0,6100 | 0,9088 | 0,9577 | 0,6383 |
| AI-Revised OOD DeepSeek-V3 (0/2) | 1440 | 0,8922 | 0,9977 | 0,3236 | 0,9597 | 0,9722 | 0,6445 |
| AI-Revised OOD Acad/Novel (0/2) | 1500 | 0,8153 | 0,9527 | 0,1747 | 0,3293 | 0,8893 | 0,5895 |
| AI-Revised OOD Reports (0/2) | 386 | 0,9129 | 0,9586 | 0,3886 | 0,6269 | 0,8661 | 0,8661 |
| AI-Revised OOD GPT-5.6-Luna (0/2) | 1200 | 0,9593 | 0,9980 | 0,5933 | 0,9850 | 0,9833 | 0,9833 |
| AI-Revised OOD Qwen3-8B (0/2) | 94 | 0,9212 | 0,9823 | 0,4681 | 0,8936 | 0,9361 | 0,6235 |

Diagnósticos adicionales reportados en la model card:

- FPR en texto académico de hablantes no nativos (ESL): `FPR@0.5 = 0,0710` y `FPR@val1%thr = 0,1148`; en el split emparejado por longitud, `0,1111` y `0,1667`.
- Recall adversarial a 0,5: traducción inversa `0,74`, parafraseo con decoder `0,9725`, homoglifos `1,0`, puntuación zh-en `1,0`, espacios `1,0`, ancho cero `1,0`.
- Recall frente a humanizadores comerciales a 0,5: CleverHumanizer `0,2125`, Rephrasy `0,2833`, StealthGPT `0,22`, UndetectableGPT `0,05`, WalterWrites `0,2667`, WriteHuman `0,1`, UndetectableAI `0,0` (n=1).
- Tamarillo 2026 AI-Only Clean → Humanized: Qwen3-8B `0,9994 → 0,9962` (caída 0,0032); Phi-4-mini-instruct `1,0 → 0,9966` (caída 0,0034).
- Texto largo en chino 2026: Claude Sonnet `0,6765`, GLM-5.3 `0,6765`, GPT-5.6 Luna `0,9429` (recall a 0,5); caída por humanización en pares: `0,8571 → 0,6571` (caída 0,2).

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 1,2 GB solo de pesos (307,5 M de parámetros); en fp16/bf16, unos 615 MB; con cuantización a 8 bits, del orden de 300 MB. El tamaño del repositorio es de 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16 en lotes pequeños; A100, H100, L40S o RTX 4090 para procesamiento por lotes de alto rendimiento.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU con cuantización a 8 bits.
- Opciones de despliegue: inferencia directa con `transformers` y `safetensors`; exportación a ONNX para `onnxruntime`; conversión a GGUF para `llama.cpp` u Ollama; despliegue como servicio con TGI o vLLM (aunque el modelo es encoder y no un LLM generativo, ambos sirven clasificación).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EEU-AIGC-Detector-mmBERT-v1 | 307,5 M | 512 | Clasificación AIGC 3 clases (zh/en) | other | Hugging Face |
| `jhu-clsp/mmBERT-base` | no disponible | no disponible | Encoder multilingüe base | no disponible | Hugging Face |
| Baseline TF-IDF v3.1.1 (referido en la model card) | no disponible (basado en TF-IDF) | no disponible | Detección binaria AIGC | no disponible | no disponible |

La model card compara el modelo con un baseline TF-IDF v3.1.1 en todos los splits; el detector supera al baseline en AUROC y TPR@1%FPR en prácticamente todos los conjuntos, salvo en diálogo corto en chino y en humanizadores comerciales, donde ambos caen. No se han encontrado en la información disponible comparativas frente a otros detectores publicados como RoFT, GPTZero o detectores basados en perplexity.

## Limitaciones y advertencias

- Sesgo y falsos positivos en texto de hablantes no nativos: la model card reporta FPR de 0,0710 a umbral 0,5 y de 0,1148 con el umbral calibrado a 1 % de FPR en el split ESL; el split emparejado por longitud sube a 0,1667. Riesgo real de marcar como IA textos de estudiantes o autores no nativos.
- Caída severa en diálogo corto en chino 2026: AUROC 0,4221 y TPR@1%FPR 0,0000, por debajo del azar. No es fiable para mensajes breves en chino.
- Vulnerabilidad frente a humanizadores comerciales: recall a 0,5 entre 0,05 y 0,28 en la mayoría de herramientas evaluadas. Un texto generado y posteriormente humanizado puede pasar sin detección.
- Dependencia del dominio: en texto revisado por IA en dominios académicos o de novela, el TPR@1%FPR baja a 0,3293; en informes, a 0,6269.
- Longitud máxima de 512 tokens: textos más largos deben trocearse, lo que puede degradar la precisión en documentos extensos.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en entradas fuera de distribución o con formato atípico.
- Licencia "other": las condiciones exactas de uso comercial no están detalladas en la información disponible; es necesario consultar el archivo de licencia del repositorio antes de desplegar en producción.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta, sin historial de uso comunitario que permita validar su comportamiento fuera de las evaluaciones del autor.
- La etiqueta "ternary" en los tags puede malinterpretarse como cuantización ternaria; en realidad describe la tarea de tres clases.

## Enlaces

- Hugging Face: https://huggingface.co/EEU/EEU-AIGC-Detector-mmBERT-v1
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Datasets referidos en la model card: `WUJUNCHAO/DetectRL-X`, `anyangsong/MAGA`, `anyangsong/MAGA-cn`, `WUJUNCHAO/DetectRL-X-Ternary`, `OpAI-Bench1/OpAI-Bench`, `jialinyyzz/humanizer-data`, `coai/ai-text-detection-training` (todos en Hugging Face)
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
