# loom-draft/caveman-so-caveling-2-mini-loom

## Resumen

`loom-draft/caveman-so-caveling-2-mini-loom` no es un modelo nuevo, sino un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado a partir del checkpoint GGUF sin modificar `caveman-so/caveling-2-mini-GGUF` (`Caveling-2-Mini-Q4_K_M.gguf`). Lo publica el usuario `loom-draft` y su proposito es servir ese GGUF concreto sobre GPUs AMD mediante el runtime Loom, en particular en equipos con Strix Halo (APUs AMD con memoria unificada).

El paquete se genero con `loom-port`, un generador que traduce el checkpoint a programas Loom sin intervencion de un LLM en el bucle. La relevancia practica es limitada pero concreta: demuestra el flujo de portado de un GGUF a Loom y publica mediciones de rendimiento frente a llama.cpp ROCm en el mismo hardware, con resultados claramente inferiores en esta revision del runtime.

Se trata de una publicacion en estado de borrador ("draft runtime"): los programas generados dependen de una revision concreta de `hrx-system` y no pueden servirse con la version publicada de `hrx-loom` 0.3.0 ni con Lemonade sin recompilar `loom-serve`. El repositorio ocupa 0,0 GB, tiene 30 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base `caveling-2-mini`; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el benchmark usa contextos de hasta 32k tokens |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas Loom (`.loom`) mas `model.json` |
| Tamano del repositorio | 0,0 GB |
| Modelo base | `caveman-so/caveling-2-mini-GGUF` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-compatible `/v1/chat/completions` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `caveling-2-mini`: no se indica si es un transformer denso, MoE o hibrido, ni el numero de capas, cabezas o dimensiones. Tampoco se documentan los datos de entrenamiento (tokens, composicion del dataset) ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Lo unico deducible del paquete es que el checkpoint original esta cuantizado en Q4_K_M y que no incluye cabeza MTP (multi-token prediction), ya que la model card indica explicitamente que no hay drafting disponible para este modelo exacto.

