# loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-1.5B-loom

## Resumen

`loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-1.5B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `DeepSeek-R1-Distill-Qwen-1.5B-UD-Q4_K_XL.gguf` de `unsloth/DeepSeek-R1-Distill-Qwen-1.5B-GGUF`. No es un modelo entrenado por `loom-draft`: es una conversión de formato generada con la herramienta `loom-port` (sin LLM en el bucle) para ejecutar el modelo base sobre el runtime Loom de AMD, orientado a GPUs Strix Halo (gfx1151).

El modelo subyacente es un destilado de DeepSeek-R1 sobre Qwen-1.5B, con 1.500 millones de parámetros en arquitectura transformer densa y capacidad de razonamiento con etiquetas think. El interés de este paquete concreto es que permite servir el modelo mediante una API compatible con OpenAI (`/v1/chat/completions`) usando el stack `hrx-loom`/`loom-serve` en lugar de llama.cpp, con un contexto declarado de 40.960 tokens por petición.

Se trata de un paquete en estado de borrador: el runtime publicado (`hrx-loom 0.3.0`) y Lemonade todavía no pueden servirlo, y las mediciones de rendimiento y las puertas de corrección en Strix Halo figuran como no re-medidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.500 millones (1,5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, cuantizacion dinamica de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas Loom (`program/*.loom`, `weights.loom`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Version de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El checkpoint subyacente es `DeepSeek-R1-Distill-Qwen-1.5B`, un destilado de DeepSeek-R1 sobre la base Qwen-1.5B. La arquitectura es un transformer denso de 1.500 millones de parámetros, con decodificacion autorregresiva estandar y soporte de razonamiento mediante etiquetas think. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el destilado.

El paquete Loom no modifica los pesos: genera programas `.loom` y un `weights.loom` a partir del GGUF original mediante `loom-port` (commit `c78994a957`), compilado contra `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime. El runtime expone la inferencia a traves de `loom-serve` y de Lemonade, con opciones de ajuste como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (memoria de pool reservada de antemano). No se declara decodificacion especulativa ni atencion lineal en este paquete.

## Capacidades

- Generacion de texto y razonamiento con etiquetas think (estado de razonamiento/thinking marcado como "no determinado" en la tarjeta).
- Generacion de codigo y matematicas, heredadas del destilado de DeepSeek-R1 sobre Qwen.
- API compatible con OpenAI para chat completions.
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Tool calling: no aplicable segun la tarjeta.
- Razonamiento multi-paso y agentes: no aplicable/ no determinado en la tarjeta.
- Vision: no aplicable.
- Audio: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Muestreo (temperature, top_k, seed): estado "no determinado".

## Casos de uso

- Servicio local de chat con API OpenAI en GPU AMD Strix Halo: el paquete expone `/v1/chat/completions` mediante `loom-serve`, de modo que un cliente compatible con OpenAI puede consumir el modelo sin adaptar el codigo, con 40.960 tokens de contexto por peticion.
- Razonamiento en el borde (edge) con presupuesto de VRAM reducido: al ser un modelo de 1,5B cuantizado en Q4_K_XL, cabe en GPUs de gama media y permite ejecutar tareas de razonamiento y matematicas sin depender de la nube.
- Generacion y revision de codigo en local: el modelo hereda capacidades de codigo de la base Qwen y puede integrarse en editores o scripts de linea de comandos mediante la API HTTP local.
- Prototipado de pipelines de agentes en un solo hilo: con concurrencia de 1 peticion y 4.096 tokens de salida, es adecuado para pruebas de flujos secuenciales de razonamiento antes de escalar a modelos mayores.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) pensadas para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Despliegue en Lemonade: el flujo `lemonade pull loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-1.5B-loom` permite incorporar el modelo a un entorno gestionado por Lemonade cuando el runtime publicado lo soporte.
- Educacion e investigacion sobre destilados de razonamiento: util para estudiar el comportamiento de un destilado R1 de 1,5B en tareas de cadena de pensamiento con etiquetas think.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "no se han re-medido todavia", y que las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; por el tamano del checkpoint (1,5B en Q4_K_XL) es previsible que quepa en GPUs de consumo, pero no hay cifra confirmada en la tarjeta.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con runtime ROCm/hrx-system.
- Compatibilidad con GPU NVIDIA o consumer GPU: no disponible.
- Opciones de despliegue: `loom-serve` (via `hrx-loom[hf]==0.3.0` o build desde el commit `c78994a957` de `loom-port`) y Lemonade. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han re-medido.
- Nota de runtime: `hrx-loom 0.3.0` publicado y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| `loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-1.5B-loom` | 1,5B | 40.960 tokens | MIT | Paquete Loom (borrador), runtime Loom |
| `unsloth/DeepSeek-R1-Distill-Qwen-1.5B-GGUF` | 1,5B | no disponible en la informacion | MIT (heredada) | GGUF, disponible en HF |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` | 1,5B | no disponible en la informacion | MIT | Pesos originales, disponible en HF |

El paquete Loom es funcionalmente equivalente al GGUF de Unsloth del que deriva; la diferencia es el runtime (Loom sobre AMD Strix Halo frente a llama.cpp) y el estado de madurez (borrador frente a checkpoint estable). No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete en estado de borrador: el runtime publicado (`hrx-loom 0.3.0`) y Lemonade no pueden servirlo todavia; requiere compilar `loom-serve` desde un commit concreto.
- Sin mediciones de rendimiento ni de correccion re-medidas en Strix Halo: no hay evidencia registrada de que las puertas de correccion pasen.
- Concurrencia limitada a 1 peticion concurrente, lo que restringe su uso en produccion con carga paralela.
- Tool calling, vision, audio, razonamiento multi-paso y decodificacion especulativa marcados como no aplicables o no determinados.
- Estado del muestreo (temperature, top_k, seed) no determinado.
- Riesgo de alucinacion inherente a un modelo de 1,5B destilado; no hay evaluaciones publicadas en la informacion disponible.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero el modelo base y el runtime pueden tener condiciones propias que deben revisarse.
- El modelo subyacente es un destilado de DeepSeek-R1; los sesgos y limitaciones del modelo original no se detallan en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-1.5B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
