# idopinto/Wonda-Qwen3-4B-Instruct-2507-V2-gt2-e2

## Resumen

Wonda-Qwen3-4B-Instruct-2507-V2-gt2-e2 es un ajuste fino supervisado (SFT) de Qwen/Qwen3-4B-Instruct-2507, desarrollado por Ido Pinto en el marco del proyecto WONDA y presentado en el articulo "Not All Invariants Are Equal: Curating Training Data to Accelerate Program Verification with SLMs" (ICML 2026, arXiv:2603.15510). No es un modelo de proposito general: esta especializado en generar invariantes de bucle para programas en C que permitan a un verificador simbolico (UAutomizer) demostrar propiedades de forma mas rapida.

El modelo resuelve un cuello de botella concreto en la verificacion formal de software: la necesidad de anotar manualmente invariantes de bucle inductivos. Dado un programa C instrumentado con marcadores de bucle y una asercion objetivo, el modelo emite un unico objeto JSON con el marcador y una expresion booleana en C que actua como invariante. La clave del trabajo es la curacion de datos de entrenamiento: solo se usan invariantes con grado de calidad mayor o igual a 2 (V2), lo que segun los autores mejora sustancialmente la tasa de verificacion frente al modelo base.

Arquitectura transformer densa de 4.022 millones de parametros heredada de Qwen3, con contexto nativo de 262.144 tokens en el modelo base (no confirmado para este ajuste). El modelo es pequeno, se distribuye bajo licencia Apache 2.0 y esta pensado para integrarse en un bucle verificar-generar-verificar junto a UAutomizer, no como asistente conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible para este ajuste (modelo base Qwen3-4B-Instruct-2507: 262.144 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; el modelo base admite cuantizacion GGUF/AWQ/BnB via ecosistema) |
| Idiomas soportados | no disponible (el modelo base es multilingue; la tarea esta formulada en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4.000 millones de parametros. Sobre esa base se aplica un ajuste fino supervisado (SFT) con la libreria TRL, durante 2 epocas, sobre el dataset idopinto/Wonda-Training-Dataset-Full en su version V2, restringido a invariantes con grado de calidad mayor o igual a 2. No se menciona RLHF ni DPO en la informacion disponible.

La innovacion tecnica central no esta en la arquitectura sino en la curacion del dataset: el articulo sostiene que no todos los invariantes son igualmente utiles para el verificador, y que filtrar por calidad (grado 2 o superior) acelera la verificacion mas que entrenar con volumen indiscriminado de datos. El formato de salida se fija mediante un system prompt que obliga a emitir un unico objeto JSON con las claves "marker" y "content", donde "content" es una expresion booleana C valida. El modelo se evalua en el split "hard" de InvBench con UAutomizer como verificador de referencia.

## Capacidades

- Generacion de invariantes de bucle en C para un marcador de bucle concreto dentro de un programa instrumentado.
- Produccion de salida estructurada en JSON de una sola linea con las claves "marker" y "content".
- Razonamiento sobre propiedades de programas: el invariante propuesto debe ser inductivo y suficiente para demostrar la asercion objetivo.
- Integracion en un bucle de verificacion automatica con UAutomizer (generar invariante, verificar, reintentar).
- Comprension de programas C con anotaciones __VERIFIER_nondet_int y aserciones assert.
- Capacidad conversacional heredada del modelo base (formato chat con apply_chat_template), aunque el ajuste esta orientado a la tarea de invariantes.
- Soporte de tool calling y agentes: no documentado en la informacion disponible.
- Capacidades de vision o audio: no disponibles (modelo de texto).

## Casos de uso

- Verificacion formal de software C en produccion: el modelo se inserta en un pipeline donde UAutomizer intenta demostrar una asercion; cuando falla por falta de invariantes, el modelo propone uno para el marcador problematico y el verificador reintenta. Es su caso de uso principal y el que reporta mejoras medibles.
- Analisis de seguridad de codigo embebido: para kernels o drivers en C con bucles sobre buffers, generar invariantes que acoten indices y eviten desbordamientos antes de la certificacion.
- Integracion en CI/CD: ejecutar la generacion de invariantes como paso previo a la verificacion simbolica en cada pull request, reduciendo el tiempo de verificacion end-to-end de 185,7 s a 165,7 s en el split hard de InvBench.
- Investigacion en verificacion asistida por IA: servir como linea base reproducible para experimentos de curacion de datos y SLMs en verificacion formal, con codigo publico en el repositorio wonda.
- Docencia en metodos formales: generar invariantes candidatos para que estudiantes comparen con sus propias anotaciones y entiendan por que un invariante es inductivo o no.
- Aumento de datasets de verificacion: producir invariantes candidatos a gran escala que luego se filtren por calidad (el propio articulo propone este flujo de curacion).
- Prototipado rapido de anotaciones: dado un programa pequeno con un unico bucle y una asercion aritmetica (como el ejemplo sum == n*(n-1)/2), obtener un invariante en segundos en lugar de derivarlo a mano.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split hard de InvBench, media de 3 ejecuciones, comparando el modelo base con este ajuste:

| Metrica | Base (Qwen3-4B-Instruct-2507) | Este modelo | Baseline solo verificador |
|---|---|---|---|
| Correct (%) | 22,8 | 44,4 | no disponible |
| Speedup rate (%) | 11,1 | 24,7 | no disponible |
| End-to-end VBP (s) | 185,7 | 165,7 | 193 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este ajuste. No se deben extrapolar los del modelo base a esta variante especializada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8-9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica 12-16 GB en GPU.
- Cuantizacion a 8 bits: unos 4-5 GB de pesos; a 4 bits: unos 2,5-3 GB, asumiendo que se generen pesos GGUF/AWQ (no publicados en el repo, pero el modelo base los admite).
- GPU recomendadas: A100 40/80 GB o H100 para lotes grandes y maxima longitud de contexto; L40S o RTX 6000 Ada para servicio; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes en fp16 para una sola peticion.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y en tarjetas de 12 GB con cuantizacion de 8 bits.
- Opciones de despliegue: transformers (referencia oficial), vLLM y TGI (el repo incluye el tag text-generation-inference y endpoints_compatible), llama.cpp/Ollama si se generan pesos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. La salida tipica es corta (un objeto JSON con una expresion booleana), por lo que el coste dominante es el prefill del programa C de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wonda-Qwen3-4B-Instruct-2507-V2-gt2-e2 | 4,02 B | no disponible (base: 262.144) | Invariantes de bucle C (SFT especializado) | Apache 2.0 | Hugging Face, 10 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | 262.144 | Proposito general, instruct | Apache 2.0 | Hugging Face, ampliamente usado |
| Alternativas especializadas en verificacion de programas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros SLMs directamente comparables en la tarea de generacion de invariantes para UAutomizer. El articulo de referencia (arXiv:2603.15510) contiene las tablas completas de comparacion, pero no se han incluido en la model card.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para generar invariantes de bucle en C; su uso como asistente general no esta validado y probablemente degrade respecto al modelo base.
- La salida debe ser JSON con las claves "marker" y "content"; fuera de ese formato el modelo puede producir respuestas no parseables.
- Riesgo de alucinacion: puede proponer invariantes sintacticamente validos pero no inductivos o insuficientes para demostrar la asercion. La verificacion con UAutomizer es obligatoria; nunca debe confiarse en el invariante sin comprobacion.
- Tasa de acierto del 44,4 % en el split hard de InvBench: mas de la mitad de las propuestas no logran demostrar la propiedad en ese conjunto, por lo que el bucle de reintentos es imprescindible.
- Idiomas: la tarea y el prompt estan formulados en ingles; no hay datos sobre rendimiento en otros idiomas.
- Sesgos: no documentados en la informacion disponible; al entrenar sobre un dataset curado de invariantes, puede reproducir los sesgos de estilo y las limitaciones de cobertura de ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene sus propios terminos que deben respetarse.
- Modelo con muy poca adopcion (10 descargas, 0 likes): no hay validacion independiente de los resultados reportados por los autores.
- El contexto maximo efectivo para este ajuste no esta documentado; programas C muy largos pueden exceder la ventana practica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idopinto/Wonda-Qwen3-4B-Instruct-2507-V2-gt2-e2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/idopinto/Wonda-Training-Dataset-Full
- Paper (ICML 2026, PMLR): https://proceedings.mlr.press/v306/pinto26a.html
- arXiv: https://arxiv.org/abs/2603.15510
- Codigo: https://github.com/idopinto/wonda
- Project page: https://idopinto.github.io/wonda-project-page/
