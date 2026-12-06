# nathancy/Qwen3.8-27B-Q4_K_M_ish-specexec

## Resumen

Qwen3.8-27B-Q4_K_M_ish-specexec es una distribucion optimizada del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el desarrollador independiente nathancy. No se trata de un modelo nuevo entrenado desde cero, sino de una empaquetadura especifica de pesos cuantizados y un motor de inferencia modificado que implementa decodificacion especulativa (speculative decoding) mediante la tecnica SpecExec descrita por Svirschevski et al. en 2024. El objetivo es permitir que un modelo de 27.320.697.856 parametros funcione en una GPU de consumo con solo 12 GB de VRAM, como una RTX 4070.

La propuesta tecnica consiste en dividir el modelo en dos artefactos: un draft model cuantizado a IQ2_KTP (8,8 GB) que reside en VRAM, y un residual del target model cuantizado a Q2K-HQ2K (9,4 GB) que permanece en RAM del sistema y se transmite por PCIe para la verificacion. La combinacion draft mas residual reconstruye el target, de modo que la calidad final se aproxima a la de una cuantizacion Q4_K_M, segun afirma el autor.

El modelo es relevante porque demuestra que la decodificacion especulativa con verificacion por arbol y vocabulario reducido puede llevar inferencia de un modelo de 27B a velocidades de 24 tok/s de media (picos de 60 tok/s) en hardware de gama media, manteniendo un contexto de aproximadamente 57.000 tokens. La licencia es Apache 2.0 y los pesos estan en formato GGUF, pero requieren un fork especifico de llama.cpp, lo que limita su interoperabilidad con el ecosistema estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B), inferencia con decodificacion especulativa y verificacion por arbol |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 57.344 tokens (`-c 57344`) en 12 GB de VRAM |
| Tipos de cuantizacion | Draft en IQ2_KTP; residual del target en Q2K-HQ2K; KV cache en q8_0; LoRA del draft en r64 |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multiples ficheros: draft, residual, LoRA y ranking de vocabulario) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer denso de 27.320.697.856 parametros. Esta publicacion no entrena pesos nuevos: parte de los pesos del modelo base y los reorganiza en dos componentes. El primero es un draft model cuantizado a IQ2_KTP de 8,8 GB que se mantiene residente en VRAM y genera borradores de tokens. El segundo es un residual del target de 9,4 GB en Q2K-HQ2K que reside en RAM fijada (pinned host memory) y se transmite a la GPU para verificar los borradores; la suma draft mas residual reconstruye el target. Adicionalmente se incluye una LoRA opcional de 98 MB sobre la `down_proj` del draft y un fichero de ranking de tokens que define un vocabulario reducido de 98.304 entradas para acelerar el draft.

La innovacion principal es la implementacion de SpecExec (Svirschevski et al., arXiv:2406.02532), que combina generacion especulativa con verificacion por arbol y un presupuesto de tokens (`--budget 128`, `--width 4`, `--rows 8`). El motor incorpora ademas verificacion residual por cabeza (`--residual-head`), decodificacion multi-token prediction (`--mtp`, `--mtp-len 2`), gestion elastica de capas residentes en VRAM (`--elastic`) y un esquema de temperatura dual para el draft (`--draft-temp 0.5`, `--draft-temp-sampled 0.7`). No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en esta publicacion concreta; esos datos corresponden a la model card original de Qwen, no incluida en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de modo razonamiento (thinking) configurable por niveles (`off`, `low`, `medium`, `xhigh`).
- Razonamiento matematico y resolucion de problemas tipo competicion: el autor cita pruebas con el problema 7 del AIME II 2026.
- Generacion de codigo y escritura de scripts, tareas en las que la decodificacion especulativa alcanza mayor velocidad por la naturaleza mas restringida de la salida.
- Tool calling y function calling, beneficiados igualmente por la aceleracion de SpecExec segun la model card.
- Razonamiento multi-paso y uso en agentes, con integracion probada en el harness Pi.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`) con soporte de streaming.
- Capacidades multilingues limitadas al ingles segun los metadatos del repositorio.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Razonamiento matematico en local: el modelo resuelve problemas de competicion como los del AIME con decodificacion especulativa, lo que permite iterar sobre soluciones en una RTX 4070 sin depender de APIs externas.
- Agentes de codigo en estaciones de trabajo con 12 GB de VRAM: la aceleracion en salidas restringidas (hasta 30 tok/s y picos de 60) hace viable el ciclo editar-ejecutar-corregir en herramientas tipo Pi con contexto de 57k tokens.
- Tool calling en pipelines automatizados: el servidor expone endpoints compatibles con OpenAI, de modo que frameworks existentes pueden apuntar a `http://127.0.0.1:8080/v1` sin cambios de codigo.
- Asistente conversacional de contexto largo: con 57.344 tokens de ventana se pueden mantener conversaciones multi-turno con documentos extensos, siempre que se acepte la penalizacion de velocidad por el streaming del residual desde RAM.
- Prototipado e investigacion en decodificacion especulativa: el repositorio sirve como banco de pruebas reproducible de SpecExec con verificacion por arbol, vocabulario reducido y MTP, util para comparar estrategias de drafting.
- Generacion de scripts y automatizacion de tareas de sistema: la naturaleza estructurada de la salida aprovecha el maximo rendimiento del motor especulativo.
- Evaluacion de cuantizaciones agresivas: permite medir en la practica la perdida de calidad de IQ2_KTP mas residual frente a Q4_K_M en tareas de razonamiento.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los unicos datos de rendimiento publicados son mediciones de velocidad del autor:

| Metrica | Q4_K_M con MTP=2 | SpecExec (esta publicacion) |
|---|---|---|
| Velocidad media de generacion | 14 tok/s | 24 tok/s |
| Picos de generacion | no disponible | hasta 60 tok/s |
| Contexto maximo en 12 GB | no disponible | 57.344 tokens |
| Calidad | referencia Q4_K_M | ligeramente superior a Q4_K_M (afirmacion del autor) |

Las mediciones se realizaron en una RTX 4070 de 12 GB con los parametros de muestreo recomendados por Qwen (`temperature=1.0`, `top_k=20`, `top_p=0.95`). No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM: 12 GB como minimo practico; el draft (8,8 GB) y la LoRA (98 MB) residen en GPU, mientras que el KV cache en q8_0 ocupa el resto.
- RAM del sistema: aproximadamente 10 GB libres, ya que el residual de 9,4 GB es memoria fijada y se transmite por PCIe durante la verificacion.
- GPU probada: NVIDIA RTX 4070 (12 GB). Se requiere toolkit CUDA y el fork `llama.cpp-specexec` (rama `verify-extras`) compilado con `-DGGML_CUDA=ON`.
- Sistemas operativos probados: WSL2 y Ubuntu Server 26.04.1 LTS. En WSL o con otras aplicaciones abiertas se recomienda reducir `-c` para dejar margen de VRAM.
- Cabe en GPU de consumo de 12 GB; no se documenta comportamiento en GPUs de 8 GB ni en soluciones AMD o Apple Silicon.
- Despliegue: exclusivamente mediante `llama-specexec-server` del fork; llama.cpp estandar no soporta IQ2_KTP, residuales ni verificacion por arbol. El servidor es compatible con la API de OpenAI.
- Latencia y throughput: 24 tok/s de media y picos de 60 tok/s en RTX 4070; el cuello de botella de la verificacion es el enlace PCIe. La velocidad se mantiene con decodificacion no greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Q4_K_M_ish-specexec (esta publicacion) | 27,3B | 57.344 | Apache 2.0 | GGUF con fork de llama.cpp | 24 tok/s en RTX 4070 con 12 GB |
| Qwen3.8-27B (base, Q4_K_M) | 27,3B | no disponible | Apache 2.0 | GGUF estandar | 14 tok/s con MTP=2 en el mismo hardware segun el autor |
| Qwen3.8-27B (base, safetensors) | 27,3B | no disponible | Apache 2.0 | safetensors | Requiere VRAM muy superior a 12 GB para inferencia comoda |

No se dispone de datos de benchmarks que permitan comparar calidad con modelos de otros fabricantes de tamano similar. La comparacion se limita al propio modelo base en distintas cuantizaciones segun las mediciones del autor.

## Limitaciones y advertencias

- Dependencia de un fork no estandar de llama.cpp: los ficheros no cargan en llama.cpp, Ollama, vLLM ni TGI sin el motor `llama-specexec-server`, lo que complica el despliegue en produccion y la actualizacion del stack.
- Soporte limitado al ingles segun los metadatos; no se garantiza calidad en castellano ni en otros idiomas.
- La calidad declarada "ligeramente superior a Q4_K_M" es una afirmacion del autor sin benchmarks publicados que la respalden.
- Riesgo de alucinacion inherente al modelo base, no evaluado en esta publicacion; no hay datos de sesgos.
- El rendimiento depende fuertemente del enlace PCIe y de la RAM del sistema; en equipos con PCIe lento o poca RAM el throughput caera por debajo de las cifras anunciadas.
- El contexto de 57k consume casi toda la VRAM disponible; en WSL o con otras aplicaciones abiertas puede provocar errores de memoria si no se reduce `-c`.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del motor modificado en cargas de produccion.
- Repositorio con muy poca traccion (38 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nathancy/Qwen3.8-27B-Q4_K_M_ish-specexec
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fork de llama.cpp con SpecExec: https://github.com/nathan-yan/llama.cpp-specexec/tree/verify-extras
- Paper de SpecExec (Svirschevski et al., 2024): https://arxiv.org/pdf/2406.02532
- Referencia arXiv adicional citada en los tags: arXiv:2611.27891 (no verificada en la informacion disponible)
- Harness Pi: https://pi.dev/schemas/models.schema.json
