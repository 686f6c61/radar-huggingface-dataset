# ABrini/fatoura-vl-4b-v0.1

## Resumen

Fatoura-VL-4B v0.1 es un ajuste fino mediante QLoRA del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, desarrollado por el usuario ABrini y orientado a una tarea muy concreta: la extraccion estructurada de datos de facturas tunecinas en un esquema JSON estricto (InvoiceTN). El modelo cubre el dominio fiscal tunecino, incluyendo importes en milimes (TND), el desglose FODEC 1% hacia TVA, el Timbre Fiscal y la deteccion de documentos fuera de alcance (OUT_OF_SCOPE). Se publica como research preview (v0.1) y el propio autor advierte de que no esta listo para produccion sin revision humana.

Tecnicamente es un modelo vision-language de aproximadamente 4 000 millones de parametros, con encoder visual, proyector multimodal y LLM ajustados sobre el base de Qwen3-VL-4B-Instruct. Se distribuye principalmente en formato GGUF para llama.cpp, con una cuantizacion Q8_0 recomendada (4 082 MB) y una Q4_K_M compacta (2 382 MB), ademas del proyector visual obligatorio en F16 (797 MB). La licencia es Apache 2.0, heredada del modelo base.

Su relevancia actual reside en la especializacion vertical: frente a modelos generalistas, aborda un pipeline documental concreto (facturas tunecinas en frances y bilingues FR-AR) con salida validable contra un esquema Pydantic. Los resultados publicados muestran que la validacion JSON es alta (93% en Q8_0 sobre facturas reales), aunque la exactitud documental completa es baja (18,4%), lo que lo situa como base de investigacion mas que como solucion desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (encoder visual + proyector multimodal + LLM), base Qwen3-VL-4B-Instruct |
| Parametros totales | ~4 000 millones (modelo base Qwen3-VL-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens recomendados en llama.cpp (`-c 8192`), con hasta 2048 tokens de salida |
| Tipos de cuantizacion | GGUF Q8_0, GGUF Q4_K_M, F16 (runtime), NF4 (evaluacion con Unsloth); proyector visual en F16 |
| Idiomas soportados | Frances (fr), arabe (ar); facturas bilingues FR-AR |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0, Q4_K_M) y proyector mmproj F16; adaptadores QLoRA sobre el base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct, un transformer multimodal con encoder visual, proyector y decodificador de lenguaje. El ajuste se realizo con QLoRA (cuantizacion NF4 durante el entrenamiento) sobre el encoder visual, el proyector multimodal y el LLM, segun la model card. La salida esta restringida a un esquema Pydantic estricto denominado InvoiceTN, lo que fuerza la generacion de JSON validable.

El entrenamiento uso exclusivamente datos sinteticos: 16 plantillas HTML/CSS renderizadas con Playwright Chromium y sometidas a degradaciones visuales, con una division estricta a nivel de plantilla. No se emplearon facturas reales ni privadas. El dominio cubierto incluye importes en milimes exactos, cascada FODEC 1% a TVA, Timbre Fiscal, plantillas manuscritas y bilingues FR-AR con direccion RTL, y casos OUT_OF_SCOPE. No se detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO; no disponible.

## Capacidades

- Extraccion de datos estructurados de imagenes de facturas a JSON segun esquema InvoiceTN.
- Comprension de documentos fiscales tunecinos: milimes exactos, FODEC 1%, TVA, Timbre Fiscal.
- Manejo de facturas en frances y bilingues frances-arabe con RTL.
- Procesamiento de plantillas manuscritas y documentos degradados (entrenado con degradaciones sinteticas).
- Deteccion de documentos fuera de alcance (OUT_OF_SCOPE) con rechazo explicito.
- Capacidades heredadas del base Qwen3-VL-4B-Instruct: vision-lenguaje general, image-text-to-text.
- Soporte de tool calling / function calling: no documentado especificamente para este ajuste; disponible segun el base, no verificado.
- Modo thinking: no documentado; etiquetas think no mencionadas en la model card.
- Capacidades de agente multi-paso: no documentadas para este ajuste.

## Casos de uso

- Digitalizacion de facturas tunecinas en papel: el modelo convierte una imagen de factura en JSON estructurado, aprovechando su entrenamiento en plantillas manuscritas y degradadas; requiere validacion humana por la baja exactitud documental real.
- Validacion fiscal automatizada: extrae FODEC 1%, TVA y Timbre Fiscal para comprobar el cumplimiento del desglose fiscal tunecino en sistemas contables.
- Procesamiento de facturas bilingues FR-AR: cubre documentos con texto en frances y arabe con direccion RTL, aunque el rendimiento real en este estrato es actualmente nulo (0/4) y precisa revision.
- Filtrado de documentos fuera de alcance: clasifica y rechaza imagenes que no son facturas tunecinas (OUT_OF_SCOPE), util en pipelines de triaje documental.
- Base para investigacion en extraccion documental: sirve como punto de partida reproducible (datos sinteticos, QLoRA, Apache 2.0) para experimentar con esquemas Pydantic y validacion aritmetica.
- Despliegue en entornos con CPU o GPU modesta: la cuantizacion Q4_K_M (2 382 MB) permite ejecutar el modelo en llama.cpp con recursos limitados para prototipos.
- Integracion en pipelines de contabilidad: la salida JSON validable y la temperatura 0.0 facilitan la conexion con sistemas de gestion, siempre con validacion aritmetica externa en enteros de milimes.

