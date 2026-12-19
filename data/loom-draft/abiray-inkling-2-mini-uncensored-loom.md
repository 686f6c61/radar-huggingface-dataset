# loom-draft/Abiray-Inkling-2-Mini-Uncensored-loom

## Resumen

Abiray-Inkling-2-Mini-Uncensored-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el autor `loom-draft` a partir del checkpoint GGUF `Inkling-2-Mini-Uncensored-Q4_K_M.gguf` de `Abiray/Inkling-2-Mini-Uncensored-GGUF`. No es un modelo nuevo ni un reentrenamiento: los pesos son los del checkpoint original, sin modificar, y el aporte del repositorio es la compilacion de esos pesos a programas Loom ejecutables sobre GPUs AMD mediante la pila ROCm/hrx-system.

El objetivo es servir el modelo en hardware AMD, en particular APUs Strix Halo (gfx1151), con una API compatible con OpenAI (`/v1/chat/completions`). La generacion se realizo con la herramienta `loom-port` (commit `85a695125d`), sin LLM en el bucle, y el paquete se publica como borrador ("draft runtime"): la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, por lo que es necesario compilar `loom-serve` desde el mismo commit de loom-port.

La relevancia es fundamentalmente de infraestructura: muestra el estado temprano del ecosistema Loom para ejecutar GGUF cuantizados en GPUs AMD fuera del stack habitual (llama.cpp, vLLM). La ficha tecnica del modelo subyacente (arquitectura, parametros, datos de entrenamiento) no esta documentada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Entrada de imagen | no soportada por Loom (el modelo upstream si la tiene) |
| Tool calling | no determinado |
| Modo razonamiento / thinking | no aplicable |
| Decodificacion especulativa | no aplicable |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo subyacente (tipo de transformer, numero de capas, dimensiones, atencion, etc.), ni el proceso de entrenamiento, el volumen de tokens, la composicion del dataset o si hubo RLHF/DPO. El checkpoint base se distribuye en formato GGUF cuantizado a Q4_K_M, lo que indica que el modelo original fue convertido y cuantizado para inferencia eficiente en CPU/GPU.

