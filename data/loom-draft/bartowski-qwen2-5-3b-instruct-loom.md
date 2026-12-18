# loom-draft/bartowski-Qwen2.5-3B-Instruct-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-3B-Instruct-loom` es un paquete de despliegue para AMD Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `bartowski/Qwen2.5-3B-Instruct-GGUF` en cuantizacion Q4_K_M. No es un modelo nuevo ni un fine-tune: es una conversión de formato generada con la herramienta `loom-port` (commit `c78994a957`) que produce programas `.loom` y una tarjeta `model.json` para servir el modelo mediante `loom-serve` o Lemonade.

El modelo subyacente es Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros desarrollado por Alibaba Qwen, con 32.768 tokens de contexto y licencia MIT. La relevancia de este paquete es de infraestructura: permite ejecutar ese GGUF sobre GPUs AMD Strix Halo con un runtime alternativo a llama.cpp, con mejoras medidas de prefill (hasta +42 % en documentos de 1k tokens) y paridad en decode de contexto corto.

Es un artefacto en estado de borrador (draft runtime): requiere compilar `loom-serve` desde el commit indicado, porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), empaquetado como runtime Loom |
| Parametros totales | 3.000 millones (3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete incluye solo esa cuantizacion |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen2.5-3B-Instruct-Q4_K_M.gguf) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no introduce cambios en los pesos: reutiliza el GGUF Q4_K_M de `bartowski/Qwen2.5-3B-Instruct-GGUF`, que a su vez es una cuantizacion del modelo Qwen2.5-3B-Instruct de Alibaba. La contribucion tecnica de `loom-draft` es la generacion de kernels y programas `.loom` mediante `loom-port` (sin LLM en el bucle), construidos contra ROCm/hrx-system `4804a0259e` con backports del runtime de loom-port.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO: esos detalles pertenecen al modelo base Qwen2.5-3B-Instruct y no se documentan en esta ficha. Tampoco hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional e instrucciones en formato chat (endpoint OpenAI-style `/v1/chat/completions`).
- Contexto de hasta 32.768 tokens por peticion.
- Maximo de 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling / function calling: no determinado en la informacion del paquete.
- Sampling: no determinado.
- Modo razonamiento / thinking: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.

## Casos de uso

- Servicio de chat local en GPU AMD Strix Halo: desplegar `loom-serve` con el preset incluido y exponer `/v1/chat/completions` para integrar el modelo en aplicaciones de asistente con contexto de hasta 32k tokens.
- Procesamiento de documentos largos en local: el prefill medido de 4.161 tok/s en documentos de 1k y 1.563 tok/s en 32k permite analizar contratos, informes o articulos completos en una sola peticion sin salir del equipo.
- Evaluacion comparativa de runtimes AMD: usar el paquete como banco de pruebas frente a llama.cpp ROCm b1410 con el mismo GGUF, mismo runner y mismos prompts, aprovechando la metodologia documentada.
- Prototipado de agentes conversacionales en entornos sin GPU NVIDIA: el modelo base Qwen2.5-3B-Instruct es ligero y el paquete ofrece un endpoint compatible con OpenAI para integrar frameworks de agentes.
- Generacion de resumenes y extraccion de informacion en pipelines internos: 3B en Q4_K_M cabe en memoria unificada de Strix Halo y permite procesar lotes de documentos con latencia de prefill alta.
- Desarrollo de aplicaciones con Lemonade: el paquete esta pensado para `lemonade pull loom-draft/bartowski-Qwen2.5-3B-Instruct-loom`, aunque la version publicada de Lemonade todavia no puede servirlo sin el runtime draft.
- Banco de pruebas de kernels generados: los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`) permiten validar los kernels `.loom` generados frente a implementaciones de referencia.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D07), limite de potencia 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1410` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 93,9 | +2 % |
| Decode tok/s, contexto 2k | 90,3 | +1 % |
| Decode tok/s, contexto 32k | 48,5 | -20 % |
| Prefill tok/s, documento 1k | 4161,1 | +42 % |
| Prefill tok/s, documento 2k | 3782,4 | +37 % |
| Prefill tok/s, documento 8k | 3091,3 | +27 % |
| Prefill tok/s, documento 16k | 2335,9 | +14 % |
| Prefill tok/s, documento 32k | 1563,5 | +1 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Metodologia: mediana de 6 sesiones; Loom servido con espera activa (`completion_spin_ns=4294967295`); llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de tuning en ninguno de los dos motores. Un margen dentro de +-3 % se considera empate. Roofline no calculado.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete esta orientado a AMD Strix Halo con memoria unificada y el GGUF Q4_K_M de 3B ocupa del orden de 2 GB de pesos.
- GPU objetivo: AMD Strix Halo (DevLab Dispatch runners). No se documenta soporte en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en GPUs AMD con memoria unificada como Strix Halo; no hay datos para GPUs NVIDIA consumer.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de loom-port) y Lemonade (con la limitacion de que la version publicada todavia no sirve este paquete). El GGUF subyacente tambien es ejecutable con llama.cpp ROCm.
- Latencia y throughput estimados: 93,9 tok/s de decode en prompt corto, 48,5 tok/s a 32k de contexto, 4.161 tok/s de prefill en 1k y 1.563 tok/s en 32k, medidos a 85 W en Strix Halo.
- Ajustes relevantes: `completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (compromete el pool de memoria por adelantado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-3B-Instruct (GGUF bartowski) | 3B | 32.768 | MIT | Hugging Face | Mismo checkpoint; se ejecuta con llama.cpp |
| loom-draft/bartowski-Qwen2.5-3B-Instruct-loom | 3B | 32.768 | MIT | Hugging Face (82 descargas) | Paquete Loom draft; runtime no publicado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | MIT | Hugging Face | Alternativa mas ligera de la misma familia |
| Qwen2.5-7B-Instruct | 7B | 32.768 | MIT | Hugging Face | Alternativa de mayor calidad y mayor coste de memoria |

La comparativa de rendimiento frente a llama.cpp con el mismo GGUF esta en la seccion de benchmarks. No hay datos de calidad comparada con otros modelos en la informacion disponible.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra ROCm/hrx-system `4804a0259e` con backports de loom-port; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos todavia. Hay que compilar `loom-serve` desde el commit `c78994a957`.
- Gates de correccion sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay validacion publicada de que los kernels generados reproduzcan fielmente la salida de llama.cpp.
- Regresion en decode de contexto largo: -20 % frente a llama.cpp a 32k tokens.
- Concurrencia limitada a 1 peticion simultanea en el preset incluido.
- Tool calling y sampling sin determinar: no se documenta si el preset soporta function calling.
- Riesgo de alucinacion: inherente a un modelo de 3B; no hay evaluaciones publicadas en este paquete.
- Sesgos e idiomas: no se documenta la lista de idiomas soportados ni sesgos conocidos del modelo base en esta informacion.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-3B-Instruct y del GGUF de bartowski.
- Los resultados de rendimiento se midieron en runners Strix Halo concretos y pueden variar entre sesiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen2.5-3B-Instruct-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50004324950
