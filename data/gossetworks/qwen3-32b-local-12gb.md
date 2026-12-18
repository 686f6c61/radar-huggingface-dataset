# GossetWorks/Qwen3-32B-Local-12GB

## Resumen

Qwen3-32B-Local-12GB (denominado internamente `Gosset E8-G2`) es una version comprimida del modelo denso Qwen/Qwen3-32B de 32.800 millones de parametros, desarrollada por Gosset Works LLC mediante quantizacion consciente del entrenamiento (QAT) nativa sobre la red de reticulos E8. El objetivo es claro: hacer que un modelo de 32B corra integramente en local y sin conexion sobre una unica GPU de consumo de 12 GB (RTX 3060 12 GB, RTX 4070, RTX 5070), escenario donde tanto el BF16 original (~61,0 GiB) como el AWQ 4-bit oficial (18,0 GiB) fallan por falta de memoria.

La innovacion tecnica reside en comprimir las 448 capas lineales del transformer a 2,26 bits por peso (BPW) mediante QAT `gosset_e8_g2_v1`, mientras que `embed_tokens` y `lm_head` usan INT8 simetrico con grupos de 128 y escalas en float32. El resultado son 9,70 GiB de pesos totales, con soporte directo en `transformers` mediante `trust_remote_code=True` y kernels Triton fusionados, sin necesidad de ruedas CUDA personalizadas. Incluye un servidor compatible con la API de OpenAI (`serve.py`) para conectarlo a editores de codigo locales.

