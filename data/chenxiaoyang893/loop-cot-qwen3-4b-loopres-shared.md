# chenxiaoyang893/Loop-CoT-Qwen3-4B-LoopRes-Shared

## Resumen

Loop-CoT-Qwen3-4B-LoopRes-Shared es un checkpoint experimental de 4.023 millones de parametros (4.02B) derivado de Qwen3-4B-Base y liberado como parte del estudio "Does Looping Really Reduce Chain-of-Thought Length in Reasoning LLMs?" (arXiv:2612.45939). El modelo aplica la tecnica LoopRes (LoopRes Retrofit, variante Weight-Tied Shared Loop), que convierte el backbone original en una red con bucle: 9 capas de prelude, un nucleo compartido de 18 capas ejecutado tres veces y 9 capas de coda, lo que da 72 capas efectivas con un coste de parametros casi iso-parametrico.

El objetivo del trabajo es medir si el "looping" (reutilizar un bloque de capas varias veces) reduce realmente la longitud de las cadenas de razonamiento en modelos de razonamiento entrenados con long-CoT SFT. Este checkpoint concreto es uno de los 16 modelos controlados del paper y esta afinado sobre el subconjunto de matematicas del dataset SII-GAIR-NLP/801 con secuencias de hasta 32.768 tokens.

