# loom-draft/unsloth-Inkling-2-Mini-loom

## Resumen

Inkling-2-Mini-loom es un paquete de despliegue para Loom, el runtime de inferencia de AMD para GPUs ROCm, generado automáticamente por la herramienta loom-port a partir del checkpoint GGUF sin modificar `unsloth/Inkling-2-Mini-GGUF` (variante `Inkling-2-Mini-UD-Q4_K_XL.gguf`). No es un modelo nuevo ni un fine-tune: es una conversión de formato que traduce los pesos del GGUF original a programas `.loom` y una tarjeta `model.json`, manteniendo intactos los pesos. El autor es `loom-draft`, un espacio orientado a paquetes experimentales del ecosistema Loom.

El interés inmediato está en que permite ejecutar Inkling-2-Mini en hardware AMD Strix Halo (APUs con memoria unificada) mediante `loom-serve` o Lemonade, con un rendimiento en decodificación comparable a llama.cpp ROCm (32,0 tok/s a 2k de contexto, 21,4 tok/s a 32k) aunque con un prefill entre un 46 % y un 87 % más lento según la longitud del documento. El paquete expone una API compatible con OpenAI en `/v1/chat/completions`, con 40.960 tokens de contexto por petición, 4.096 tokens de salida máxima y una sola petición concurrente.

Es relevante ahora porque Loom es un runtime incipiente: este paquete es un borrador (`Draft runtime`) que no funciona con la versión publicada de hrx-loom 0.3.0 ni con Lemonade sin compilar `loom-serve` desde un commit concreto de loom-port. Su valor es de evaluación temprana de la pila ROCm/hrx-system sobre Strix Halo, no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base; el paquete solo contiene los programas `.loom` y `model.json` generados por loom-port) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (preset del paquete) |
| Tipos de cuantizacion | Q4_K_XL (Unsloth Dynamic, `UD-Q4_K_XL`), empaquetado como programas `.loom` |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | programas `.loom` generados a partir de GGUF (`Inkling-2-Mini-UD-Q4_K_XL.gguf`) |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente no está documentada en la información disponible: la model card del paquete describe únicamente el proceso de conversión y el runtime de ejecución, no el modelo. Lo que sí consta es que el checkpoint de origen es `unsloth/Inkling-2-Mini-GGUF`, en cuantización dinámica UD-Q4_K_XL de Unsloth, y que el GGUF no incluye cabeza MTP ni un drafter publicado para este modelo exacto, por lo que la decodificación especulativa no está disponible.

