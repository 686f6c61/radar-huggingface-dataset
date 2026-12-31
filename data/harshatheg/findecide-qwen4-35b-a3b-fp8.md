# harshatheg/FinDecide-Qwen4-35B-A3B-FP8

## Resumen

FinDecide-Qwen4-35B-A3B-FP8 es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B-FP8 publicado por el usuario harshatheg. Se trata de un modelo de decision financiera y cuantitativa de una sola pasada (single-pass) disenado para, dado un documento financiero, una tabla, un filing (como un 10-K, 10-Q o 8-K) o una senal de mercado junto a una lista de opciones candidatas, devolver probabilidades calibradas sobre cada opcion. No introduce modificaciones arquitectonicas respecto al modelo base: hereda su arquitectura MoE de tipo Qwen4 con 35B de parametros totales y 3B activos, ademas de su ventana de contexto nativa.

Su relevancia radica en que combina dos propiedades poco frecuentes: la calibracion de las probabilidades de salida y la latencia muy baja al ejecutarse en modo sin razonamiento explicito (0 tokens de razonamiento). El autor reporta 11-118 ms por consulta sobre 1 GPU H200 y un Error de Calibracion Esperado (ECE) agrupado de 0,019 en 6.424 predicciones financieras, frente a 0,218 del Qwen4 base. Esto permite construir pipelines de verificacion y triaje de alto rendimiento que auto-resuelven las consultas de alta confianza y escalan solo la cola incierta (10-20%) a un modelo de razonamiento frontera o a un analista humano.

