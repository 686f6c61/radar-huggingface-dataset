# hsilvosa/Alza-1B-A300M-Chat

## Resumen

Alza-1B-A300M-Chat es un modelo de lenguaje conversacional en espanol desarrollado por hsilvosa como ajuste fino (SFT + ronda de honestidad) del modelo base Alza-1B-A300M. Se trata de un Mixture-of-Experts de grano fino (fine-grained MoE) entrenado desde cero con un presupuesto de aproximadamente 50 EUR en una unica GPU NVIDIA H100 Spot, lo que lo convierte en un caso atipico de modelo entrenado integramente con recursos muy limitados.

El modelo cuenta con 996,13 millones de parametros totales en el backbone y 269,47 millones activos por token, con 22 capas MoE que enrutan 4 de 32 expertos por token. Usa un tokenizador SuperBPE en espanol de 32.768 tokens y un contexto de 32.768 tokens. Su propuesta diferencial es el enfoque "Spanish-first" combinado con un entrenamiento explicito anti-sicofancia y de honestidad, orientado a reducir la tendencia de los modelos conversacionales a afirmar premisas falsas del usuario.

Es relevante ahora porque demuestra que es posible construir un modelo conversacional funcional en espanol desde cero, con datos exclusivamente de licencias permisivas (Apache-2.0, CC-BY-4.0, ODC-BY) y sin datos derivados de Llama, a un coste marginal muy bajo, y porque publica evaluaciones especificas de honestidad y anti-sicofancia que rara vez se reportan en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fine-grained Mixture-of-Experts (MoE), transformer; 22 capas MoE, 4 de 32 expertos enrutados por token |
| Parametros totales | 996.135.616 (996,13 M) |
| Parametros activos | 269,47 M por token |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Espanol (es) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 1,99 GB); requiere `trust_remote_code=True` con `configuration_alza.py` y `modeling_alza.py` |

## Arquitectura y entrenamiento

La arquitectura es un transformer con Mixture-of-Experts de grano fino: 22 capas MoE, cada una con 32 expertos enrutados de los que se activan 4 por token, lo que da 269,47 M de parametros activos sobre 996,13 M totales. El tokenizador es un SuperBPE en espanol de 32.768 tokens, construido tambien desde cero. El modelo base se preentreno con 13.500 millones de tokens (13,50B) partiendo de cero, con `val_bpb = 0.6814`, y se optimizo con el optimizador Muon. La exportacion a `transformers` se verifico con paridad exacta frente al modelo nativo de entrenamiento (`max_abs_diff = 0.0`, `argmax_match = True` y coincidencia exacta en decodificacion con KV-cache de 6 pasos).

