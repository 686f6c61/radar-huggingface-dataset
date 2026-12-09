# idopinto/Wonda-Qwen3-8B-nt-V2-gt2-LoRA-e2

## Resumen

Wonda-Qwen3-8B-nt-V2-gt2-LoRA-e2 es un adaptador LoRA publicado por el investigador Ido Pinto (con coautoria de Yizhak Yisrael Elboher, Haoze Wu, Nina Narodytska y Guy Katz) sobre el modelo base Qwen/Qwen3-8B. No es un modelo de proposito general: esta especializado en la generacion de invariantes de bucle para programas en C, que despues se inyectan en el verificador simbolico UAutomizer para acelerar la demostracion de propiedades de correccion. Forma parte del proyecto WONDA, presentado en el paper "Not All Invariants Are Equal: Curating Training Data to Accelerate Program Verification with SLMs" (ICML 2026, arXiv:2603.15510).

El modelo resuelve un cuello de botella concreto en la verificacion formal de software: los verificadores simbolicos como UAutomizer a menudo fallan o tardan mucho porque no encuentran invariantes de bucle lo bastante fuertes. WONDA propone un modelo pequeno de lenguaje (SLM, 8B parametros) afinado con datos curados de invariantes (grado de calidad >= 2) que genera una unica expresion booleana en C por marcador de bucle, en formato JSON. El resultado es una mejora medible en la tasa de verificacion correcta y en el tiempo end-to-end.

La relevancia actual radica en que demuestra que un SLM de 8B, afinado con LoRA sobre Qwen3, puede superar a un verificador simbolico puro en una tarea de razonamiento formal, con un coste computacional muy inferior al de modelos frontera. El adaptador se distribuye bajo licencia Apache 2.0 y ocupa 5,5 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA (r=128, alpha=64) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors del adaptador; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (la model card no los declara; el entrenamiento es en ingles tecnico sobre C) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA sobre Qwen3-8B) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rango 128, alpha 64) entrenado durante 2 epocas sobre el modelo base Qwen3-8B, que es un transformer decoder-only de 8B parametros. El entrenamiento se realizo mediante SFT (supervised fine-tuning) con la libreria TRL, sobre el dataset idopinto/Wonda-Training-Dataset-Full en su version V2, filtrado por grado de calidad >= 2. El modo de generacion es no-thinking (la model card indica explicitamente `enable_thinking=False`), lo que implica que el adaptador se entreno sin cadenas de razonamiento explicitas.

La innovacion principal no esta en la arquitectura sino en la curacion de datos: el paper sostiene que "no todos los invariantes son iguales" y que filtrar por calidad (grado >= 2) acelera la verificacion mas que entrenar con volumen bruto. La salida del modelo es un unico objeto JSON con las claves `marker` (el marcador de bucle objetivo) y `content` (una expresion booleana valida en C). El modelo se usa en un bucle con UAutomizer: el verificador propone el marcador, el modelo genera el invariante y el verificador lo comprueba.

## Capacidades

- Generacion de invariantes de bucle en C para un marcador `INVARIANT_MARKER_k()` dado.
- Produccion de una unica expresion booleana en C por invocacion, en formato JSON estricto.
- Razonamiento sobre programas C instrumentados con aserciones y marcadores de bucle.
- Modo de generacion no-thinking (entrenado sin etiquetas think).
- No soporta tool calling ni function calling de forma nativa segun la informacion disponible.
- No se documentan capacidades de vision, audio ni agentes multi-paso.
- Capacidades multilingues: no disponibles; el entrenamiento es en ingles tecnico.

## Casos de uso

