# loom-draft/caveman-so-caveling-2-mini-loom

## Resumen

`loom-draft/caveman-so-caveling-2-mini-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `caveman-so/caveling-2-mini-GGUF`, en su variante `Caveling-2-Mini-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero, sino un artefacto de portabilidad: traduce el grafo de inferencia del GGUF a programas Loom ejecutables sobre el runtime `ROCm/hrx-system` para GPUs AMD, con foco declarado en Strix Halo (gfx1151).

El paquete se genero con la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el bucle, y expone una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve` o Lemonade. Su relevancia es acotada pero tecnica: demuestra el camino de portar checkpoints GGUF de terceros a un runtime alternativo para hardware AMD, y documenta de forma explicita el estado de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`), todas ellas marcadas como "not yet re-measured" en Strix Halo.

Es un borrador de runtime: la propia model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas, y que es necesario compilar `loom-serve` desde el commit de `loom-port` indicado. El repo ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete es un port del GGUF base; la arquitectura del modelo original no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (checkpoint `Caveling-2-Mini-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Backend | Loom sobre `ROCm/hrx-system` (AMD, objetivo Strix Halo / gfx1151) |
| Version de esquema de tarjeta | `loom-card/3` |
| Generador | `loom-port` commit `85a695125d`, card generator `7742274` |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura del modelo original `caveling-2-mini` ni sobre su proceso de entrenamiento: la model card del paquete Loom no describe capas, atencion, datos de preentrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Todo lo que se documenta es el proceso de portabilidad: el checkpoint GGUF `Caveling-2-Mini-Q4_K_M.gguf` (revision `8486ba8`) se traduce con `loom-port` a un conjunto de programas `.loom` y un fichero `weights.loom`, junto con `tokenizer.json`, `llm_config.json`, `model.json` (con bloqueo de sha256 verificado por `loom-fetch`) e `info.json` con las mediciones y evidencias de versiones.

La innovacion tecnica relevante no esta en el modelo sino en el runtime: Loom compila el grafo de inferencia a kernels especificos para el dispositivo AMD y ofrece opciones de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, con consumo de CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). La tarjeta declara que no aplica decodificacion especulativa ni modo de razonamiento, y que la entrada de imagen no esta soportada por Loom aunque el modelo original si la tenga.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida limitada a 4.096 tokens por preset.
- Concurrencia limitada a una peticion simultanea.
- Tool calling: estado "not determined" (no determinado).
- Razonamiento o modo thinking: no aplica segun la tarjeta; el esfuerzo de razonamiento figura como "not determined".
- Decodificacion especulativa: no aplica.
- Entrada de imagen: no soportada por Loom, pese a que el modelo upstream la tiene.
- Entrada y salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de portabilidad de GGUF a AMD: el paquete sirve para comprobar si un checkpoint Q4_K_M de terceros puede ejecutarse sobre `hrx-system` en Strix Halo, comparando tokens greedy y log-probs top-5 contra la referencia de llama.cpp mediante la puerta `golden`.
- Pruebas de correccion numerica de kernels: la puerta `kl` compara las probabilidades de siguiente palabra de Loom frente a una ejecucion f32 del mismo GGUF en miles de predicciones, lo que permite validar kernels generados antes de adoptar el runtime.
- Integracion en Lemonade: con `lemonade pull loom-draft/caveman-so-caveling-2-mini-loom` el paquete se incorpora al gestor de modelos local, util para prototipos de chat en equipos con GPU AMD.
- Servicio local de chat con API OpenAI: `loom-serve` expone `/v1/chat/completions` en `127.0.0.1:8080`, adecuado para clientes que ya hablan el protocolo OpenAI y necesitan un endpoint local sin dependencias de CUDA.
- Banco de pruebas de puertas de inferencia: las puertas `consistency`, `sampling`, `logits` y `decision` permiten verificar que peticiones concurrentes, parametros de muestreo y lecturas de logits se comportan como en llama.cpp antes de pasar a produccion.
- Escenarios de agente multi-turno (puertas `agent` y `agent_think_off`): pensados para validar renderizado exacto de prompts, reutilizacion de historial y validez de llamadas a herramientas, aunque el soporte de tool calling figura como no determinado.
- Analisis de documentos largos: el contexto de 40.960 tokens permite tareas de resumen o preguntas sobre documentos extensos, siempre que se acepte la limitacion de una sola peticion concurrente y la ausencia de mediciones de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion "Performance vs llama.cpp" de la tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint es Q4_K_M, pero no se indica el numero de parametros del modelo base, por lo que no puede calcularse el consumo de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada en la tarjeta.
- GPU recomendadas: no disponible. El runtime `ROCm/hrx-system` apunta a AMD; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Flujo de ejecucion: `loom-fetch huggingface:loom-draft/caveman-so-caveling-2-mini-loom:chat --output=caveling-2-mini` y despues `loom-serve --model=caveling-2-mini '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base `caveling-2-mini` que permitan compararlo con alternativas de la misma categoria. Como referencia estructural, el unico punto de comparacion citado es llama.cpp, usado como referencia de tokens greedy y log-probs top-5 en las puertas de correccion, pero sin valores numericos publicados.

| Aspecto | Este paquete | llama.cpp (referencia citada) |
|---|---|---|
| Formato | Programas `.loom` + `weights.loom` | GGUF nativo |
| Hardware objetivo | AMD Strix Halo (gfx1151) | Multiplataforma |
| Contexto | 40.960 tokens | No disponible |
| Concurrencia | 1 peticion | No disponible |
| Mediciones publicadas | Ninguna (todas "not yet re-measured") | Referencia de comparacion |

## Limitaciones y advertencias

- Es un borrador de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; se requiere compilar `loom-serve` desde un commit concreto de `loom-port`.
- Todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) estan sin re-medir en Strix Halo, por lo que no hay evidencia registrada de correccion numerica ni de paridad con llama.cpp.
- El rendimiento frente a llama.cpp no esta medido en la plataforma objetivo.
- La entrada de imagen no esta soportada por Loom aunque el modelo upstream la tenga.
- Tool calling, esfuerzo de razonamiento y muestreo figuran como "not determined".
- Concurrencia limitada a una peticion simultanea y salida maxima de 4.096 tokens por preset.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni calidad del modelo base; no pueden evaluarse con los datos disponibles.
- La licencia MIT del paquete no exime de comprobar la licencia del checkpoint de origen `caveman-so/caveling-2-mini-GGUF` antes de un uso comercial.
- El repo no registra descargas ni likes, y el pipeline no esta disponible; se trata de un artefacto experimental sin adopcion demostrada.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/caveman-so-caveling-2-mini-loom
- Checkpoint base: https://huggingface.co/caveman-so/caveling-2-mini-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
