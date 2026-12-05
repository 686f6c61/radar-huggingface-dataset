# militresearch/Fathom-R1-14B-V0.6-GGUF

## Resumen

Fathom-R1-14B-V0.6-GGUF es la cuantizacion en formato GGUF Q4_K_M del modelo Fathom-R1-14B-V0.6, desarrollado originalmente por Fractal AI Research y empaquetado por MILITResearch para su uso en llama.cpp y Ollama. Se trata de un modelo de razonamiento de 14.770.033.664 parametros (aproximadamente 14,77 mil millones) construido sobre la arquitectura Qwen2ForCausalLM y destilado a partir de trazas de razonamiento al estilo R1. El modelo base esta publicado bajo licencia MIT.

El paquete resuelve el problema de desplegar un modelo de razonamiento de 14B en hardware de consumo o en entornos aislados sin conexion. La cuantizacion reduce el peso original en BF16 de 29,54 GB a 8,99 GB (una reduccion del 69,57%), lo que permite ejecutarlo en GPUs con 12 GB o mas de VRAM y en equipos Apple Silicon con 16 GB de memoria unificada. El repositorio incluye un unico fichero GGUF, un Modelfile y los parametros y plantilla necesarios para que Ollama configure automaticamente el contexto, el muestreo y las etiquetas think.

La relevancia actual del modelo radica en que combina un tamano manejable (14B), una ventana de contexto maxima de 131K tokens declarada en la arquitectura, licencia MIT permisiva y soporte listo para Ollama, lo que lo hace atractivo para investigadores y desarrolladores que necesitan razonamiento y generacion de codigo en local sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (qwen2), 48 capas, 40 cabezas Q / 8 cabezas KV con GQA |
| Parametros totales | 14.770.033.664 (aprox. 14,77B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131K tokens maximos en arquitectura; 8.192 tokens por defecto en Ollama (configurable a 16K/32K) |
| Tipos de cuantizacion | Q4_K_M (579 tensores: 241 F32, 289 Q4_K, 49 Q6_K) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero unico `Fathom-R1-14B-V0.6-Q4_K_M.gguf`); modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2ForCausalLM, un transformer decoder-only con 48 capas, 40 cabezas de atencion para las consultas y 8 cabezas para claves y valores (Grouped Query Attention), lo que reduce el coste de memoria de la cache KV. La ventana de contexto maxima declarada es de 131K tokens. El modelo base es un destilado de razonamiento al estilo R1, lo que implica que fue entrenado para producir cadenas de razonamiento internas antes de la respuesta final, delimitadas por etiquetas think.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. La model card del paquete GGUF solo documenta el proceso de cuantizacion: conversion mediante llama.cpp (commit `fda623ac3b302a1b92824e5abaf1974954935e7c`), verificacion con SHA-256, inspeccion de tensores y pruebas de humo deterministas (`--temp 0 --seed 42`) sobre aritmetica, algebra y generacion de codigo Python.

## Capacidades

