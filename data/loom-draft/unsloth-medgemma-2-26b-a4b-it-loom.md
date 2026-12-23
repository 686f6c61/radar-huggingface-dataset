# loom-draft/unsloth-medgemma-2-26B-A4B-it-loom

## Resumen

`loom-draft/unsloth-medgemma-2-26B-A4B-it-loom` es un paquete de ejecucion en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/medgemma-2-26B-A4B-it-GGUF`, en su variante cuantizada `medgemma-2-26B-A4B-it-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y se ha construido con `loom-port` (sin LLM en el bucle), apuntando a GPUs AMD Strix Halo bajo el stack ROCm/hrx-system.

El modelo subyacente es `medgemma-2-26B-A4B-it`, un modelo de la familia MedGemma de Google orientado al dominio biomedico y medico, de 26 mil millones de parametros totales y 4 mil millones activos por token (arquitectura MoE, segun la nomenclatura A4B), con capacidad de entrada de imagen en el modelo original. El paquete Loom expone una API compatible con OpenAI (`/v1/chat/completions`) con 40.960 tokens de contexto por peticion y un maximo de 4.096 tokens de salida.

Su relevancia radica en que demuestra la ejecucion de un MoE medico grande cuantizado en Q4 sobre APU Strix Halo con rendimiento de decodificacion cercano o superior a llama.cpp ROCm en contextos cortos y medios, aunque con prefill considerablemente mas lento y con el respaldo de un runtime en estado borrador: los programas requieren `hrx-loom` compilado desde un commit concreto de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no los sirven.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (denominacion A4B en el checkpoint base); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 26B (segun identificador `medgemma-2-26B-A4B-it`) |
| Parametros activos | 4B (segun sufijo `A4B`) |
| Longitud de contexto | 40.960 tokens por peticion (limite de la preset Loom) |
| Tipos de cuantizacion | Q4_K_XL (Unsloth Dynamic `UD-Q4_K_XL`), formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado en programas `.loom` y `model.json` |
| Tamano del repo | 0,0 GB reportado por Hugging Face |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | Compatible OpenAI `/v1/chat/completions` |
| Entrada de imagen | No soportada en Loom (el modelo original si la admite) |
| Acelerador objetivo | AMD Strix Halo (ROCm/hrx-system) |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna del modelo base (tipo de atencion, numero de capas, expertos, dimension de embeddings) ni sobre el dataset de entrenamiento, numero de tokens, composicion o fases de alineacion (RLHF/DPO/RL). El identificador indica un modelo de mezcla de expertos con 26B totales y 4B activos, y la etiqueta `medgemma` lo situa en la familia MedGemma de Google, orientada a tareas biomedicas y medicas.

El elemento diferencial de este paquete no es el entrenamiento del modelo, sino el proceso de compilacion a Loom: `loom-port` (commit `85a695125d`) genera los kernels y programas `.loom` contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime, sin modificar los pesos del GGUF. La preset de ejecucion usa `completion_spin_ns=4294967295` (espera activa en completions de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija de memoria en lugar de crecimiento elastico). No se usa decodificacion especulativa: el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI.
- Razonamiento y contenido en dominio medico/biomedico heredado del modelo base MedGemma (`it`, es decir, ajustado para instrucciones).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos clinicamente extensos.
- Soporte de tool calling: no determinado (`?` en la model card).
- Modo de razonamiento/thinking: no determinado (`?`; no se especifican esfuerzo de razonamiento).
- Entrada de imagen: no soportada por el runtime Loom, aunque el modelo subyacente dispone de esa capacidad.
- Entrada/salida de audio: no determinado (`?`).
- Muestreo: no determinado (`?`).
- Concurrencia: 1 peticion simultanea; no hay decodificacion especulativa.
- Captura del perfil llama.cpp: no afecta al modelo, indica como se comparo (`-ngl 99 -cram 0 -c 65536 -np 1`).

## Casos de uso

- Resumen y extraccion de informacion en informes clinicos largos: la ventana de 40.960 tokens permite cargar historiales o protocolos extensos en una sola peticion; el limite de 4.096 tokens de salida obliga a planificar resumentes por bloques.
- Asistente de documentacion medica para desarrolladores: generacion de borradores de notas clinicas o resumenes de literatura a partir de texto pegado, con la ventaja de que ya existe una API compatible con OpenAI para integrarlo en aplicaciones existentes.
- Pruebas de razonamiento medico mediante peticiones en lote: la latencia de prefill medida (en torno a 270-298 tok/s) permite procesar documentos de 1k-16k tokens por peticion en un servidor local Strix Halo, aunque la velocidad de procesamiento inicial es un factor limitante.
- Investigacion de runtime y optimizacion: comparar el rendimiento de Loom frente a llama.cpp ROCm sobre el mismo GGUF en el mismo runner, usando la model card como referencia metodologica reproducible (`-ngl 99 -cram 0 -c 65536 -np 1`).
- Experimentacion con modelos medicos cuantizados en local: ejecutar un MoE de 26B en Q4_K_XL sin dependencias de la nube en un nodo Strix Halo, con 50,5 tokens/s de decodificacion en contexto corto y 37,5 tokens/s en 32k.
- Educacion y formacion en IA abierta: analizar como se empaqueta un GGUF en programas `.loom` y que implicaciones tiene el estado borrador del runtime para despliegues de produccion.
- Evaluacion de calidad del runtime: los gates de correccion (unit tests de kernels, salida golden, comparacion token a token y KL) figuran como "no evidence", de modo que sirve mas para probar el runtime que para servir un asistente medico en produccion.

