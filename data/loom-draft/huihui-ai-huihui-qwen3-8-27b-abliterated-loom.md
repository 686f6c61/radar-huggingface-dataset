# loom-draft/huihui-ai-Huihui-Qwen3.8-27B-abliterated-loom

## Resumen

`loom-draft/huihui-ai-Huihui-Qwen3.8-27B-abliterated-loom` es un paquete de despliegue para el runtime Loom de AMD, no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF `Huihui-Qwen3.8-27B-abliterated-UD-Q4_K_XL.gguf` de `huihui-ai`, una variante "abliterated" (sin rechazo) de Qwen3.8-27B, en forma de programas `.loom` y una tarjeta `model.json` generados con la herramienta `loom-port`.

El objetivo del paquete es servir ese GGUF sobre GPUs AMD Strix Halo (APUs con memoria unificada) mediante `loom-serve` y el stack `hrx-system`, ofreciendo una API compatible con OpenAI (`/v1/chat/completions`). Es relevante porque demuestra la portabilidad de pesos GGUF a un runtime alternativo a llama.cpp en hardware AMD, con mejoras medidas de hasta un 21 % en prefill y un rendimiento de decodificación comparable.

Se trata de una publicación en estado de borrador ("draft runtime"): requiere compilar `loom-serve` desde un commit concreto de `loom-port`, y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo. El repo tiene 196 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles internos no disponibles) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, cuantizacion dinamica de 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Modelo base | huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF |

## Arquitectura y entrenamiento

El paquete no incluye informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base. Por el nombre y la procedencia (`Qwen3.8-27B`), se trata de un transformer denso de 27.000 millones de parametros derivado de la familia Qwen3.8, y la variante "abliterated" de `huihui-ai` es un ajuste que elimina los mecanismos de rechazo del modelo original mediante intervencion sobre direcciones de activacion. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del modelo base.

Lo que si documenta la model card es la capa de despliegue: los programas `.loom` se generaron con `loom-port` (commit `c78994a957`), compilados contra `ROCm/hrx-system` (`4804a0259e`) con backports de runtime propios. El paquete expone una API estilo OpenAI y soporta un maximo de 40.960 tokens de contexto por peticion con una sola peticion concurrente. La decodificacion especulativa no aplica: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos.
- Salida maxima de 4.096 tokens por respuesta (limite del preset).
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Esfuerzo de razonamiento configurable: no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplica.
- Decodificacion especulativa: no aplica (sin cabeza MTP ni drafter).
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con APU AMD Strix Halo: el modelo se sirve con `loom-serve` sobre memoria unificada y expone un endpoint compatible con OpenAI, lo que permite conectar clientes existentes sin adaptadores.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, es adecuado para resumir o extraer informacion de contratos, informes o expedientes que no caben en ventanas de 8k-16k.
- Generacion de codigo en entornos sin GPU NVIDIA: al ejecutarse sobre ROCm en hardware AMD, cubre equipos donde CUDA no esta disponible y se quiere un modelo de 27B cuantizado a 4 bits.
- Prototipado de agentes y pipelines de razonamiento multi-paso: la API estilo OpenAI permite integrarlo en frameworks de orquestacion, aunque la concurrencia de 1 peticion limita el paralelismo.
- Evaluacion de runtimes alternativos a llama.cpp: el paquete incluye benchmarks comparativos frente a `llamacpp-rocm/b1410` en el mismo GGUF y el mismo runner, util para decidir el motor de inferencia en produccion.
- Investigacion sobre modelos sin rechazo: la variante abliterated permite estudiar comportamientos sin mecanismos de negativa en tareas de red teaming y evaluacion de seguridad, con las cautelas legales y eticas correspondientes.
- Despliegue en Lemonade: el paquete se puede instalar con `lemonade pull`, integrandose en el ecosistema de servidores locales de AMD una vez que la version de `hrx-loom` incluya la revision necesaria.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1410` sobre el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,0 | +2 % |
| Decode tok/s, contexto 2k | 12,7 | +1 % |
| Decode tok/s, contexto 32k | 10,6 | -5 % |
| Prefill tok/s, documento 1k | 397,0 | +20 % |
| Prefill tok/s, documento 2k | 415,2 | +21 % |
| Prefill tok/s, documento 8k | 405,6 | +18 % |
| Prefill tok/s, documento 16k | 367,3 | +10 % |
| Prefill tok/s, documento 32k | 318,5 | +3 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: valores medianos de 3 sesiones, con Loom servido con espera activa (`completion_spin_ns=4294967295`) y llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de +-3 % se considera empate. Medicion del 2026-12-17 en un runner X2-LA03-S01-D05. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el GGUF UD-Q4_K_XL de un modelo de 27B ocupa aproximadamente 15-17 GB, pero la model card no lo confirma.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), segun los benchmarks del autor.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete usa el runtime Loom sobre ROCm y no documenta soporte CUDA.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`), o compilacion manual de `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel.
- Latencia y throughput: 13,0 tok/s en decode con prompt corto y 397-415 tok/s en prefill de 1k-2k tokens en Strix Halo a 85 W; el decode cae a 10,6 tok/s con 32k de contexto.
- Nota: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia; hace falta compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, Qwen3.8-27B abliterated) | 27B | 40.960 tokens | Loom / ROCm | MIT | Borrador, requiere compilacion |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF | 27B | no disponible | llama.cpp, otros | MIT | Publicado en Hugging Face |
| Qwen3.8-27B (original, sin abliterar) | 27B | no disponible | Multiples | no disponible | Publicado por Qwen |
| llama.cpp ROCm `b1410` sobre el mismo GGUF | 27B | 65.536 tokens (`-c 65536`) | llama.cpp | MIT | Estable |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks de calidad para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit concreto de `loom-port` y no funcionan con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade; es necesario compilar `loom-serve` manualmente.
- Correctitud sin verificar: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no hay validacion de que la salida coincida con la referencia de llama.cpp.
- Modelo abliterated: la eliminacion de mecanismos de rechazo implica que el modelo puede generar contenido que el modelo original rechazaria; requiere filtros y politicas de uso en produccion.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe el uso en servicios con trafico paralelo.
- Sin soporte de imagen en Loom, aunque el modelo upstream si lo tiene.
- Sin datos sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- La licencia MIT cubre el paquete, pero el uso comercial del modelo abliterated debe evaluarse frente a las politicas del modelo base y a la normativa aplicable.
- El rendimiento en decode empeora un 5 % frente a llama.cpp con 32k de contexto.
- No se ha calculado el roofline ni medido el rendimiento con 4 streams.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/huihui-ai-Huihui-Qwen3.8-27B-abliterated-loom
- Modelo base GGUF: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Repositorio de loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/49977219340