Lo que si esta documentado es la capa de despliegue: `loom-port` traduce el GGUF a programas Loom (`.loom`) y un fichero `weights.loom`, con el tokenizador (`tokenizer.json`) y la configuracion (`llm_config.json`) extraidos del checkpoint. El paquete incluye un sistema de compuertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) disenado para verificar que la inferencia Loom coincide con la referencia de llama.cpp sobre el mismo GGUF; en el momento de publicar la tarjeta, ninguna de esas compuertas tiene mediciones registradas para Strix Halo ("not yet re-measured"). El paquete fija el checkpoint de origen en el commit `4f86d37` y verifica los sha256 con `loom-fetch`.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling / function calling: no determinado en la tarjeta del paquete.
- Agentes y razonamiento multi-paso: no determinado; existe una compuerta `agent` para bucles de tool calling multi-turno, pero sin resultados registrados.
- Modo de razonamiento (thinking): no aplicable segun la tarjeta.
- Capacidades multilingues: no disponibles.
- Vision: el modelo upstream soporta entrada de imagen, pero Loom no la soporta en este paquete.
- Audio: no aplicable.
- Muestreo (`temperature`, `top_k`, `seed`): no determinado.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete esta pensado para ejecutarse en Ryzen AI Max+ 395 (gfx1151) con `loom-serve`, lo que permite servir un modelo cuantizado Q4_K_M en equipos con memoria unificada sin depender de llama.cpp.
- Evaluacion del ecosistema Loom: util para desarrolladores que quieran probar el generador `loom-port` y la pila hrx-system sobre un GGUF real, con una API compatible con OpenAI que simplifica la integracion en clientes existentes.
- Prototipos de chat con contexto largo: la ventana de 40.960 tokens permite resumir documentos extensos o mantener conversaciones multi-turno con historial amplio, siempre que la peticion se ajuste al limite de 4.096 tokens de salida.
- Integracion en Lemonade: la tarjeta documenta `lemonade pull loom-draft/Abiray-Inkling-2-Mini-Uncensored-loom` como via de despliegue, aunque con la advertencia de que la version publicada de Lemonade todavia no puede servir estos programas.
- Banco de pruebas de correccion frente a llama.cpp: las compuertas `golden`, `compare` y `kl` estan disenadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, lo que lo convierte en un caso de uso de validacion de kernels.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su uso y redistribucion en proyectos internos o comerciales, sujeto a las condiciones del checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que ninguna de las compuertas de correccion tiene evidencia registrada. Tampoco hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint es Q4_K_M, pero no se indica el numero de parametros ni el tamano en disco (el repo del paquete ocupa 0.0 GB, lo que sugiere que los pesos se descargan aparte con `loom-fetch`).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la tarjeta.
- Otras GPU AMD: no documentadas.
- GPU NVIDIA: no soportadas por esta pila (ROCm/hrx-system).
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port con Bazel: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete, y Lemonade (con la limitacion indicada). La version publicada de hrx-loom 0.3.0 no sirve estos programas.
- Parametros de ejecucion recomendados en la tarjeta: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Abiray-Inkling-2-Mini-Uncensored-loom | llama.cpp sobre el mismo GGUF | Lemonade con hrx-loom 0.3.0 |
|---|---|---|---|
| Formato | Programas `.loom` + `weights.loom` | GGUF directo | Paquetes Loom |
| Hardware objetivo | AMD Strix Halo (gfx1151) | CPU y GPU (amplio soporte) | AMD (segun version) |
| API | OpenAI `/v1/chat/completions` | Servidor propio compatible con OpenAI | API de Lemonade |
| Estado | Borrador; requiere `loom-serve` del commit `85a695125d` | Estable | No puede servir este paquete |
| Contexto | 40.960 tokens por peticion | Segun configuracion | Segun configuracion |
| Vision | No soportada por Loom | Soportada con el proyector del modelo | No aplica a este paquete |
| Licencia | MIT | MIT (herramienta) | Segun proyecto |

No se dispone de datos para comparar con otros modelos de la misma categoria (mismo tamano o misma tarea), porque no se documentan los parametros ni el rendimiento del modelo subyacente.

## Limitaciones y advertencias

- Estado de borrador: el paquete depende de un commit concreto de loom-port (`85a695125d`) y de backports de runtime; la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia.
- Sin evidencia de correccion: todas las compuertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo; no hay garantia publicada de que la salida coincida con llama.cpp.
- Rendimiento sin medir: no hay datos de latencia, throughput ni comparativa con llama.cpp para este paquete.
- Capacidades sin determinar: tool calling, razonamiento multi-paso, muestreo y concurrencia (1 peticion) no estan verificados o estan limitados.
- Vision no soportada por Loom, aunque el modelo upstream si la tenga.
- Salida maxima de 4.096 tokens y una sola peticion concurrente, lo que restringe escenarios de produccion con alta carga.
- El modelo se etiqueta como "Uncensored": es previsible que tenga menos filtros de seguridad que un modelo alineado, con mayor riesgo de generar contenido inapropiado; no se documentan sesgos ni evaluaciones de seguridad.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Licencia MIT en el paquete, pero conviene verificar las condiciones del checkpoint base antes de uso comercial.
- El repo del paquete no incluye los pesos (tamano 0.0 GB); es necesario descargarlos con `loom-fetch`.
- Los resultados de busqueda web no aportan informacion sobre el modelo (corresponden a productos no relacionados con el nombre "Loom").

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Abiray-Inkling-2-Mini-Uncensored-loom
- Modelo base: https://huggingface.co/Abiray/Inkling-2-Mini-Uncensored-GGUF
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Pila ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