## Benchmarks y rendimiento

Resultados publicados en la model card. Facturas reales tunecinas (N = 43, in_scope = 38, OOS = 5):

| Runtime / modelo | JSON valido (k/43) | Doc exact match (k/38) | Aritmetica OK ±5m | Critico silencioso (TTC erroneo) | OOS F1 | supplier_mf | total_ttc |
|---|---:|---:|---:|---:|---:|---:|---:|
| HF/Unsloth base (NF4) | 30/43 (69,8%) | 1/38 (2,6%) | 7/38 (18,4%) | 0/38 | 0,0% | 26,3% | 44,7% |
| HF/Unsloth v3 (NF4) | 38/43 (88,4%) | 8/38 (21,1%) | 12/38 (31,6%) | 1/38 | 80,0% | 60,5% | 68,4% |
| llama.cpp F16 | 40/43 (93,0%) | 7/38 (18,4%) | 15/38 (39,5%) | 3/38 | 80,0% | 52,6% | 71,1% |
| llama.cpp Q8_0 | 40/43 (93,0%) | 7/38 (18,4%) | 14/38 (36,8%) | 3/38 | 80,0% | 52,6% | 68,4% |
| llama.cpp Q4_K_M | 39/43 (90,7%) | 6/38 (15,8%) | 12/38 (31,6%) | 2/38 | 66,7% | 47,4% | 65,8% |

Stress-test con facturas fotorrealistas generadas con Google Flow (N = 36, in_scope = 20, OOS = 16):

| Runtime / modelo | JSON valido (k/36) | Doc exact match (k/20) | Aritmetica OK ±5m | Critico silencioso | OOS F1 | supplier_mf | total_ttc |
|---|---:|---:|---:|---:|---:|---:|---:|
| HF/Unsloth base | 23/36 (63,9%) | 0/20 (0,0%) | 3/20 (15,0%) | 0/20 | 22,2% | 25,0% | 60,0% |
| HF/Unsloth v3 | 36/36 (100,0%) | 7/20 (35,0%) | 11/20 (55,0%) | 0/20 | 100,0% | 60,0% | 100,0% |
| llama.cpp F16 | 36/36 (100,0%) | 7/20 (35,0%) | 12/20 (60,0%) | 0/20 | 100,0% | 70,0% | 95,0% |
| llama.cpp Q8_0 | 36/36 (100,0%) | 6/20 (30,0%) | 12/20 (60,0%) | 0/20 | 100,0% | 65,0% | 95,0% |
| llama.cpp Q4_K_M | 36/36 (100,0%) | 4/20 (20,0%) | 9/20 (45,0%) | 0/20 | 100,0% | 55,0% | 100,0% |

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere aproximadamente 4,9 GB (4 082 MB de pesos + 797 MB del proyector F16, mas overhead de contexto); Q4_K_M aproximadamente 3,2 GB; F16 aproximadamente 8,8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas para Q8_0 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); A100/H100 no necesarias pero validas para lotes grandes.
- Cabe en GPU de consumo: si, Q4_K_M en GPUs de 6 GB y Q8_0 en GPUs de 8 GB; tambien ejecutable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server con `--mmproj` y `-c 8192`), Ollama (via GGUF), vLLM y TGI no verificados para este ajuste; Unsloth/HF para NF4.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Recomendacion del autor: usar siempre `-c 8192` o superior para imagenes A4 de alta resolucion mas 2048 tokens de salida, y `temperature=0.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fatoura-VL-4B v0.1 | ~4B | 8192 tokens (recomendado) | Extraccion de facturas tunecinas | Apache 2.0 | GGUF (HF) |
| Qwen3-VL-4B-Instruct (base) | ~4B | no disponible en esta ficha | Vision-lenguaje general | Apache 2.0 | HF |
| Modelos OCR/VLM generalistas (p. ej. variantes de Qwen2.5-VL) | variable | variable | Documentos genericos | variable | HF |

No se dispone de datos de benchmarks comparativos con modelos de extraccion de facturas especificos en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- No apto para produccion sin revision humana: el Doc Exact Match real es 7/38 (18,4%) en Q8_0.
- Estratos reales sin resolver: bilingue FR/AR (0/4), manuscritos (0/5), fotos muy degradadas (1/8) y facturas multipagina (0/1, inframuestreado).
- Anclaje al prompt en escaneos ilegibles: en 1-2 fotos reales muy degradadas el modelo recurre al ejemplo "1191.000" del system prompt e inventa un total con IVA del 19% (1417.290), un fallo silencioso critico.
- Facturas densas (30+ lineas): pueden superar los 2048 tokens de salida.
- Riesgo de alucinacion en importes y totales; validar siempre la aritmetica externamente en enteros de milimes, nunca en coma flotante.
- Sesgos conocidos: no documentados; el entrenamiento es 100% sintetico con 16 plantillas, lo que limita la generalizacion a formatos reales no vistos.
- Limitaciones de idioma: solo frances y arabe; el rendimiento en bilingue es actualmente nulo en la evaluacion real.
- Licencia Apache 2.0: permite uso comercial, pero el autor desaconseja produccion sin verificacion humana.
- El conjunto de evaluacion real no es un test ciego no visto (se uso como diagnostico entre v2 y v3).

## Enlaces

- Hugging Face: https://huggingface.co/ABrini/fatoura-vl-4b-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
