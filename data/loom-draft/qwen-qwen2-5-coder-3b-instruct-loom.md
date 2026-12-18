# loom-draft/Qwen-Qwen2.5-Coder-3B-Instruct-loom

## Resumen
`loom-draft/Qwen-Qwen2.5-Coder-3B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `Qwen/Qwen2.5-Coder-3B-Instruct-GGUF` en su cuantizacion `q4_k_m`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port`, sin ningun LLM en el bucle de generacion. El modelo subyacente es Qwen2.5-Coder-3B-Instruct, un transformer de 3.000 millones de parametros especializado en codigo, con licencia MIT.

El objetivo del paquete no es mejorar el modelo, sino ofrecer una via de ejecucion optimizada sobre GPU AMD (en concreto Strix Halo) mediante el runtime `hrx-system`/`loom-serve`, con una API compatible con OpenAI. Es relevante porque publica mediciones de rendimiento frente a llama.cpp ROCm (por ejemplo, 95,5 tok/s de decodificacion en prompt corto y 3916,1 tok/s de prefill en 1k tokens, con margenes de +3 % y +39 % respectivamente).

Se trata de un draft runtime: los programas se generaron contra una revision concreta de `hrx-system` y no son servibles todavia con la version publicada de `hrx-loom` 0.3.0 ni con Lemonade, por lo que requiere compilar `loom-serve` desde el mismo commit de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-Coder-3B-Instruct); el paquete Loom no modifica la arquitectura |
| Parametros totales | 3.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF `qwen2.5-coder-3b-instruct-q4_k_m.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` (formato Loom) |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen2.5-Coder-3B-Instruct, un transformer denso de 3.000 millones de parametros desarrollado por Qwen (Alibaba) y especializado en generacion de codigo, con variante Instruct ajustada para seguir instrucciones. Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se documentan en la informacion disponible de esta ficha.

El paquete Loom en si no reentrena ni modifica los pesos: toma el GGUF `q4_k_m` sin cambios y genera programas `.loom` mediante `loom-port` (commit `c78994a957`), compilados contra `ROCm/hrx-system` (revision `4804a0259e`) con backports de runtime. La innovacion tecnica destacable no esta en el modelo sino en el runtime: `loom-serve` expone una API estilo OpenAI y permite ajustes como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No hay cabecera MTP en el GGUF ni drafter publicado, por lo que la decodificacion especulativa no aplica.

## Capacidades
- Generacion de texto y codigo: el modelo base Qwen2.5-Coder-3B-Instruct esta especializado en tareas de programacion y sigue instrucciones.
- Razonamiento y matematicas: capacidades propias del modelo base; no se detallan en la tarjeta Loom.
- Tool calling / function calling: marcado como "not determined" en la tarjeta Loom.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking / razonamiento explicito: no aplica segun la tarjeta Loom.
- Vision y audio: no aplica.
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Concurrencia: 1 peticion concurrente.
- Salida maxima: 4096 tokens (preset `max_tokens`).
- Contexto: 32.768 tokens por peticion.

## Casos de uso
- Asistente de codigo en local sobre GPU AMD: el paquete permite servir Qwen2.5-Coder-3B-Instruct con `loom-serve` y consumirlo via API OpenAI, adecuado para entornos de desarrollo con Strix Halo donde se quiera autocompletado y generacion de codigo sin salir de la maquina.
- Autocompletado y generacion en IDE: con 32.768 tokens de contexto y 4096 tokens de salida maxima, el modelo puede recibir fragmentos de archivo y contexto de proyecto para sugerir funciones o corregir errores.
- Procesamiento de documentos largos en prefill: las mediciones de prefill (3916 tok/s en 1k, 1548 tok/s en 32k) lo hacen util para analizar prompts largos, como revisiones de codigo sobre archivos extensos.
- Prototipado de pipelines de IA generativa: al exponer una API compatible con OpenAI, se puede integrar en scripts y herramientas existentes sin cambiar el cliente.
- Evaluacion de rendimiento en hardware AMD: el paquete incluye datos de benchmark frente a llama.cpp ROCm, util para equipos que comparan runtimes en Strix Halo.
- Despliegue en entornos con memoria limitada: al estar cuantizado en Q4_K_M, el checkpoint ocupa un espacio reducido y cabe en GPUs integradas de gama alta como Strix Halo.
- Investigacion sobre runtimes alternativos: sirve como caso de estudio de `loom-port` y del ecosistema Loom frente a llama.cpp.

## Benchmarks y rendimiento
La tarjeta Loom publica mediciones en AMD DevLab Dispatch Strix Halo (limite de 85 W) frente a llama.cpp ROCm `llamacpp-rocm/b1411`, con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 95,5 | +3 % |
| Decode tok/s, contexto 2k | 91,2 | +4 % |
| Decode tok/s, contexto 32k | no medido | no medido |
| Prefill tok/s, documento 1k | 3916,1 | +39 % |
| Prefill tok/s, documento 2k | 3725,2 | +36 % |
| Prefill tok/s, documento 8k | 3051,6 | +26 % |
| Prefill tok/s, documento 16k | 2312,2 | +14 % |
| Prefill tok/s, documento 32k | 1548,2 | +1 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: mediana de 6 sesiones; Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajustes en ninguno de los dos motores; margen dentro de +-3 % considerado empate. Mediciones del 18 de diciembre de 2026 en un runner X2-LA03-S04-D07. No hay resultados de benchmarks del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el checkpoint Q4_K_M de un modelo de 3B ocupa del orden de 2 GB, pero la tarjeta no publica una cifra de VRAM.
- GPU recomendadas: AMD Strix Halo (medido en DevLab Dispatch con limite de 85 W). No se documentan GPU NVIDIA ni otras.
- GPU consumer: no disponible; el unico hardware validado es Strix Halo.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), o Lemonade con `lemonade pull loom-draft/Qwen-Qwen2.5-Coder-3B-Instruct-loom`. Requiere compilar `loom-serve` desde el commit `c78994a957` de `loom-port` mientras no haya release de `hrx-loom` con esa revision.
- Latencia y throughput: 95,5 tok/s de decode en prompt corto, 91,2 tok/s en 2k, y prefill de 3916,1 tok/s (1k) a 1548,2 tok/s (32k) en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen2.5-Coder-3B-Instruct (GGUF) | 3B | 32.768 | MIT | GGUF, ampliamente disponible |
| Paquete Loom (esta ficha) | 3B | 32.768 | MIT | `.loom` + `model.json`, draft runtime |
| Alternativas de 3B en codigo | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la tarjeta es frente a llama.cpp ROCm en rendimiento (ver seccion de benchmarks). No se dispone de comparativas de calidad (benchmarks) con otros modelos.

## Limitaciones y advertencias
- Draft runtime: los programas no son servibles con `hrx-loom` 0.3.0 publicado ni con Lemonade; hay que compilar `loom-serve` desde el commit indicado.
- Concurrencia limitada a 1 peticion concurrente.
- Tool calling sin determinar; no se garantiza su funcionamiento.
- Sin decodificacion especulativa (no hay MTP head en el GGUF ni drafter publicado).
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la tarjeta.
- Solo validado en AMD Strix Halo; no hay datos para otras GPU.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son los propios de un modelo de 3B.
- Idiomas soportados no disponibles.
- Licencia MIT: permite uso comercial, pero el estado de draft del runtime limita su uso en produccion.
- Mediciones de rendimiento realizadas en runners que varian entre sesiones y con margenes dentro de +-3 % considerados empate.

## Enlaces
- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-Coder-3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct-GGUF
- Repositorio hrx-system: https://github.com/ROCm/hrx-system
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50230195337
