# Chargezen/Chargezen-10K-Forensics-4B-LoRA

## Resumen

Chargezen-10K-Forensics-4B-LoRA es un adaptador LoRA de rango 24 entrenado sobre el modelo base Qwen/Qwen3.5-4B para auditar notas al pie de formularios SEC 10-K en inglés. Lo desarrolla Chargezen y resuelve un problema concreto: cuando un modelo de 4B sin adaptar debe verificar aritmética decimal de notas contables (subtotales, discrepancias en puntos básicos o `discrepancy_bps`), comete errores de cálculo y parafrasea cifras redondeadas que no aparecen en el filing. La propuesta combina un hook determinista de aritmética XBRL (`[COMPUTED_XBRL_ARITHMETIC_FACTS]`) con post-entrenamiento LoRA.

Según la model card, el adaptador eleva la precisión exacta de auditoría forense con cero alucinaciones en un split de test disjunto por CIK (`n = 60` disclosures) del 8,33 % del base sin adaptar y el 30,00 % del base con hook aritmético hasta el 73,33 % (McNemar exacto `p = 3.820e-11` frente al base; `p = 1.060e-04` frente al base con hook). El entrenamiento se realizó en 100 iteraciones sobre 480 disclosures, con una reducción de la pérdida de validación de 0,8911 a 0,0244 en 5,67 minutos sobre un Apple M5 Pro (14,08 GB de memoria Metal pico).

