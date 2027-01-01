# loom-draft/pengsonal-DeepSeek-V4-All-Devices-loom

## Resumen
`loom-draft/pengsonal-DeepSeek-V4-All-Devices-loom` es un paquete de ejecucion para Loom (programas `.loom` y un fichero `model.json`) generado por loom-port a partir de un checkpoint GGUF externo, `pengsonal/DeepSeek-V4-All-Devices-GGUF` (fichero `DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic.Q4_K_M.gguf`, cuantizacion Q4_K_M). No es un entrenamiento nuevo: es una traduccion del grafo de inferencia a los kernels de Loom para GPU AMD (objetivo declarado: Strix Halo), orientada a ofrecer una API compatible con OpenAI (`/v1/chat/completions`) con servidor propio `loom-serve`.

El paquete llama la atencion por su modelo de despliegue (runtime Loom sobre ROCm/hrx-system, con memoria de pool fija y espera activa de completions) y por publicar comparativas de throughput frente a llama.cpp ROCm sobre el mismo GGUF y la misma maquina Strix Halo a 85 W. El autor lo etiqueta como "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia; hay que compilar `loom-serve` desde un commit concreto de loom-port.

La ficha es escasa en datos de modelo (arquitectura, parametros, contexto original, idiomas, datos de entrenamiento no aparecen en la informacion disponible); el contenido tecnico disponible se centra en rendimiento, confeccion del preset y limitaciones del runtime.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el artefacto es un paquete Loom sobre GGUF; no se documenta el grafo interno) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion en el preset Loom; el servidor llama.cpp de referencia se arranca con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (fikero GGUF origen: `DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic.Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programa Loom (`.loom`) + `model.json` |
| Concurrencia (preset) | 1 peticion concurrente |
| Maximo de tokens de salida (preset) | 4.096 (`max_tokens`) |
| Runtime | hrx-loom 0.3.0 + `loom-serve` compilado desde loom-port `85a695125d` |

## Arquitectura y entrenamiento
No hay informacion sobre la arquitectura del modelo subyacente ni sobre el proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO o tecnicas de decodificacion especulativa). El GGUF de origen carece de cabeza MTP segun la model card, y no hay un drafter publicado para este modelo concreto, por lo que la decodificacion especulativa se marca como no aplicable en las mediciones.

Lo que si documenta la ficha es el despliegue: el paquete se genera con loom-port (`85a695125d`) compilado contra ROCm/hrx-system (`cffb8e5e85`) y sus backports de runtime. El servidor se lanza con `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa a completions de GPU, consume CPU mientras hay trabajo en vuelo; es la configuracion de las mediciones) y `--pool_backing=fixed` (reserva previa del pool de memoria del preset en lugar de un crecimiento elastico). El autor advierte que se trata de un runtime en borrador.

## Capacidades
- Generacion de texto con API compatible con OpenAI: `POST /v1/chat/completions` en `http://127.0.0.1:8080`.
- Contexto de hasta 40.960 tokens por peticion (segun el preset), con una sola peticion concurrente.
- Maximo de 4.096 tokens de salida por defecto en el preset.
- Tool calling: estado no determinado en la model card.
- Razonamiento / modo "thinking": estado no determinado; las pruebas de "reasoning effort" se marcan como no aplicables.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF y sin drafter para este modelo).
- Entrada de imagen: no soportada en Loom, aunque el modelo original si la soportaria segun el autor.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Generacion de codigo, matematicas o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso
- Servir un chat interno en grafo AMD Radeon (Strix Halo): el paquete funciona como servidor local compatible con `/v1/chat/completions`, apto para entornos donde todo el servicio corre sobre Linux y GPU AMD sin CUDA ni drivers NVIDIA.
- Pruebas de integracion de clientes OpenAI: por la API compatible con OpenAI, se pueden comprobar clientes, wrappers y cadenas de prompt contra un backend local sin tocar codigo del cliente.
- Procesado de documentos de hasta ~32k tokens en una sola pasada: las mediciones muestran prefill de hasta 1.392,7 tok/s a 32k, lo que permite resumir o analizar documentos largos con una sola peticion en un equipo con una GPU Strix Halo.
- Evaluacion comparativa de motores (Loom frente a llama.cpp ROCm): el paquete incluye `info.json` con los datos crudos y metodologia, util para reproducir la comparativa en un runner DevLab con Strix Halo a 85 W.
- Prototipos de agentes con una sola conversacion activa: la limitacion de concurrencia (1 peticion) lo hace adecuado a demos y prototipos de un solo usuario en los que no se necesita paralelismo de usuarios.
- Generacion de texto con fines ofensivos/éticos en entornos controlados: la linea "UNCENSORED-heretic" sugiere un modelo sin censura adicional; util para red-teaming, evaluacion de seguridad o estudios de contenido sesgado, siempre que el entorno no exponga el servicio a usuarios finales.
- Pruebas de kernels y portabilidad: el paquete es un caso de estudio del flujo loom-port para portar un GGUF a kernels propios de GPU AMD; util para desarrollo de runtime, no para producción.

## Benchmarks y rendimiento
Las unicas metricas disponibles son las del runtime Loom sobre AMD Strix Halo (runner DevLab Dispatch X2-LA05-S01-D04), a 85 W, comparadas con llama.cpp ROCm `llamacpp-rocm/b1421` con el mismo GGUF y las mismas prompts (`-ngl 99 -cram 0 -c 65536 -np 1`). No hay datos de MMLU, HumanEval, GSM8K ni similares.

