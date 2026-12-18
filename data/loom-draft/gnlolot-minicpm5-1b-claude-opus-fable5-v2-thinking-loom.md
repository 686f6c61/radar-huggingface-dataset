# loom-draft/GnLOLot-MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-loom

## Resumen

`loom-draft/GnLOLot-MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `GnLOLot/MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-GGUF`, en su cuantizacion Q8_0. No es un modelo nuevo: es un artefacto de portabilidad que traduce el GGUF a un runtime especifico de AMD (ROCm/hrx-system) pensado para GPUs Strix Halo, generado con la herramienta `loom-port` sin intervencion de un LLM en el bucle.

El modelo subyacente es un MiniCPM de 1.000 millones de parametros (variante "5-1B") afinado por el autor `GnLOLot` con un supuesto estilo "Claude Opus" y modo de razonamiento ("Thinking"). El paquete es relevante porque demuestra un flujo de publicacion de modelos en el ecosistema Loom, con benchmark comparativo frente a llama.cpp ROCm en hardware AMD Strix Halo, y porque expone un patron de distribucion alternativo al GGUF tradicional (servido via `loom-serve` o Lemonade).

El repo ocupa 0,0 GB, registra 100 descargas y 0 likes, y se publico el 15 de diciembre de 2026 con actualizacion el 17 de diciembre de 2026. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM de 1B; arquitectura exacta no declarada) |
| Parametros totales | 1B (segun el nombre del modelo base; no confirmado en la card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la card del paquete Loom) |
| Tipos de cuantizacion | Q8_0 (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo MiniCPM5-1B subyacente ni su proceso de entrenamiento: no se indican numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. El nombre "Claude-Opus-Fable5-V2-Thinking" sugiere un afinado orientado a razonamiento y a imitar el estilo de salida de un modelo tipo Claude, pero la card no aporta detalles tecnicos sobre ese proceso.

Lo que si documenta la card es la capa de despliegue: el paquete se genera con `loom-port` (commit `c78994a957`), compilado contra ROCm/hrx-system `4804a0259e`, con backports de runtime. El paquete expone un servidor compatible con la API OpenAI (`/v1/chat/completions`), con un preset de memoria fija (`--pool_backing=fixed`) y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`). Se trata de un runtime en estado de borrador ("draft runtime"): las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia, y es necesario compilar `loom-serve` desde el mismo commit de loom-port.

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia: 1 peticion simultanea.
- Tool calling: no determinado en la card.
- Razonamiento / modo thinking: no determinado en la card (el nombre del modelo sugiere soporte de etiquetas think, pero no se confirma).
- Esfuerzo de razonamiento configurable: no aplicable.
- Decodificacion especulativa: no aplicable en este paquete (no hay cabecera MTP en el GGUF ni drafter publicado).
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en GPUs AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint OpenAI, por lo que puede sustituir a un backend en la nube en flujos de chat de un solo usuario con hasta 40.960 tokens de contexto.
- Prototipado de aplicaciones con API OpenAI: al mantener el esquema `/v1/chat/completions`, se puede apuntar un cliente existente al endpoint local (`http://127.0.0.1:8080`) sin reescribir el codigo de integracion.
- Evaluacion de rendimiento en hardware AMD: la card incluye benchmarks comparativos frente a llama.cpp ROCm en runners DevLab Dispatch Strix Halo a 85 W, utiles para decidir entre motores de inferencia en ese hardware.
- Procesamiento de documentos de hasta 32k tokens: el benchmark de prefill cubre prompts de 1k a 32k tokens, lo que permite usar el modelo para resumen o pregunta-respuesta sobre documentos largos dentro del limite de contexto.
- Investigacion sobre runtimes alternativos: el paquete sirve como caso de estudio del flujo `loom-port` (generacion automatica de programas `.loom` a partir de un GGUF) y de la comparativa Loom frente a llama.cpp en ROCm y Vulkan.
- Despliegue en entornos con requisitos de licencia permisiva: al declararse MIT, el artefacto puede integrarse en pipelines internos o productos derivados sin restricciones copyleft, siempre que se respete la licencia del modelo base.
- Pruebas de regresion de inferencia: la card define gates de correctitud (`kernel_tests`, `golden`, `compare`) contra llama.cpp como referencia, utiles para validar la fidelidad numerica del runtime.

