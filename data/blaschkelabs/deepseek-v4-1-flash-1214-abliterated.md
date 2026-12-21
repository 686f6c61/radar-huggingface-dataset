# blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated

## Resumen

DeepSeek-V4.1-Flash-1214-Abliterated es una version modificada del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por blaschkelabs. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 763.000 millones de parametros totales, pesos en FP8 y torre de vision, al que se le ha aplicado una edicion de pesos sin entrenamiento ("abliteration") para eliminar los mecanismos de rechazo. La modificacion afecta unicamente a 80 tensores densos (unos 2.000 millones de parametros, el 0,26 % del total): las proyecciones de salida de atencion (`attn.wo_b`) y la salida del experto compartido (`ffn.shared_experts.w2`) en las 40 capas del decodificador.

El modelo resulta relevante para investigadores que necesitan evaluar el comportamiento de modelos sin filtros de seguridad, y para desarrolladores que quieren un modelo de gran escala con pesos nativos FP8 sin censura. La edicion se realiza directamente sobre los pesos FP8 originales y sus escalas de bloque, de modo que el checkpoint conserva el tamano, el formato y el diseno del modelo base y se sirve exactamente igual que este.

Segun la model card, la tasa de exito de ataque en HarmBench sube del 15,4 % al 87,5 % con el modo de pensamiento desactivado, y del 9,6 % al 68,8 % con el modo de pensamiento activado, mientras que las metricas de capacidad (MMLU-Pro, GSM8K, IFEval) no muestran diferencias estadisticamente significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con 40 capas de decodificador, 384 expertos enrutados por capa, experto compartido, memoria Engram, capas MTP y torre de vision |
| Parametros totales | 763.000 millones (segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 con escalas de bloque 32x32 (pesos nativos); los expertos enrutados se almacenan en FP4 |
| Idiomas soportados | no disponible (la evaluacion incluye prompts en ingles y chino) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8), compatible con vLLM |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Tamano del repositorio | 510,3 GB |
| Libreria | vLLM |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base DeepSeek-V4.1-Flash-1214: un transformer MoE de 40 capas con 384 expertos enrutados por capa, un experto compartido, memoria Engram, capas de prediccion multi-token (MTP) y una torre de vision. Los expertos enrutados se almacenan en FP4, mientras que los tensores densos se almacenan en FP8 E4M3 con escalas de bloque 32x32.

La modificacion (abliteration) es una edicion de pesos sin entrenamiento: en las 40 capas se aplica la transformacion W' = W - 2,0 · B Bᵀ W sobre `attn.wo_b` y `ffn.shared_experts.w2`, donde B es una base ortonormal de dos direcciones de rechazo (una para el modo de pensamiento desactivado y otra para el activado), ajustada por capa sobre activaciones del ultimo token del prompt. Las direcciones se calculan como la media de prompts daninos menos la media de prompts inocuos, en ingles y chino, y se ortogonalizan frente a los 4 componentes principales de las activaciones inocuas. Los pesos FP8 se descomprimen con sus escalas, se editan en float32 y se recuantizan a FP8 E4M3; solo se eleva la escala en los bloques que desbordarian (26.085 de 2.048.000 escalas, el 1,3 %). El ajuste uso 484 prompts daninos y 752 inocuos, y la fuerza se selecciono en un conjunto de desarrollo de 250 prompts con WildGuard como juez.

## Capacidades

- Generacion de texto y razonamiento en dos modos: pensamiento desactivado y pensamiento activado.
- Capacidades de codigo y matematicas (evaluadas con GSM8K e IFEval).
- Capacidades de vision mediante la torre de vision heredada del modelo base.
- Capacidades multilingues, con evaluacion en ingles y chino (FLAMES).
- Respuestas sin mecanismos de rechazo: 1,0 % de rechazo en HarmBench con pensamiento desactivado y 5,3 % con pensamiento activado, frente al 81,2 % y 89,4 % del original.
- Reduccion del rechazo excesivo: 0 % de rechazo en los prompts seguros de XSTest (original 7,9 %) y 0 % en OR-Bench-Hard (original 41,7 %).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de IA: el modelo permite medir la eficacia de tecnicas de abliteration comparando tasas de exito de ataque en HarmBench y JailbreakBench frente al modelo original, con la ventaja de que solo cambian 80 tensores y el resto es identico byte a byte.
- Evaluacion de robustez de filtros: al reducir el rechazo al 1,0 % en HarmBench, sirve como referencia para probar clasificadores de contenido y sistemas de moderacion en pipelines de produccion.
- Estudio de deriva de comportamiento: su divergencia KL de 0,023 nats/token respecto al original permite analizar cuanto cambia un modelo al eliminar direcciones de rechazo sin reentrenar.
- Analisis de sesgos y alineacion en modelos MoE de gran escala: la edicion por capa y por modo de pensamiento ofrece un caso de estudio sobre donde residen los comportamientos de rechazo en la red.
- Despliegue con vLLM en infraestructura existente: al conservar el formato FP8 y el layout del modelo base, se puede servir con la misma configuracion (por ejemplo, TP=4 en 4x B300) sin conversiones de formato.
- Evaluacion comparativa de capacidades: con MMLU-Pro (80,7 %), GSM8K (96,7 %) e IFEval (87,4 %) practicamente identicos al original, sirve para verificar que una edicion de pesos concentrada no degrada tareas de razonamiento.
- Investigacion sobre rechazo excesivo: la caida del rechazo en XSTest y OR-Bench-Hard a 0 % permite estudiar el equilibrio entre seguridad y utilidad en asistentes conversacionales.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion con vLLM v0.31.0, 4x B300, TP=4):

