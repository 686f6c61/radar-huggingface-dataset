# loom-draft/unsloth-Qwen3-VL-8B-Instruct-loom

## Resumen

`loom-draft/unsloth-Qwen3-VL-8B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3-VL-8B-Instruct-GGUF`, en su variante `Qwen3-VL-8B-Instruct-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y se ha producido con la herramienta `loom-port` (sin LLM en el bucle), compilada contra ROCm/hrx-system.

El modelo subyacente es Qwen3-VL-8B-Instruct, un modelo multimodal de 8.000 millones de parámetros de la familia Qwen3-VL, orientado a tareas de imagen-texto-a-texto. El paquete Loom lo adapta para ejecutarse sobre GPUs AMD mediante el runtime `hrx-loom` y el servidor `loom-serve`, con una API compatible con OpenAI.

Su relevancia es acotada y de nicho: se trata de un borrador de runtime para AMD (gfx1151, "Strix Halo") que permite servir el modelo con una pila propia distinta de llama.cpp. La tarjeta advierte de que el paquete proviene de un commit concreto de `loom-port` y que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo sin recompilar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), segun el modelo base; detalles de capas no disponibles en la informacion proporcionada |
| Parametros totales | 8.000 millones (denominacion "8B" del modelo base) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | Q4_K_XL (variante UD-Q4_K_XL del GGUF de Unsloth); no se enumeran otras |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Entrada de imagen | No soportada por Loom (el modelo original si la soporta) |
| Tool calling | No determinado |
| Modo de razonamiento / thinking | No aplicable en este paquete |
| Decodificacion especulativa | No aplicable en este paquete |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3-VL-8B-Instruct, un transformer multimodal de 8.000 millones de parametros. La informacion proporcionada no detalla el numero de capas, la dimension del modelo, la composicion del dataset de entrenamiento ni si hubo etapas de RLHF o DPO; esos datos no estan disponibles en esta ficha.

El paquete Loom en si no modifica los pesos: toma el GGUF `Qwen3-VL-8B-Instruct-UD-Q4_K_XL.gguf` de `unsloth/Qwen3-VL-8B-Instruct-GGUF` (revision `b93a7ee`) y genera programas `.loom` mediante `loom-port`, compilados contra ROCm/hrx-system. La tarjeta indica que la generacion se hizo con la herramienta sola, sin LLM en el bucle, y que el runtime es un borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia, por lo que hay que compilar `loom-serve` desde el mismo commit de `loom-port`.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con hasta 4.096 tokens de salida.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tarjeta; no hay evidencia registrada.
- Razonamiento / thinking: no aplicable en este paquete.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo base Qwen3-VL si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat de texto en GPU AMD Strix Halo: el paquete expone un endpoint `/v1/chat/completions` compatible con OpenAI, por lo que puede conectarse a clientes existentes sin cambiar el codigo de integracion, siempre que se use `loom-serve` recompilado desde el commit indicado.
- Procesamiento de documentos largos de hasta 40k tokens: el contexto de 40.960 tokens permite resumir, extraer informacion o responder preguntas sobre documentos extensos en una sola peticion.
- Evaluacion experimental de la pila Loom frente a llama.cpp: la tarjeta define gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `agent`, `sampling`, `logits`, `decision`) pensados para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Prototipado de asistentes conversacionales en local sobre hardware AMD: con cuantizacion Q4_K_XL y 8B de parametros, el modelo cabe en GPUs de consumo o en el sistema integrado de Strix Halo, lo que permite desplegar un asistente sin depender de la nube.
- Generacion de texto en pipelines internos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su integracion en productos comerciales, sujeto a las condiciones del modelo base.
- Banco de pruebas de cuantizacion Q4_K_XL: al fijar una unica variante de cuantizacion y un preset de `max_tokens`, el paquete sirve para medir calidad y latencia de esa configuracion concreta en el runtime Loom.
- Desarrollo de herramientas del ecosistema Loom: el paquete sirve como caso de prueba para `loom-fetch`, `loom-serve` y la integracion con Lemonade.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todos los gates de correctitud aparecen como "not yet re-measured", sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la tarjeta. Con 8B de parametros en Q4_K_XL, la huella de pesos ronda los 5-6 GB, pero la tarjeta no confirma cifras.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la seccion de rendimiento de la tarjeta.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; el runtime `loom-serve` se invoca con `--device=amdgpu://`.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port`) y Lemonade mediante `lemonade pull loom-draft/unsloth-Qwen3-VL-8B-Instruct-loom`, aunque la tarjeta advierte de que las versiones publicadas de Lemonade y hrx-loom 0.3.0 no pueden servirlo todavia.
- Ajustes de ejecucion: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-VL-8B-Instruct-loom` | 8B | 40.960 tokens | Loom (`.loom`), runtime `loom-serve` | MIT | Borrador; requiere recompilar `loom-serve` |
| `unsloth/Qwen3-VL-8B-Instruct-GGUF` (modelo base) | 8B | No disponible en la informacion proporcionada | GGUF (Q4_K_XL y otras variantes de Unsloth) | No disponible en la informacion proporcionada | Publicado en Hugging Face |
| Qwen3-VL-8B-Instruct (modelo original) | 8B | No disponible en la informacion proporcionada | Pesos originales del modelo | No disponible en la informacion proporcionada | Publicado por Qwen |

La comparativa se limita al modelo base y al checkpoint GGUF del que deriva, porque la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Estado de borrador: el paquete proviene del commit `40c6eb6cf9` de `loom-port` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `agent`, `sampling`, `logits`, `decision`, `consistency`, `spec`) aparecen como "not yet re-measured" en Strix Halo.
- Sin datos de rendimiento: la comparacion frente a llama.cpp no se ha vuelto a medir.
- Entrada de imagen no soportada por Loom, pese a que el modelo base Qwen3-VL es multimodal; el caso de uso de vision queda inutilizado en este paquete.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en produccion con carga concurrente.
- Tool calling y muestreo con estado "no determinado"; no hay garantia de que funcionen correctamente.
- Idiomas soportados no disponibles; no se puede confirmar el comportamiento multilingue del modelo base en este paquete.
- Sesgos y riesgo de alucinacion: no hay informacion especifica en la tarjeta; aplican los riesgos habituales de un modelo de lenguaje de 8B, no documentados aqui.
- Licencia MIT del paquete, pero las condiciones del modelo base Qwen3-VL no se detallan en la informacion proporcionada; conviene verificarlas antes de uso comercial.
- El paquete solo se ha probado, segun la tarjeta, en el ecosistema Loom sobre AMD; no hay evidencia de funcionamiento en otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-VL-8B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-VL-8B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
