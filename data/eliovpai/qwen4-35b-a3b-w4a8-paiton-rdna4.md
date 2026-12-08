# EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4

## Resumen

Qwen4-35B-A3B-W4A8-Paiton-RDNA4 es una cuantizacion de 4 bits de los pesos del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por EliovpAI y optimizada especificamente para ejecutarse en una unica GPU AMD Radeon AI PRO R9700 de 32 GB mediante el runtime Paiton sobre vLLM 0.29 con kernels HIP propios. El modelo base es un transformer con arquitectura MoE (mixture of experts) de 35B parametros totales y 3B activos por token, con una ventana de contexto de 262.144 tokens por peticion. Esta version reduce los pesos a aproximadamente 44,6 GB combinando expertos en 4 bits y pesos densos en 8 bits (e4m3), lo que permite servir el modelo completo en hardware de consumo profesional AMD.

La relevancia de esta ficha radica en que es una de las pocas cuantizaciones publicas orientadas al ecosistema ROCm y RDNA4, un terreno tradicionalmente dominado por CUDA. El autor reporta velocidades de decodificacion de 310,1 tok/s con una peticion y 614,3 tok/s con ocho concurrentes, ademas de una lectura de prompt de 23.560 tokens a 9.387 tok/s. La fidelidad respecto al modelo de 16 bits se mide con una divergencia KL de 0,0349 y una coincidencia del 92,89 % en el token mas probable.

