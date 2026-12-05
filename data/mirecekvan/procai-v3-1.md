# MirecekVan/procai-v3-1

## Resumen

ProcAI v3.1 es un modelo de lenguaje en ingles de 93 millones de parametros desarrollado por Miroslav Vanek (MirecekVan) que prescinde por completo del nucleo transformer convencional. En su lugar combina 14 bloques de recurrencia lineal con compuertas paralelas (PGLR) y solo 2 bloques de atencion de ventana deslizante de 512 tokens, con una dimension oculta de 640 y un vocabulario de 12.000 tokens con embeddings atados. Fue entrenado desde cero en una unica GPU RTX 3070 Laptop de 8 GB y esta disenado explicitamente para inferencia en CPU.

La innovacion principal es que el estado de generacion tiene tamano fijo (aproximadamente 1,35 millones de numeros, unos 5 MB) independientemente de la longitud de la conversacion: el coste por token es identico en la posicion 100 y en la 1.000.000. Esto lo convierte en un artefacto de investigacion interesante para estudiar arquitecturas recurrentes eficientes, no en un asistente listo para produccion. El autor lo describe literalmente como "un artefacto de investigacion, no un asistente".

La version 3.1 anade 14.500 pasos de continuacion sobre tareas sinteticas cortas con perdida solo en la respuesta, lo que eleva el acierto en aritmetica retenida del 2 % al 63 %, a costa de un 5 % mas de perplejidad en texto ordinario. El modelo es base, sin ajuste de instrucciones ni de seguridad, y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida no-transformer: 14 bloques PGLR (recurrencia lineal con compuertas) + 2 bloques de atencion de ventana deslizante (ventana 512, 8 cabezas, RoPE) |
| Parametros totales | 93 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de atencion de 512 tokens; estado fijo que permite prompts de hasta 1M de tokens con recall degradado mas alla de ~500 tokens |
| Tipos de cuantizacion | no disponible (pesos en fp32 y bf16; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, `torch.load` con `weights_only=True`); fp32 (373 MB) y bf16 (187 MB); tokenizador BPE JSON embebido |

## Arquitectura y entrenamiento

Cada uno de los 16 bloques sigue el patron RMSNorm → convolucion causal depthwise (k=4) → RMSNorm → mixer → RMSNorm → MLP SiLU, con conexiones residuales. El mixer es de dos tipos: PGLR en 14 bloques, una recurrencia lineal con compuertas paralelas donde compuertas de olvido y entrada junto con un candidato tanh actualizan un estado matricial por token; el entrenamiento resuelve la recurrencia para todas las posiciones a la vez mediante un escaneo asociativo de Hillis-Steele, y la generacion requiere un unico multiply-add por canal y token. Los bloques 5 y 11 usan atencion causal de ventana deslizante con 8 cabezas y RoPE para proporcionar recall exacto dentro de la ventana, algo en lo que las recurrencias puras fallan. La dimension oculta es 640 y el vocabulario de 12.000 tokens usa embeddings atados; los numeros se tokenizan digito a digito.

El entrenamiento consta de 120.000 pasos desde cero sobre 1,97 mil millones de tokens (Muon + AdamW, schedule WSD, bf16, ~70 horas de computo en una RTX 3070 Laptop de 80 W), seguidos de 14.500 pasos de continuacion (0,24 mil millones de tokens) sobre tareas sinteticas cortas con perdida solo en la respuesta y un replay de ~110 millones de tokens del corpus original. Los datos base son 1,9 millones de documentos (9,4 GB de texto) provenientes de FineWeb-Edu, DCLM-baseline, Cosmopedia, FineMath y CodeSearchNet; la receta exacta del corpus nunca se registro, por lo que no puede reconstruirse byte a byte.

## Capacidades

- Generacion de texto en ingles sobre un modelo base sin ajuste de instrucciones.
- Aritmetica corta: sumas y restas de 2-3 digitos con 68-88 % de acierto; productos superiores a 12x12 con 25 %; division con 30 %; suma de 4 digitos con 1 de cada 40.
- Razonamiento de tareas cortas: 36 de 53 tareas fijas de evaluacion resueltas por coincidencia de subcadena en v3.1 (frente a 18 en v3).
- Estado de conversacion persistente: el estado puede guardarse a fichero, restaurarse y bifurcarse (API `procai.state`, demo en `scripts/state_demo.py`).
- Sin soporte de tool calling ni function calling.
- Sin modo de razonamiento extendido, vision ni audio.
- Sin capacidades multilingues: solo ingles.
- Sin generalizacion de longitud: `27 + 35` se responde correctamente como `64`, pero el modelo no extrapola a operandos mas largos de los vistos en entrenamiento.

## Casos de uso

