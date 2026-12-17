# loom-draft/bartowski-j4n4_Flux-35B-A3B-CyberAgent-loom

## Resumen

`loom-draft/bartowski-j4n4_Flux-35B-A3B-CyberAgent-loom` es un paquete de inferencia en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `bartowski/j4n4_Flux-35B-A3B-CyberAgent-GGUF`, en su variante Q4_K_M. Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero, sino una portabilidad del GGUF original a los programas de ejecucion de Loom para GPUs AMD, con foco declarado en Strix Halo (gfx1151).

El modelo subyacente, segun la nomenclatura, es un MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token (`35B-A3B`), afinado por CyberAgent sobre una base llamada `j4n4_Flux`. La model card indica que el modelo original acepta entrada de imagen, aunque el runtime Loom no la soporta.

Su relevancia es acotada y experimental: se trata de un borrador de runtime (draft runtime) generado con `loom-port` contra una revision concreta de `ROCm/hrx-system`, y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo. Ademas, las mediciones de rendimiento y las puertas de correccion aparecen como "not yet re-measured". Es util para quien este evaluando la pila Loom en hardware AMD, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), inferido de la nomenclatura `35B-A3B`; detalles de capas y atencion no disponibles |
| Parametros totales | 35.000 millones (segun el nombre del checkpoint) |
| Parametros activos | aproximadamente 3.000 millones (segun el nombre del checkpoint) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` y `weights.loom`; incluye `tokenizer.json`, `llm_config.json`, `model.json` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: no hay datos de numero de capas, dimension de atencion, numero de expertos, tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Lo unico deducible es que se trata de un modelo de mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos, una relacion de activacion de aproximadamente 8,6 %, tipica de configuraciones MoE dispersas. El sufijo `Flux` y el prefijo `CyberAgent` indican un afinado posterior sobre una base denominada `j4n4_Flux`, pero no se especifica el proceso.

La innovacion tecnica de este repositorio no esta en el modelo sino en el empaquetado: `loom-port` (commit `c78994a957`, construido contra `ROCm/hrx-system` `4804a0259e` con backports de runtime) compila el GGUF sin modificarlo a programas Loom y genera un `model.json` con los ficheros fuente fijados por sha256. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con un maximo de 4.096 tokens de salida y una sola peticion concurrente. La decodificacion especulativa figura como "no aplicable" y no se documenta ningun mecanismo de atencion lineal o hibrida.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API estilo OpenAI en `127.0.0.1:8080/v1/chat/completions`.
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones extensas.
- Entrada de imagen: el modelo original la soporta, pero Loom la marca como no soportada (`image input: not supported by Loom`).
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; no se confirma soporte de effort de razonamiento.
- Sampling: estado "no determinado" (no se confirma el comportamiento de temperature, top_k, seed ni penalizaciones).
- Concurrencia: 1 peticion simultanea.
- Multilingue: no disponible.
- Audio: no aplicable.

## Casos de uso

- Evaluacion del runtime Loom en AMD Strix Halo (gfx1151): el paquete sirve para medir si los programas `.loom` generados producen la misma salida que llama.cpp sobre el mismo GGUF, usando las puertas `golden`, `compare` y `kl` definidas en `gates.sh`; es el proposito principal declarado del repositorio.
- Pruebas de integracion con la API OpenAI-compatible: un cliente que hable con `/v1/chat/completions` puede apuntar a `loom-serve` en `127.0.0.1:8080` para validar el contrato de la API antes de portar cargas reales.
- Prototipado de asistentes con contexto largo: con 40.960 tokens de ventana y un MoE de 3.000 millones activos, el modelo es adecuado para resumir o consultar documentos extensos en una unica peticion, siempre que se acepte el estado experimental del runtime.
- Banco de pruebas de cuantizacion: al estar fijado a Q4_K_M con sha256 verificados por `loom-fetch`, sirve como referencia reproducible para comparar precision y velocidad entre backends (Loom frente a llama.cpp).
- Experimentos de despliegue en Lemonade: el paquete esta pensado para `lemonade pull`, aunque la model card advierte de que la version publicada de Lemonade todavia no puede servirlo; es util para probar esa ruta de instalacion cuando se actualice.
- Investigacion sobre formatos de empaquetado de modelos: los ficheros `program/*.loom`, `weights.loom`, `llm_config.json` e `info.json` documentan como se traduce un GGUF a un formato de ejecucion especifico de acelerador, util para quien disene herramientas de portabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp para Strix Halo "are not yet re-measured" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un GGUF Q4_K_M de un modelo de 35.000 millones de parametros suele ocupar del orden de 20 GB de pesos, pero la model card no publica cifra medida.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU recomendadas: solo se menciona Strix Halo; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el runtime es especifico de AMD (`--device=amdgpu://`).
- Opciones de despliegue: `lemonade pull` (no operativo con la version publicada segun la model card), `loom-fetch` + `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`, o compilando `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; las mediciones estan pendientes de repetir.
- Notas de configuracion: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU, lo que consume CPU mientras hay trabajo en vuelo; `--pool_backing=fixed` reserva el pool de memoria por adelantado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni de otros modelos comparables de la misma categoria. Como referencia estructural, el checkpoint base `bartowski/j4n4_Flux-35B-A3B-CyberAgent-GGUF` es el mismo modelo en formato GGUF sin empaquetar y seria el termino de comparacion natural frente a este paquete Loom, pero no se han publicado cifras que permitan contrastarlos.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision concreta de `hrx-system` (`4804a0259e`) y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; hay que compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: ninguna de las puertas de calidad (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) tiene ejecucion registrada para Strix Halo, por lo que no hay garantia de que la salida coincida con la de llama.cpp.
- Sin mediciones de rendimiento: no hay latencia ni throughput publicados.
- Capacidades sin determinar: tool calling, modo de razonamiento, effort de razonamiento y sampling figuran como "not determined".
- Vision no disponible en Loom aunque el modelo original la soporte.
- Concurrencia limitada a una peticion simultanea y salida maxima de 4.096 tokens.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card.
- Licencia MIT declarada en el paquete, pero la licencia y las condiciones del modelo base (`j4n4_Flux`, `CyberAgent`) no se detallan en la informacion disponible; conviene verificarlas antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja su caracter experimental y la ausencia de validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-j4n4_Flux-35B-A3B-CyberAgent-loom
- Checkpoint GGUF base: https://huggingface.co/bartowski/j4n4_Flux-35B-A3B-CyberAgent-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Los resultados de busqueda web devueltos corresponden a Loom (herramienta de grabacion de video) y Loom (marca de ropa), sin relacion con este modelo.
