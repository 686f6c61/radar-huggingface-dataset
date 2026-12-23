# loom-draft/bartowski-Qwen_Qwen3.5-4B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3.5-4B-loom` es un paquete de inferencia en formato `.loom` (programas `.loom` mas una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/Qwen_Qwen3.5-4B-GGUF`, concretamente la cuantizacion `Q4_K_M`. No es un modelo nuevo ni un fine-tune: es un artefacto de portabilidad que traduce un GGUF existente al runtime Loom, desarrollado en el ecosistema ROCm/hrx-system y orientado a GPUs AMD, con enfasis en Strix Halo.

Lo relevante no es el modelo en si (Qwen3.5-4B, ya conocido), sino la propuesta de ejecucion: un runtime alternativo a llama.cpp para hardware AMD con backend ROCm, que en las mediciones publicadas por el autor alcanza un prefill entre un 12 % y un 51 % superior a llama.cpp en documentos de 1k a 16k tokens, a costa de un decode entre un 5 % y un 6 % inferior. El paquete se publica como borrador ("draft runtime") y no es servible con las versiones estables de hrx-loom 0.3.0 ni con Lemonade sin compilar desde un commit concreto.

El repo tiene un tamano declarado de 0.0 GB, 111 descargas y 0 likes, con licencia MIT heredada del modelo base. La documentacion disponible es la de la model card del autor; no hay informacion sobre arquitectura, entrenamiento ni benchmarks del modelo Qwen3.5-4B en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no describe la arquitectura del modelo base) |
| Parametros totales | no disponible (el nombre del checkpoint indica 4B, sin confirmacion en la ficha) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom); el benchmark usa contextos de hasta 32k |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` mas `model.json` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Qwen3.5-4B en la documentacion proporcionada: la model card del paquete Loom no describe capas, atencion, tipo de transformer ni datos de entrenamiento. El artefacto publicado es exclusivamente un port de inferencia: `loom-port` (commit `85a695125d`) genera los programas `.loom` a partir del GGUF `Qwen_Qwen3.5-4B-Q4_K_M.gguf` sin modificar los pesos y sin intervencion de un LLM en el bucle de generacion, segun indica el autor.

La innovacion tecnica destacable es el propio runtime Loom sobre ROCm/hrx-system (commit `cffb8e5e85`), con backports de runtime de loom-port. El preset de servicio fija `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo). El paquete declara soporte de API estilo OpenAI en `/v1/chat/completions`, concurrencia de 1 peticion y un maximo de 4.096 tokens de salida por preset. No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con rendimiento medido hasta 32k.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.
- Limite de 4.096 tokens de salida por peticion (parametro `max_tokens` del preset).
- Tool calling: no determinado en la ficha del autor.
- Razonamiento / modo thinking: no determinado en la ficha del autor.
- Esfuerzo de razonamiento (reasoning effort): no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada y salida de audio: no aplica.
- Muestreo: no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio local de chat sobre GPU AMD: el paquete expone un endpoint compatible con OpenAI, de modo que un cliente existente puede apuntar a `http://127.0.0.1:8080/v1/chat/completions` sin adaptar el codigo, siempre que se compile `loom-serve` desde el commit indicado.
- Procesamiento de documentos largos en Strix Halo: con 40.960 tokens de contexto y un prefill medido de 2.496,9 tok/s en documentos de 1k y 1.866,4 tok/s en 16k, el paquete es adecuado para resumir o extraer informacion de documentos extensos en un equipo con GPU integrada AMD.
- Evaluacion comparativa de runtimes de inferencia: el paquete incluye `info.json` con throughput bruto y metodologia, lo que permite reproducir la comparacion Loom frente a llama.cpp ROCm en el mismo runner y con el mismo GGUF.
- Prototipado de asistentes conversacionales de un solo usuario: la concurrencia de 1 peticion y el limite de 4.096 tokens de salida encajan con escenarios de escritorio o desarrollo individual, no con servicios multi-cliente.
- Pruebas de portabilidad GGUF a Loom: util para validar que un checkpoint cuantizado Q4_K_M se ejecuta correctamente en el runtime antes de portar modelos mayores o de integrar el flujo en un pipeline propio.
- Integracion con Lemonade: el flujo `lemonade pull loom-draft/bartowski-Qwen_Qwen3.5-4B-loom` permite desplegar el paquete desde el gestor de modelos de Lemonade, aunque la ficha advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo.
- Benchmarking de hardware AMD: las mediciones del autor (decode de 60,1 tok/s en prompt corto y 44,7 tok/s a 32k) sirven como referencia para validar el rendimiento de un equipo Strix Halo a 85 W.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo Qwen3.5-4B (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos numericos son de rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412`, medidos el 2026-12-19 en AMD Strix Halo (DevLab Dispatch runner X2-LA05-S01-D06, Linux, limite de 85 W), con el mismo GGUF, el mismo runner y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 60,1 | -5 % |
| Decode tok/s, contexto 2k | 58,7 | -5 % |
| Decode tok/s, contexto 32k | 44,7 | -6 % |
| Prefill tok/s, documento 1k | 2.496,9 | +51 % |
| Prefill tok/s, documento 2k | 2.535,7 | +43 % |
| Prefill tok/s, documento 8k | 2.322,3 | +29 % |
| Prefill tok/s, documento 16k | 1.866,4 | +12 % |
| Prefill tok/s, documento 32k | 1.303,2 | -10 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Notas de metodologia del autor: los valores son la mediana de 3 sesiones (cada sesion, mediana de sus muestras: 4 muestras para decode_2k y una muestra para el resto); Loom se cronometra desde el cliente y llama.cpp desde su servidor; ambos motores se ejecutan con sus valores por defecto sin barrido de ajuste; llama.cpp ROCm se lanza con `-ngl 99 -cram 0 -c 65536 -np 1`; un margen dentro de +-3 % se considera empate; el margen se calcula como (Loom / max(ROCm, Vulkan) - 1) x 100 %. El roofline no se calculo.

Las puertas de correccion declaradas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la informacion disponible; la descripcion de la puerta `kl` aparece truncada en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el checkpoint es Q4_K_M de un modelo etiquetado como 4B, pero la ficha no publica cifras de memoria.
- GPU medidas: AMD Strix Halo (DevLab Dispatch runner X2-LA05-S01-D06) a 85 W de limite de potencia.
- GPU recomendadas: no disponibles; el runtime apunta a AMD ROCm/hrx-system, no hay datos para NVIDIA ni para GPUs de escritorio discretas.
- Encaje en GPU de consumo: no confirmado; Strix Halo es un SoC con GPU integrada, no una GPU discreta.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, pero el paquete requiere compilar desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el preset, y Lemonade como gestor (no puede servirlo todavia en las versiones publicadas). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode de 60,1 tok/s en prompt corto, 58,7 tok/s a 2k y 44,7 tok/s a 32k; prefill de 2.496,9 tok/s a 1k y 1.303,2 tok/s a 32k, con espera activa de GPU activada.
- Ajustes de despliegue relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, consume CPU) y `--pool_backing=fixed` (reserva fija de memoria).

## Comparativa con modelos similares

No hay datos del modelo base Qwen3.5-4B en la informacion disponible para comparar parametros, contexto o rendimiento. La comparativa posible se limita al runtime:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1412 |
|---|---|---|
| Formato | programas `.loom` + `model.json` | GGUF directo |
| Backend | ROCm/hrx-system | ROCm |
| Decode (prompt corto) | 60,1 tok/s | ~5 % superior |
| Prefill 1k | 2.496,9 tok/s | ~51 % inferior |
| Prefill 16k | 1.866,4 tok/s | ~12 % inferior |
| Prefill 32k | 1.303,2 tok/s | ~10 % superior |
| Decodificacion especulativa | no disponible | no disponible (sin drafter) |
| Estado de publicacion | borrador, requiere compilacion | estable |

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Concurrencia de 1 peticion: no apto para servicios multi-cliente sin cambios en el preset o en el runtime.
- Limite de salida de 4.096 tokens por peticion en el preset publicado.
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la soporta.
- Tool calling y modo de razonamiento sin determinar en la ficha del autor; no deben asumirse en produccion.
- Puertas de correccion sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` figuran como no verificadas, por lo que no hay garantia publicada de equivalencia numerica frente a llama.cpp.
- El margen de prefill se invierte a 32k (-10 % frente a llama.cpp), por lo que el beneficio no es uniforme con contextos muy largos.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en equipos con CPU limitada puede degradar el rendimiento global.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no disponibles en la informacion proporcionada.
- Licencia MIT heredada del modelo base; no se detallan restricciones adicionales, pero conviene revisar la licencia del checkpoint original de Qwen antes de uso comercial.
- Repo con 0.0 GB declarados, 111 descargas y 0 likes: senal de adopcion muy baja y de empaquetado reciente (creado el 2026-12-15, actualizado el 2026-12-19).
- Los resultados de busqueda web devueltos corresponden a Loom (la plataforma de grabacion de video) y a Loom (marca de ropa), no al runtime Loom de ROCm; no aportan informacion tecnica relevante.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3.5-4B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen_Qwen3.5-4B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50539983764
- `info.json` con throughput bruto: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3.5-4B-loom/blob/main/info.json
