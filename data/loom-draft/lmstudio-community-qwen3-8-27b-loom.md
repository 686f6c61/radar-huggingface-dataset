# loom-draft/lmstudio-community-Qwen3.8-27B-loom

## Resumen

`loom-draft/lmstudio-community-Qwen3.8-27B-loom` es un paquete de despliegue para el runtime Loom (ROCm/hrx-system) del checkpoint GGUF `Qwen3.8-27B-Q4_K_M.gguf`, publicado originalmente por `lmstudio-community`. No es un modelo entrenado desde cero ni un ajuste fino: es un artefacto de portabilidad generado automáticamente con `loom-port` (sin LLM en el bucle) que traduce los pesos GGUF a programas `.loom` y una tarjeta `model.json` consumible por `loom-serve` y Lemonade.

El interés es fundamentalmente de infraestructura: permite ejecutar un modelo de 27.000 millones de parámetros cuantizado en Q4_K_M sobre GPUs AMD Strix Halo (APU con memoria unificada) con una API compatible con OpenAI (`/v1/chat/completions`). En las mediciones del autor, el prefill es entre un 25 % y un 46 % más rápido que llama.cpp ROCm en documentos de 1k a 16k tokens, mientras que la decodificación queda en torno a un ±4 % respecto al mejor backend de llama.cpp.

Se trata de un runtime en estado de borrador: la versión publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavía y es necesario compilar `loom-serve` desde un commit concreto de `loom-port`. El repositorio tiene un tamaño de 0,0 GB y 160 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base Qwen3.8-27B; no se detalla en la informacion proporcionada) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom); el servidor llama.cpp de referencia se lanzo con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

La ficha no documenta arquitectura ni proceso de entrenamiento del modelo subyacente: el autor solo describe el empaquetado. El checkpoint de partida es `lmstudio-community/Qwen3.8-27B-GGUF` en cuantizacion Q4_K_M, y el paquete se genera con `loom-port` en el commit `85a695125d`, compilado contra ROCm/hrx-system `cffb8e5e85` con backports de runtime propios.

El detalle tecnico relevante del paquete es la traduccion de los kernels del GGUF a programas Loom ejecutables sobre `amdgpu://`, con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). El preset fija `max_tokens` a 4.096 y una concurrencia de 1 peticion. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto y chat multi-turno mediante API estilo OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, con procesamiento de documentos largos (medido hasta 32k tokens de prompt).
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.
- Limite de salida de 4.096 tokens por respuesta segun el preset.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card (no se confirma soporte de etiquetas think ni de control de esfuerzo de razonamiento).
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la admite.
- Entrada y salida de audio: no aplica.
- Muestreo: no determinado.
- Multilingue: no disponible.

## Casos de uso

- Servicio local de chat sobre APU AMD Strix Halo: desplegar `loom-serve` con `--device=amdgpu://` y exponer un endpoint compatible con OpenAI para asistentes de escritorio o herramientas internas que ya hablan el protocolo de OpenAI.
- Procesamiento de documentos largos en local: el prefill medido de 492,9 a 513,0 tokens/s en documentos de 1k a 8k tokens y de 428,7 tokens/s en 16k permite resumir o extraer informacion de contratos, informes o expedientes sin salir de la maquina.
- Evaluacion de rendimiento de runtimes: el paquete incluye `info.json` con throughput bruto y metodologia reproducible (jobs de DevLab Dispatch), lo que lo convierte en banco de pruebas para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts.
- Prototipado de pipelines RAG de contexto medio: con 40.960 tokens de ventana se pueden inyectar varios fragmentos recuperados y mantener la conversacion, aceptando la limitacion de una sola peticion concurrente.
- Integracion con Lemonade: `lemonade pull loom-draft/lmstudio-community-Qwen3.8-27B-loom` permite gestionar el paquete desde el gestor de modelos, util en entornos de desarrollo donde ya se usa Lemonade para otros modelos.
- Experimentacion con cuantizacion Q4_K_M en memoria unificada: sirve para medir el equilibrio entre calidad y velocidad de un 27B en 4 bits sobre hardware de consumo profesional AMD, sin depender de CUDA.
- Generacion de codigo y tareas de desarrollo en local: el modelo base es un Qwen de 27B, pero conviene validar primero el soporte real de tool calling, ya que la model card lo marca como no determinado.

