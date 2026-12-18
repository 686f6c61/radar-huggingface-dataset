# loom-draft/mradermacher-Cyber-Ornith-1.5-9B-OBLITERATED-i1-loom

## Resumen

Cyber-Ornith-1.5-9B-OBLITERATED-i1 es un checkpoint de lenguaje de 9.000 millones de parametros, derivado de un modelo base del que solo se conoce la referencia mradermacher/Cyber-Ornith-1.5-9B-OBLITERATED-i1-GGUF. El paquete publicado por loom-draft no contiene pesos nuevos ni un fine-tuning: redistribuye el GGUF original en cuantizacion Q4_K_M empaquetado como programa `.loom` para el runtime Loom de AMD, orientado a GPU integradas Strix Halo.

Su relevancia es de infraestructura mas que de modelado: demuestra el flujo de portado automatico de GGUF a Loom mediante la herramienta loom-port, sin intervencion de un LLM en el bucle, y publica mediciones comparativas frente a llama.cpp ROCm en el mismo hardware. El paquete es experimental (runtime en estado de borrador, sin evidencia de validacion de correccion) y esta pensado para desarrolladores que evaluan alternativas de motor de inferencia en AMD, no para despliegues de produccion.

La informacion disponible sobre arquitectura, entrenamiento e idiomas del modelo subyacente es practicamente nula: la model card solo describe el empaquetado, la puesta en marcha y los benchmarks del motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre indica 9B; no se documenta si es transformer denso o MoE) |
| Parametros totales | 9.000 millones (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF empaquetado en formato `.loom`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) convertido a programas `.loom` y tarjeta `model.json` |

## Arquitectura y entrenamiento

No se documenta la arquitectura interna del modelo base: la model card no incluye capa, atencion, tipo de normalizacion ni detalles de la red. El unico dato estructural derivable es el tamano de 9.000 millones de parametros y que el checkpoint original es un GGUF de llama.cpp, lo que implica una arquitectura compatible con el formato GGUF (tipicamente transformer).

Respecto al entrenamiento, no hay informacion sobre volumen de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas del modelo. Si se describe el proceso de empaquetado: loom-port (commit `c78994a957`) genero los programas `.loom` a partir del GGUF sin modificar, contra ROCm/hrx-system `4804a0259e`, con backports de runtime propios. El sufijo `i1` corresponde al esquema de cuantizacion de mradermacher y `OBLITERATED` es parte del nombre del checkpoint de origen, sin explicacion adicional en la documentacion.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con decodificacion tras contextos de 2k y 32k tokens medida en el benchmark del motor.
- Limite de salida de 4.096 tokens (valor `max_tokens` del preset).
- Concurrencia de una sola peticion simultanea.
- Tool calling: no determinado.
- Razonamiento / modo thinking: no determinado.
- Decodificacion especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo).
- Entrada de imagen y audio: no aplicable.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de motores de inferencia en AMD Strix Halo: el paquete sirve para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones; los datos publicados muestran ventajas de prefill de entre el 30 % y el 55 % y paridad en decodificacion.
- Procesado de documentos largos en local: con 40.960 tokens de contexto y un prefill de 1.246 tokens/s a 32k, es viable resumir o extraer informacion de documentos extensos en una GPU integrada de 85 W.
- Prototipado de asistentes conversacionales en equipos sin GPU dedicada: el consumo de cuantizacion Q4_K_M de un modelo de 9B cabe en memoria unificada, y la API compatible con OpenAI permite reutilizar clientes existentes.
- Desarrollo de pipelines de portado GGUF a Loom: el repositorio actua como caso de referencia del generador loom-port y de las opciones de runtime (`completion_spin_ns`, `--pool_backing=fixed`).
- Pruebas de integracion con Lemonade: el paquete se instala con `lemonade pull` y permite validar el flujo de distribucion de modelos en ese servidor.
- Benchmarking de latencia y throughput por token en hardware integrado: los datos de decodificacion (39,7 tok/s en prompt corto, 32,5 tok/s a 32k) sirven como linea base para planificar cargas interactivas.

