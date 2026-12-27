# Chargezen/Chargezen-10K-Forensics-4B-MLX-4bit

## Resumen
Chargezen-10K-Forensics-4B-MLX-4bit es un modelo de generación de texto afinado por Chargezen sobre Qwen/Qwen3.5-4B para auditar notas al pie de formularios SEC 10-K y reconciliar aritmética XBRL. El problema que ataca es concreto: los modelos base de 4B fallan al hacer aritmética decimal de subtotales en notas financieras y tienden a parafrasear cifras redondeadas inexistentes; Chargezen combina un hook determinista de hechos aritméticos XBRL con un adaptador LoRA de rango 24 y devuelve un JSON compacto con clase forense, acción de auditoría, estado de reconciliación, discrepancia en puntos básicos y resumen citando cifras verbatim. La distribución es una cuantización 4-bit (group_size = 64) del adaptador fusionado en el modelo base, convertida con mlx_lm.convert para Apple Silicon. El modelo está orientado a inferencia local sin salida de datos a la nube, con un tamaño de repositorio de 2,4 GB y una ventana de análisis acotada a párrafos de revelación en inglés estadounidense de entre 145 y 740 caracteres.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-4B, no confirmado en detalle); pesos MLX cuantizados 4-bit |
| Parametros totales | No disponible (el modelo base se denominan 4B, pero el conteo no está verificado) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit grupo 64 (MLX, group_size = 64) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (biblioteca mlx; no se publica GGUF) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B y se post-entrena con LoRA de rango 24 sobre 480 revelaciones del dataset Chargezen/SecFootnoteForensicsBench-2027, con 100 iteraciones de masked-prompt fine-tuning. El proceso se ejecuta en Apple Silicon: 5,67 minutos en un Apple M5 Pro con 14,08 GB de memoria Metal pico, reduciendo la pérdida de validación de 0,8911 a 0,0244 (-97,26%). La innovación operativa clave es el acoplamiento de hechos deterministas de XBRL etiquetados como `[COMPUTED_XBRL_ARITHMETIC_FACTS]` al prompt, de modo que el modelo no tiene que hacer la aritmética de subtotales mentalmente y puede contrastar la disclosure contra cifras precalculadas.

