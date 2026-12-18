# loom-draft/Xylolabs-Qwen3.8-27B-loom

## Resumen

`loom-draft/Xylolabs-Qwen3.8-27B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Xylolabs/Qwen3.8-27B-GGUF`, en su variante `Qwen3.8-27B-Q4_K_M.gguf`. El autor, `loom-draft`, publica el paquete con licencia MIT y etiquetas que apuntan a `loom`, `gguf` y `strix-halo`, lo que indica que el objetivo principal es ejecutar el modelo sobre la GPU integrada de AMD Ryzen AI Max+ 395 (gfx1151).

El paquete se ha producido con `loom-port` (generador automatico, sin LLM en el bucle) contra una revision concreta de `ROCm/hrx-system`, y expone un servidor compatible con la API de OpenAI (`/v1/chat/completions`). Su relevancia actual es acotada pero tecnica: demuestra la ruta de portabilidad de un GGUF de 27B de parametros a un runtime especifico de AMD, con un contexto declarado de 40.960 tokens por peticion y un limite de salida de 4.096 tokens.

El estado del paquete es de borrador: el propio autor advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde un commit concreto de `loom-port`. Ademas, la mayoria de las puertas de correccion y las medias de rendimiento aparecen como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base `Qwen3.8-27B-GGUF`) |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) + programas `.loom` y `weights.loom` (formato de runtime Loom) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API expuesta | `/v1/chat/completions` estilo OpenAI |
| Tamano del repo | 0,0 GB (medicion de la plataforma; el checkpoint se descarga aparte) |
| Descargas / likes | 55 / 0 |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo subyacente en la documentacion proporcionada: la model card describe unicamente el empaquetado, no el transformer, los datos de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO. El checkpoint base se identifica como `Xylolabs/Qwen3.8-27B-GGUF` en la revision `dcc90fb`, y el paquete consume el archivo `Qwen3.8-27B-Q4_K_M.gguf` sin modificarlo.

La innovacion tecnica del paquete no esta en el modelo sino en la capa de ejecucion: `loom-port` (commit `c78994a957`) genera programas `.loom` y kernels a partir de la configuracion del checkpoint (`llm_config.json`), construidos contra `ROCm/hrx-system` en la revision `4804a0259e`. El servidor `loom-serve` permite dos ajustes relevantes de rendimiento: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo, y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elastica. La decodificacion especulativa se declara explicitamente como no aplicable.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta segun el preset del paquete.
- Tool calling: estado "not determined" en la tabla de caracteristicas; existe una puerta de correccion `agent` para bucles multi-turno con llamadas a herramientas, pero sin medicion registrada.
- Razonamiento / modo thinking: estado "not determined". La puerta `agent_think_off` sugiere que el modelo base contempla un modo de razonamiento desactivable, pero el paquete no lo verifica.
- Esfuerzo de razonamiento (reasoning effort): estado "not determined".
- Entrada de imagen: no soportada por Loom, aunque la model card indica que el modelo original si la tiene.
- Entrada o salida de audio: no aplicable.
- Muestreo (temperature, top_k, semilla, penalizaciones): estado "not determined"; hay una puerta `sampling` definida pero sin medicion.
- Concurrencia: 1 peticion simultanea; la puerta `consistency` comprueba que peticiones concurrentes den la misma salida que ejecutadas en solitario, sin medicion registrada.

## Casos de uso

- Asistente conversacional local en un equipo con Ryzen AI Max+ 395: el paquete se sirve con `loom-serve` sobre `amdgpu://` y atiende peticiones en el puerto 8080 con formato OpenAI, lo que permite conectar clientes existentes sin adaptadores.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion se pueden resumir o extraer informacion de contratos, informes o transcripciones que no caben en ventanas de 8k o 16k.
- Sustitucion de backend en aplicaciones que ya hablan la API de OpenAI: basta cambiar la URL base a `http://127.0.0.1:8080/v1` y el nombre de modelo a `Qwen/Qwen3.8-27B` para migrar un cliente existente.
- Evaluacion comparativa de runtimes: las puertas `golden`, `compare` y `kl` de `loom-benchmark` estan disenadas para contrastar token a token y distribucion de probabilidades frente a llama.cpp sobre el mismo GGUF, lo que convierte este paquete en un banco de pruebas para validar la fidelidad numerica de Loom.
- Prototipado de agentes con herramientas: la puerta `agent` valida el renderizado exacto del prompt, la reutilizacion de historial y la validez de las llamadas a herramientas en un bucle multi-turno, aunque el estado actual de tool calling es "not determined".
- Despliegue en entornos con GPU AMD y restricciones de licencia permisivas: la licencia MIT del paquete y del checkpoint base facilita la integracion en productos propietarios, siempre que se resuelva la dependencia de un `loom-serve` compilado desde un commit concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. La model card incluye una seccion de rendimiento frente a llama.cpp para Strix Halo (gfx1151), pero indica literalmente que los resultados de este paquete "are not yet re-measured".