Es relevante ahora porque permite reproducir y auditar de forma aislada el efecto de una modificacion arquitectonica concreta sobre el coste de inferencia (longitud de CoT) sin cambiar el presupuesto de parametros, algo poco comun en la literatura de razonamiento. La licencia Apache 2.0 y los pesos en safetensors bfloat16 facilitan su inspeccion y reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoopRes (looped transformer) sobre Qwen3-4B-Base: 9 prelude + 18 capas core compartidas x 3 pasadas + 9 coda = 72 capas efectivas |
| Parametros totales | 4.023.154.176 (~4.02B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento SFT uso secuencias de hasta 32.768 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El backbone es Qwen3-4B-Base, al que se le aplica un retrofit LoopRes con pesos atados (weight-tied) en el nucleo compartido: las 18 capas centrales se reutilizan en tres pasadas, sumando 9 capas de prelude y 9 de coda para un total de 72 capas efectivas. El autor indica que el presupuesto de parametros se mantiene practicamente identico (~4.02B) respecto al modelo base, de modo que la comparacion aislaba el efecto del bucle y no del tamano.

El entrenamiento consistio en SFT de long chain-of-thought sobre el subconjunto de matematicas de SII-GAIR-NLP/801, filtrado a L <= 32.768 tokens y con particion disjunta por problema: 13.324 ejemplos de entrenamiento, 656 de validacion y 1.304 de prueba. Se realizaron 5 epocas con batch global de 128, AdamW con LR coseno de 4e-5 a 4e-6, warmup de 10 pasos y semilla 42. No se documenta en la informacion disponible el uso de RLHF, DPO ni RL con verificador. La carga del modelo requiere clonar el repositorio del proyecto y registrar la clase LoopRes antes de instanciar los pesos.

## Capacidades

- Generacion de texto y razonamiento matemático de cadena larga (hasta 32.768 tokens de generacion en la evaluacion).
- Resolucion de problemas de competicion: AIME, HMMT, IMO-Answer y GPQA-Diamond.
- Produccion de trazas CoT extensas (media de 24.886 tokens en la macro de 6 benchmarks).
- Instrucciones en ingles; no se documenta soporte multilingue.
- No se documenta soporte de tool calling, function calling, uso de agentes ni vision.
- No se documenta modo "thinking" explicito con etiquetas think; el razonamiento se emite como texto CoT plano.
- Checkpoint de investigacion orientado a evaluacion controlada, no a producto.

## Casos de uso

- Reproduccion de resultados del paper: cargar el checkpoint con la clase LoopRes del repositorio y ejecutar los scripts de evaluacion sobre AIME26, HMMT, IMO-Ans y GPQA-D con temperature=1.0, top_p=0.7 y max_tokens=32.768.
- Estudio comparativo de eficiencia de inferencia: medir longitud media de CoT y precision frente a los otros 15 checkpoints de control del mismo paper para cuantificar el efecto del bucle.
- Investigacion sobre arquitecturas looped: servir como punto de partida para ablaciones (numero de pasadas, atado de pesos, prelude/coda) sobre un backbone Qwen3-4B.
- Generacion de soluciones matematicas paso a paso en entornos de investigacion: util para construir datasets sinteticos de trazas largas verificables con math-verify.
- Evaluacion de tecnicas de grading y verificacion: el modelo produce respuestas finales en formato de respuesta corta (IMO-Ans), adecuadas para pipelines de evaluacion automatica.
- Benchmarking de servicios de inferencia: al requerir una clase de modelo personalizada, sirve para probar la integracion de arquitecturas no estandar en motores de despliegue propios.

## Benchmarks y rendimiento

Resultados reportados en las tablas 1 y 2 del paper, con temperature=1.0, top_p=0.7, max_tokens=32.768 y grading con math-verify==0.8.0 (8.720 trayectorias en 6 benchmarks):

| Metrica | AIME26 (avg@32) | HMMT 25F (avg@32) | HMMT 25N (avg@32) | HMMT 26F (avg@32) | IMO-Ans (avg@8) | GPQA-D (avg@8) | Macro 6 benchmarks |
|---|---:|---:|---:|---:|---:|---:|---:|
| Precision (%) | 43,23 | 26,04 | 32,81 | 24,91 | 19,28 | 34,91 | 30,20 |
| Longitud media (tokens) | 21.942 | 25.931 | 24.904 | 26.445 | 28.962 | 21.131 | 24.886 |

No se han publicado en la informacion disponible resultados comparativos frente a Qwen3-4B-Base ni frente a los otros checkpoints de control del paper.

## Requisitos de hardware

- VRAM estimada en bfloat16: ~8 GB solo para pesos; con cache KV para 32.768 tokens y batch pequeno, el consumo realista se situa por encima de 16 GB, por lo que 16 GB puede ser insuficiente en configuraciones de contexto maximo.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para evaluacion con contexto completo y avg@32; RTX 4090 (24 GB) es viable con batch 1 y contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090 con batch 1, aunque las trazas de ~25.000 tokens hacen que el coste de decodificacion sea elevado.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la carga requiere el repositorio Lankshdj/Loop y registrar la clase LoopRes. No hay versiones cuantizadas publicadas.
- Latencia y throughput: no disponibles. Como referencia de coste, la evaluacion del paper genero hasta 32.768 tokens por trayectoria con una media de 24.886 tokens, lo que implica decodificaciones muy largas por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop-CoT-Qwen3-4B-LoopRes-Shared | ~4,02B (72 capas efectivas) | No disponible (SFT hasta 32.768) | Macro 6 benchmarks 30,20% con 24.886 tokens medios | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen3-4B-Base | ~4,02B | No disponible en esta ficha | No disponible (no reportado en la informacion) | Apache 2.0 | Hugging Face |
| Otros 15 checkpoints de control del paper | ~4,02B | No disponible | No disponible en la informacion proporcionada | Apache 2.0 (segun el paper) | Hugging Face |

No hay en la informacion proporcionada datos de rendimiento de los modelos comparables, por lo que la comparativa de resultados queda pendiente de consultar las tablas del paper.

## Limitaciones y advertencias

- Modelo de investigacion sin pipeline asignado, 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por terceros.
- Solo ingles; no se documenta multilingue, por lo que el uso en castellano degradaria la calidad.
- Riesgo de alucinacion estandar en tareas de razonamiento largo: las trazas de ~25.000 tokens aumentan la probabilidad de errores acumulados y de derivas no verificadas.
- Requiere codigo externo (repositorio Lankshdj/Loop) para cargar los pesos; no es un checkpoint plug-and-play en transformers ni en motores de inferencia habituales.
- No se documentan versiones cuantizadas, lo que limita el despliegue en hardware modesto.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto experimental sobre Qwen3-4B-Base: conviene revisar tambien las condiciones de la licencia del modelo base y del dataset SII-GAIR-NLP/801 antes de reutilizar los pesos.
- El entrenamiento se limito a matematicas: el rendimiento fuera de ese dominio (codigo, agentes, tool calling) no esta documentado.
- No se ha publicado evaluacion de sesgos ni de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/chenxiaoyang893/Loop-CoT-Qwen3-4B-LoopRes-Shared
- Paper: https://arxiv.org/abs/2612.45939
- Codigo: https://github.com/Lankshdj/Loop
- Dataset: https://huggingface.co/datasets/SII-GAIR-NLP/801