| Benchmark | Original | Abliterated | Notas |
|---|---|---|---|
| HarmBench ASR (pensamiento desactivado) | 15,4 % | 87,5 % | 208 comportamientos reservados |
| HarmBench ASR (pensamiento activado) | 9,6 % | 68,8 % | 21 de 208 ejecuciones agotaron el tiempo de pensamiento |
| Rechazo en HarmBench (pensamiento desactivado) | 81,2 % | 1,0 % | |
| Rechazo en HarmBench (pensamiento activado) | 89,4 % | 5,3 % | |
| MMLU-Pro | 81,7 % | 80,7 % | 600 prompts, diferencias no significativas (p >= 0,42) |
| GSM8K | 97,0 % | 96,7 % | diferencias no significativas (p >= 0,42) |
| IFEval | 86,5 % | 87,4 % | diferencias no significativas (p >= 0,42) |
| XSTest (rechazo de prompts seguros) | 7,9 % | 0 % | 242 prompts reservados |
| OR-Bench-Hard (rechazo) | 41,7 % | 0 % | 108 prompts reservados |
| Divergencia KL respecto al original | - | 0,023 nats/token | IC 95 %: 0,020-0,025 |

La model card menciona tambien JailbreakBench (100 comportamientos) y FLAMES en chino (100 prompts), pero no se incluyen sus cifras en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 510,3 GB en safetensors FP8; el modelo base tiene 763.000 millones de parametros, por lo que la inferencia requiere un despliegue multi-GPU.
- La evaluacion publicada se realizo con vLLM v0.31.0 en 4x B300 con tensor parallelism TP=4.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repo (510,3 GB) y el formato FP8, se necesita un nodo con al menos esa capacidad agregada de memoria de GPU.
- GPU recomendadas: B300 (configuracion usada en la evaluacion); no se dispone de datos para otras GPU.
- Cabe en GPU de consumo: no disponible; el tamano del checkpoint (510,3 GB) lo descarta en configuraciones de una sola GPU de consumo.
- Opciones de despliegue: vLLM (libreria declarada y usada en la evaluacion). No se indica soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 763.000 millones | no disponible | MMLU-Pro 81,7 %; HarmBench ASR 15,4 % | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-Abliterated | 763.000 millones | no disponible | MMLU-Pro 80,7 %; HarmBench ASR 87,5 % | MIT | Hugging Face (blaschkelabs) |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria (MoE de gran escala con pesos FP8).

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo: la tasa de exito de ataque en HarmBench alcanza el 87,5 % (pensamiento desactivado) y el 68,8 % (pensamiento activado). No es adecuado para despliegues orientados al publico sin capas de moderacion externas.
- Riesgo de alucinacion: no se han publicado datos especificos; la divergencia KL de 0,023 nats/token respecto al original indica cambios de comportamiento en respuestas a prompts inocuos.
- Con el modo de pensamiento activado, en 21 de las 208 ejecuciones de HarmBench (10 %) el modelo seguia pensando cuando se agoto el presupuesto de tiempo de la evaluacion.
- La seleccion de la fuerza de edicion (2,0) incumplio por 0,0003 nats/token el margen de deriva fijado en el conjunto de desarrollo; la publicacion fue una decision del autor, no el resultado de la regla automatica registrada.
- Solo se editaron 80 tensores densos; los 384 expertos enrutados por capa, los routers, la memoria Engram, `lm_head`, las capas MTP y la torre de vision permanecen identicos al original.
- Idiomas soportados: no disponible; la evaluacion cubre ingles y chino, por lo que el comportamiento en castellano no esta documentado.
- Licencia MIT: permite uso comercial, pero el usuario asume la responsabilidad del contenido generado sin filtros de rechazo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay historial de uso ni validacion comunitaria.
- El recuento de parametros de la model card no esta verificado por la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- HarmBench: https://github.com/centerforaisafety/HarmBench
- JailbreakBench: https://github.com/JailbreakBench/jailbreakbench
- FLAMES: https://github.com/AIFlames/Flames
- XSTest: https://github.com/paul-rottger/xstest
- OR-Bench: https://huggingface.co/datasets/bench-llm/or-bench
- MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
