# loom-draft/ggml-org-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/ggml-org-Qwen4-35B-A3B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ggml-org/Qwen4-35B-A3B-GGUF`, en su variante de cuantizacion `Q4_K_M` repartida en tres ficheros. Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino portar Qwen4-35B-A3B al runtime Loom de AMD (ROCm/hrx-system) para ejecutarlo sobre aceleradores Strix Halo.

El modelo subyacente, Qwen4-35B-A3B, es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura `35B-A3B`. El paquete Loom expone una API compatible con OpenAI (`/v1/chat/completions`), una ventana de contexto de 40.960 tokens por peticion y un limite de salida de 4.096 tokens definido en el preset.

Su relevancia es acotada pero tecnica: los benchmarks publicados por el autor muestran que Loom supera a llama.cpp ROCm en velocidad de decodificacion (45,2 frente a ~41,8 tok/s en prompt corto, y 44,8 frente a ~39,3 tok/s con 32k de contexto), a costa de un prefill entre 77 % y 79 % mas lento. El paquete es un runtime en estado de borrador (`draft runtime`) y no esta soportado todavia por las versiones publicadas de hrx-loom 0.3.0 ni por Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun la nomenclatura del modelo base |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete incluye el preset generado para esa cuantizacion |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen4-35B-A3B-Q4_K_M-00001-of-00003.gguf`); empaquetado en programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

La model card del paquete no describe la arquitectura interna del modelo base mas alla de su identificador `Qwen4-35B-A3B`, que implica una arquitectura de mezcla de expertos con 35B parametros totales y 3B activos. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base en la informacion disponible.

Lo que si describe la model card es la capa de despliegue: el paquete se genero con `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`) mediante generacion automatica de kernels, sin intervencion de un LLM en el bucle. El runtime Loom emplea espera activa para las finalizaciones de GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo, y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado en lugar de crecer de forma elastica. No se ha incluido decodificacion especulativa: el GGUF no trae cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, con hasta 4.096 tokens de salida (limite del preset `max_tokens`).
- Concurrencia de una unica peticion simultanea (`1 concurrent requests`).
- Soporte de tool calling: no determinado segun la model card.
- Modo de razonamiento o thinking: no determinado segun la model card.
- Esfuerzo de razonamiento (reasoning effort): no determinado segun la model card.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada o salida de audio: no aplicable.
- Estrategia de muestreo: no determinada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en hardware AMD Strix Halo: el paquete esta optimizado para ejecutarse en runners Strix Halo con ROCm, con un rendimiento de decodificacion de 44-45 tok/s que lo hace adecuado para asistentes interactivos en un equipo de escritorio con GPU integrada de gran ancho de banda.
- Evaluacion comparativa de runtimes: sirve para medir el rendimiento de Loom frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts, util en tareas de seleccion de motor de inferencia.
- Integracion en Lemonade Server: el paquete se puede instalar con `lemonade pull loom-draft/ggml-org-Qwen4-35B-A3B-loom`, pensado para despliegues gestionados con esa plataforma una vez que las versiones publicadas soporten el runtime.
- Procesamiento de documentos de hasta 32k tokens: la ventana de 40.960 tokens permite prefill de documentos largos, aunque con un throughput de prefill de ~240 tok/s (77-79 % inferior a llama.cpp), lo que limita su uso a cargas no sensibles a la latencia de primera respuesta.
- Chat multi-turno con contexto largo: la decodificacion se mantiene en 44,8 tok/s con 32k de contexto, lo que favorece conversaciones largas una vez amortizado el coste de prefill.
- Prototipado de agentes y function calling: la API compatible con OpenAI facilita la integracion con clientes existentes, aunque el soporte de tool calling no esta verificado en este paquete.
- Banco de pruebas de correccion de kernels: el paquete incluye gates de verificacion (`kernel_tests`, `golden`, `compare`, `kl`) pensados para validar la fidelidad numerica de los kernels generados frente a llama.cpp y frente a la matematica exacta del modelo.

## Benchmarks y rendimiento

Los datos provienen de los benchmarks publicados en la model card, medidos el 2026-12-19 en runners AMD DevLab Dispatch Strix Halo (X2-LA03-S04-D02) a 85 W de limite de potencia, comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 45,2 | +8 % |
| Decode tok/s, contexto 2k | 44,4 | +7 % |
| Decode tok/s, contexto 32k | 44,8 | +14 % |
| Prefill tok/s, documento 1k | 238,8 | -77 % |
| Prefill tok/s, documento 2k | 239,6 | -77 % |
| Prefill tok/s, documento 8k | 240,0 | -79 % |
| Prefill tok/s, documento 16k | 244,0 | -78 % |
| Prefill tok/s, documento 32k | 242,9 | -77 % |
| 4 streams, decode agregado tok/s | No medido | No aplicable |
| Decodificacion especulativa, tokens aceptados | No aplicable | No aplicable |

Metodologia: valores medianos de 3 sesiones; cada sesion es la mediana de sus muestras (4 muestras para `decode_2k`, una muestra para el resto). Loom se cronometra desde el cliente y llama.cpp desde su servidor. Ambos motores se ejecutan con sus valores por defecto sin barrido de ajuste; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. El roofline no se calculo.

No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Con 35B parametros totales en Q4_K_M (aproximadamente 4,5 bits por peso) el peso del modelo ronda los 19-20 GB, a lo que se suma el pool de memoria fijo del runtime Loom y la cache KV para 40.960 tokens.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), unico hardware sobre el que se han publicado mediciones.
- Cabe en GPU de consumo: no hay datos para GPUs de consumo NVIDIA o AMD discretas; el benchmark se realizo exclusivamente en Strix Halo.
- Opciones de despliegue: Lemonade (`lemonade pull`), `loom-serve` con `hrx-loom[hf]==0.3.0` (o compilado desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), y `loom-fetch` para descargar el paquete.
- Latencia y throughput: decodificacion de 44,4-45,2 tok/s y prefill de 238,8-244,0 tok/s en Strix Halo a 85 W, segun los datos de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `loom-draft/ggml-org-Qwen4-35B-A3B-loom` (este paquete) | 35B totales / 3B activos | 40.960 tokens | MIT | Hugging Face, runtime Loom en borrador |
| `ggml-org/Qwen4-35B-A3B-GGUF` (modelo base) | 35B totales / 3B activos | No disponible | No disponible | Hugging Face, GGUF |
| `loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom` | 35B totales / 3B activos | No disponible | No disponible | Lemonade Server Models |
| `loom-fun/ggml-org-Qwen3.6-35B-A3B-loom` | 35B totales / 3B activos | No disponible | No disponible | Lemonade Server Models |

Los paquetes de `loom-fun` aparecen en el catalogo de Lemonade Server Models, pero la informacion disponible no detalla sus especificaciones ni su rendimiento, por lo que no se puede establecer una comparativa cuantitativa con este paquete.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: los gates `kernel_tests`, `golden` y `compare` figuran como "no evidence", y el gate `kl` no aparece con resultado en la informacion disponible. No hay validacion publicada de que la salida coincida token a token con llama.cpp.
- Rendimiento de prefill muy inferior: entre 77 % y 79 % mas lento que llama.cpp, lo que penaliza cargas con prompts largos o documentos extensos.
- Concurrencia limitada a una peticion simultanea, lo que impide servir varios usuarios en paralelo sin instancias adicionales.
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo.
- Entrada de imagen no soportada por Loom aunque el modelo upstream si la tiene.
- Tool calling, razonamiento y muestreo sin determinar: no hay documentacion sobre su funcionamiento en este paquete.
- Idiomas soportados no disponibles.
- Sesgos y riesgo de alucinacion: no hay informacion proporcionada sobre sesgos del modelo base ni evaluaciones de fidelidad factual.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial, aunque la licencia del modelo base no se detalla en la informacion disponible.
- Consumo de CPU: la espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en vuelo.
- Benchmarks medidos en un unico tipo de hardware (Strix Halo a 85 W) y con runners que varian entre sesiones, por lo que los numeros no son directamente extrapolables a otras GPUs.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen4-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Repositorio de loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server, guia de instalacion: https://lemonade-server.ai/docs/guide/install/
- Lemonade Server, catalogo de modelos: https://lemonade-server.ai/docs/models.html
- Ejecucion de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50515346029
- Hilo de Reddit sobre Qwen4-35B-A3B en Strix Halo: https://www.reddit.com/r/StrixHalo/comments/1yily3i/i_built_an_uncensored_qwen435ba3b_that_drops_into/