El modelo se distribuye como un checkpoint FP8 autonomo, es compatible de forma directa con vLLM, SGLang y Hugging Face y se publica bajo licencia Apache-2.0. Los pesos ocupan 74,9 GB en el repositorio de Hugging Face y los metadatos del Hub indican 56.823.261.843 parametros totales en el checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, `qwen4_moe`), con soporte de entrada imagen-texto segun las etiquetas del Hub (no se detalla el mecanismo) |
| Parametros totales | 56.823.261.843 segun metadatos del Hub; el autor indica 35B totales / 3B activos (discrepancia no aclarada) |
| Parametros activos | 3B (segun el autor) |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de despliegue usa `--max-model-len 8192` |
| Tipos de cuantizacion | FP8 (checkpoint ya cuantizado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

FinDecide-Qwen4-35B-A3B-FP8 se construye como un finetune del checkpoint Qwen/Qwen4-35B-A3B-FP8 sin cambios en la arquitectura: mismo numero de capas, misma configuracion de mezcla de expertos y mismo tokenizador. El modelo base es un transformer de mezcla de expertos (MoE) de 35B de parametros totales con 3B activos por token, segun la model card. El pipeline tag del Hub es `text-generation`, aunque las etiquetas incluyen `image-text-to-text`, lo que sugiere capacidad de entrada multimodal no detallada en la informacion disponible.

El autor describe el modelo como un "decision model" de una sola pasada: en lugar de emitir texto generativo, devuelve probabilidades calibradas sobre opciones candidatas. La model card no proporciona detalles sobre el dataset de entrenamiento, el numero de tokens, la composicion del corpus, ni si se emplearon tecnicas como SFT, DPO o RLHF. Tampoco se documenta la metodologia de calibracion mas alla de los ficheros `calibration_read1.json` y `calibration_read2.json` y del protocolo de evaluacion con `enable_thinking=False`. Como innovacion practica, el autor ofrece compatibilidad con el endpoint `/v1/systemone` de OpenJev-2 y un cliente Python (`FinDecideClient`) que aplica la calibracion y gestiona niveles de cobertura (`cov_90`, etc.) para decidir que consultas se resuelven de forma automatica y cuales se derivan a revision humana.

## Capacidades

- Decisiones financieras calibradas: dada una pregunta y un conjunto de opciones, devuelve probabilidades normalizadas por opcion en una sola pasada.
- Verificacion de afirmaciones sobre filings: soportado para 10-K, 10-Q y Form 8-K segmentados por evento.
- Razonamiento sobre tablas financieras: evaluado en suites FinQA y TAT-QA.
- Triaje de eventos corporativos: categorizacion de formularios 8-K por tipo de evento.
- Analisis de regimenes de mercado y direccion semanal de indices (Dow-30).
- Analisis de sentimiento de aspectos financieros (FiQASA) y clasificacion de stance monetario de la Fed (FOMC).
- Modo de lectura unica (1-read) o doble (2-read, con `repeat=1`) para mayor precision a costa de latencia.
- Compatibilidad con tool-calling general (`when2call_general` como control).
- Soporte de endpoint estilo OpenAI y compatible con OpenJev-2 `/v1/systemone`.
- No se documentan capacidades de agentes multi-paso, vision activa, audio ni idiomas distintos del ingles.

## Casos de uso

- Verificacion de afirmaciones financieras en produccion: extraer de un 10-K o 10-Q una afirmacion candidata y las opciones (correcto/incorrecto o categorias), obtener una probabilidad calibrada y aplicar un umbral automatizado. El ECE de 0,019 permite fijar umbrales sin recalibrar por lote.
- Triaje masivo de formularios 8-K: clasificar automaticamente miles de 8-K al dia en categorias (resultados, acuerdos de credito, cambios de directiva). El autor reporta 38-73 ms por consulta en H200 y un Decision Index de 90,5 en cobertura total.
- Verificacion de aritmetica en tablas financieras: procesar pares pregunta-tabla de tipo FinQA/TAT-QA y devolver, para cada opcion numerica, la probabilidad de ser correcta; el escalado selectivo deja pasar solo el 10% dudoso a un modelo de razonamiento.
- Deteccion de reexpresiones y datos point-in-time en EDGAR: identificar si una cifra publicada corresponde a un dato point-in-time o a una reexpresion posterior, con Decision Index de 93,8 en cobertura total para la suite de EDGAR PIT.
- Filtrado de titulares y noticias para senales de trading: clasificar rapidamente titulares en categorias de impacto y descartar los de baja confianza antes de pasarlos al analista o a un modelo de frontera.
- Deteccion de cambios de stance de la Fed: categorizar comunicados FOMC segun el sesgo monetario con una salida calibrada para combinar en un score de expectativas.
- Enrutado en pipelines hybridos de decision: usar el modelo como primera etapa (fast path) y escalar solo el 10-20% de consultas con prediccion menos segura a un LLM de razonamiento grounding, reduciendo coste y latencia.
- Control de calidad en generacion de informes: comprobar si un informe generado por otro modelo es consistente con las fuentes citadas, opcion por opcion, con un coste de milisegundos por consulta.

## Benchmarks y rendimiento

Los datos siguientes son los reportados por el autor en la model card. El protocolo es single-pass con `enable_thinking=False`, en 12 benchmarks (`n = 6.824`), 11 financieros/cuantitativos y uno de control de tool-call. La metrica es el Decision Index `DI = 50 × (1 + c − (p − c)²)`, donde `c` indica correccion y `p` la probabilidad calibrada de la respuesta correcta.

| Modelo | Modo | Fin Macro DI (11 suites) | Fin Acc | Macro ECE ↓ | Zero-Shot DI (6 suites) | `when2call` DI |
|---|---|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B-FP8 (base, raw) | 1-read | 71,78 | 68,51% | 0,2305 | 71,79 | 53,50 |
| Qwen/Qwen4-35B-A3B-FP8 (base, cal) | 1-read | 75,63 | 69,65% | 0,0769 | 75,37 | 60,92 |
| openjev/OpenJev-Flash-9B-FP8 (cal) | 1-read | 78,46 | 73,54% | 0,0868 | 77,32 | 68,53 |
| openjev/OpenJev-2-FP8 | 1-read | 80,30 | 75,41% | 0,0710 | 76,48 | 64,14 |
| openjev/OpenJev-2-FP8 | 2-read | 81,81 | 77,51% | 0,0643 | 78,32 | 69,81 |
| FinDecide-Qwen4-35B-A3B-FP8 | 1-read | 83,36 | 79,89% | 0,0616 | 78,16 | 64,05 |
| FinDecide-Qwen4-35B-A3B-FP8 | 2-read | 84,01 | 80,74% | 0,0626 | 78,77 | 67,29 |

Desglose relevante por suite (2-read, comparado con OpenJev-2-FP8): `pit_edgar_test` 95,42 (n=372), `finqa_tatqa_test` 94,67 (n=900), `financebench_verify` 93,59 (n=387), `sec_8k_2026_test` 91,72 (n=822), `ma_deal_zero_shot` 88,16 (n=500), `fpb_test` 87,57 (n=970), `quant_market_test` 82,14 (n=650), `headlines_zero_shot` 81,08 (n=792), `fiqasa_zero_shot` 75,49 (n=235), `fomc_zero_shot` 70,86 (n=496), `dow30_quant_zero_shot` 63,41 (n=300), `when2call_general` 67,29 (n=400). El autor reporta una diferencia de +3,06 de Fin Macro DI frente a OpenJev-2-FP8 en 1-read (IC 95% con 10.000 bootstrapes `[+2,65; +3,82]`) y +2,20 en 2-read (`[+1,93; +3,03]`).

En cobertura selectiva, el autor reporta exactitud de auto-decision del 98,8% al 90% de cobertura en EDGAR PIT (2-read) y del 97,4% en verificacion FinanceBench, con latencias de 21-118 ms por consulta en una H200.

## Requisitos de hardware

- El checkpoint ocupa 74,9 GB en el Hub y se distribuye ya en FP8, por lo que la inferencia FP8 requiere del orden de 75 GB de VRAM mas espacio para KV cache; no cabe en GPUs de consumo.
- GPU recomendadas: NVIDIA H200 (el autor reporta 11-118 ms por consulta), H100, y en general GPUs con 80 GB o mas de VRAM que soporten FP8. No se documentan mediciones en A100.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB); con versiones cuantizadas a menor precision no verificadas por el autor, el uso en consumer GPU no esta documentado.
- Opciones de despliegue declaradas: vLLM, SGLang, Hugging Face y Databricks; ejemplo de arranque `vllm serve harshatheg/FinDecide-Qwen4-35B-A3B-FP8 --port 8000 --max-model-len 8192`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia reportada (1× H200): 21-40 ms/consulta en EDGAR PIT, 37-72 ms en FinQA/TAT-QA, 38-73 ms en 8-K y 65-118 ms en FinanceBench. El throughput agregado en peticiones por segundo no esta disponible.
- El cliente `FinDecideClient` requiere el fichero de calibracion (`calibration_read1.json` o `calibration_read2.json` con `repeat=1`) para la gestion de cobertura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fin Macro DI (1-read) | Fin Acc | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| FinDecide-Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | no disponible (ejemplo con 8192) | 83,36 | 79,89% | 0,0616 | Apache-2.0 | HF, vLLM, SGLang, Databricks |
| OpenJev-2-FP8 | no disponible en la info | no disponible | 80,30 | 75,41% | 0,0710 | no disponible | HF |
| OpenJev-Flash-9B-FP8 | 9B | no disponible | 78,46 | 73,54% | 0,0868 | no disponible | HF |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B / 3B activos | no disponible | 71,78 (raw) / 75,63 (cal) | 68,51% / 69,65% | 0,2305 / 0,0769 | no disponible en la info | HF |