## Benchmarks y rendimiento

Mediciones del autor en runners AMD DevLab Dispatch Strix Halo con limite de potencia de 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, las mismas prompts y sin barrido de ajuste en ninguno de los dos motores. Valores medianos de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,4 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +1 % |
| Decode tok/s, contexto 32k | 11,0 | -4 % |
| Prefill tok/s, documento 1k | 492,9 | +44 % |
| Prefill tok/s, documento 2k | 513,0 | +46 % |
| Prefill tok/s, documento 8k | 508,1 | +43 % |
| Prefill tok/s, documento 16k | 428,7 | +25 % |
| Prefill tok/s, documento 32k | 301,8 | -5 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Notas de metodo: el margen se calcula como (Loom / max(ROCm, Vulkan) - 1) x 100 %; un margen dentro de ±3 % se considera empate por ruido del mismo runner. Loom se cronometra desde el cliente y llama.cpp desde su servidor. El servidor llama.cpp se lanzo con `-ngl 99 -cram 0 -c 65536 -np 1`. El techo roofline no se calculo.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM/memoria: no se indica cifra explicita. Un checkpoint de 27B en Q4_K_M ocupa del orden de 15-17 GB de pesos, pero el paquete no publica el requisito de memoria del preset ni el tamano del pool fijo.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch (`X2-LA03-S04-D03`).
- Compatibilidad con GPU de consumo NVIDIA: no disponible; el paquete esta generado contra ROCm/hrx-system y el backend es `amdgpu://`.
- Despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` mientras no haya release de hrx-loom con esa revision) o Lemonade. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete `.loom`.
- Latencia y throughput: 13,4 tokens/s de decode en prompt corto y 11,0 tokens/s con 32k de contexto; prefill de 301,8 a 513,0 tokens/s segun longitud del documento, a 85 W.
- Concurrencia: 1 peticion simultanea en el preset publicado; la fila de 4 streams quedo sin medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (GGUF Q4_K_M via llama.cpp ROCm) | 27B | 65.536 en la configuracion medida | Referencia de la comparativa: prefill 25-46 % inferior a Loom en 1k-16k | MIT (segun este paquete) | Publico en `lmstudio-community/Qwen3.8-27B-GGUF` |
| Qwen3.8-27B-loom (este paquete) | 27B | 40.960 por peticion | +44 % prefill en 1k, -4 % decode en 32k | MIT | Publico, runtime en borrador |
| Alternativas de 27B con soporte CUDA/vLLM | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada. La unica comparacion documentada es frente a llama.cpp con el mismo checkpoint.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "sin evidencia": no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp ni de que las probabilidades se aproximen al calculo exacto del modelo.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado, por lo que no se puede acelerar la decodificacion por esa via.
- Entrada de imagen no soportada en Loom aunque el modelo original la tiene; no se puede usar como modelo multimodal en este runtime.
- Tool calling, razonamiento, esfuerzo de razonamiento y muestreo figuran como "no determinado": no deben asumirse en produccion sin validacion previa.
- Concurrencia de 1 peticion y salida maxima de 4.096 tokens en el preset: limita el uso en servicios con varios usuarios.
- Contexto efectivo de 40.960 tokens en Loom, inferior a los 65.536 con los que se configuro llama.cpp en la comparativa.
- Rendimiento de decode plano o ligeramente inferior a llama.cpp con contextos largos (-4 % a 32k) y en prefill de 32k (-5 %).
- El margen de ±3 % se considera empate por ruido del runner; las diferencias de decode en prompt corto y 2k caen dentro de ese margen.
- No hay datos de sesgos, idiomas soportados ni evaluaciones de calidad; la licencia MIT del paquete no exime de revisar los terminos del modelo base.
- El repositorio ocupa 0,0 GB segun la plataforma, dato que no cuadra con un empaquetado de 27B en Q4_K_M y conviene verificar antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Qwen3.8-27B-loom
- Modelo base (GGUF): https://huggingface.co/lmstudio-community/Qwen3.8-27B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50585569653