El paquete se ha generado con loom-port (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`), con "the generator alone, no LLM in the loop", es decir, una conversión determinista sin intervención de un modelo en el bucle. No hay datos sobre tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO, porque el paquete no entrena nada: redistribuye los pesos del checkpoint original. Las innovaciones técnicas relevantes están en el runtime (espera activa de completados en GPU mediante `completion_spin_ns=4294967295` y pool de memoria con `--pool_backing=fixed`), no en el modelo.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con salida máxima de 4.096 tokens (límite del preset `max_tokens`).
- Concurrencia limitada a una petición simultánea.
- Tool calling: no determinado en la model card.
- Razonamiento y modo thinking: no disponible; la tarjeta los marca como "not applicable".
- Decodificación especulativa: no disponible.
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la admite.
- Entrada y salida de audio: no disponible.
- Muestreo: no determinado.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de la pila Loom sobre Strix Halo: desplegar el paquete con `lemonade pull` o `loom-fetch` y comparar su rendimiento con llama.cpp ROCm usando los mismos prompts, como ya hace la model card con decode y prefill a distintas longitudes.
- Desarrollo de kernels y runtime: usar el paquete como banco de pruebas para validar las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) de hrx-loom, que en esta versión aparecen sin evidencia.
- Asistente conversacional local en una APU Strix Halo: con 32,0 tok/s de decodificación a 2k de contexto y 21,4 tok/s a 32k, es viable para chat interactivo de un solo usuario sobre memoria unificada.
- Procesamiento de documentos largos en local: el preset admite hasta 40.960 tokens, aunque el prefill cae a 62,0 tok/s con 32k de documento, por lo que es adecuado para cargas por lotes y no para interacción en tiempo real con entradas muy largas.
- Integración en servidores compatibles con OpenAI: el endpoint `/v1/chat/completions` permite conectar clientes existentes sin cambiar el código de la aplicación, siempre que se acepte la limitación de una sola petición concurrente.
- Benchmarking de hardware AMD: el paquete sirve para medir el techo de rendimiento de una Strix Halo a 85 W comparando Loom frente a llama.cpp ROCm y Vulkan con el mismo GGUF.
- Investigación de cuantización dinámica: permite reproducir el comportamiento de UD-Q4_K_XL de Unsloth en un runtime distinto, incluyendo pruebas de paridad de probabilidades (`kl`) frente a una ejecución f32 de referencia.

## Benchmarks y rendimiento

La model card no incluye benchmarks de capacidades (MMLU, HumanEval, GSM8K ni similares) del modelo; los únicos datos publicados son de rendimiento del runtime en AMD DevLab Dispatch Strix Halo a 85 W, medidos el 2026-12-20 frente a llama.cpp ROCm `llamacpp-rocm/b1413`:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 35,7 | -3 % |
| Decode tok/s, contexto 2k | 32,0 | +0 % |
| Decode tok/s, contexto 32k | 21,4 | +4 % |
| Prefill tok/s, documento 1k | 295,6 | -46 % |
| Prefill tok/s, documento 2k | 253,0 | -57 % |
| Prefill tok/s, documento 8k | 181,2 | -69 % |
| Prefill tok/s, documento 16k | 114,0 | -79 % |
| Prefill tok/s, documento 32k | 62,0 | -87 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología declarada: mismo GGUF, mismo runner y mismos prompts; medianas de 3 sesiones (4 muestras en `decode_2k`, una muestra en el resto); Loom sirve el preset por defecto y llama.cpp usa `-ngl 99 -cram 0 -c 65536 -np 1`; sin ajuste de parámetros en ninguno de los dos motores; margen calculado como (Loom / mejor backend disponible - 1) × 100 %; el roofline no se calculó. En las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) la model card indica "❌ no evidence", por lo que no hay validación publicada de que la salida coincida con la del grafo exacto del modelo.

## Requisitos de hardware

- Entorno medido: AMD Strix Halo en un runner AMD DevLab Dispatch, con límite de potencia de 85 W y Linux; apto por tanto para APUs con memoria unificada, no para GPUs discretas NVIDIA.
- VRAM estimada: no disponible en la información proporcionada; el paquete no indica tamaño de pesos ni pico de memoria.
- GPU recomendadas: AMD Strix Halo es el único hardware con datos publicados; no hay cifras para A100, H100, MI300X ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el runtime Loom está orientado a arquitecturas ROCm, no a CUDA.
- Opciones de despliegue: `loom-serve` de hrx-loom (versión 0.3.0 publicada no sirve estos programas; hay que compilarlo con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit `85a695125d` de loom-port) y Lemonade, aunque la tarjeta advierte de que Lemonade tampoco puede servirlos todavía. También `loom-fetch` para descargar el paquete desde Hugging Face.
- Latencia y throughput: 35,7 tok/s en decode con prompt corto, 32,0 tok/s a 2k y 21,4 tok/s a 32k; prefill de 295,6 tok/s con 1k y 62,0 tok/s con 32k, todo con espera activa (`completion_spin_ns=4294967295`) y pool de memoria fijo.
- Concurrencia: una única petición concurrente (`-np 1` en la referencia de llama.cpp); no hay medición publicada de 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-loom (este paquete) | no disponible | 40.960 tokens | 32,0 tok/s decode a 2k; 253,0 tok/s prefill a 2k en Strix Halo | MIT | Borrador: requiere `loom-serve` compilado desde loom-port `85a695125d` |
| unsloth/Inkling-2-Mini-GGUF (checkpoint base) | no disponible | no disponible | Referencia frente a la que se mide; el paquete declara paridad en decode y desventaja en prefill | no disponible | GGUF estándar, ejecutable con llama.cpp y Ollama |
| llama.cpp ROCm sobre el mismo GGUF | no disponible | 65.536 en la configuración medida | Prefill hasta un 87 % más rápido con 32k; decode dentro del ±3 % | MIT (llama.cpp) | Estable, ampliamente desplegado |

La única comparación con datos en la información disponible es frente a llama.cpp ejecutando exactamente el mismo GGUF en el mismo hardware; no hay datos para comparar con modelos alternativos de la misma categoría (mismo tamaño o misma tarea) porque no se han publicado.

## Limitaciones y advertencias

- Es un borrador de runtime: la tarjeta advierte de que hrx-loom 0.3.0 publicado y Lemonade no pueden servir estos programas; hace falta compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Sin evidencia de corrección: las cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence", de modo que no está validado que las salidas coincidan token a token ni en probabilidades con una ejecución de referencia.
- Concurrencia de 1 petición: no sirve para cargas multiusuario sin colas explícitas ni para despliegues con paralelismo de peticiones.
- Entrada de imagen no soportada: aunque el modelo original la admite, Loom la bloquea en este paquete.
- Prefill lento en documentos largos: la desventaja frente a llama.cpp crece con la longitud (hasta -87 % con 32k), lo que penaliza casos RAG y entradas extensas.
- Muestreo, tool calling y effort de razonamiento no determinados; no hay que asumir soporte de function calling en producción.
- Idiomas y arquitectura del modelo base no documentados en este paquete; la model card no distribuye pesos ni configuración del transformer, solo los programas generados.
- Estado experimental y muy poca difusión: 65 descargas y 0 likes en el momento de la consulta, y size del repo de 0,0 GB según la API de Hugging Face.
- Licencia MIT en el paquete, pero las condiciones del checkpoint base (`unsloth/Inkling-2-Mini-GGUF`) no aparecen en la información disponible y conviene verificarlas antes de uso comercial.
- Los resultados de la web para "Loom" corresponden a productos homónimos (la herramienta de grabación de vídeo de Atlassian y la marca de ropa francesa) y no guardan relación con este runtime; no debe confundirse con ellos.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Inkling-2-Mini-loom
- Checkpoint GGUF base: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalación): https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50664490639