En todos los casos el modelo es el de mayor Decision Index en modo 1-read y 2-read, con la diferencia mas marcada frente a OpenJev-2-FP8 en las suites de EDGAR PIT, 8-K, FinQA/TAT-QA y FinanceBench. En cambio, OpenJev-2-FP8 supera a FinDecide en `when2call_general` (2-read: 69,81 vs 67,29), en titulares zero-shot y en FiQASA zero-shot.

## Limitaciones y advertencias

- Discrepancia entre los 35B totales que cita el autor y los 56,8B de parametros que reportan los metadatos del Hub: conviene verificar la configuracion real antes de dimensionar hardware.
- El modelo solo esta validado en ingles; los textos en castellano u otros idiomas no han sido evaluados.
- Sesgos: no se documentan analisis de sesgo etnico, de genero ni de dominio financiero. Los benchmarks estan mayoritariamente construidos sobre fuentes estadounidenses (EDGAR, 10-K, 8-K, FOMC) y los resultados podrian no trasladarse a otras jurisdicciones.
- Las probabilidades calibradas dependen de los ficheros `calibration_read1.json` y `calibration_read2.json`; usarlo sin aplicar esa calibracion degrada el ECE (el Qwen4 base sin calibrar reporta 0,2305).
- Riesgo de alucinacion: aunque el formato es de opcion multiple, el modelo puede asignar alta probabilidad a una opcion incorrecta en documentos mal segmentados o con tablas truncadas. Se recomienda usar el nivel de cobertura para forzar revision humana en la cola de baja confianza.
- Los resultados en tareas zero-shot debiles (Dow-30 semanal 61,92 DI; FOMC 69,76 DI; FiQASA 75,88 DI) advierten de que no debe usarse como senal autonoma de trading ni para decisiones de inversion no supervisadas.
- No hay informacion sobre licencias del modelo base Qwen4 en la informacion proporcionada; la licencia del finetune es Apache-2.0, pero la redistribucion comercial depende de las condiciones del modelo base.
- El repositorio no tiene descargas ni likes en el momento de la consulta (0/0) y la model card no detalla el dataset de entrenamiento, la metodologia de calibracion ni pruebas de robustez frente a prompt injection o ataques adversariales en documentos financieros.
- No se documenta soporte en llama.cpp, Ollama o TGI; el despliegue depende de vLLM o SGLang y de GPU de datacenter con FP8.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/harshatheg/FinDecide-Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Ficheros del repositorio mencionados en la model card: `serve_systemone.py`, `calibration_read1.json`, `calibration_read2.json`, `assets/benchmark_overview.png`, `assets/selective_calibration.png`
- No se han proporcionado en la informacion disponible enlaces a papers, blogs tecnicos, repositorios de GitHub ni demos interactivas adicionales.