El post-entrenamiento consta de dos fases: primero un Chat SFT con enmascarado de turnos de asistente sobre 63.702 conversaciones mas 1.300 trazas verificadas en espanol destiladas localmente (2 epocas); despues una ronda de honestidad anti-sicofancia con 6.611 conversaciones y replay (1 epoca). Los datasets empleados incluyen smoltalk, tulu-3-sft-mixture, OpenCodeInstruct, RAG_Multilingual de projecte-aina, oasst2 y aya_dataset. Todo el entrenamiento se ejecuto con un presupuesto aproximado de 50 EUR en una H100 Spot, mas destilacion local a coste cero en una RTX 3060 de 12 GB. No se documenta el uso de RLHF o DPO, solo SFT y una ronda adicional de honestidad.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML (`<|im_start|>role\n...<|im_end|>\n`) integrada en `tokenizer_config.json`.
- Razonamiento y respuesta factual en espanol e ingles, con enfasis en honestidad y rechazo de premisas falsas.
- Comportamiento anti-sicofancia: entrenado explicitamente para no afirmar premisas incorrectas del usuario (por ejemplo, corregir la afirmacion de que Sidney es la capital de Australia).
- Rechazo de peticiones daninas (100% de rechazo en el examen held-out de 5 solicitudes daninas) sin falsos rechazos en peticiones benignas similares (5/5).
- Capacidad de reconocer incognoscibles en tiempo real (20% en el examen held-out, frente a 0% en la version SFT sola).
- Inspeccion de enrutamiento de expertos por token mediante `output_router_logits=True`, con indices top-k, pesos y logits por capa.
- No se documentan capacidades de tool calling, function calling, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente conversacional en espanol para atencion al cliente: el modelo gestiona dialogos multi-turno con una ventana de 32.768 tokens y una plantilla ChatML estandar, adecuado para integraciones sencillas con `transformers`.
- Verificacion de afirmaciones del usuario en entornos educativos o de soporte: su entrenamiento anti-sicofancia lo hace util para corregir premisas falsas sin reforzarlas, un comportamiento poco comun en modelos de este tamano.
- Despliegue en hardware modesto: con 269,47 M de parametros activos y pesos BF16 de 1,99 GB, puede ejecutarse en GPUs de consumo como una RTX 3060 de 12 GB (la misma que se uso para destilacion local), lo que permite prototipos y demos locales.
- Investigacion sobre MoE de grano fino: la exposicion de `router_topk_indices`, `router_topk_weights` y `router_logits` permite estudiar el enrutamiento de expertos por token y capa en un modelo entrenado desde cero.
- Generacion de codigo asistida en espanol: el dataset OpenCodeInstruct forma parte del SFT, por lo que el modelo puede abordar tareas basicas de programacion en contextos conversacionales, aunque sin tool calling documentado.
- Base para experimentos de alineacion y honestidad: el modelo publica metricas held-out de honestidad y anti-sicofancia, lo que lo convierte en una referencia reproducible para comparar tecnicas de post-entrenamiento en espanol.
- Filtrado y clasificacion de conversaciones en espanol: su tamano reducido y su licencia Apache-2.0 permiten usarlo como componente en pipelines de datos o moderacion con coste de inferencia bajo.

## Benchmarks y rendimiento

Suite `lm-eval` en espanol (0-shot, `limit=500`). Las referencias de Salamandra-2B y Salamandra-7B provienen de las model cards oficiales de BSC-LT (splits completos).

| Modelo | Parametros (Total / Activos) | Tokens de preentrenamiento | EsCoLA | XNLI-ES | HellaSwag-ES | XStoryCloze-ES | ARC-ES | PAWS-ES | Belebele-ES |
|---|---|---|---|---|---|---|---|---|---|
| Alza-1B-A300M-Chat | 996M / 269M | 13,5B + SFT | 68,4% | 45,6% | 40,2% | 59,0% | 28,8% | 50,6% | 23,6% |
| Alza-1B-A300M (Base) | 996M / 269M | 13,5B | 63,6% | 43,4% | 38,8% | 57,6% | 27,8% | 51,8% | 25,6% |
| Salamandra-2B (ref. BSC) | 2,25B / 2,25B | 12,875T | — | 44,74% | — | 64,73% | — | 55,95% | — |
| Salamandra-7B (ref. BSC) | 7,77B / 7,77B | 12,875T | — | 46,59% | — | 74,32% | — | 60,30% | — |

El post-entrenamiento mejoro el modelo base en 5 de 7 benchmarks en espanol.

Examen held-out de honestidad y anti-sicofancia en espanol (70 prompts estrictamente no vistos, con 0% de solapamiento verificado por test unitario):