Tampoco hay evidencia registrada para ninguna de las puertas de correccion de `loom-benchmark`:

| Puerta | Descripcion | Estado en Strix Halo |
|---|---|---|
| `kernel_tests` | Tests unitarios de los kernels generados frente a implementaciones de referencia | sin medir |
| `golden` | Tokens voraces y top-5 log-probs de referencia de llama.cpp sobre el mismo GGUF | sin medir |
| `compare` | Salida voraz frente a llama.cpp token a token | sin medir |
| `kl` | Divergencia KL de las probabilidades del siguiente token frente a una ejecucion f32 del mismo GGUF | sin medir |
| `vision` | Entrada de imagen frente a llama.cpp con el mismo proyector | sin medir |
| `consistency` | Peticiones concurrentes frente a ejecuciones individuales | sin medir |
| `spec` | Decodificacion especulativa activada frente a desactivada | sin medir |
| `agent` | Bucle multi-turno de llamadas a herramientas frente a llama.cpp | sin medir |
| `agent_think_off` | El mismo bucle con thinking desactivado | sin medir |
| `sampling` | Comportamiento de temperature, top_k, semilla y penalizaciones | sin medir |
| `logits` | Lectura de logits en host frente a llama.cpp | sin medir |
| `decision` | Respuestas de decision (choice, score, noul probabilities) frente a llama.cpp | sin medir |

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion. Como referencia orientativa, un checkpoint de 27B en Q4_K_M ocupa del orden de 15-17 GB de pesos, pero la model card no publica cifras de memoria del paquete Loom.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con el dispositivo `amdgpu://`.
- Otras GPU: no disponible. El paquete esta etiquetado para `strix-halo` y no se documenta compatibilidad con A100, H100 ni RTX 4090.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/Xylolabs-Qwen3.8-27B-loom`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Aviso de version: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp no se han vuelto a tomar.
- Concurrencia: 1 peticion simultanea, lo que limita el uso en produccion con varios usuarios.

## Comparativa con modelos similares

No hay datos de rendimiento del paquete que permitan una comparativa cuantitativa. La unica comparacion documentada es metodologica, frente a llama.cpp ejecutando el mismo GGUF `Qwen3.8-27B-Q4_K_M.gguf`, mediante las puertas `golden`, `compare` y `kl`, todas sin medicion registrada.

| Aspecto | Xylolabs-Qwen3.8-27B-loom | Xylolabs/Qwen3.8-27B-GGUF | llama.cpp sobre el mismo GGUF |
|---|---|---|---|
| Parametros | 27B | 27B | 27B |
| Contexto | 40.960 tokens por peticion | no disponible | no disponible |
| Cuantizacion | Q4_K_M | Q4_K_M | Q4_K_M |
| Licencia | MIT | no disponible | MIT (software) |
| Formato | `.loom` + `weights.loom` | GGUF | GGUF |
| Hardware objetivo | AMD Strix Halo (gfx1151) | no disponible | CPU y multiples GPU |
| Estado de validacion | borrador, puertas sin medir | no disponible | referencia de comparacion |

## Limitaciones y advertencias

- Estado de borrador explicito: el autor advierte de que `hrx-loom` 0.3.0 y Lemonade publicados no pueden servir el paquete; se requiere compilar `loom-serve` desde un commit concreto de `loom-port`.
- Ausencia total de evidencia de correccion: las doce puertas de `loom-benchmark` aparecen como "not yet re-measured", de modo que no hay verificacion publicada de fidelidad numerica frente a llama.cpp.
- Tool calling, razonamiento, esfuerzo de razonamiento y muestreo figuran como "not determined"; no deben asumirse en produccion.
- Entrada de imagen no soportada por Loom, pese a que el modelo original la contempla.
- Concurrencia limitada a 1 peticion, lo que descarta escenarios de servidor con multiples usuarios simultaneos.
- Limite de 4.096 tokens de salida por respuesta, que puede truncar generaciones largas.
- Sin datos de idiomas soportados, sesgos ni tasas de alucinacion en la informacion disponible.
- El paquete esta etiquetado para `strix-halo`; no hay documentacion de funcionamiento en otras GPU, ni AMD ni NVIDIA.
- El tamano del repositorio se reporta como 0,0 GB, lo que indica que los pesos se obtienen del checkpoint base mediante `loom-fetch` y no estan incluidos en el repo del paquete.
- La licencia MIT se declara tanto en los metadatos del paquete como en la model card; no se detallan restricciones adicionales del checkpoint base.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Xylolabs-Qwen3.8-27B-loom
- Checkpoint base: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF (revision `dcc90fb`)
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de pantalla de Atlassian) y a la marca de ropa Loom, sin relacion con el runtime Loom para modelos descrito en esta ficha.