La innovacion tecnica de esta publicacion no esta en el modelo sino en el runtime: `loom-port` compila el GGUF a programas Loom ejecutables sobre `hrx-system`, con un preset de memoria fija (`--pool_backing=fixed`) y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`). El paquete se genero con el commit `85a695125d` de `loom-port`, construido contra `hrx-system` `cffb8e5e85` con backports de runtime propios.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Ejecucion en un unico flujo concurrente (1 peticion simultanea).
- Tool calling: estado "no determinado" en la model card.
- Razonamiento o modo thinking: no aplicable segun la model card.
- Esfuerzo de razonamiento: no determinado.
- Decodificacion especulativa: no aplicable (el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada o salida de audio: no aplicable.
- Muestreo: no determinado.

## Casos de uso

- Evaluacion de la cadena de portado Loom: el paquete sirve para validar el flujo `loom-port` → `loom-fetch` → `loom-serve` sobre un GGUF real y comprobar que la API OpenAI-compatible responde correctamente con `curl`.
- Benchmarking de runtimes en Strix Halo: comparar Loom frente a llama.cpp ROCm con el mismo GGUF, el mismo runner y los mismos prompts, tal como hace la propia model card, para decidir que motor usar en una APU AMD.
- Pruebas de integracion con Lemonade: verificar el comando `lemonade pull` y el enrutado de peticiones en un entorno de desarrollo, teniendo en cuenta que la version publicada de Lemonade aun no puede servir estos programas.
- Desarrollo de kernels y backends: los programas `.loom` generados sirven como material de prueba para quien trabaje en `hrx-system` o en el soporte AMD de Loom, aunque las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia.
- Chat local de proposito general en hardware AMD: con 40.960 tokens de contexto y una sola peticion concurrente, encaja en escenarios de asistente personal monousuario sobre una APU con memoria unificada.
- Referencia de cuantizacion Q4_K_M: util para medir el impacto de la cuantizacion en calidad y velocidad dentro del ecosistema Loom, siempre que se complete la validacion de correctitud frente a llama.cpp.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo con limite de potencia de 85 W, comparando Loom (hrx-loom desde `loom-port 85a695125d`) frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts. Loom se sirvio con espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Valores medianos de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 13,4 | -55 % | no calculado |
| Decode tok/s, contexto 2k | 12,9 | -52 % | no calculado |
| Decode tok/s, contexto 32k | 10,8 | -40 % | no calculado |
| Prefill tok/s, documento 1k | 304,7 | -55 % | no calculado |
| Prefill tok/s, documento 2k | 263,3 | -64 % | no calculado |
| Prefill tok/s, documento 8k | 186,2 | -74 % | no calculado |
| Prefill tok/s, documento 16k | 115,6 | -83 % | no calculado |
| Prefill tok/s, documento 32k | 63,0 | -89 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no calculado |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable | no calculado |

El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. La model card advierte de que un margen dentro de ±3 % se considera empate por el ruido del mismo runner. No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el paquete esta orientado a memoria unificada de APU, no a VRAM dedicada.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), con limite de potencia de 85 W en las mediciones publicadas.
- GPU dedicadas: no se documenta soporte para A100, H100 ni RTX 4090; el runtime Loom de este paquete usa el dispositivo `amdgpu://`.
- Compatibilidad con GPU de consumo: no confirmada; el unico hardware validado en la model card es Strix Halo.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), o Lemonade mediante `lemonade pull loom-draft/caveman-so-caveling-2-mini-loom`. Con la revision publicada de `hrx-loom` 0.3.0 los programas no se pueden servir; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones no soportadas en este paquete: vLLM, llama.cpp, Ollama y TGI no aparecen como vias de despliegue de este artefacto (llama.cpp solo se usa como referencia de rendimiento con el GGUF original).
- Latencia y throughput: decode de 10,8 a 13,4 tok/s y prefill de 63,0 a 304,7 tok/s segun longitud de contexto, en Strix Halo a 85 W. El rendimiento cae de forma acusada con contextos largos: el prefill a 32k es un 89 % inferior al mejor llama.cpp.
- Ajustes relevantes: `completion_spin_ns=4294967295` activa la espera activa de finalizaciones en GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` reserva el pool de memoria por adelantado.

## Comparativa con modelos similares

No hay datos suficientes para comparar el modelo base con alternativas de la misma categoria, ya que no se publican parametros, contexto ni resultados de calidad de `caveling-2-mini`. La comparativa relevante que si aporta la model card es entre runtimes, usando el mismo GGUF:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1412 |
|---|---|---|
| Modelo servido | `Caveling-2-Mini-Q4_K_M.gguf` | `Caveling-2-Mini-Q4_K_M.gguf` |
| Hardware | Strix Halo, 85 W | Strix Halo, 85 W |
| Decode, prompt corto | 13,4 tok/s | hasta un 55 % mas |
| Decode, 32k contexto | 10,8 tok/s | hasta un 40 % mas |
| Prefill, 32k | 63,0 tok/s | hasta un 89 % mas |
| API | OpenAI-compatible | servidor llama.cpp |
| Estado | borrador, requiere compilar `loom-serve` | build estable |
| Licencia del paquete | MIT | MIT (llama.cpp) |

## Limitaciones y advertencias

- Estado de borrador: los programas dependen de una revision no publicada de `hrx-system`; `hrx-loom` 0.3.0 y Lemonade no pueden servirlos sin recompilar `loom-serve`.
- Rendimiento inferior a llama.cpp en todas las metricas medidas, con margenes de entre -40 % y -89 %; la desventaja crece con la longitud del contexto.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no esta verificado que las salidas coincidan con las de llama.cpp ni con la matematica exacta del modelo.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens, lo que restringe su uso en produccion con carga concurrente.
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo.
- Entrada de imagen no soportada por Loom aunque el modelo upstream la tenga.
- Tool calling, esfuerzo de razonamiento y muestreo figuran como "no determinado" o "no determinado"; no deben asumirse en produccion.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Licencia MIT en el paquete; conviene verificar la licencia del modelo base `caveling-2-mini-GGUF` antes de uso comercial, ya que la model card no la detalla.
- Repositorio con 0,0 GB de tamano declarado, 30 descargas y 0 likes: sin senales de adopcion ni mantenimiento comunitario.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/caveman-so-caveling-2-mini-loom
- Modelo base GGUF: https://huggingface.co/caveman-so/caveling-2-mini-GGUF
- Repositorio `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50542832005
- `info.json` con throughput bruto y fuentes de medicion: https://huggingface.co/loom-draft/caveman-so-caveling-2-mini-loom/blob/main/info.json
