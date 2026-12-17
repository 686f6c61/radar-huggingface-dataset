# loom-draft/ggml-org-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom

## Resumen

Este repositorio no contiene un modelo entrenado por el autor, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Q8_0.gguf`, publicado originalmente por ggml-org. El paquete ha sido generado con la herramienta `loom-port` (commit `c78994a957`) a partir del GGUF sin modificaciones, y su objetivo es ejecutar ese checkpoint en GPUs AMD mediante el runtime ROCm/hrx-system y el servidor `loom-serve`.

El modelo subyacente, NVIDIA Nemotron 3.5 Lightning 30B-A3B, es un transformer de tipo Mixture-of-Experts con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B del identificador. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) con una ventana de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida.

Su relevancia es acotada: se trata de un borrador de runtime (el propio autor advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo) y el repositorio tiene 0 descargas y 0 likes, con un tamano de 0,0 GB, lo que sugiere que los pesos no estan alojados en el propio repo sino que se resuelven via `loom-fetch`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (deducida del identificador 30B-A3B; no detallada en la model card) |
| Parametros totales | 30B (segun el identificador del modelo) |
| Parametros activos | ~3B (segun el identificador A3B) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q8_0 (checkpoint GGUF de origen); el paquete Loom se presenta como BF16 en los comandos de ejemplo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programas `.loom` + `weights.loom` (paquete de despliegue) |

Otros datos del paquete: maximo de tokens de salida 4.096 (preset `max_tokens`), concurrencia de 1 peticion simultanea, esquema de tarjeta `loom-card/3`, generador de tarjeta `7742274`.

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura interna ni el proceso de entrenamiento del modelo base: solo indica que se empaqueta el GGUF `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Q8_0.gguf` de ggml-org sin modificarlo. Por la nomenclatura del identificador cabe inferir una arquitectura Mixture-of-Experts con 30B parametros totales y unos 3B activos, pero no hay en la informacion disponible datos sobre numero de capas, dimensiones, numero de expertos, tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica del repositorio no esta en el modelo sino en el runtime: `loom-port` traduce el grafo del GGUF a programas `.loom` ejecutables sobre ROCm/hrx-system, con soporte de pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). La tarjeta declara explicitamente que la decodificacion especulativa y el razonamiento con esfuerzo configurable no son aplicables en este paquete.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos largos y conversaciones multi-turno.
- Salida limitada a 4.096 tokens por respuesta (valor del preset `max_tokens`).
- Concurrencia de una sola peticion simultanea.
- Tool calling / function calling: estado "no determinado" en la tabla de caracteristicas de la model card.
- Razonamiento / modo thinking: estado "no determinado"; el razonamiento con esfuerzo configurable figura como no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen y entrada/salida de audio: no aplicables.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de chat local en GPUs AMD Strix Halo: el paquete esta orientado a gfx1151 (Ryzen AI Max+ 395) y expone un endpoint compatible con OpenAI, por lo que puede sustituir a un servidor remoto en prototipos de asistente conversacional que deban ejecutarse en hardware AMD integrado.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede resumir o responder preguntas sobre contratos, informes o documentacion tecnica de decenas de miles de tokens en una sola pasada.
- Evaluacion comparativa de runtimes: las puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`, `agent`) estan disenadas para comparar token a token la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF, lo que convierte al paquete en una herramienta de validacion de fidelidad numerica del runtime.
- Integracion en Lemonade: el comando `lemonade pull` permite descargar el paquete desde el gestor de modelos de Lemonade, aunque el autor advierte que las versiones actuales aun no pueden servirlo, por lo que el caso realista es el de pruebas preliminares de integracion.
- Inferencia en entornos con restricciones de licencia permisiva: al ser MIT tanto el paquete como la licencia declarada, puede incorporarse a flujos internos o comerciales sin obligaciones de atribucion complejas, siempre que se cumplan las condiciones de la licencia del checkpoint de origen.
- Banco de pruebas de cuantizacion Q8_0: al partir de un GGUF Q8_0 concreto, sirve para medir latencia y consumo de memoria de esa cuantizacion en GPUs AMD frente a otras configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la seccion de rendimiento de la model card.
- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un checkpoint de 30B parametros en Q8_0 ocupa aproximadamente 30 GB de pesos, cantidad que excede la memoria dedicada tipica de GPUs de consumo y encaja con el perfil de memoria unificada de Strix Halo.
- GPUs NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que se distribuye para el runtime ROCm/hrx-system.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, o compilado desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade via `lemonade pull`.
- Opciones de llama.cpp, vLLM, Ollama o TGI: no disponibles para este paquete; llama.cpp se usa unicamente como referencia de correccion.
- Latencia y throughput: no disponibles; las mediciones para Strix Halo no se han vuelto a realizar.
- Concurrencia maxima: 1 peticion simultanea, lo que limita el throughput agregado en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Estado |
|---|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (paquete Loom, este repo) | 30B totales, ~3B activos | 40.960 tokens | MIT | `.loom` sobre ROCm/hrx-system | Borrador, 0 descargas |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B GGUF (ggml-org) | 30B totales, ~3B activos | no disponible | no disponible | GGUF, ejecutable con llama.cpp | Checkpoint de origen |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Estado de borrador: el autor advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de loom-port.
- Ausencia total de validacion: ninguna de las puertas de correccion tiene evidencia registrada para Strix Halo, incluida la comparacion token a token frente a llama.cpp.
- Tool calling, razonamiento y muestreo figuran como "no determinado", por lo que no deben asumirse en produccion.
- Concurrencia limitada a una peticion simultanea y salida maxima de 4.096 tokens.
- Sin soporte de vision, audio ni decodificacion especulativa.
- El repositorio ocupa 0,0 GB y tiene 0 descargas: los pesos no estan alojados aqui y dependen de `loom-fetch` y del repositorio de ggml-org.
- Riesgo de alucinacion y sesgos: no disponible; no hay evaluaciones publicadas en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Licencia MIT declarada para el paquete, pero la licencia y condiciones del checkpoint de origen no se detallan en la informacion disponible; conviene verificarlas antes de un uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ggml-org-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom
- Checkpoint GGUF de origen: https://huggingface.co/ggml-org/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