El repositorio publica pesos PEFT en `bfloat16` (`adapter_model.safetensors`, 5,70 MB) y pesos nativos `mlx_lm` en `mlx/adapters.safetensors`, verificados con una diferencia máxima de delta lineal de 0,00e+00 (< 1e-5) en 15 módulos adaptados. Está pensado como pre-cribado local para analistas financieros, sin salida de datos a APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, rango 24) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible para el adaptador (tamaño de fichero 5,70 MB); modelo base de 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat16` en PEFT; variante MLX 4-bit en repositorio separado; GGUF Q4_K_M en repositorio separado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT en raíz y `mlx/adapters.safetensors`) |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | text-generation |
| Dataset de evaluacion | Chargezen/SecFootnoteForensicsBench-2027 |
| Modulos adaptados | 15 (`down_proj, gate_proj, in_proj_a, in_proj_b, in_proj_qkv, in_proj_z, k_proj, o_proj, out_proj, q_proj, up_proj, v_proj`) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 24 aplicado sobre `Qwen/Qwen3.5-4B`, que actúa como modelo base de 4B parámetros; la model card no detalla la arquitectura interna del base (tipo de atención, número de capas o dimensión oculta), por lo que esos datos figuran como no disponibles. El entrenamiento se realizó con 100 iteraciones de LoRA con enmascarado de prompt (masked-prompt LoRA fine-tuning) sobre 480 disclosures, y la pérdida de validación pasó de 0,8911 a 0,0244 (-97,26 %) en 5,67 minutos en un Apple M5 Pro con 14,08 GB de memoria Metal pico. No se menciona el uso de RLHF ni DPO.

El dato de entrenamiento y evaluación procede de fuentes públicas: la API `companyfacts` de XBRL de la SEC EDGAR (dominio público de EE. UU.), con partidas US-GAAP (`Revenues`, `CostOfGoodsAndServicesSold`, `ResearchAndDevelopmentExpense`, `SellingGeneralAndAdministrativeExpense`, `OperatingIncomeLoss`, `NetIncomeLoss`, `ShareBasedCompensation`, `DepreciationDepletionAndAmortization`, `NetCashProvidedByUsedInOperatingActivities`) de más de 40 registrantes públicos; y párrafos de notas financieras del Item 8 de formularios 10-K reales extraídos de `TeraflopAI/SEC-EDGAR` (Apache-2.0 / dominio público, publicado por Datamule, Teraflop AI y Eventual). La innovación técnica destacada es la combinación de un hook determinista de verificación aritmética de subtotales XBRL con el adaptador LoRA, de modo que el modelo no tenga que calcular decimales token a token. El adaptador y los pesos MLX son equivalentes con una diferencia máxima de 0,00e+00 (< 1e-5) en los 15 módulos adaptados.

## Capacidades

- Auditoría forense de notas al pie de formularios SEC 10-K en inglés, con clasificación de `forensic_class`, `audit_action`, `arithmetic_reconciled` y `discrepancy_bps` (tolerancia de ±2 bps).
- Conciliación aritmética de subtotales XBRL a partir de los hechos computados que se le suministran en `[COMPUTED_XBRL_ARITHMETIC_FACTS]`.
- Calibración de umbrales de acción de auditoría: distinción entre `FLAG_ANALYST_REVIEW` y `HOLD_DISCREPANCY`.
- Cita literal de cifras presentes en el texto de entrada, con instrucción explícita de no inventar números fuera del texto y de los hechos computados.
- Generación de salida con esquema JSON, con una validez de esquema del 98,33 % en el split de test.
- Generación de texto en inglés como tarea de pipeline (`text-generation`).
- Despliegue en dos ecosistemas: PyTorch/PEFT (servidor) y Apple MLX (Mac con Apple Silicon), más conversión GGUF para Ollama.
- No se documentan capacidades de visión, audio, tool calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Pre-cribado de notas al pie antes de un filing: el analista pasa el párrafo de la nota y los hechos XBRL calculados y obtiene una clasificación forense y una discrepancia en bps, lo que permite priorizar qué disclosures revisar manualmente.
- Verificación de subtotales en un pipeline de contabilidad: el hook determinista calcula los hechos y el LoRA decide si la discrepancia excede el umbral de 2 bps, evitando errores de división de decimales típicos de un 4B sin adaptar.
- Auditoría en local sin salida de datos: al ejecutarse sobre pesos de 5,70 MB más el base de 4B, un analista puede procesar borradores pre-filing en un portátil sin enviar documentos a APIs externas.
- Triaje de cartera de registrantes: con la API `companyfacts` de la SEC como fuente, se pueden procesar notas de decenas de emisores y clasificar discrepancias de forma reproducible con temperatura 0,0.
- Control de calidad de extracciones XBRL: detectar párrafos donde el texto del filing no concilia con los hechos reportados en XBRL y generar una alerta de revisión.
- Filtro previo en herramientas de análisis financiero: combinar el adaptador con la puerta ONNX `Chargezen-GAAPDrift-12M-ONNX` (6,073 ms en INT8) para descartar drift contable antes de la auditoría de notas.
- Integración en flujos con validación de esquema: la salida JSON (98,33 % válida) permite encadenar el resultado a sistemas de ticketing o revisión sin post-procesado manual.
- Demostración en navegador sin salida de red: la Space `SEC-10K-Footnote-Forensics-and-XBRL-Reconciler` permite probar el flujo completo de notas y reconciliación XBRL.

## Benchmarks y rendimiento

Ablación de tres brazos sobre el split de test disjunto por CIK de `Chargezen/SecFootnoteForensicsBench-2027` (`n = 60`, temperatura 0,0), según la model card:

| Brazo | Esquema JSON válido | Precisión exacta (forense + bps + 0 alucinaciones) | Mejora vs. brazo A (IC bootstrap 95 %) | McNemar exacto p vs. brazo C |
|---|---:|---:|---:|---:|
| Brazo A: Qwen3.5-4B sin adaptar (solo nota) | 100,00 % | 8,33 % | línea base | 3,820e-11 |
| Brazo B: Qwen3.5-4B sin adaptar + `[COMPUTED_XBRL_ARITHMETIC_FACTS]` | 93,33 % | 30,00 % | +21,67 % | 1,060e-04 |
| Brazo C: LoRA post-entrenado + `[COMPUTED_XBRL_ARITHMETIC_FACTS]` | 98,33 % | 73,33 % | +65,00 % ([+51,67 %, +76,67 %]) | — |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador LoRA pesa 5,70 MB además del modelo base de 4B. Como referencia, el entrenamiento consumió 14,08 GB de memoria Metal pico en un Apple M5 Pro.
- GPU recomendadas: no disponibles de forma explícita; el flujo PEFT con `torch_dtype=torch.bfloat16` y `device_map="auto"` está documentado para cargar sobre el base de 4B.
- Consumer GPU: el repositorio ofrece pesos MLX 4-bit (`Chargezen-10K-Forensics-4B-MLX-4bit`) para Apple Silicon y GGUF `Q4_K_M` para Ollama, orientados a equipos de consumo; el modelo base de 4B en 4 bits debería caber en GPU de consumo contemporáneas, aunque la model card no aporta cifras concretas.
- Opciones de despliegue: PEFT + Transformers (PyTorch), `mlx_lm` en Apple Silicon, Ollama (`ollama run hf.co/Chargezen/Chargezen-10K-Forensics-4B-GGUF:Q4_K_M`) y la puerta ONNX complementaria `Chargezen-GAAPDrift-12M-ONNX` (6,073 ms en INT8).
- Latencia y throughput: no disponibles para inferencia del adaptador; solo se documenta el tiempo de entrenamiento (5,67 minutos para 100 iteraciones) y la latencia de la puerta ONNX (6,073 ms).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión forense (benchmark propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-10K-Forensics-4B-LoRA + Qwen3.5-4B | 4B base + LoRA rango 24 | no disponible | 73,33 % (n = 60) | Apache-2.0 | PEFT safetensors, MLX 4-bit, GGUF Q4_K_M |
| Qwen/Qwen3.5-4B sin adaptar (brazo A) | 4B | no disponible | 8,33 % | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B + hook aritmético (brazo B) | 4B | no disponible | 30,00 % | no disponible | Hugging Face |
| Chargezen-GAAPDrift-12M-ONNX | no disponible | no disponible | no disponible (puerta ONNX de 6,073 ms INT8) | no disponible | Hugging Face |

La model card no proporciona comparaciones con otros modelos de auditoría financiera de terceros; los únicos puntos de comparación son las ablaciones internas del propio benchmark.

## Limitaciones y advertencias

- Alcance restringido a notas al pie de en inglés de formularios 10-K de EE. UU. con estándares US GAAP/Non-GAAP, en párrafos de 145 a 740 caracteres.
- No cubre auditorías reales que requieran cruzar balances multi-página, puentes indirectos de flujo de caja o calculation linkbases XBRL; la propia model card lo señala como objeción válida.
- La salida no constituye una opinión de CPA ni una auditoría estatutaria; es un pre-cribado local para analistas.
- El adaptador está entrenado únicamente en inglés y no se documenta soporte multilingüe.
- La precisión exacta en el split de test es del 73,33 % con `n = 60`, por lo que la varianza del estimador es apreciable pese a los intervalos bootstrap reportados.
- La validez de esquema JSON es del 98,33 %, no del 100 %, por lo que en producción conviene validar la salida antes de encadenarla.
- Riesgo de alucinación de cifras mitigado por instrucción y por el hook aritmético, pero el modelo puede seguir parafraseando o redondeando valores fuera de los hechos computados.
- Los pesos están publicados como adaptador LoRA: requieren cargar el modelo base `Qwen/Qwen3.5-4B` y respetar su licencia y condiciones de uso, no indicadas en la información disponible.
- El repositorio no registra descargas ni likes y fue creado el 26 de diciembre de 2026, por lo que no existe validación externa de la comunidad.
- Sesgos conocidos: no disponibles de forma explícita; al entrenarse sobre filings de más de 40 registrantes públicos de la SEC, los sesgos del modelo base y de la muestra de emisores pueden trasladarse a la clasificación.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/Chargezen/Chargezen-10K-Forensics-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de evaluación: https://huggingface.co/datasets/Chargezen/SecFootnoteForensicsBench-2027
- Variante MLX 4-bit: https://huggingface.co/Chargezen/Chargezen-10K-Forensics-4B-MLX-4bit
- Variante GGUF para Ollama: https://huggingface.co/Chargezen/Chargezen-10K-Forensics-4B-GGUF
- Puerta ONNX complementaria: https://huggingface.co/Chargezen/Chargezen-GAAPDrift-12M-ONNX
- Demo en navegador: https://huggingface.co/spaces/Chargezen/SEC-10K-Footnote-Forensics-and-XBRL-Reconciler
- Dataset de filings SEC EDGAR: https://huggingface.co/datasets/TeraflopAI/SEC-EDGAR
- API XBRL companyfacts de la SEC: https://data.sec.gov/api/xbrl/companyfacts/