| Metrica | Loom | Margen frente al mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 68,4 | -1 % |
| Decode tok/s, contexto 2k | 66,6 | +0 % |
| Decode tok/s, contexto 32k | 50,4 | +0 % |
| Prefill tok/s, documento 1k | 2.816,9 | +54 % |
| Prefill tok/s, documento 2k | 2.877,2 | +48 % |
| Prefill tok/s, documento 8k | 2.599,5 | +31 % |
| Prefill tok/s, documento 16k | 2.032,8 | +11 % |
| Prefill tok/s, documento 32k | 1.392,7 | -11 % |
| 4 flujos, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Notas de metodologia: los valores son mediana de 3 sesiones (4 muestras para decode_2k; una muestra para el resto), sin barrido de tuning en ninguno de los dos motores; margen frente al mejor llama.cpp = (Loom / max(ROCm, Vulkan) - 1) × 100 %; Loom medido en cliente, llama.cpp en su servidor; sin roofline calculado. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "sin evidencia" en la model card.

## Requisitos de hardware
- GPU objetivo de las mediciones: AMD Strix Halo (iGPU, 85 W). No se indica si funciona en otras GPU AMD o en CPU.
- VRAM estimada: no disponible. El paquete usa un pool de memoria fijo (`--pool_backing=fixed`) y el repositorio tiene 0,0 GB de tamano declarado, pero no se publican requisitos de memoria.
- GPU recomendadas: no disponibles; el autor solo menciona los runners DevLab Dispatch con Strix Halo.
- Compatibilidad con GPU de consumo: no disponible para NVIDIA/RTX. Para AMD, los datos apuntan a Strix Halo; no se documentan Radeon RX.
- Despliegue: `loom-serve` (compilado desde loom-port `85a695125d`), `loom-fetch` de `hrx-loom[hf]` y Lemonade. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete hasta que se incluya esa revision; hay que usar `loom-serve` compilado con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Throughput/latencia: decode 68,4 tok/s en prompt corto, 66,6 tok/s a 2k y 50,4 tok/s a 32k; prefill entre 1.392,7 y 2.877,2 tok/s segun tamano (ver tabla).
- Concurrencia: 1 peticion en el preset (no hay medicion para 4 flujos).
- Advertencia de runtime: es un runtime en borrador, no publicado como version estable.

## Comparativa con modelos similares
No hay informacion sobre modelos comparables concretos en mismo tamano o misma tarea; los datos disponibles permiten comparar solo el motor de ejecucion, no un modelo de Chat equivalente.

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1421 |
|---|---|---|
| Motor | hrx-loom `loom-serve` (draft) | llama.cpp ROCm |
| GGUF origen | mismo GGUF Q4_K_M | mismo GGUF Q4_K_M |
| Decode prompt corto | 68,4 tok/s | margen -1 % |
| Decode 32k | 50,4 tok/s | margen +0 % |
| Prefill 1k | 2.816,9 tok/s | margen +54 % |
| Prefill 32k | 1.392,7 tok/s | margen -11 % |
| Concurrencia en preset | 1 peticion | `-np 1` en las pruebas |
| Licencia | MIT | no disponible / aplicable |

Para modelos alternativos de dimensiones similares, la informacion proporcionada no aporta datos de parametros, contexto ni benchmarks; no disponible.

## Limitaciones y advertencias
- Runtime en borrador: el paquete lo etiqueta como "draft runtime" y exige compilar `loom-serve` desde un commit de loom-port; no se sabe cuando habra una version estable.
- Fallan las pruebas de correccion: `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia", por lo que no hay garantia de que la salida coincida con la de llama.cpp.
- Soporte de imagen desactivado en Loom aunque el modelo original lo soporta.
- Concurrencia limitada a 1 peticion; no apto para cargas multiusuario.
- Tool calling y modo de razonamiento no determinados; no conviene asumir su funcionamiento.
- Modelo base con cuantizacion Q4_K_M (perdida de calidad frente a FP16) y con denominacion "UNCENSORED-heretic": riesgo elevado de contenido sensible o no alineado; exige revision antes de exponerlo.
- No hay datos sobre sesgos, idiomas, entrenamiento ni evaluaciones de calidad; no se puede verificar el comportamiento en contexto largo mas alla de 32k, y 32k es el mayor medido.
- No se documenta compatibilidad con GPU NVIDIA; el despliegue depende de ROCm/hrx-system.
- El servidor llama.cpp de referencia usa un contexto de 65.536; el preset Loom usa 40.960, lo que reduce el contexto disponible respecto a la configuracion de referencia.
- Licencia MIT declarada, pero debe verificarse que no entren en conflicto con la del modelo base (no documentada).

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/loom-draft/pengsonal-DeepSeek-V4-All-Devices-loom
- Modelo base GGUF: https://huggingface.co/pengsonal/DeepSeek-V4-All-Devices-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion DevLab: https://github.com/loom-fun/loom-port/actions/runs/52465839282
- `info.json` con datos crudos: en el propio repositorio

Aviso: las busquedas web devolvieron resultados de Loom (la herramienta de grabacion de pantalla), Loom France (moda) y Atlassian, que no guardan relacion con este paquete de modelos; no se han listado como fuentes.