- Investigacion en arquitecturas recurrentes eficientes: el modelo sirve como banco de pruebas reproducible para estudiar recurrencias lineales con compuertas frente a atencion, con codigo de entrenamiento y evaluacion publicados en el repositorio.
- Inferencia en CPU de bajo coste: con ~60 tok/s en una sola conversacion y ~1.500 tok/s en lote (B=128) en un i7-11800H, encaja en escenarios de generacion de texto donde no hay GPU disponible.
- Procesamiento de documentos muy largos con estado fijo: un prompt de 1M de tokens se prellena en ~45 s en la GPU del portatil consumiendo menos de 1 GiB, lo que permite experimentar con flujos de lectura de documentos extensos aunque el recall mas alla de 500 tokens sea deficiente.
- Demostraciones educativas de mecanismos de atencion y recurrencia: la separacion explicita entre bloques PGLR y bloques de atencion de ventana facilita explicar en clase que aporta cada mecanismo.
- Pruebas de aritmetica basica controlada: util como baseline para medir cuanto aprende un modelo de 93M en sumas y restas de 2-3 digitos con tokenizacion digito a digito.
- Experimentos de bifurcacion de estado: la capacidad de guardar y bifurcar el estado de conversacion permite explorar tecnicas de branching en generacion sin recalcular el prefijo.
- Evaluacion de tecnicas de entrenamiento descartadas: el repositorio conserva los experimentos fallidos (prediccion multi-token, filtrado por sorpresa, cuatro optimizadores alternativos, rejection sampling y fine-tuning con mezcla de razonamiento), utiles como referencia negativa.

## Benchmarks y rendimiento

| Metrica | v3 base | v3.1 |
|---|---|---|
| 53 tareas fijas (`eval_reason.py`), coincidencia de subcadena | 18/53 | 36/53 |
| Mismas tareas, la primera salida debe ser la respuesta | 15/53 | 34/53 |
| Aritmetica retenida (400 problemas nunca vistos) | 9 (2 %) | 252 (63 %) |
| Perdida en texto sin digitos | 2,234 | 2,283 (+5 % perplejidad) |

Rendimiento medido en i7-11800H + RTX 3070 Laptop:

| Escenario | CPU | GPU |
|---|---|---|
| Una conversacion | ~60 tok/s | ~180 tok/s |
| En lote (B=128) | ~1.500 tok/s | ~12.000 tok/s |
| Prefill de 1M tokens | ~7 min | ~45 s, menos de 1 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GiB para el prefill de 1M tokens en GPU; los pesos bf16 ocupan 187 MB y los fp32 373 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; el autor lo entreno y probo en una RTX 3070 Laptop de 8 GB. Cabe holgadamente en GTX 1650, RTX 3050, RTX 4060 y superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el modelo usa codigo personalizado (`custom-code`) y se carga con `torch.load`; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI. El repositorio incluye `chat.py` como punto de entrada.
- Latencia y throughput: ~60 tok/s en CPU de una conversacion, ~180 tok/s en GPU; ~1.500 tok/s (CPU) y ~12.000 tok/s (GPU) en lote de 128.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| ProcAI v3.1 | 93M | Ventana 512, estado fijo para prompts largos | Hibrida PGLR + atencion ventana | Apache 2.0 | Base, solo ingles, sin benchmarks estandar |
| GPT-2 small | 124M | 1.024 | Transformer | MIT | Referencia clasica de modelos pequenos en ingles |
| Qwen2.5-0.5B | 494M | 32.768 | Transformer | Apache 2.0 | Mayor capacidad, ajuste de instrucciones disponible |
| SmolLM2-135M | 135M | 8.192 | Transformer | Apache 2.0 | Entrenado en varios billones de tokens, con version instruct |

La comparacion directa es dificil porque ProcAI v3.1 no publica resultados en benchmarks estandar y su proposito es la investigacion arquitectonica, no la competicion en tareas. Frente a GPT-2 small o SmolLM2-135M, ofrece un estado de generacion de tamano constante y un coste por token independiente de la longitud, pero con menor conocimiento factual y sin ajuste de instrucciones.

## Limitaciones y advertencias

- Modelo base sin ajuste de seguridad ni de instrucciones: no debe desplegarse como asistente sin capas adicionales.
- Solo ingles; no hay soporte multilingue.
- El recall mas alla de ~500 tokens no funciona: la ventana de atencion es de 512 y las recurrencias puras no compensan la perdida.
- Perplejidad un 5 % superior a la version v3 en texto ordinario, como coste del ajuste en tareas sinteticas.
- Aritmetica limitada a operandos cortos: sin generalizacion de longitud ni a productos grandes o divisiones.
- Los hechos que el modelo no aprendio durante el entrenamiento permanecen incorrectos; riesgo alto de alucinacion en conocimiento factual.
- La receta exacta del corpus de entrenamiento no se registro y no puede reconstruirse; los datasets de origen tienen licencias distintas (algunos con acceso restringido) que no se aclararon individualmente antes de la publicacion, lo que supone un riesgo legal para uso comercial pese a la licencia Apache 2.0 del modelo.
- Requiere codigo personalizado para cargar y ejecutar; no hay integracion con los runners de inferencia habituales.

## Enlaces

- Hugging Face: https://huggingface.co/MirecekVan/procai-v3-1
- Repositorio GitHub: https://github.com/mirecekvan/procai
- Documentacion de arquitectura: https://github.com/mirecekvan/procai/blob/main/docs/ARCHITECTURE.md
- Plan de razonamiento: https://github.com/mirecekvan/procai/blob/main/docs/REASONING_PLAN.md
- Ideas y experimentos descartados: https://github.com/mirecekvan/procai/blob/main/docs/ideas.md
