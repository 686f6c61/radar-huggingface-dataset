# loom-draft/empero-ai-Qwythos-9B-Claude-Mythos-5-1M-loom

## Resumen

`loom-draft/empero-ai-Qwythos-9B-Claude-Mythos-5-1M-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `empero-ai/Qwythos-9B-Claude-Mythos-5-1M-GGUF`, en cuantizacion Q4_K_M. Lo publica el usuario `loom-draft` y su proposito no es ofrecer un modelo nuevo, sino empaquetar un modelo de ~9B parametros para ejecutarlo sobre GPUs AMD mediante el runtime Loom (`hrx-loom` / `hrx-system`), con enfasis en el APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete se genera con la herramienta `loom-port` (commit `c78994a957`, sin LLM en el bucle) y expone una API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve` o Lemonade. Segun la model card, soporta 40.960 tokens de contexto por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida. Es relevante ahora porque representa un intento temprano de llevar inferencia de modelos abiertos a hardware AMD de consumo mediante un stack propio, aunque el propio autor advierte de que es un runtime en borrador (draft) y de que las mediciones de rendimiento y las gates de correccion aun no se han vuelto a medir.

La informacion disponible es muy escasa: el repositorio ocupa 0.0 GB, no tiene descargas ni likes, no declara idiomas y la model card no documenta arquitectura, datos de entrenamiento ni benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | ~9B (inferido del nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base `empero-ai/Qwythos-9B-Claude-Mythos-5-1M-GGUF`: la model card del paquete Loom no describe si es un transformer denso, un MoE o una arquitectura hibrida, ni detalla el numero de capas, dimensiones o mecanismo de atencion. Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF, DPO o similares.

Lo que si documenta la model card es la capa de empaquetado: los programas `.loom` se generan con `loom-port` a partir del GGUF Q4_K_M, junto con `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. El runtime Loom emplea kernels generados y verificados contra implementaciones de referencia, y permite activar espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y un pool de memoria fijo (`--pool_backing=fixed`). La model card menciona que el modelo original soporta entrada de imagen, pero Loom no la implementa en este paquete.

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida maxima de 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling / function calling: estado "not determined" en la model card; no hay evidencia registrada.
- Modo de razonamiento o thinking: estado "not determined"; no hay evidencia registrada.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Concurrencia: 1 peticion concurrente.
- Decodificacion especulativa: no aplicable en este paquete.
- Idiomas: no disponibles.

## Casos de uso

- Asistente conversacional local sobre APU AMD Strix Halo: el paquete permite servir un modelo de ~9B en cuantizacion Q4_K_M con contexto de 40.960 tokens mediante `loom-serve` o Lemonade, util para prototipos de chat en equipos con Ryzen AI Max+ 395.
- Procesamiento de documentos largos en local: la ventana de 40.960 tokens permite resumir o extraer informacion de informes y articulos sin trocear en exceso, siempre que se acepte una unica peticion concurrente.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye gates de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) pensadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Integracion en pipelines con API compatible OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, puede conectarse a clientes y frameworks que ya hablan el protocolo de OpenAI sin adaptadores adicionales.
- Desarrollo de kernels y runtime para ROCm: los programas `.loom` generados sirven como banco de pruebas para validar kernels en gfx1151 y medir desviaciones de probabilidades frente a la matematica exacta del modelo en f32.
- Despliegue experimental en entornos de investigacion: con licencia MIT y pesos GGUF abiertos, es adecuado para experimentar con cuantizacion Q4_K_M y comparar latencia y calidad en hardware AMD de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured" y que todas las gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", por lo que no hay evidencia registrada de rendimiento ni de fidelidad numerica.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para un modelo de ~9B en Q4_K_M cabe esperar del orden de 6-7 GB de pesos, mas overhead de contexto y runtime, pero la model card no publica cifras.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU consumer: el paquete esta orientado a AMD via ROCm/hrx-system; no se documenta soporte para NVIDIA ni para GPUs consumer AMD discretas.
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/empero-ai-Qwythos-9B-Claude-Mythos-5-1M-loom`), `loom-serve` con `hrx-loom[hf]==0.3.0` o compilado desde el commit `c78994a957` de `loom-port` con Bazel.
- Advertencia de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit indicado.
- Latencia y throughput: no disponibles; no se han vuelto a medir en Strix Halo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento del modelo base ni de alternativas comparables, y no se han publicado mediciones en la model card del paquete Loom.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de un commit concreto de `loom-port` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no los sirven; hay que compilar `loom-serve` manualmente.
- Sin evidencia de correccion: todas las gates de correccion figuran como "not yet re-measured"; no hay verificacion publicada de que la salida coincida con llama.cpp.
- Funcionalidades sin determinar: tool calling, razonamiento/thinking y sampling aparecen como "not determined".
- Sin soporte de vision en Loom, pese a que el modelo upstream la tiene.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- Repositorio vacio en cuanto a tamano (0.0 GB), 0 descargas y 0 likes: no hay senales de uso ni validacion por la comunidad.
- Idiomas no declarados: no se puede asumir cobertura multilingue.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia y condiciones del checkpoint base `empero-ai/Qwythos-9B-Claude-Mythos-5-1M-GGUF` antes de produccion.
- Hardware restringido: orientado a AMD Strix Halo (gfx1151); no se documenta soporte para otras GPUs.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/empero-ai-Qwythos-9B-Claude-Mythos-5-1M-loom
- Modelo base GGUF: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