- Verificacion formal de programas C en produccion: el modelo se integra en un pipeline con UAutomizer para generar invariantes que permitan demostrar aserciones que el verificador solo no puede probar. Es adecuado por su salida JSON estricta y su especializacion en la tarea.
- Aceleracion de pipelines de CI/CD con verificacion formal: dado un programa instrumentado, el modelo genera invariantes en milisegundos (256 tokens maximos) y reduce el tiempo end-to-end de verificacion de 181,7 s a 166,7 s en el split Hard de InvBench.
- Investigacion en verificacion de software: sirve como baseline reproducible para experimentos con invariantes, dado que el codigo y el dataset son publicos.
- Generacion de candidatos de invariantes para revision humana: en entornos donde el verificador no cierra la prueba, el modelo propone expresiones que un ingeniero puede revisar y reforzar.
- Educacion en metodos formales: permite ilustrar como un SLM puede asistir a un verificador simbolico en la construccion de invariantes inductivos.
- Prototipado rapido de asistentes de verificacion: al ser un adaptador LoRA sobre Qwen3-8B, se puede desplegar junto al modelo base en una sola GPU y experimentar con distintos prompts de sistema.
- Benchmarking de tecnicas de curacion de datos: el modelo y su dataset permiten reproducir el resultado del paper sobre InvBench.

## Benchmarks y rendimiento

Resultados en el split Hard de InvBench, media de 3 ejecuciones, segun la model card:

| Metrica | Base (Qwen3-8B) | Este modelo | Baseline solo verificador |
|---|---|---|---|
| Correct (%) | 23,8 | 42,8 | no disponible |
| Speedup rate (%) | 10,8 | 21,7 | no disponible |
| End-to-end VBP (s) | 181,7 | 166,7 | 193 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 5,5 GB en el repo, pero requiere cargar el modelo base Qwen3-8B. En fp16 el modelo base necesita aproximadamente 16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 para despliegue de alta concurrencia; RTX 4090 (24 GB) para fp16 en una sola GPU; RTX 3090 (24 GB) tambien valida en fp16.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en fp16, y en GPUs de 8-12 GB con cuantizacion 4/8 bits.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card), vLLM, TGI y llama.cpp (previa conversion del adaptador y del modelo base a GGUF).
- Latencia y throughput: no disponibles de forma directa; la generacion esta limitada a 256 tokens nuevos por invocacion segun el ejemplo de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wonda-Qwen3-8B-nt-V2-gt2-LoRA-e2 | 8B (LoRA) | no disponible | Invariantes de bucle en C | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8B | no disponible | Proposito general | Apache 2.0 | Hugging Face |
| Verificador UAutomizer (solo) | no aplica | no aplica | Verificacion simbolica | no disponible | Herramienta externa |

No se dispone de informacion sobre otros modelos especializados en generacion de invariantes con los que comparar directamente.

## Limitaciones y advertencias

- Especializacion estrecha: solo genera invariantes de bucle para C; no es un modelo de proposito general y su rendimiento fuera de esa tarea no esta documentado.
- Entrenado en modo no-thinking; no se debe esperar razonamiento explicito ni cadenas de pensamiento.
- Salida restringida a un unico objeto JSON con las claves `marker` y `content`; no admite tool calling ni formatos alternativos.
- Riesgo de alucinacion: puede generar invariantes sintacticamente validos pero no inductivos o no utiles para el verificador; el bucle con UAutomizer es necesario para filtrar.
- Idiomas no declarados; el entrenamiento es en ingles tecnico, por lo que el soporte multilingue no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B tiene su propia licencia que debe respetarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en produccion por terceros.
- La fecha de creacion (2026-01-19) y la referencia a ICML 2026 indican que el material es reciente; la validacion independiente es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/idopinto/Wonda-Qwen3-8B-nt-V2-gt2-LoRA-e2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset: https://huggingface.co/datasets/idopinto/Wonda-Training-Dataset-Full
- Paper (ICML 2026): https://proceedings.mlr.press/v306/pinto26a.html
- arXiv: https://arxiv.org/abs/2603.15510
- Codigo: https://github.com/idopinto/wonda
- Project page: https://idopinto.github.io/wonda-project-page/