La relevancia actual es que demuestra que un modelo de 32B con calidad de codigo y razonamiento puede desplegarse en hardware de consumo, algo que hasta ahora solo lograban modelos de 7B-14B o cuantizaciones agresivas de menor fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3-32B) con cuantizacion E8-G2 QAT y cabezas INT8 |
| Parametros totales | 32,8 mil millones (6.453.709.824 parametros en pesos completos segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 8.192 tokens verificados en 16 GB; 4.096 tokens en 12 GB |
| Tipos de cuantizacion | E8-G2 QAT a 2,26 BPW en capas lineales; INT8 simetrico con grupos de 128 en embeddings y lm_head |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, con codigo personalizado (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-32B, un transformer denso de 32.800 millones de parametros. Gosset Works aplica un proceso de QAT (quantization-aware training) denominado `gosset_e8_g2_v1` sobre las 448 capas lineales del transformer, que concentran 31,2 mil millones de parametros (8,21 GiB). Este esquema comprime cada peso a 2,26 bits por peso apoyandose en la estructura de reticulos E8, y se entrena con una perdida Pure-KL para preservar la distribucion de salida del modelo profesor. Las capas `embed_tokens` y `lm_head` (0,747 GiB cada una) se cuantizan a INT8 simetrico con grupos de 128 y escalas en float32, con una penalizacion de perplejidad de +0,0012 en WikiText-2 respecto a cabezas BF16.

El proceso reportado incluye 800 pasos de QAT sobre los pesos E8-G2. La inferencia se apoya en kernels Triton fusionados para E8 e INT8 integrados en el codigo del repositorio, de modo que no se requieren extensiones CUDA compiladas. En Windows nativo sin Triton, el modelo recurre a decodificacion en PyTorch puro por fragmentos, funcional pero sensiblemente mas lenta. No se detalla la composicion del dataset de entrenamiento original de Qwen3-32B ni si hubo fases adicionales de RLHF o DPO en esta version.

## Capacidades

- Generacion de texto y razonamiento de proposito general heredados de Qwen3-32B.
- Generacion de codigo con calidad medida en HumanEval (81,10% pass@1 sin modo thinking).
- Razonamiento matematico con GSM8K (79,76% exact match en 5-shot).
- Modo thinking opcional mediante etiquetas think, desactivable con `enable_thinking=False` para decodificacion directa y rapida.
- Conversacion multi-turno con plantilla de chat de Qwen3.
- Compatibilidad con clientes OpenAI mediante el servidor incluido `serve.py` en `http://127.0.0.1:8000/v1`.
- Integracion en editores de codigo locales (Cline, Aider, Continue, OpenWebUI).
- No se documentan capacidades de vision, audio ni tool calling especificas en la informacion disponible.

## Casos de uso

- Asistencia de codigo en local sin conexion: el modelo puede ejecutarse en una RTX 3060 12 GB o RTX 4070 y conectarse a Aider o Continue mediante `serve.py`, ofreciendo autocompletado y generacion de funciones con 4.096 tokens de contexto dentro de 11,5 GiB de VRAM.
- Revision y refactorizacion de codigo en entornos con requisitos de privacidad: al ejecutarse 100% offline, es adecuado para repositorios que no pueden enviarse a APIs en la nube, manteniendo un pass@1 de 81,10% en HumanEval.
- Generacion de scripts y utilidades de linea de comandos: con `enable_thinking=False` la decodificacion alcanza 11,28 tok/s en RTX 5080, suficiente para tareas interactivas de generacion de codigo de 256 tokens.
- Razonamiento matematico asistido en cuadernos locales: el 79,76% en GSM8K permite usarlo como apoyo para resolver problemas aritmeticos paso a paso en entornos educativos o de prototipado.
- Servidor de inferencia personal para un unico usuario: el servidor OpenAI-compatible permite integrar el modelo en pipelines locales de automatizacion (scripts, agentes sencillos, generacion de documentacion) sin coste de API.
- Evaluacion e investigacion de tecnicas de cuantizacion: al publicarse con licencia Apache 2.0 y codigo de kernels Triton, sirve como referencia reproducible para estudiar QAT sobre reticulos E8 en modelos de 32B.
- Despliegue en estaciones de trabajo con GPU de 16 GB: con 8.192 tokens de contexto el pico de VRAM es de 13,2 GiB, lo que permite casos de analisis de documentos largos en RTX 4080 o RTX 5080.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Modelo / perfil | Pesos en disco | Cabe en GPU de 12 GB | HumanEval pass@1 (164, sin thinking) | GSM8K Flex / Strict | WikiText-2 PPL (24x1024) |
|---|---|---|---|---|---|
| Qwen3-32B BF16 original | ~61,0 GiB | No (OOM) | No ejecutado | 64,29% / 74,37% | 8,0481 (profesor) |
| Qwen3-32B-AWQ 4-bit oficial | 18,00 GiB | No (OOM en 12 y 16 GB) | No ejecutado | 0,00% (desbordamiento FP16) | NaN (desbordamiento FP16) |
| Gosset E8-G2 con cabezas BF16 (800 pasos QAT) | 11,11 GiB | Ajustado (<1 GiB libre) | Mismo nucleo E8-G2 | 79,76% / 78,32% | 8,6110 |
| Gosset E8-G2 Local-12GB | 9,70 GiB | Si (contexto 4K < 11,5 GiB) | 81,10% (133/164, 0 errores de sintaxis) | 79,76% / 78,32% | 8,6122 (+0,0012 vs cabezas BF16) |

Mediciones en vivo en RTX 5080 con Triton sobre WSL2:

| Medicion | Pico de CUDA asignada | Notas |
|---|---|---|
| Pesos cargados | 9,7036 GiB | Embeddings INT8 + lineales INT8 + 448 capas E8-G2 |
| Decodificacion de 256 tokens de codigo | 9,7893 GiB | 11,28 tok/s con `enable_thinking=False` |
| Prefill + decode con 2.048 tokens de contexto | 10,5836 GiB | 4,24 s totales, 1,4 GiB de margen en 12 GB |
| Prefill + decode con 4.096 tokens de contexto | 11,4558 GiB | 5,83 s totales, cabe en 12 GB |
| Prefill + decode con 8.192 tokens de contexto | 13,2000 GiB | 9,15 s totales, requiere 16 GB |

## Requisitos de hardware

- VRAM para inferencia: 9,70 GiB de pesos; pico de 9,79 GiB en decodificacion de 256 tokens, 11,46 GiB con 4.096 tokens de contexto y 13,20 GiB con 8.192 tokens.
- GPU recomendadas: cualquier GPU con 12 GB o mas; el autor cita RTX 3060 12 GB, RTX 4070, RTX 4070 Super y RTX 5070 como objetivos de diseno, y RTX 5080 como plataforma de medida.
- Cabe en GPU de consumo: si, en modelos de 12 GB para contextos de hasta 4K y en 16 GB para contextos de hasta 8K.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (soporte directo), servidor `serve.py` compatible con OpenAI, y en el futuro runtime compilado CUDA o vLLM para despliegue en flota.
- Entorno recomendado: Linux o Windows WSL2 para aprovechar los kernels Triton; en Windows nativo sin Triton funciona con decodificacion fragmentada en PyTorch puro, mucho mas lenta.
- Throughput estimado: 11,28 tok/s en decodificacion de codigo con RTX 5080 y Triton, sin grafo CUDA ni rueda compilada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GossetWorks/Qwen3-32B-Local-12GB | 32,8B denso (2,26 BPW E8-G2) | 4K en 12 GB, 8K en 16 GB | HumanEval 81,10%, GSM8K 79,76%, PPL 8,6122 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-32B (BF16) | 32,8B denso | No disponible | GSM8K 64,29% flex / 74,37% strict, PPL 8,0481 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-32B-AWQ | 32,8B denso (4-bit) | No disponible | No ejecutado en 12/16 GB (OOM); fallo numerico en FP16 segun el autor | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; el campo `verified` es `false` en todos los resultados.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio del autor; conviene auditar `serve.py` y los modulos personalizados antes de usarlo en produccion.
- El rendimiento depende fuertemente del entorno: sin Triton (Windows nativo) la decodificacion cae a PyTorch puro fragmentado, con latencia mucho mayor.
- El contexto efectivo esta limitado por la VRAM: 4K en 12 GB, 8K en 16 GB; no se documenta el contexto maximo nativo de Qwen3-32B.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (17 de diciembre de 2026); no hay evidencia publica de uso ni validacion por terceros.
- No se documentan idiomas soportados, sesgos conocidos ni comportamiento de alucinacion especifico de esta version cuantizada.
- El autor indica que el despliegue en flota con vLLM o runtime CUDA compilado requiere contacto comercial con Gosset Works, aunque la licencia es Apache 2.0.
- La discrepancia entre los 32,8B declarados y los 6.453.709.824 parametros de los metadatos del Hub sugiere que los pesos almacenados corresponden a la representacion cuantizada, no a los parametros nominales; conviene verificarlo antes de integrarlo en pipelines que cuenten parametros.

## Enlaces

- Hugging Face: https://huggingface.co/GossetWorks/Qwen3-32B-Local-12GB
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Contacto de licencia del autor: licensing@gossetworks.com