## Benchmarks y rendimiento

Rendimiento del motor Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1411`) sobre el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,7 | +2 % |
| Decode tok/s, contexto 2k | 38,7 | +0 % |
| Decode tok/s, contexto 32k | 32,5 | +0 % |
| Prefill tok/s, documento 1k | 1593,0 | +55 % |
| Prefill tok/s, documento 2k | 1629,6 | +52 % |
| Prefill tok/s, documento 8k | 1614,3 | +48 % |
| Prefill tok/s, documento 16k | 1466,8 | +40 % |
| Prefill tok/s, documento 32k | 1246,3 | +30 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones, mismo runner y mismas peticiones en ambos motores, sin barrido de ajustes; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de +-3 % se considera empate. Medicion del 17 de diciembre de 2026 en un runner X2-LA03-S04-D06. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del modelo (9B en Q4_K_M) se situa en torno a 5-6 GB de pesos, mas la cache KV para hasta 40.960 tokens.
- GPU objetivo: AMD Strix Halo (memoria unificada), unica plataforma validada en los benchmarks.
- GPU consumer: no se documenta compatibilidad con NVIDIA ni con GPU AMD discretas; el runtime Loom usa el backend `amdgpu://`.
- Despliegue: Loom (`loom-serve`, `loom-fetch`) o Lemonade con `lemonade pull`; llama.cpp ROCm como alternativa usando el GGUF original.
- Runtime requerido: `hrx-loom` 0.3.0 publicado no puede servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port con Bazel.
- Throughput medido: 39,7 tok/s de decodificacion en prompt corto y hasta 1.629,6 tok/s de prefill, con una sola peticion concurrente.
- Memoria: `--pool_backing=fixed` reserva el pool del preset al arranque en lugar de crecer de forma elastica.

## Comparativa con modelos similares

No hay datos de calidad del modelo subyacente, por lo que la comparativa se limita al plano de empaquetado y motor:

| Aspecto | Este paquete (Loom) | GGUF original (llama.cpp) | Otros modelos 9B en Q4_K_M |
|---|---|---|---|
| Parametros | 9B | 9B | 9B |
| Contexto | 40.960 tokens (preset) | configurable, 65.536 en el benchmark | variable |
| Motor | Loom (AMD Strix Halo) | llama.cpp ROCm/Vulkan | llama.cpp, vLLM, Ollama |
| Prefill | hasta +55 % vs llama.cpp | linea base | no disponible |
| Decodificacion | paridad (+0 % a +2 %) | linea base | no disponible |
| Licencia | MIT | MIT (heredada) | variable |
| Madurez | borrador, sin validacion de correccion | estable | estable |

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no hay verificacion token a token frente a la referencia de llama.cpp.
- Concurrencia limitada a una peticion simultanea, lo que descarta cargas con varios usuarios en paralelo.
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter para este modelo.
- Tool calling y modo de razonamiento sin determinar, por lo que no se recomienda para flujos de agentes sin validacion previa.
- Calidad, sesgos y riesgo de alucinacion del modelo subyacente no documentados; el nombre `OBLITERATED` sugiere una modificacion del checkpoint original cuyo alcance no se explica.
- Idiomas soportados no disponibles.
- Licencia MIT declarada en el paquete, pero la procedencia y las condiciones del checkpoint base no se detallan.
- Los benchmarks se midieron en runners que varian entre sesiones y solo en una plataforma (Strix Halo a 85 W); no son extrapolables a otras GPU.
- Tamano del repositorio informado como 0.0 GB, lo que no refleja el contenido real del paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Cyber-Ornith-1.5-9B-OBLITERATED-i1-loom
- GGUF base: https://huggingface.co/mradermacher/Cyber-Ornith-1.5-9B-OBLITERATED-i1-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50180223409
- Fichero de metricas: https://huggingface.co/loom-draft/mradermacher-Cyber-Ornith-1.5-9B-OBLITERATED-i1-loom/blob/main/info.json