El modelo conserva capacidades de generacion de texto, razonamiento, codigo y vision (esta ultima activable con el flag `--vision`), e incluye un drafter de decodificacion especulativa (Paiton-Q4-35B-Draft) activado por defecto. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con capa de multi-token prediction (MTP) |
| Parametros totales | 35B en el modelo base; 1.534.110.464 tensores reportados en safetensors del repo cuantizado |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 262.144 tokens por peticion; KV cache de 466.320 tokens totales (fp8 QSA pages), 355.904 con `--vision` |
| Tipos de cuantizacion | Expertos enrutados en 4 bits (grupo de escala de 64 pesos, 4,125 bits por peso); atencion, experto compartido y pesos densos en 8 bits float e4m3 con una escala por fila |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (estructura por capas en `layers/`, `mtp/`, `common/`; manifiesto en `manifest.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token manteniendo una capacidad de representacion propia de un modelo mucho mayor. Incluye una capa de multi-token prediction (MTP) cuyos expertos se distribuyen en el directorio `mtp/` del repositorio, y una tabla n-gram (PLE) en `common/`. La ventana de contexto alcanza los 262.144 tokens por peticion, con gestion de cache KV en paginas fp8 QSA.

El proceso de cuantizacion, realizado por EliovpAI, aplica 4 bits a los expertos enrutados con grupos de escala de 64 pesos (4,125 bits efectivos por peso de experto) y 8 bits e4m3 a la atencion, al experto compartido y al resto de pesos densos, con una escala por fila. La calibracion y los checksums de cada fichero se documentan en `manifest.json`. La fidelidad se evaluo enviando 118 conversaciones de chat y agente (169.310 tokens puntuados) al servidor en ejecucion y comparando sus log-probabilidades con las del modelo de 16 bits: la divergencia KL resultante es de 0,0349 (intervalo de confianza del 95 %: 0,0316-0,0383), frente a 0,0142 del modelo de 16 bits contra si mismo, y la coincidencia en el token mas probable es del 92,89 %. La diferencia de log-verosimilitud es de -0,0013 (-0,0034, +0,0009).

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens por peticion.
- Razonamiento con modo "thinking" opcional, activable por peticion mediante `"chat_template_kwargs": {"enable_thinking": true}`; desactivado por defecto.
- Generacion de codigo: HumanEval del 95,7 % con el drafter activado y thinking activado.
- Razonamiento matematico: GSM8K del 93,3 % con drafter y thinking activados.
- Conocimiento general y razonamiento experto: MMLU-Pro del 84,2 % en el subconjunto emparejado.
- Vision: soportada al arrancar el servidor con el flag `--vision`; los ficheros del procesador de imagenes se incluyen en el repositorio.
- Decodificacion especulativa mediante el drafter Paiton-Q4-35B-Draft, incluido en la imagen y activado por defecto.
- Servidor compatible con la API de OpenAI en el puerto 8000 con nombre de modelo `qwen4`.
- Soporte de tool calling y function calling: no se detalla explicitamente en la informacion disponible, aunque el modelo base Qwen4 esta orientado a uso conversacional y de agentes.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana, manteniendo el hilo de la conversacion y el historial de tickets sin truncar. La decodificacion de 310 tok/s con una peticion permite respuestas interactivas.
- Generacion de codigo en produccion: con un 95,7 % en HumanEval, puede integrarse en pipelines de CI/CD para autocompletar, revisar y generar tests. El servidor compatible con OpenAI facilita la integracion con herramientas existentes.
- Razonamiento matematico asistido: el 93,3 % en GSM8K lo hace adecuado para tutoria o resolucion de problemas paso a paso, activando el modo thinking cuando se requiera mayor profundidad.
- Procesamiento de documentos largos: la lectura de prompts de 23.560 tokens a 9.387 tok/s y la decodificacion de 181,7 tok/s tras un prompt de 113.994 tokens permiten resumir, extraer y analizar documentos extensos en una sola pasada.
- Analisis de imagenes en flujo conversacional: con `--vision` activado, el modelo puede recibir imagenes y responder preguntas sobre ellas, util para soporte tecnico visual o inspeccion de capturas.
- Despliegue en hardware AMD de consumo profesional: una unica Radeon AI PRO R9700 de 32 GB sirve el modelo completo con 614,3 tok/s agregados con ocho peticiones concurrentes, lo que lo hace viable para equipos de desarrollo sin acceso a clusters CUDA.
- Agentes multi-paso: la capa MTP y el drafter permiten decodificacion rapida en bucles de agente; el contexto largo soporta historiales de herramientas y observaciones extensas.

## Benchmarks y rendimiento

Resultados de tareas con thinking activado, comparando 3 bits y 4 bits con drafter activado/desactivado:

| Benchmark | 3 bits, drafter on / off | 4 bits, drafter on / off |
|---|---|---|
| GSM8K (1.319 preguntas) | 94,2 / 94,1 % | 93,3 / 94,0 % |
| HumanEval (164) | 98,8 / 97,0 % | 95,7 / 95,7 % |
| MMLU-Pro (subconjunto emparejado) | 84,5 / 84,5 % | 84,2 / 83,8 % |

Ninguna de las diferencias es estadisticamente significativa: todos los intervalos de confianza del 95 % contienen cero. Las filas de MMLU-Pro comparan solo las preguntas que ambos brazos completaron (1.306 para 3 bits, 1.193 para 4 bits).

Rendimiento en una R9700 (BetterBench 0.6.0, temperatura 0,7, thinking off, drafter on, imagen `qwen4-35b-a3b-rocm10-vllm029-20261207-r2.1`, tarjeta a 300 W):

| Metrica | Valor |
|---|---|
| Decodificacion, 1 / 2 / 4 / 8 peticiones | 310,1 / 341,8 / 476,6 / 614,3 tok/s |
| Lectura de prompt a 1.528 / 5.906 / 11.813 / 23.560 / 47.028 tokens | 9.780 / 9.728 / 9.559 / 9.387 / 9.263 tok/s |
| Primer token, prompt corto / prompt de 113.994 tokens | 59 ms / 12,7 s |
| Decodificacion tras prompt de 28.230 / 113.994 tokens, 1 peticion | 195,0 / 181,7 tok/s |

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 44,6 GB en disco; el modelo esta disenado para caber en una GPU de 32 GB (Radeon AI PRO R9700) gracias a la cuantizacion mixta 4/8 bits y a la cache KV en fp8.
- GPU recomendada: AMD Radeon AI PRO R9700 (32 GB, RDNA4). El autor no reporta compatibilidad con otras GPU en la informacion disponible.
- Cabe en GPU de consumo: si, en la R9700 de 32 GB; no se dispone de datos para otras GPU de consumo.
- Opciones de despliegue: vLLM 0.29 con el plugin Paiton y kernels HIP propios. Los pesos no cargan en vLLM estandar. El arranque se realiza con `bash models/Qwen4-35B-A3B/run-qwen4-35b.sh --weights 4bit` desde el checkout de `paiton-vllm-plugin`; la imagen descarga el repositorio en una revision fijada, verifica cada fichero contra `SHA256SUMS` y levanta un servidor OpenAI en el puerto 8000. Opciones adicionales: `--vision` para imagenes.
- Latencia y throughput: 59 ms hasta el primer token con prompt corto y 12,7 s con 113.994 tokens; decodificacion de 310,1 tok/s con una peticion y 614,3 tok/s con ocho.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (16 bits, base) | 35B totales / 3B activos | 262.144 | Apache 2.0 | Hugging Face | Referencia de fidelidad; mayor huella de memoria |
| Qwen4-35B-A3B-W4A8-Paiton-RDNA4 (este) | 35B totales / 3B activos | 262.144 | Apache 2.0 | Hugging Face | 4/8 bits, 44,6 GB, optimizado para RDNA4 |
| Cuantizacion de 3 bits del mismo autor | 35B totales / 3B activos | 262.144 | Apache 2.0 | Mencionada en la model card | GSM8K 94,2 %, HumanEval 98,8 %, MMLU-Pro 84,5 % con drafter |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere el runtime Paiton y kernels HIP propios; no carga en vLLM estandar ni, presumiblemente, en stacks CUDA sin adaptacion. La informacion no detalla soporte para otras GPU.
- La cuantizacion introduce una divergencia respecto al modelo de 16 bits (KL 0,0349; 92,89 % de coincidencia en el token mas probable), aceptable pero no nula.
- El modo thinking esta desactivado por defecto; los resultados de razonamiento profundo requieren activarlo explicitamente por peticion.
- La vision requiere arrancar el servidor con `--vision` y reduce la cache KV total de 466.320 a 355.904 tokens.
- Los idiomas soportados no se detallan en la informacion disponible; no se puede confirmar cobertura multilingue mas alla del comportamiento del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se reportan evaluaciones especificas de factualidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime Paiton y de sus kernels HIP puede imponer condiciones adicionales no detalladas.
- El repositorio tiene pocas descargas (298) y un solo like en el momento de la consulta; es un artefacto reciente con validacion limitada por parte de la comunidad.

## Enlaces

- [Hugging Face: EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4](https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Repositorio paiton-vllm-plugin](https://github.com/Eliovp-BV/paiton-vllm-plugin)
- [Guia del modelo Qwen4-35B-A3B en el repositorio del plugin](https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261207-r2.1/models/Qwen4-35B-A3B/README.md)
