# loom-draft/unsloth-Qwen3-Next-80B-A3B-Instruct-loom

## Resumen

`loom-draft/unsloth-Qwen3-Next-80B-A3B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen3-Next-80B-A3B-Instruct-UD-Q4_K_XL.gguf` de Unsloth, que a su vez deriva del modelo Qwen3-Next-80B-A3B-Instruct de Alibaba Qwen. No es un modelo nuevo: es una reempaquetacion para el runtime Loom sobre GPUs AMD (en concreto, la APU Ryzen AI Max+ 395 "Strix Halo", gfx1151), generada con la herramienta `loom-port` sin intervencion de un LLM en el bucle.

El interes practico del paquete es permitir servir un modelo MoE de 80.000 millones de parametros totales (con unos 3.000 millones activos por token, segun la nomenclatura A3B) en hardware AMD de consumo mediante el runtime `hrx-loom` y el servidor `loom-serve`, con una API compatible con OpenAI. El repositorio se publica como borrador ("draft runtime"): las mediciones de rendimiento y las puertas de correccion frente a llama.cpp no se han vuelto a medir todavia, y la version publicada de hrx-loom 0.3.0 no puede servir estos programas sin compilar `loom-serve` desde un commit concreto de loom-port.

La ficha describe tanto el paquete Loom (formato, runtime, limites de servicio) como las caracteristicas conocidas del modelo base Qwen3-Next-80B-A3B-Instruct, marcando explicitamente lo que no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del modelo base Qwen3-Next; el paquete Loom contiene kernels y programas generados para el runtime hrx-loom |
| Parametros totales | 80B (segun el nombre del modelo base: Qwen3-Next-80B-A3B-Instruct) |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre) |
| Longitud de contexto | 40.960 tokens por peticion en el paquete Loom (context size configurado); contexto nativo del modelo base: no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, cuantizacion dinamica de Unsloth); otras cuantizaciones del checkpoint base no detalladas en esta ficha |
| Idiomas soportados | no disponibles (la model card del paquete Loom no los declara) |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas Loom (`program/*.loom`, `weights.loom`) mas `model.json`, `tokenizer.json` y `llm_config.json` |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: parte del GGUF `Qwen3-Next-80B-A3B-Instruct-UD-Q4_K_XL.gguf` publicado por Unsloth (revision `6688872`) y lo compila a programas Loom mediante `loom-port` (commit `c78994a957`), construido contra ROCm/hrx-system `4804a0259e`. El resultado son kernels generados y programas `.loom` que implementan la inferencia del modelo sobre el backend AMD, junto con una tarjeta `model.json` que fija los archivos fuente con sha256.

