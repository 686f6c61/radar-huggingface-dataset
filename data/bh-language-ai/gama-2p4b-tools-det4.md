# BH-Language-AI/gama-2p4b-tools-det4

## Resumen
GAMA-2.4B Tools (det4) es un modelo de lenguaje causal de 2.410 millones de parámetros (2,41B) entrenado desde cero para bosnio y las lenguas BCS (bosnio, croata, serbio), desarrollado por BH-Language-AI. Su clase de arquitectura es `BsLlmForCausalLM`, un transformer de 34 capas, dimensión oculta 2304, 18 cabezas de atención, RoPE, vocabulario de 65.536 tokens y longitud máxima de contexto de 1024 tokens en bf16.

El modelo está especializado en la emisión de llamadas a herramientas canónicas para seis herramientas deterministas (`pdv17`, `date_add`, `convert`, `percent`, `strip_diacritics`, `json_check`). El problema que resuelve es la fiabilidad de la generación de tool calls en un idioma de bajos recursos: partiendo de un modelo base sin habilidades de tool calling (0/200 llamadas válidas), el checkpoint alcanza 193/200 llamadas válidas (96,5%) y 185/200 resultados exactos (92,5%) en un banco interno determinista con validación de esquema y ejecución con hasta 2 reintentos.

Es relevante porque demuestra un pipeline completo from-scratch (base, SFT general y SFT de herramientas con datos propios) y aporta un componente especializado en tool calling para BCS, con licencia Apache-2.0 y pesos en formato PyTorch/safetensors. Su alcance de contexto es corto (1024 tokens) y su rendimiento en conversación general es inferior al de su checkpoint padre, lo que lo posiciona como especialista y no como modelo generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal `BsLlmForCausalLM`, 34 capas, hidden 2304, 18 cabezas, RoPE |
| Parámetros totales | ~2,41B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | No disponible (sin GGUF; pesos en bf16) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch/safetensors (`transformers`, con `trust_remote_code=True`; repo de 4,9 GB) |

## Arquitectura y entrenamiento
La arquitectura es un transformer causal propio (`bs_llm`), de 34 capas con dimensión oculta 2304, 18 cabezas de atención, RoPE, vocabulario de 65.536 tokens y una ventana máxima de 1024 tokens en bf16. Requiere los ficheros `modeling_bs_llm.py` y `configuration_bs_llm.py` incluidos en el repositorio, por lo que la carga exige `trust_remote_code=True`. No se ha publicado información sobre el número de tokens de preentrenamiento, la composición del corpus ni el uso de RLHF o DPO.

El entrenamiento se estructuró en cuatro etapas: (1) base BHS from-scratch `base2p4b`; (2) SFT v9 con herramientas canónicas y posteriormente SFT v17 (31.998 filas, 1000 pasos, LR 2,5e-6, BATCH=2, ACC=2); (3) det3 con `det_tool_sft_v1` (2100 filas, 400 pasos, LR 4e-6, BATCH=1, ACC=2); y (4) det4, que añade 573 tarjetas extra de `json_check` y 600 ejemplos de replay, con 150 pasos, LR 2e-6, BATCH=2, ACC=2. El formato de salida esperado son etiquetas de tool call en JSON (`{"name","arguments"}`), con validación mediante esquema ELIZA-BOX y ejecución determinista con hasta dos reintentos y decodificación greedy.

## Capacidades
- Generación de texto en bosnio, croata, serbio e inglés.
- Tool calling y function calling canónicos para seis herramientas deterministas: `pdv17` (cálculo de IVA del 17%), `date_add`, `convert`, `percent`, `strip_diacritics` y `json_check`.
- Emisión de llamadas en formato estructurado con etiquetas de tool call en JSON (`{"name","arguments"}`), validables contra un esquema.
- Razonamiento de un solo paso orientado a la ejecución determinista; no se documenta razonamiento multi-paso ni modo de pensamiento (no aparece explícitamente un thinking mode en la model card).
- Flujo con reintentos dentro de un bucle de herramientas controlado externamente (hasta 2 reintentos) y decodificación greedy recomendada.
- Capacidades multilingües limitadas a bs/hr/sr/en.
- No se documentan capacidades de visión, audio ni matemáticas avanzadas fuera de las operaciones de las seis herramientas.

## Casos de uso
- Cálculo de precios con IVA: en un flujo de facturación en bosnio, el modelo recibe el importe base y el tipo (17%) y emite la llamada a `pdv17`; la ejecución determinista del backend devuelve el importe final. Adecuado por su 59/60 en resultados exactos en la familia pdv.
- Automatización de fechas en formularios: extracción de expresiones como "en 30 días" y conversión a fecha mediante `date_add`, con 29/30 exactos en el banco interno; útil en APIs de reservas o plazos administrativos.
- Normalización de texto para búsqueda: llamada a `strip_diacritics` para eliminar diacríticos en nombres o direcciones antes de indexar, con 25/25 exactos.
- Conversión de unidades y divisas estáticas: uso de `convert` (30/30 exactos) dentro de un asistente de pedidos o de logística en idioma local.
- Validación de JSON generado por otros componentes: encaminar a `json_check` las cadenas producidas por otro sistema para comprobar su validez; la familia es la de menor rendimiento (13/25 exactos, 19/25 llamadas válidas), por lo que conviene combinar con validación en código.
- Enrutado de tareas deterministas: actuar como especialista en un pipeline con dos modelos, en el que un modelo generalista responde consultas abiertas y este checkpoint resuelve las tareas deterministas identificadas por el enrutador.
- Procesamiento de porcentajes en informes: llamada a `percent` para mezclas, descuentos o variaciones (29/30 exactos) en un generador de informes para mercados BCS.

