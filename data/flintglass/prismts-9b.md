# flintglass/PrismTS-9B

## Resumen

PrismTS-9B es un adaptador LoRA de tipo PEFT, publicado por el usuario flintglass, que especializa el modelo base Qwen/Qwen3.5-9B en la generacion de codigo TypeScript 5.7 estricto y Node.js 22. El adaptador se entrena sobre el corpus sintetico flintglass/PrismTS-Hard-Corpus y se valida en vivo con el compilador oficial Microsoft tsc 5.7.2 (modo strict, noUncheckedIndexedAccess y noImplicitOverride, sin any ni @ts-ignore) y con pruebas unitarias ejecutadas mediante node v22.12.0 --test.

El modelo resuelve un problema muy concreto: los modelos generalistas rara vez producen TypeScript que pase la comprobacion estricta de tipos a la primera. Segun la model card, el adaptador eleva la tasa de aprobacion Pass@1 en el benchmark hard_test (n=500) del 6,40% del base sin ajuste al 56,20%, una mejora de +49,80 puntos, y reduce el consumo medio de tokens de 1330,3 a 920,6 (-30,8%). El repo ocupa 0,2 GB, lo que confirma que se distribuyen unicamente los pesos del adaptador y no el modelo completo.

Es relevante porque demuestra que un ajuste LoRA de bajo coste sobre un modelo de 9B puede acercarse al rendimiento de modelos frontera de 31B a 120B en una tarea de codigo muy restringida, manteniendo licencia Apache-2.0 y un formato ligero de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA PEFT sobre Qwen/Qwen3.5-9B) |
| Parametros totales | No disponible (adaptador LoRA; tamano del repo 0,2 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; existe una variante GGUF en flintglass/PrismTS-9B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repo hermano PrismTS-9B-GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante PEFT sobre el modelo base Qwen/Qwen3.5-9B. No se publica el rango LoRA, la tasa de aprendizaje, el numero de pasos ni el detalle de la configuracion de entrenamiento. El corpus de entrenamiento es flintglass/PrismTS-Hard-Corpus, descrito como 100% Apache-2.0 y compuesto por tareas sinteticas de TypeScript 5.7 estricto de modulo unico, verificadas con tsc --strict --noUncheckedIndexedAccess y node --test.

El checkpoint final se selecciona estrictamente sobre el conjunto de validacion (n=300) en la epoca 2. La model card incluye una divulgacion explicita de que la distribucion de entrenamiento y evaluacion es sintetica y de modulo unico, y advierte de que las aplicaciones web reales pueden implicar frameworks externos, APIs del DOM y monorepos multi-paquete. No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de codigo TypeScript 5.7 conforme al modo strict, con noUncheckedIndexedAccess y noImplicitOverride activados.
- Produccion de codigo sin uso de any ni directivas @ts-ignore, segun los criterios de evaluacion del autor.
- Generacion de codigo Node.js 22 con pruebas unitarias ejecutables mediante node --test.
- Soporte de tipos estrictos y manejo de tipos indexados sin comprobacion de acceso.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Generacion de modulos TypeScript aislados: el modelo produce funciones o modulos de un solo archivo que compilan con tsc --strict, adecuado para utilidades, parsers y validadores que deban integrarse en un pipeline con comprobacion de tipos obligatoria.
- Creacion de pruebas unitarias Node.js: puede generar suites ejecutables con node --test para funciones existentes, aprovechando su entrenamiento sobre tareas verificadas con el runner nativo de Node 22.
- Migracion de codigo JavaScript a TypeScript estricto: el adaptador puede anotar tipos y resolver accesos indexados sin comprobacion, reduciendo el trabajo manual de tipado en modulos pequenos.
- Asistente de revision en CI: integrado en un pipeline que ejecute tsc --strict sobre el codigo generado, el modelo sirve para proponer parches que se validan automaticamente antes de fusionar.
- Refactorizacion de tipos en librerias pequenas: util para eliminar any y @ts-ignore en modulos concretos, ya que esos patrones estan penalizados en su criterio de evaluacion.
- Generacion de codigo para entornos con requisitos de licencia permisiva: al ser Apache-2.0 tanto el adaptador como el corpus, encaja en proyectos que no admiten licencias copyleft o restrictivas.
- Prototipado de APIs Node.js sin dependencias externas: su enfoque en modulo unico y en APIs nativas de Node 22 lo hace util para scripts y servicios ligeros.

## Benchmarks y rendimiento

Resultados publicados en la model card para el benchmark hard_test (n=500), evaluados con tsc 5.7.2 en modo strict y node v22.12.0 --test:

| Modelo | All-StrictTS Pass@1 | tsc --strict | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismTS-9B (Trained, Ep 2) | 56,20% | 74,6% | 68,4% | 57,6% | 920,6 |
| Qwen/Qwen3.5-9B (Zero-Shot Base) | 6,40% | 14,8% | 9,2% | 8,2% | 1330,3 |
| Gemma-4-31B-IT (Frontier Zero-Shot) | 59,20% | 70,6% | 69,2% | 61,4% | 1231,1 |
| GPT-OSS-120B (Frontier Zero-Shot) | 53,60% | 65,2% | 63,8% | 55,2% | 2431,1 |
| DeepSeek-V3.2 (Frontier Zero-Shot) | 46,80% | 64,0% | 58,4% | 49,0% | 1129,4 |
| Qwen3.8-27B (Frontier Zero-Shot) | 43,80% | 55,4% | 51,0% | 45,2% | 1372,5 |
| Qwen3.6-35B-A3B (Frontier Zero-Shot) | 24,80% | 43,0% | 37,4% | 31,6% | 1559,1 |

Metricas derivadas declaradas por el autor: ganancia neta frente al base identico de +49,80 puntos (6,40% a 56,20%) y eficiencia de tokens de -30,8% (1330,3 a 920,6). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al ser un adaptador LoRA sobre un modelo base de 9B, la inferencia requiere cargar el base Qwen/Qwen3.5-9B completo mas el adaptador; el repo del adaptador ocupa 0,2 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del base (9B), cabria esperar ejecucion en GPU de consumo con cuantizacion, pero el autor no publica requisitos.
- Cabe en GPU de consumo: no confirmado en la model card; existe una variante GGUF en flintglass/PrismTS-9B-GGUF destinada a Ollama, llama.cpp y LM Studio, lo que sugiere despliegue local.
- Opciones de despliegue: Ollama, llama.cpp y LM Studio mediante la variante GGUF; el adaptador PEFT en safetensors requiere cargar el base con una libreria compatible con PEFT (no se detalla cuales).
- Latencia y throughput: no disponibles. El unico dato relacionado es el consumo medio de tokens por tarea en el benchmark (920,6 tokens en el modelo ajustado frente a 1330,3 en el base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismTS-9B | 9B (base) + LoRA | No disponible | 56,20% | Apache-2.0 | Adaptador PEFT y GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | 6,40% | No disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | 31B | No disponible | 59,20% | No disponible en la informacion | No disponible en la informacion |
| GPT-OSS-120B | 120B | No disponible | 53,60% | No disponible en la informacion | No disponible en la informacion |
| DeepSeek-V3.2 | No disponible | No disponible | 46,80% | No disponible en la informacion | No disponible en la informacion |

La comparativa se limita a los datos del benchmark del autor; no se dispone de informacion sobre contexto, licencia ni disponibilidad de los modelos frontera citados.

## Limitaciones y advertencias

- Distribucion sintetica: el entrenamiento y la evaluacion usan tareas sinteticas de modulo unico; el rendimiento en aplicaciones reales con frameworks, DOM y monorepos puede degradarse.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la model card; el codigo generado debe validarse siempre con tsc y pruebas antes de usarse.
- Idioma: solo ingles declarado; el soporte de otros idiomas, incluido el castellano, no esta documentado.
- Contexto: la longitud de contexto no se publica, lo que impide garantizar el manejo de archivos grandes o conversaciones multi-turno extensas.
- Licencia: Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen3.5-9B, no detallada en la informacion disponible.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento continuado.
- Despliegue: el adaptador no es autonomo; requiere el modelo base completo, y no se documentan requisitos de hardware ni latencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismTS-9B
- Variante GGUF: https://huggingface.co/flintglass/PrismTS-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