## Benchmarks y rendimiento

Los datos publicados por el autor son de throughput del runtime sobre AMD Strix Halo, con el mismo GGUF y el mismo runner que llama.cpp ROCm (`cffb8e5e85` y bench `2026-12-20`):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 50,5 | +2 % |
| Decode tok/s, contexto 2k | 47,8 | +10 % |
| Decode tok/s, contexto 32k | 37,5 | -1 % |
| Prefill tok/s, documento 1k | 292,9 | -79 % |
| Prefill tok/s, documento 2k | 297,7 | -78 % |
| Prefill tok/s, documento 8k | 282,5 | -80 % |
| Prefill tok/s, documento 16k | 269,7 | -78 % |
| Prefill tok/s, documento 32k | 250,7 | -74 % |
| 4 streams, decodificacion agregada | no registrado | no registrado |
| Decodificacion especulativa (tokens aceptados) | n/a | n/a |

Metodologia: mediana de 3 sesiones, con 4 muestras en `decode_2k` y una muestra en el resto de filas; ambos motores sin ajuste fino y con 4 streams; 85 W de limite de potencia en runners AMD DevLab Dispatch Strix Halo. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) * 100`. Los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`) constan como "no evidence". La barrera roofline no se ha calculado. No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo del paquete: AMD Strix Halo (APU con memoria unificada), con ROCm/hrx-system; no se publican requisitos de VRAM minimos.
- El peso en Q4_K_XL de un modelo de 26B totales implica del orden de 13-15 GB de pesos, mas los buffers de contexto, aunque el autor no ofrece cifras exactas.
- No se indica que funcionen en GPUs consumer NVIDIA (RTX 4090, etc.) ni si el runtime Loom soporta otros aceleradores distintos de amdgpu.
- El modelo base original es un GGUF habitual, por lo que llama.cpp, Ollama o vLLM (segun soporte del GGUF y del MoE) serian las alternativas habituales de despliegue, aunque el autor solo detalla la ruta Loom (`loom-serve`, Lemonade) y su comparacion con llama.cpp ROCm.
- Latencia y throughput: 50,5 tokens/s de decode en contexto corto, 37,5 tokens/s a 32k y prefill de 250,7-297,7 tokens/s en documentos de 1k-32k en Strix Halo a 85 W.
- La opcion `completion_spin_ns=4294967295` consume CPU mientras hay trabajo en GPU en vuelo; la preset `--pool_backing=fixed` reserva la memoria pool de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-medgemma-2-26B-A4B-it-loom` | 26B totales / 4B activos | 40.960 tokens (preset Loom) | 50,5 tok/s decode corto; 250,7-297,7 tok/s prefill | MIT | Hugging Face, 255 descargas; requiere `hrx-loom` con backports |
| `unsloth/medgemma-2-26B-A4B-it-GGUF` (base) | 26B totales / 4B activos | no disponible | no disponible | MIT | Hugging Face |
| `google/medgemma-2-26B-A4B-it` (upstream) | 26B totales / 4B activos | no disponible | no disponible | no disponible | no indicada en la informacion |

No se han encontrado en la busqueda web resultados relacionados con el modelo: las consultas devuelven paginas de la herramienta de grabacion de video Loom y de la marca de ropa Loom, sin conexion con el runtime ni con MedGemma. No hay datos publicados para comparar frente a alternativas del mismo tamano o tarea.

## Limitaciones y advertencias

- Runtime en estado borrador: los programas se compilan contra un commit concreto (`loom-port 85a695125d`) y no funcionan con `hrx-loom` 0.3.0 publicado ni con Lemonade; es necesario compilar `loom-serve` manualmente con bazel.
- Solo una peticion concurrente y maximo de 4.096 tokens de salida, lo que reduce su uso en produccion de alto volumen o en tareas de generacion muy larga.
- Sin soporte de imagen en Loom, pese a que el modelo base si admite entrada de imagen.
- Tool calling y modo de razonamiento no determinados (`?`), por lo que no se puede garantizar su uso en agentes.
- Sin decodificacion especulativa ni cabeza MTP en el GGUF, lo que limita el rendimiento en decodificacion a largo plazo.
- Prefill entre un 74 % y un 80 % por debajo del mejor llama.cpp, un lastre importante para cargas con documentos largos.
- Gates de correccion sin evidencia (tests de kernels, golden, comparacion greedy, KL): no hay garantia publicada de fidelidad numerica frente a una ejecucion f32 del modelo.
- El repositorio figura con 0,0 GB de tamano, lo que puede indicar que los instructivos `.loom` o los pesos se descargan aparte; conviene verificar antes de usarlo en un pipeline.
- Contexto maximo 40.960 tokens frente a las especificaciones del upstream, que no se detallan en la informacion proporcionada; no se debe asumir mayor ventana sin verificar.
- Licencia MIT declarada para el paquete; no se detalla si el upstream MedGemma impone condiciones adicionales sobre el uso medico, aunque el modelo devuelve informacion no apta para diagnostico.
- Riesgo alto de alucinacion en contexto medico si se usa sin supervision humana; los datos de calidad y evaluacion publicados en esta tarjeta no lo cubren.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-medgemma-2-26B-A4B-it-loom
- Modelo base GGUF: https://huggingface.co/unsloth/medgemma-2-26B-A4B-it-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de referencia de loom-port: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (despliegue): https://lemonade-server.ai/docs/guide/install/
- Run de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50664494094