## Benchmarks y rendimiento

La card incluye una comparativa de rendimiento de Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1411`) sobre el mismo GGUF y el mismo runner AMD DevLab Dispatch Strix Halo a 85 W. Los valores son medianas de 6 sesiones; el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 128,8 | -25 % |
| Decode tok/s, contexto 2k | 154,3 | -7 % |
| Decode tok/s, contexto 32k | 68,8 | -33 % |
| Prefill tok/s, documento 1k | 2808,2 | -69 % |
| Prefill tok/s, documento 2k | 1717,6 | -81 % |
| Prefill tok/s, documento 8k | 496,5 | -93 % |
| Prefill tok/s, documento 16k | 248,9 | -94 % |
| Prefill tok/s, documento 32k | 116,5 | -96 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: sin tuning en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin drafting en ninguna fila de un solo stream; medicion del 17 de diciembre de 2026 en runner X2-LA03-S03-D02 con hrx-loom desde loom-port `c78994a957`. El roofline no se calculo.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 1B parametros en Q8_0, por lo que la huella de pesos ronda el orden de 1 GB, aunque la card no lo confirma.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), segun los benchmarks y el tag `strix-halo`.
- Compatibilidad con GPU consumer: no se documenta soporte para NVIDIA ni para GPUs AMD discretas distintas de Strix Halo.
- Backend: ROCm/hrx-system con `loom-serve` compilado desde loom-port `c78994a957`; tambien via Lemonade (`lemonade pull`), aunque la card advierte que la version publicada de Lemonade todavia no puede servir este paquete.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`) o Lemonade; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI con este paquete.
- Latencia y throughput: ver tabla de benchmarks (decode 128,8 tok/s en prompt corto; prefill 2808,2 tok/s en documento de 1k; caida progresiva hasta 116,5 tok/s en 32k).
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/GnLOLot-MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-loom` | 1B (segun nombre) | 40.960 tokens | Decode 128,8 tok/s (Strix Halo, Loom) | MIT | Paquete Loom + GGUF base |
| `GnLOLot/MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-GGUF` | 1B (segun nombre) | no disponible | Referencia llama.cpp ROCm en la misma comparativa | no disponible en esta ficha | GGUF en Hugging Face |
| llama.cpp ROCm (`llamacpp-rocm/b1411`) sirviendo el mismo GGUF | 1B | 65.536 tokens configurados (`-c 65536`) | Mejor que Loom en todas las filas medidas (margen de +7 % a +96 %) | N/A (motor) | Disponible |

No se dispone de datos para comparar con otros modelos de 1B de la misma categoria (por ejemplo, variantes de Qwen, Llama o Phi de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Gates de correctitud sin evidencia: `kernel_tests` (tests unitarios de kernels generados) y `golden` (referencia llama.cpp con tokens greedy y top-5 log-probs) figuran como "no evidence"; el gate `compare` aparece truncado en la card. No hay garantia publicada de fidelidad numerica frente a llama.cpp.
- Rendimiento inferior a llama.cpp en todas las metricas medidas: margenes de -7 % a -96 % segun la fila, con especial penalizacion en prefill de documentos largos.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta escenarios de servidor multiusuario.
- Tool calling, modo thinking y muestreo figuran como "no determinado": no se puede asumir su funcionamiento en produccion.
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la card; un modelo de 1B afinado con estilo "Claude Opus" presenta riesgo elevado de fabricacion de hechos y de imitacion superficial de estilo sin capacidad de razonamiento equivalente.
- Licencia MIT declarada, pero la licencia y condiciones del modelo base `GnLOLot/MiniCPM5-1B-...` no se detallan en esta ficha; conviene verificar la del checkpoint original antes de uso comercial.
- Hardware restringido: orientado a AMD Strix Halo; no hay evidencia de funcionamiento en otras GPUs.
- Repo con 0,0 GB y 100 descargas: el paquete puede no incluir los pesos completos o estar incompleto; verificar el contenido antes de desplegar.

## Enlaces

- Hugging Face (paquete Loom): https://huggingface.co/loom-draft/GnLOLot-MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-loom
- Modelo base GGUF: https://huggingface.co/GnLOLot/MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor de inferencia): https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con los benchmarks: https://github.com/loom-fun/loom-port/actions/runs/50093488060
