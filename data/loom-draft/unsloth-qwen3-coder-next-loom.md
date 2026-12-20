# loom-draft/unsloth-Qwen3-Coder-Next-loom

## Resumen

`loom-draft/unsloth-Qwen3-Coder-Next-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `unsloth/Qwen3-Coder-Next-GGUF`, en su variante `Qwen3-Coder-Next-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y esta orientado a ejecutar el modelo Qwen3-Coder-Next sobre GPUs AMD mediante el runtime `hrx-loom` (proyecto ROCm/hrx-system) y el generador `loom-port`.

No es un modelo entrenado desde cero ni un fine-tune: es un artefacto de portabilidad que traduce el GGUF a un formato ejecutable por el stack Loom, con benchmarks medidos en hardware AMD Strix Halo (APU con memoria unificada). Su relevancia es practica: permite servir un modelo de codigo de la familia Qwen3 en GPUs AMD sin depender de llama.cpp, con una API compatible con OpenAI.

El estado del paquete es de borrador: las pruebas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card, y el runtime necesario no esta aun en las versiones publicadas de `hrx-loom` ni en Lemonade, por lo que hay que compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-Coder-Next; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (configuracion del preset Loom) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unica variante incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura del modelo base Qwen3-Coder-Next (tipo de transformer, atencion, datos de entrenamiento, uso de RLHF o DPO, numero de tokens de entrenamiento). La model card se limita a describir el proceso de portabilidad: los programas `.loom` se generan con `loom-port` (commit `85a695125d`), compilado contra `ROCm/hrx-system` (commit `cffb8e5e85`) con backports del runtime, a partir del GGUF `Qwen3-Coder-Next-UD-Q4_K_XL.gguf` de Unsloth, sin bucle de LLM en la generacion.

La innovacion tecnica del artefacto es el propio formato Loom: kernels generados especificamente para la GPU objetivo, un preset de servicio con `max_tokens` de 4.096, pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). La model card indica que el GGUF no incluye cabeza MTP y que no hay drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto y codigo (herencia de Qwen3-Coder-Next; el paquete no detalla capacidades adicionales).
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Tool calling: estado "not determined" en la model card.
- Razonamiento / modo thinking: no aplicable segun la model card.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen y audio: no aplicable.
- Muestreo: estado "not determined".
- Concurrencia: 1 peticion concurrente.
- Salida maxima: 4.096 tokens (preset `max_tokens`).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistencia de codigo en local sobre AMD Strix Halo: servir el modelo con `loom-serve` y consumirlo desde un IDE o CLI mediante la API OpenAI-compatible en `127.0.0.1:8080`, aprovechando la ventana de 40.960 tokens para pegar ficheros completos y contexto de repositorio.
- Procesamiento de documentos largos de hasta 32k tokens: los benchmarks muestran prefill de 662,5 tok/s a 32k, lo que permite resumir o analizar ficheros extensos en una APU sin GPU discreta.
- Evaluacion comparativa de runtimes en GPUs AMD: el paquete incluye mediciones frente a llama.cpp ROCm `b1413` con la misma cuantizacion y las mismas prompts, util para decidir entre motores de inferencia en hardware Strix Halo.
- Prototipado de agentes de codigo de un solo hilo: con concurrencia 1 y 4.096 tokens de salida, encaja en flujos secuenciales de edicion de codigo donde cada paso cabe en la ventana configurada.
- Integracion en Lemonade: `lemonade pull loom-draft/unsloth-Qwen3-Coder-Next-loom` permite desplegar el paquete en entornos que ya usan Lemonade, una vez que el runtime incluya la revision necesaria.
- Validacion de portabilidad GGUF a Loom: util para desarrolladores que quieran medir el rendimiento de kernels generados frente a llama.cpp antes de adoptar el formato en produccion.

## Benchmarks y rendimiento

Mediciones de la model card en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `b1413` con el mismo GGUF, mismas prompts y mismo runner. Valores medianos de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 44,6 | +0 % |
| Decode tok/s, contexto 2k | 43,5 | -2 % |
| Decode tok/s, contexto 32k | 34,3 | -10 % |
| Prefill tok/s, documento 1k | 705,8 | -22 % |
| Prefill tok/s, documento 2k | 766,8 | -21 % |
| Prefill tok/s, documento 8k | 747,6 | -25 % |
| Prefill tok/s, documento 16k | 747,2 | -19 % |
| Prefill tok/s, documento 32k | 662,5 | -19 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete esta pensado para AMD Strix Halo, APU con memoria unificada, y la cuantizacion es UD-Q4_K_XL.
- GPU objetivo: AMD Strix Halo (runners DevLab Dispatch X2-LA03-S04-D06 a 85 W).
- Compatibilidad con GPU consumer NVIDIA: no disponible.
- Opciones de despliegue: `loom-serve` (hrx-loom) y Lemonade. La model card advierte que la version publicada `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Throughput medido: 44,6 tok/s en decode con prompt corto, 34,3 tok/s a 32k de contexto; prefill entre 662,5 y 766,8 tok/s segun longitud del documento.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-Coder-Next-loom` | no disponible | 40.960 tokens (preset) | 44,6 tok/s decode en Strix Halo; -2 % a -25 % frente a llama.cpp ROCm | MIT | Paquete Loom en Hugging Face, runtime en borrador |
| `unsloth/Qwen3-Coder-Next-GGUF` | no disponible | no disponible | Referencia GGUF; ejecutable con llama.cpp y servidores GGUF habituales | no disponible | Publico en Hugging Face |
| llama.cpp ROCm `b1413` + mismo GGUF | no disponible | 65.536 tokens (`-c 65536` en el benchmark) | Mejor que Loom en prefill (-19 % a -25 % para Loom) y empate en decode corto | MIT (llama.cpp) | Publico |

No se dispone de comparativas con otros modelos de codigo de tamano equivalente en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` `85a695125d` y no los sirven `hrx-loom 0.3.0` publicado ni Lemonade; hay que compilar `loom-serve` desde ese commit.
- Pruebas de correccion sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay garantia publicada de equivalencia numerica con llama.cpp.
- Rendimiento inferior a llama.cpp en prefill: entre un 19 % y un 25 % por debajo en documentos de 1k a 32k tokens, y un 10 % por debajo en decode a 32k.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens en el preset.
- Tool calling, muestreo y capacidades multilingues sin determinar.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Licencia MIT del paquete; la licencia del modelo base Qwen3-Coder-Next no se detalla en la informacion disponible, por lo que conviene verificar las condiciones del modelo original antes de uso comercial.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; son los propios del modelo base Qwen3-Coder-Next, no evaluados aqui.
- El repo ocupa 0,0 GB segun los metadatos de Hugging Face, lo que sugiere que los pesos no estan incluidos o se descargan aparte mediante `loom-fetch`.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-Coder-Next-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-Coder-Next-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50670646310