El modelo base Qwen3-Next-80B-A3B-Instruct es un transformer con mezcla de expertos (MoE) de 80.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. En la informacion disponible no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO; tampoco se documentan innovaciones tecnicas concretas del modelo base en esta ficha. La model card del paquete Loom indica que no aplican decodificacion especulativa, modo de razonamiento ni esfuerzo de razonamiento en esta configuracion.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion en el paquete Loom.
- Salida maxima de 4.096 tokens (preset `max_tokens` del paquete).
- Concurrencia: 1 peticion concurrente.
- Tool calling / function calling: estado "no determinado" en la model card.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Razonamiento / thinking: no aplicable segun la model card del paquete.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local de chat sobre APU AMD Strix Halo: desplegar un asistente conversacional con `loom-serve` y consumirlo desde clientes compatibles con OpenAI mediante `curl` o cualquier SDK que apunte a `http://127.0.0.1:8080/v1/chat/completions`. Es adecuado porque el paquete esta compilado especificamente para gfx1151 y evita depender de CUDA.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, el modelo puede resumir o responder preguntas sobre documentos extensos (informes, contratos, articulos) sin salir de la maquina, usando una unica peticion por documento.
- Generacion de codigo asistida en entornos sin GPU NVIDIA: el modelo base Qwen3-Next-80B-A3B-Instruct esta orientado a instrucciones generales y codigo; el paquete permite servirlo en hardware AMD de consumo para asistentes de programacion locales.
- Prototipado de pipelines de agentes: aunque el tool calling figura como "no determinado", la API compatible con OpenAI permite experimentar con bucles multi-turno y evaluar si el paquete Loom los soporta antes de llevarlo a produccion.
- Evaluacion comparativa de runtimes: el paquete incluye puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, `decision`) pensadas para comparar Loom frente a llama.cpp sobre el mismo GGUF, lo que lo hace util para ingenieros que quieran validar la fidelidad numerica del runtime.
- Integracion con Lemonade: `lemonade pull loom-draft/unsloth-Qwen3-Next-80B-A3B-Instruct-loom` permite incorporar el modelo a un servidor local gestionado por Lemonade una vez que la version de hrx-loom incluya el commit requerido.
- Banco de pruebas de cuantizacion UD-Q4_K_XL: sirve para medir en Strix Halo la calidad y velocidad de la cuantizacion dinamica de Unsloth en un MoE de 80B con 3B activos, un caso de interes para quien planifique despliegues en memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion figuran como "not yet re-measured", por lo que no hay evidencia registrada de latencia, throughput ni fidelidad numerica.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible en la informacion proporcionada; el checkpoint es un MoE de 80B en cuantizacion Q4_K_XL, lo que en la practica exige memoria unificada o VRAM del orden de decenas de GB, pero la cifra exacta no se declara en la model card.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; es el unico dispositivo mencionado en la model card.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que genera programas para el backend AMD (`--device=amdgpu://...`).
- Cabe en GPU de consumo: si, en APUs AMD Strix Halo con memoria unificada; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), Lemonade (`lemonade pull ...`), y `loom-fetch` para descargar el paquete. llama.cpp, vLLM, Ollama y TGI no se mencionan para este paquete.
- Ajustes recomendados: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; las mediciones estan pendientes de repetir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-Next-80B-A3B-Instruct-loom` (este paquete) | 80B totales / 3B activos | 40.960 tokens por peticion (Loom) | MIT | Loom (`.loom`, `model.json`) sobre hrx-loom / AMD | Borrador; 0 descargas, 0 likes; repo de 0,0 GB |
| `unsloth/Qwen3-Next-80B-A3B-Instruct-GGUF` (modelo base del paquete) | 80B totales / 3B activos | no disponible | MIT (segun el paquete derivado) | GGUF (incluye UD-Q4_K_XL) | Publicado en Hugging Face; runtime generico (llama.cpp y similares) |
| Qwen3-Next-80B-A3B-Instruct (modelo original de Qwen) | 80B totales / 3B activos | no disponible | no disponible | safetensors (formato habitual de Qwen) | Publicado por Qwen; requiere runtime estandar |

La comparativa se limita a variantes del mismo modelo base porque la informacion disponible no incluye datos de rendimiento ni de otros modelos de la misma categoria. No se dispone de cifras de benchmarks que permitan comparar calidad frente a alternativas.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `c78994a957` con backports; la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured"; no hay garantia registrada de que la salida coincida con llama.cpp.
- Rendimiento sin medir: no hay datos de latencia ni throughput en Strix Halo para este paquete.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en produccion con varios usuarios.
- Salida maxima de 4.096 tokens por peticion, insuficiente para tareas que requieran respuestas muy largas.
- Tool calling y muestreo sin determinar: no se debe asumir soporte de function calling ni de parametros de muestreo avanzados sin probarlo.
- Sin modo de razonamiento ni decodificacion especulativa en esta configuracion.
- Idiomas soportados no declarados en la model card del paquete; la cobertura linguistica real depende del modelo base y no esta verificada aqui.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de lenguaje generativo, persiste el riesgo habitual, agravado por la ausencia de benchmarks publicados para este paquete.
- Licencia MIT declarada en los metadatos del repositorio; conviene verificar las condiciones del modelo base Qwen3-Next y del checkpoint de Unsloth antes de uso comercial, ya que la model card del paquete no detalla obligaciones adicionales.
- Repositorio con 0 descargas, 0 likes y tamano de 0,0 GB: el paquete parece no estar publicado por completo o no haber sido validado por la comunidad.
- Dependencia de hardware concreto (AMD gfx1151): no es portable a GPUs NVIDIA sin recompilar o usar otro runtime.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/loom-draft/unsloth-Qwen3-Next-80B-A3B-Instruct-loom
- Checkpoint GGUF base (Unsloth): https://huggingface.co/unsloth/Qwen3-Next-80B-A3B-Instruct-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