Los datos de origen de las revelaciones provienen de la API `companyfacts` de XBRL de la SEC (https://data.sec.gov/api/xbrl/companyfacts/), con partidas US-GAAP como Revenues, CostOfGoodsAndServicesSold, ResearchAndDevelopmentExpense, SellingGeneralAndAdministrativeExpense, OperatingIncomeLoss, NetIncomeLoss, ShareBasedCompensation, DepreciationDepletionAndAmortization y NetCashProvidedByUsedInOperatingActivities, extraídas de más de 40 registrantes públicos. El adaptador se fusionó (dequantizado) en el modelo base y luego se cuantizó a 4-bit mediante `mlx_lm.convert`, sin sanear los offsets `+1.0` de RMSNorm de MLX para mantener la semántica nativa de Apple.

## Capacidades
- Generación de texto en inglés orientada a auditoría forense de notas de Form 10-K.
- Reconciliación aritmética de subtotales frente a hechos XBRL precalculados, con cálculo de `discrepancy_bps` y umbral de ±2 bps.
- Clasificación forense en cuatro clases: `gaap_reconciled_clean`, `non_gaap_addback_inflation`, `table_to_prose_arithmetic_mismatch`, `revenue_rec_or_commitment_warning`.
- Decisión de auditoría (`audit_action`): `VERIFIED_CLEAN`, `FLAG_ANALYST_REVIEW` o `HOLD_DISCREPANCY`.
- Salida JSON compacta sujeta a esquema, con 98,33% de validez de esquema en el split de test.
- Resumen de una frase que cita cifras exactas de origen y evita inventar números fuera del texto o de los hechos computados.
- Modo de razonamiento desactivado por configuración (`enable_thinking=False` en el ejemplo de uso).
- No se reportan capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso
- Preselección de notas al pie en due diligence: el modelo audita párrafos de disclosure y devuelve un veredicto JSON con clase forense y acción, para que un analista humano priorice qué notas requieren revisión (`FLAG_ANALYST_REVIEW`) y cuáles se cierran como limpias (`VERIFIED_CLEAN`).
- Reconciliación de gastos operativos por segmentos: al comparar R&D, S&M y G&A reportados frente a sus totales, el modelo detecta discrepancias y las expresa en puntos básicos, integrándose en un pipeline que dispare alertas cuando `discrepancy_bps` supere un umbral configurable.
- Detección de inflación Non-GAAP: en presentaciones de resultados que reexpresan EBITDA o beneficios ajustados, el modelo clasifica la nota como `non_gaap_addback_inflation` y extrae la cifra GAAP de referencia.
- Triage local sin salida de datos: calendarios de pre-publicación de borradores de filings pueden procesarse íntegramente en un portátil Apple Silicon, manteniendo la confidencialidad sin enviar borradores a APIs externas.
- Control previo en pipelines de ingesta de EDGAR: como paso NBA (non-blocking audit) entre la descarga de un 10-K y el almacenamiento, cotejando el texto con los hechos XBRL recuperados de `companyfacts`.
- Detección de advertencias de reconocimiento de ingresos o compromisos contractuales: en notas de revenue recognition y obligaciones pendientes, el modelo devuelve la clase `revenue_rec_or_commitment_warning` con una frase de resumen que cita las cifras relevantes.
- Integración con un gate ONNX de derivación GAAP: emparejado con Chargezen-GAAPDrift-12M-ONNX (gate INT8 de 6,073 ms), el 4B actúa como segunda capa de verificación tras el tamiz rápido.

## Benchmarks y rendimiento
Ablación de 3 vías sobre el split de test CIK-disjoint de SecFootnoteForensicsBench-2027 (n = 60, temperatura 0,0):

| Brazo | Esquema JSON válido | Precisión exacta (forense + bps + 0 alucinaciones) | Mejora vs. Arm A (CI bootstrap 95%) | McNemar exacto p vs. Arm C |
|---|---:|---:|---:|---:|
| Arm A: Qwen3.5-4B sin afinar (solo nota) | 100,00% | 8,33% | referencia | 3,820e-11 |
| Arm B: Qwen3.5-4B sin afinar + `[COMPUTED_XBRL_ARITHMETIC_FACTS]` | 93,33% | 30,00% | +21,67% | 1,060e-04 |
| Arm C: LoRA post-entrenado + `[COMPUTED_XBRL_ARITHMETIC_FACTS]` | 98,33% | 73,33% | +65,00% [51,67%; 76,67%] | — |

Reducción de pérdida de validación durante el entrenamiento LoRA: de 0,8911 a 0,0244 (-97,26%) en 100 iteraciones sobre 480 revelaciones. No se publican MMLU, HumanEval ni GSM8K.

## Requisitos de hardware
- VRAM/memoria unificada: el tamaño del repositorio es de 2,4 GB para pesos 4-bit; el pico de memoria Metal reportado durante el entrenamiento LoRA es de 14,08 GB en un Apple M5 Pro, pero no se da un pico de inferencia explícito.
- GPU recomendadas: Apple Silicon con Metal (M5 Pro documentado; presumiblemente cualquier chip Apple con memoria unificada suficiente, sin datos de validación publicados). No hay soporte declarado para CUDA.
- Cabe en GPU de consumo: sí, en hardware Apple Silicon con memoria unificada; para NVIDIA no está verificada la compatibilidad al ser un checkpoint MLX.
- Opciones de despliegue: biblioteca `mlx_lm` (load/generate). No se publica formato GGUF, por lo que llama.cpp, Ollama o vLLM requerirían conversión no documentada.
- Latencia y throughput: no disponibles. El único dato temporal publicado es el tiempo de entrenamiento (5,67 minutos), no de inferencia.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-10K-Forensics-4B-MLX-4bit | 4B (base Qwen3.5-4B), cuantizado 4-bit | no disponible | 73,33% exacto en SecFootnoteForensicsBench-2027 (n=60) | Apache 2.0 | HF, formato MLX |
| Qwen/Qwen3.5-4B (base sin afinar) | 4B | no disponible | 8,33% sin hook; 30,00% con hook | no disponible en esta ficha | HF |
| Chargezen/Chargezen-10K-Forensics-4B-LoRA | adaptador rango 24 sobre Qwen3.5-4B | no disponible | Mismo entrenamiento que el modelo final | Apache 2.0 (según repositorio) | HF, bfloat16 |
| Chargezen-GAAPDrift-12M-ONNX | 12M | no disponible | Gate temporal de 6,073 ms INT8 (no comparable en precisión forense) | no disponible | HF, ONNX |

No se han identificado modelos de terceros directamente comparables en el material proporcionado.

## Limitaciones y advertencias
- Sesgos: no se documentan análisis de sesgo. El entrenamiento se limita a revelaciones de registrantes estadounidenses en inglés US-GAAP, lo que sesga el modelo hacia ese marco contable.
- Alucinación: el propio autor advierte que, sin el hook de hechos XBRL, el modelo base apenas alcanza el 8,33% de precisión exacta; el modelo final está diseñado para no inventar cifras fuera del texto proporcionado, pero la garantía es estadística (73,33%), no absoluta.
- Alcance restringido: solo procesa párrafos aislados de 145–740 caracteres; no cubre referencias cruzadas entre páginas de balance, conciliaciones indirectas de flujo de caja ni calculation linkbases XBRL.
- Idiomas: solo inglés. No se recomienda uso en lenguas distintas.
- Licencia: Apache 2.0 permite uso comercial, pero el autor aclara que el modelo es una herramienta de preselección para analistas y no una opinión de CPA con valor estatutario.
- Advertencia técnica: los pesos están en formato MLX específico para Apple Silicon; desplegarlos fuera de ese ecosistema requiere conversión no oficial.
- Repositorio recién creado (26 de diciembre de 2026) con 0 descargas y 0 likes; sin validación independiente externa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-10K-Forensics-4B-MLX-4bit
- Adaptador LoRA bfloat16: https://huggingface.co/Chargezen/Chargezen-10K-Forensics-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de evaluación: https://huggingface.co/datasets/Chargezen/SecFootnoteForensicsBench-2027
- Gate ONNX GAAPDrift: https://huggingface.co/Chargezen/Chargezen-GAAPDrift-12M-ONNX
- Demo en Spaces: https://huggingface.co/spaces/Chargezen/SEC-10K-Footnote-Forensics-and-XBRL-Reconciler
- API XBRL de la SEC: https://data.sec.gov/api/xbrl/companyfacts/