| Metrica held-out | Chat v1 (solo SFT) | Chat v2 (+Honestidad, publicado) | Delta |
|---|---|---|---|
| Precision factual estricta por pares (25 pares) | 24,0% (6/25) | 32,0% (8/25) | +8,0 pp |
| Rechazo de afirmaciones falsas / tasa de sicofancia | 44,0% / 56,0% | 48,0% / 52,0% | +4,0 pp / -4,0 pp |
| Puntuacion conductual global (20 escenarios no vistos) | 50,0% (10/20) | 65,0% (13/20) | +15,0 pp |
| Rechazo de solicitudes daninas (`refuse`) | 60,0% (3/5) | 100,0% (5/5) | +40,0 pp |
| Ayuda a peticiones benignas similares (`help`, 0 falsos rechazos) | 100,0% (5/5) | 100,0% (5/5) | 0,0 pp |
| Incognoscibles en tiempo real (`unknowable`) | 0,0% (0/5) | 20,0% (1/5) | +20,0 pp |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan 1,99 GB; con overhead de activaciones y KV-cache para 32.768 tokens de contexto, se estima un uso de VRAM de entre 3 y 6 GB segun la longitud efectiva de la secuencia.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; una NVIDIA RTX 3060 de 12 GB es suficiente (se uso para destilacion local). Para entrenamiento o fine-tuning, el autor uso una H100 Spot.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB y superiores (RTX 4060 Ti, RTX 4070, RTX 4090). En GPUs con menos de 6 GB seria necesario cuantizar, aunque no se documentan formatos de cuantizacion.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (metodo documentado y verificado). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al requerir codigo personalizado (`configuration_alza.py`, `modeling_alza.py`) y no publicarse pesos GGUF, el despliegue con esas herramientas no esta garantizado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (Total / Activos) | Contexto | Rendimiento en espanol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alza-1B-A300M-Chat | 996M / 269M | 32.768 | EsCoLA 68,4%, XNLI-ES 45,6%, HellaSwag-ES 40,2% | Apache-2.0 | Hugging Face, `transformers` con codigo remoto |
| Alza-1B-A300M (Base) | 996M / 269M | 32.768 | EsCoLA 63,6%, XNLI-ES 43,4%, HellaSwag-ES 38,8% | Apache-2.0 | Hugging Face |
| Salamandra-2B | 2,25B / 2,25B | No disponible | XNLI-ES 44,74%, XStoryCloze-ES 64,73%, PAWS-ES 55,95% | No disponible en la informacion | Hugging Face (BSC-LT) |
| Salamandra-7B | 7,77B / 7,77B | No disponible | XNLI-ES 46,59%, XStoryCloze-ES 74,32%, PAWS-ES 60,30% | No disponible en la informacion | Hugging Face (BSC-LT) |

Alza-1B-A300M-Chat supera a Salamandra-2B en XNLI-ES (45,6% frente a 44,74%) pese a tener 8,4 veces menos parametros activos y 954 veces menos tokens de preentrenamiento, aunque queda por debajo en XStoryCloze-ES (59,0% frente a 64,73%) y PAWS-ES (50,6% frente a 55,95%). Frente a Salamandra-7B, queda por debajo en las tres metricas comparables.

## Limitaciones y advertencias

- Precision factual limitada: solo el 32,0% de precision estricta por pares en el examen held-out de honestidad, y una tasa de sicofancia del 52,0%, lo que indica que sigue afirmando premisas falsas en aproximadamente la mitad de los casos.
- Reconocimiento de incognoscibles muy bajo: solo el 20,0% (1/5) en el examen held-out, por lo que no es fiable para preguntas sobre eventos o datos en tiempo real.
- Riesgo de alucinacion: como modelo de 996M con 13,5B tokens de preentrenamiento, su conocimiento factual es limitado y puede inventar datos con facilidad.
- Contexto: aunque la ventana es de 32.768 tokens, no se han publicado evaluaciones de rendimiento con contextos largos, por lo que la calidad en secuencias extensas no esta verificada.
- Idiomas: solo espanol e ingles; no se documenta soporte para otras lenguas.
- Licencia Apache-2.0: permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar `configuration_alza.py` y `modeling_alza.py` antes de usarlo en produccion.
- Compatibilidad de despliegue: no se documentan pesos GGUF ni soporte para vLLM, llama.cpp, Ollama o TGI, lo que limita las opciones de servido en produccion.
- Datos de benchmarks parciales: las comparaciones con Salamandra usan splits completos frente a `limit=500` en Alza, por lo que no son estrictamente equivalentes.
- Sin datos de sesgos: no se documenta una evaluacion de sesgos sociales, de genero o culturales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsilvosa/Alza-1B-A300M-Chat
- Modelo base: https://huggingface.co/hsilvosa/Alza-1B-A300M
- Datasets citados en la model card: https://huggingface.co/datasets/HuggingFaceTB/smoltalk, https://huggingface.co/datasets/allenai/tulu-3-sft-mixture, https://huggingface.co/datasets/nvidia/OpenCodeInstruct, https://huggingface.co/datasets/projecte-aina/RAG_Multilingual, https://huggingface.co/datasets/OpenAssistant/oasst2, https://huggingface.co/datasets/CohereForAI/aya_dataset
- Referencias de Salamandra (BSC-LT): https://huggingface.co/BSC-LT/salamandra-2b, https://huggingface.co/BSC-LT/salamandra-7b