## Benchmarks y rendimiento

Banco interno determinista del autor (200 tareas, 60/30/30/30/25/25 por familia, bucle de herramientas con validación de esquema ELIZA-BOX, ejecutor determinista y hasta 2 reintentos, decodificación greedy):

| Modelo | Llamada de herramienta válida | Resultado ejecutado exacto |
|---|---:|---:|
| det4 (este modelo) | 193/200 = 96,5% | 185/200 = 92,5% |
| Baseline v9 (antes del SFT de herramientas) | 0/200 | 0/200 |
| Respuesta directa desde el modelo base | No disponible | 1/200 = 0,5% |

Desglose por familia en exactos: pdv 59/60 · date_add 29/30 · convert 30/30 · percent 29/30 · diacritics 25/25 · json_check 13/25 (llamadas válidas 19/25).

Comprobación con rúbrica general interna (360 tareas held-out): 186/360 = 51,7 micro / 50,9 macro; base v17: 185/360; mejor checkpoint general kn18k: 193/360.

No se han publicado resultados de benchmarks de terceros (MMLU, HumanEval, GSM8K) en la información disponible; todas las cifras proceden del banco interno del autor.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 4,8-5 GB en bf16, dado el tamaño del repo (4,9 GB) y los 2,41B parámetros; en FP16 sería similar.
- GPU recomendadas: cualquiera con al menos 8 GB de VRAM para bf16 con overhead de KV cache; GPU de datacenter (A100, H100) innecesarias para el modelo en sí, pero útiles si se sirve en lote.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4090). El contexto máximo de 1024 tokens reduce el KV cache.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada. vLLM, TGI, llama.cpp y Ollama no están confirmados para esta arquitectura personalizada y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tool calling | Licencia | Notas |
|---|---|---|---|---|---|
| GAMA-2.4B Tools (det4) | ~2,41B | 1024 | 96,5% llamadas válidas / 92,5% exactos en banco interno | Apache-2.0 | From-scratch, arquitectura personalizada, foco BCS |
| GAMA base v17 (padre) | ~2,41B | 1024 | 0/200 llamadas válidas en banco determinista | Apache-2.0 | Mejor en rúbrica general (185/360 frente a 186/360, prácticamente igual) |
| GAMA general kn18k | ~2,41B | 1024 | No disponible | Apache-2.0 (según repo del autor) | Mejor rúbrica general: 193/360 |
| Modelos de terceros comparables | No disponible | No disponible | No disponible | No disponible | No se han aportado datos de terceros |

## Limitaciones y advertencias
- Contexto de solo 1024 tokens, insuficiente para conversaciones largas o documentos extensos.
- No hay cuantizaciones GGUF publicadas, lo que limita el despliegue en entornos CPU o de VRAM reducida.
- Arquitectura personalizada: requiere `trust_remote_code=True` y los ficheros de definición del modelo, con el riesgo de ejecución de código que ello implica.
- Los resultados provienen de un banco interno del autor, no de evaluaciones independientes ni de leaderboards de terceros.
- Rendimiento inferior al checkpoint general en conversación abierta (186/360 frente a 193/360 en el mejor general); debe usarse como especialista en herramientas o con enrutado.
- La familia `json_check` es la más débil: 13/25 exactos y 19/25 llamadas válidas, por lo que requiere validación adicional en el backend.
- Riesgo de alucinación en tareas fuera de las seis herramientas definidas y en idiomas distintos de bs/hr/sr/en.
- Sesgos lingüísticos y culturales propios de un corpus BCS no documentado en composición ni tamaño.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar los términos del repositorio y del conjunto de datos asociado (`BH-Language-AI/gama-det-tool-sft`).
- El formato de salida depende de un system prompt concreto (`SYS` de `det_tool_sft_v1.jsonl`); no respetarlo degrada la tasa de llamadas válidas.
- Recomendación de producción: decodificación greedy, validación de esquema y ejecución determinista con reintentos acotados.

## Enlaces
- Hugging Face: https://huggingface.co/BH-Language-AI/gama-2p4b-tools-det4
- Conjunto de datos: https://huggingface.co/datasets/BH-Language-AI/gama-det-tool-sft
- Repositorio de código y datos: https://github.com/gamai-io/gama-models
- Paper o blog adicional: no disponible en la información proporcionada.