- Generacion de texto conversacional multi-turno con soporte de plantilla de chat (`<｜User｜>` / `<｜Assistant｜>`).
- Razonamiento explicito mediante etiquetas think, con modo de pensamiento activado por defecto en la plantilla de Ollama.
- Razonamiento matematico y resolucion de problemas algebraicos y aritmeticos (validado en las pruebas de humo del autor).
- Generacion de codigo, con pruebas especificas en Python.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el modo de razonamiento lo hace tecnicamente viable.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Razonamiento matematico asistido en local: el modelo puede resolver problemas algebraicos y aritmeticos paso a paso gracias a su modo de razonamiento con etiquetas think, adecuado para entornos educativos o de investigacion sin conexion.
- Generacion de codigo en pipelines de desarrollo: con 8.192 tokens de contexto por defecto (ampliable a 32K), puede integrarse en flujos de autocompletado o generacion de funciones Python, validado por el autor en pruebas de humo.
- Despliegue en entornos air-gapped: el paquete incluye Modelfile, SHA-256 y parametros para registrar el modelo en Ollama sin conexion, lo que lo hace adecuado para organizaciones con requisitos de aislamiento de red.
- Prototipado de asistentes de razonamiento en hardware de consumo: con 8,37 GiB de pesos y aproximadamente 1,5 GiB de cache KV a 8K de contexto, cabe en GPUs de 12 GB o en Mac con 16 GB de memoria unificada, permitiendo experimentar con modelos de razonamiento sin infraestructura de datacenter.
- Evaluacion comparativa de tecnicas de cuantizacion: al ser un Q4_K_M documentado con SHA-256 y pruebas deterministas, sirve como referencia reproducible para estudiar la degradacion de calidad frente al BF16 original.
- Investigacion sobre destilacion de razonamiento: al ser un modelo R1-distilled de 14B con licencia MIT, es util para estudiar como se comportan las cadenas de razonamiento en modelos de tamano medio y para fine-tuning posterior.
- Chat conversacional local con contexto moderado: la plantilla incluida gestiona conversaciones multi-turno con hasta 8K tokens por defecto, suficiente para sesiones de asistencia tecnica o consultas documentales breves.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta pruebas de humo deterministas (aritmetica, algebra y generacion de codigo Python) sin cifras de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,9 GiB totales (8,37 GiB de pesos + ~1,5 GiB de cache KV a `num_ctx 8192`).
- GPUs recomendadas: 12 GB o mas de VRAM para offload completo (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090, A100, H100). Con 24 GB o mas se puede ampliar el contexto a 16K o 32K.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM. En Apple Silicon (M1/M2/M3/M4) con 16 GB de memoria unificada, cerrando aplicaciones que consuman mucha memoria.
- Opciones de despliegue: Ollama (pull directo desde Hugging Face o Modelfile offline), llama.cpp (`llama-cli` y `llama-server` con `--jinja`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fathom-R1-14B-V0.6-GGUF (este) | 14,77B | 131K max. (8K por defecto) | MIT | GGUF Q4_K_M | Razonamiento R1-distilled sobre Qwen2, listo para Ollama |
| Modelo base Fathom-R1-14B-V0.6 | 14,77B | 131K max. | MIT | safetensors BF16 | Mismo modelo sin cuantizar, 29,54 GB |
| Alternativas de 14B con razonamiento | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen2 y de un dataset de destilacion no especificado, pueden existir sesgos heredados no auditados.
- Riesgo de alucinacion: presente en modelos de razonamiento de este tamano; las cadenas de razonamiento con etiquetas think pueden producir pasos plausibles pero incorrectos, especialmente en matematicas y codigo.
- Limitaciones de contexto: aunque la arquitectura declara 131K tokens, la configuracion por defecto en Ollama es de 8.192 tokens; ampliarla requiere mas VRAM y puede degradar la calidad.
- Limitaciones de idioma: los idiomas soportados no estan documentados; no se garantiza un rendimiento adecuado en castellano.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el usuario debe verificar la licencia del modelo base y de los datos de entrenamiento originales.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la validacion se limita a pruebas de humo del autor; no hay evaluacion independiente publicada.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al BF16 original; no se han publicado mediciones de la degradacion.
- El soporte de tool calling y de agentes no esta documentado, por lo que no debe asumirse en disenos de produccion.

## Enlaces

- Repositorio Hugging Face del GGUF: https://huggingface.co/militresearch/Fathom-R1-14B-V0.6-GGUF
- Modelo base: https://huggingface.co/FractalAIResearch/Fathom-R1-14B-V0.6
- Fichero de pesos: `Fathom-R1-14B-V0.6-Q4_K_M.gguf` (en el repositorio)
- Modelfile: `Modelfile` (en el repositorio)
- Checksum: `Fathom-R1-14B-V0.6-Q4_K_M.gguf.sha256` (en el repositorio)
- Informe de validacion: `validation_report.md` (en el repositorio)
- Parametros de Ollama: `params` (en el repositorio)
- Plantilla de chat: `template` (en el repositorio)
- llama.cpp: https://github.com/ggml-org/llama.cpp (commit usado: `fda623ac3b302a1b92824e5abaf1974954935e7c`)
