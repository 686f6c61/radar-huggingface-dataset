# loom-draft/AtomicChat-MiniCPM-V-4.7-35B-A3B-Uncensored-loom

## Resumen

AtomicChat-MiniCPM-V-4.7-35B-A3B-Uncensored-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `MiniCPM-V-4.7-35B-A3B-Uncensored-AD-Q6_K.gguf`, procedente de AtomicChat/MiniCPM-V-4.7-35B-A3B-Uncensored-GGUF. Lo publica el usuario loom-draft y lo genera la herramienta loom-port, que traduce el GGUF a programas ejecutables para el runtime Loom de AMD (hrx-system/ROCm), sin modificar los pesos originales. El modelo subyacente es un MiniCPM-V 4.7 de 35B totales con 3B activos (arquitectura MoE) afinado para eliminar restricciones de contenido ("uncensored").

Su relevancia es de nicho: no es un modelo nuevo, sino un artefacto de portabilidad pensado para ejecutar un GGUF multimodal de gran tamano en GPUs AMD Strix Halo (APUs con memoria unificada) mediante el runtime Loom, comparandose directamente contra llama.cpp ROCm. La tarjeta publica mediciones de rendimiento en ese hardware concreto (54,4 tok/s en decodificacion de contexto corto, 1.153 tok/s de prefill en 1k), pero no incluye benchmarks de calidad del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) segun la nomenclatura 35B-A3B del checkpoint base; detalles internos no disponibles |
| Parametros totales | 35B (segun nombre del checkpoint) |
| Parametros activos | 3B (segun nombre del checkpoint) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q6_K (unico checkpoint empaquetado: `MiniCPM-V-4.7-35B-A3B-Uncensored-AD-Q6_K.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json` para el runtime Loom) |

## Arquitectura y entrenamiento

El artefacto es un port de un GGUF existente: loom-port genera los programas `.loom` a partir del checkpoint `MiniCPM-V-4.7-35B-A3B-Uncensored-AD-Q6_K.gguf` sin modificar los pesos y sin intervencion de un LLM en el bucle de generacion. El checkpoint base sigue la nomenclatura de MiniCPM-V 4.7 con 35B parametros totales y 3B activos, lo que implica una arquitectura de mezcla de expertos. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF o DPO.

La innovacion tecnica del paquete es el propio runtime: Loom (hrx-system, ROCm) ejecuta el modelo en AMD Strix Halo con un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de completaciones GPU (`completion_spin_ns=4294967295`). Segun la tarjeta, esta version concreta se genero con loom-port `c78994a957` contra hrx-system `4804a0259e` y requiere compilar `loom-serve` desde ese commit, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirla.

## Capacidades

- Generacion de texto y razonamiento conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y salida maxima de 4.096 tokens (valor del preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea en el preset incluido.
- Tool calling: no determinado en la tarjeta.
- Razonamiento / modo thinking: no determinado en la tarjeta.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la admite.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (el GGUF no incluye cabeza MTP ni hay drafter publicado para este modelo).
- Multilingue: no disponible.

## Casos de uso

- Evaluacion de runtimes alternativos en AMD Strix Halo: comparar Loom frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts para decidir que motor desplegar en una APU con memoria unificada.
- Prototipado de asistentes conversacionales de contexto largo: el limite de 40.960 tokens permite procesar documentos extensos en una sola peticion, aunque con una sola peticion concurrente.
- Procesamiento de documentos en local: con 1.153-1.421 tok/s de prefill en documentos de 1k a 8k tokens, es viable resumir o extraer informacion de textos medianos en hardware de escritorio AMD.
- Investigacion sobre modelos sin censura: el checkpoint afinado permite estudiar comportamiento y sesgos de modelos "uncensored" en entornos controlados, con la cautela de que la salida no esta filtrada.
- Banco de pruebas de portabilidad GGUF: validar que un GGUF MoE de 35B en Q6_K funciona correctamente bajo Loom antes de integrarlo en un pipeline mayor.
- Despliegue experimental en estaciones de trabajo AMD: servir un modelo de 35B en una APU Strix Halo sin GPU dedicada, usando Lemonade o `loom-serve` directamente.

## Benchmarks y rendimiento

La tarjeta publica rendimiento de inferencia frente a llama.cpp ROCm (`llamacpp-rocm/b1410`) en AMD DevLab Dispatch Strix Halo a 85 W, medianas de 3 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 54,4 | +0 % |
| Decode tok/s, contexto 2k | 52,9 | -1 % |
| Decode tok/s, contexto 32k | 41,4 | -10 % |
| Prefill tok/s, documento 1k | 1.153,1 | -7 % |
| Prefill tok/s, documento 2k | 1.178,5 | -9 % |
| Prefill tok/s, documento 8k | 1.421,4 | +5 % |
| Prefill tok/s, documento 16k | 1.227,8 | -1 % |
| Prefill tok/s, documento 32k | 1.043,9 | -4 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la tarjeta.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q6_K de 35B implica del orden de 30 GB de pesos, aunque la tarjeta no lo confirma. En Strix Halo la memoria es unificada.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada); es el unico hardware con mediciones publicadas.
- GPU consumer: no hay datos para NVIDIA RTX 4090 ni similares; el runtime Loom es especifico de AMD ROCm.
- Opciones de despliegue: `loom-serve` (hrx-loom, compilacion desde el commit de loom-port indicado) y Lemonade (`lemonade pull loom-draft/AtomicChat-MiniCPM-V-4.7-35B-A3B-Uncensored-loom`), con la salvedad de que la version publicada aun no soporta este paquete.
- Latencia y throughput: 54,4 tok/s de decode en contexto corto y 1.153-1.421 tok/s de prefill segun longitud, medidos a 85 W en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomicChat-MiniCPM-V-4.7-35B-A3B-Uncensored-loom (este) | 35B totales / 3B activos | 40.960 tokens | 54,4 tok/s decode en Strix Halo | MIT | Paquete Loom en Hugging Face |
| AtomicChat/MiniCPM-V-4.7-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| MiniCPM-V 4.7 (upstream, sin afinado uncensored) | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El checkpoint esta afinado para eliminar restricciones de contenido ("uncensored"): no aplica filtros de seguridad y puede generar contenido inapropiado; requiere supervision en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad ni evaluaciones publicadas.
- La entrada de imagen no funciona en Loom aunque el modelo original la soporte; el paquete es solo texto.
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos sin escalado externo.
- Runtime en estado draft: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como no verificadas, por lo que la fidelidad numerica frente a llama.cpp no esta demostrada.
- Hardware restringido: solo hay mediciones y soporte para AMD Strix Halo con ROCm; no hay datos para NVIDIA ni Apple Silicon.
- Idiomas soportados no disponibles; no se puede garantizar calidad en castellano.
- Repositorio de 0,0 GB y solo 89 descargas: artefacto muy reciente y poco validado por la comunidad.
- Licencia MIT declarada, pero el modelo base y el afinado tienen condiciones propias que no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/AtomicChat-MiniCPM-V-4.7-35B-A3B-Uncensored-loom
- Modelo base GGUF: https://huggingface.co/AtomicChat/MiniCPM-V-4.7-35B-A3B-Uncensored-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark: https://github.com/loom-fun/loom-port/actions/runs/49985277764
