# ilhamfp/Pasal-CrossRef-Qwen3-4B-GRPO

## Resumen

Pasal-CrossRef-Qwen3-4B-GRPO es un modelo de 4.000 millones de parámetros especializado en la extracción de referencias cruzadas y relaciones operativas entre artículos de la legislación indonesia. Lo desarrolla el autor independiente ilhamfp como componente del proyecto Pasal.id, un corpus que agrupa 226.798 normas indonesias. El modelo parte de Qwen/Qwen3-4B-Instruct-2507 y se post-entrena con el framework White Circle Halo 1.3.1 en tres etapas: SFT con LoRA, DPO con corrección de sesgo y GRPO offline con recompensas verificables.

El problema que aborda es concreto: dado un artículo legal, identificar de forma fundamentada a qué otras disposiciones deroga, modifica o remite, distinguiendo entre referencias explícitas, cadenas de enmienda y derogaciones operativas. Es relevante porque automatiza una tarea de alto valor para el sector legal indonesio, donde el volumen normativo hace inviable el seguimiento manual, y porque demuestra una metodología de post-entrenamiento con recompensas deterministas aplicada a un dominio de nicho.

Arquitectura transformer densa (familia Qwen3), contexto heredado del modelo base, licencia Apache 2.0 y soporte para indonesio e inglés. El modelo reporta un 85,73 % de exactitud exacta fundamentada en un conjunto de test posterior al corte temporal de entrenamiento, con cero auto-referencias falsas en 1.461 ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), post-entrenado con LoRA SFT + DPO + GRPO offline |
| Parametros totales | 4B (según modelo base Qwen/Qwen3-4B-Instruct-2507) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Indonesio (id), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3, inicializado desde Qwen3-4B-Instruct-2507. El post-entrenamiento se articula en tres etapas sobre el framework White Circle Halo 1.3.1. La primera es un SFT con LoRA de rango 64, 2 épocas y tasa de aprendizaje 1e-4 sobre 5.455 filas anteriores a 2024 del dataset ilhamfp/PasalCrossRef-Train-ID. La segunda es un DPO con corrección de sesgo (Zero-Skew) con LoRA de rango 32, 1 época, tasa 4e-6 y beta 0,1 sobre 690 pares balanceados. La tercera es un GRPO offline con recompensas verificables y política White Circle, con LoRA de rango 32, 1,5 épocas, tasa 1,5e-5, kl_beta 0,05, loss_type dapo y advantage_method quantile_norm, sobre 200 grupos de K=8 sin ruido, puntuados mediante un scorer.py determinista y una lista de verificación nativa de cinco políticas de fundamentación legal.

La innovación principal reside en el uso de recompensas verificables deterministas combinadas con una auditoría de políticas de fundamentación legal, lo que permite optimizar directamente la precisión de las referencias extraídas y penalizar violaciones como auto-referencias falsas o citas no verbatim. El entrenamiento acumuló 9.120 eventos entre entrenamiento y auditorías. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición completa del corpus más allá de los datasets citados.

## Capacidades

- Extracción de referencias cruzadas entre artículos de normativa indonesia, con fundamentación en el texto citado.
- Distinción de relaciones operativas: derogación, modificación, remisión y cadenas de enmienda.
- Manejo de casos difíciles tipificados: cadenas de enmienda (amend_chain), derogación operativa (operative_repeal), rangos (range) y referencias citadas en el pasal de cambio.
- Generación de citas verbatim del texto legal de referencia.
- Capacidad multilingüe limitada a indonesio e inglés.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Automatización de la consolidación normativa: el modelo puede procesar cada artículo de un corpus regulatorio y devolver las referencias a disposiciones derogadas o modificadas, reduciendo el trabajo manual de seguimiento en bases legales como Pasal.id.
- Auditoría de vigencia legal: dado un artículo, identificar qué normas posteriores lo han derogado o enmendado, útil para despachos y departamentos de compliance que necesitan verificar si una norma sigue vigente.
- Construcción de grafos de conocimiento legal: las salidas de referencias cruzadas y relaciones operativas permiten poblar un grafo dirigido de dependencias entre normas, base para sistemas de búsqueda jurídica.
- Verificación de citas en documentos legales: comprobar que las referencias citadas en un escrito corresponden a artículos existentes y con la relación declarada, gracias a la alta tasa de coincidencia exacta con el catálogo.
- Enriquecimiento de repositorios normativos abiertos: procesar lotes de regulaciones para anotar metadatos de relación, con un coste reportado de 0,0697 USD por cada 1.000 referencias válidas.
- Investigación en procesamiento de lenguaje legal: servir como base para experimentos de post-entrenamiento con recompensas verificables en dominios de nicho, dado que la metodología y los datasets están publicados.
- Despliegue en pipelines de ingesta documental: integrar el modelo en un servicio de extracción por lotes con vLLM para procesar nuevas normas a medida que se publican.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre conjuntos posteriores al corte temporal de entrenamiento (2026), con Halo 1.3.1, 3 semillas (42/43/44) y vLLM sobre H200:

| Metrica | Resultado |
|---|---|
| Grounded EM en test_gold (n=334, 301 familias legales) | 85,73 % (+56,99 pp vs base sin tocar, 28,74 %) |
| Grounded EM vs Stage-2 DPO | +0,70 pp (85,03 % del DPO) |
| Grounded EM con vLLM greedy en H200 | 86,53 % |
| Grounded EM sobre estatutos verificados en vivo con Firecrawl | 87,91 % |
| Auto-referencias falsas | 0 en 1.461 ejecuciones |
| Fallos de cita verbatim (semilla 42) | 10 -> 7 (-30,0 %) |
| hard:amend_chain | 68,42 % -> 78,95 % (+10,53 pp) |
| hard:operative_repeal | +4,17 pp |
| hard:range | +3,33 pp |
| hard:pasal_perubahan_quoted_ref | +1,67 pp |
| Violaciones de las 5 políticas White Circle en test_gold 2026 | 5,39 % (-92,3 % vs base 70,06 %; -25,0 % vs DPO 7,19 %) |
| Violaciones en dev_gold 2025 | 1,89 % (-42,9 % vs 3,30 %) |
| Reproducción sobre 226.798 obras de Pasal.id | 2.673,7 enlaces válidos/1k; 1.009,0 coincidencias exactas/1k; 242,5 enlaces de derogación o enmienda operativa/1k; 0,0 auto-referencias falsas/1k; 0,0697 USD/1k; 17,94 artículos/s |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo denso de 4B en precisión completa se requieren del orden de 8-10 GB, y menos con cuantización, pero el autor no publica cifras oficiales.
- GPU recomendadas por el autor: NVIDIA H200 con vLLM para las evaluaciones reportadas.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 12-16 GB o más, aunque no está confirmado por el autor.
- Opciones de despliegue: vLLM es el runtime utilizado en las evaluaciones; no se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: 17,94 artículos por segundo en la reproducción sobre 226.798 obras con vLLM en H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasal-CrossRef-Qwen3-4B-GRPO | 4B | No disponible | Referencias cruzadas legales (Indonesia) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Propósito general | Apache 2.0 | Hugging Face |
| Stage-2 DPO (etapa intermedia del mismo autor) | 4B | No disponible | Referencias cruzadas legales | Apache 2.0 | No publicada como modelo independiente en la información disponible |

No se dispone de información sobre otros modelos especializados en referencias cruzadas legales indonesias para una comparación más amplia.

## Limitaciones y advertencias

- El modelo está especializado en normativa indonesia; su rendimiento fuera de ese dominio o en otros idiomas distintos del indonesio y el inglés no está documentado.
- Los benchmarks reportados provienen del propio autor y no han sido validados de forma independiente.
- Riesgo de alucinación en referencias a artículos inexistentes o mal citados, aunque el autor reporta cero auto-referencias falsas en sus evaluaciones; no se documenta una tasa de error para referencias a terceros.
- El contexto máximo no está especificado, lo que dificulta planificar el procesamiento de artículos muy extensos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo se distribuye sin garantías y el autor no ofrece soporte ni compromisos de mantenimiento.
- El modelo está entrenado sobre datos anteriores a 2024 y evaluado sobre normas de 2025-2026; su comportamiento ante reformas legislativas futuras no está garantizado.
- No se documentan sesgos específicos más allá de los derivados del corpus normativo indonesio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún nula y ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilhamfp/Pasal-CrossRef-Qwen3-4B-GRPO
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de SFT: https://huggingface.co/datasets/ilhamfp/PasalCrossRef-Train-ID
- Dataset de GRPO: https://huggingface.co/datasets/ilhamfp/PasalCrossRef-GRPO-Train-ID
- Demo interactiva y explorador de 487 leyes: https://huggingface.co/spaces/ilhamfp/PasalCrossRef
- Proyecto Pasal.id: https://pasal.id
