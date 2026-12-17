# fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-Strata-SQ20

## Resumen

Inkling-2-Mini-Unbound-v3-Fast-pi-Strata-SQ20 es un empaquetado cuantizado del modelo Inkling 2 Mini de Thinking Machines, publicado por el usuario fritskarl en formato propietario `.strata` (SQ-20) para su uso con el motor Strata. El paquete combina tres modificaciones sobre el modelo base: Unbound v3 de nokeepai (elimina los rechazos del modelo y añade un complemento Prime que favorece la acción frente a la deliberación), Fast de Lucebox (razonamiento conciso, aproximadamente la mitad de tokens de pensamiento) y un LoRA pi de harness-hub (ajustado con RL para el agente de programación pi, con menos llamadas a herramientas para el mismo resultado).

Arquitectura MoE con cuantización NVFP4 en los expertos de las capas 0-19, MXFP8 en las capas 20-23 y tronco en BF16/F32. El autor afirma que el repack es sin pérdida: cada tensor de experto y del tronco es bit-idéntico al checkpoint de precisión completa. Está pensado para ejecutarse en modo COMPACT en una GPU RTX 50 de 16 GB (probado en RTX 5060 Ti), con el drafter DFlash 2 para decodificación especulativa, alcanzando unos 117,7 tok/s en chat.

Es relevante ahora porque muestra una técnica de despliegue de modelos MoE grandes en VRAM consumer mediante cuantización sin pérdida y decodificación especulativa, aunque el propio autor marca este paquete como superado ("superseded") por una versión GGUF posterior con 128K de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); formato de cuantizacion SQ-20 con expertos NVFP4 (capas 0-19), MXFP8 (capas 20-23) y tronco BF16/F32 |
| Parametros totales | no disponible (el modelo base LuceLoop aparece referenciado como 26B en el nombre del repo, pero no se confirma en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 128K permitidos; contexto rapido en VRAM de 12.800 tokens (FP8) o 17.400 tokens (`--kv k8v4`) |
| Tipos de cuantizacion | SQ-20 (NVFP4 + MXFP8, sin perdida segun el autor); tambien existe una variante IQ3_M GGUF del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (SQ-20); el autor publica ademas variantes GGUF y oQ4e MLX |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Mini de Thinking Machines, una arquitectura MoE. Sobre el se aplican tres capas de ajuste: Unbound v3 (eliminacion de rechazos y complemento Prime para favorecer la accion), Fast (razonamiento conciso, con unos 527 tokens de pensamiento totales en 12 preguntas de prueba frente a 1006 del modelo base en SQ-20) y un LoRA pi ajustado con RL para el agente de programacion pi. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La innovacion tecnica destacable es el empaquetado sin perdida: el autor verifica byte a byte que los tensores del checkpoint SQ-20 son identicos a los del checkpoint de precision completa, usando NVFP4 para expertos en las capas 0-19 y MXFP8 en 20-23. Ademas, el despliegue emplea decodificacion especulativa con el drafter DFlash 2, que acelera especialmente tareas donde la salida repite la entrada (edicion de codigo: 159,2 tok/s frente a 117,7 tok/s en chat).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento conciso (etiquetas think, aproximadamente la mitad de tokens que el base).
- Programacion y edicion de codigo: probado reescribiendo un archivo Python de 146 lineas con renombrado y docstrings (~2.700 tokens de salida).
- Uso como agente de programacion con el harness pi, con tool calling y menos llamadas a herramientas gracias al LoRA pi.
- Sub-agentes de pi (scout, reviewer, ediciones pequenas) en modo ligero.
- Recuerdo de contexto largo: el autor verifico que encuentra codigo oculto a 48K y 96K tokens.
- Modelo sin censura (Unbound): sigue instrucciones daninas, sin rechazos.
- Capacidades multilingues: no disponible.
- Vision y audio: no disponible.

## Casos de uso

- Sub-agentes de programacion en local: ejecutar tareas acotadas (revision, busqueda de codigo, ediciones pequenas) como sub-agentes de pi iniciados en modo ligero (`pi -nc -ns -ne --no-mcp --tools read,bash`), con ~1.026 tokens de prompt inicial y ~15K de contexto rapido disponible en la RTX 5060 Ti.
- Edicion de codigo asistida en una GPU consumer: reescribir archivos Python de ~150 lineas con renombrado y docstrings, donde el drafter DFlash 2 alcanza 159,2 tok/s.
- Chat corto y tareas unicas: conversaciones de una sola tarea que caben en los 12.800-17.400 tokens de contexto rapido en VRAM, con ~118 tok/s.
- Recuperacion de informacion en contexto largo: localizar fragmentos de codigo en prompts de 48K-96K tokens, aunque la decodificacion cae a 3-23 tok/s por el acceso a KV cache en RAM via PCIe.
- Evaluacion de tecnicas de cuantizacion sin perdida: reproducir el repack SQ-20 y comparar con IQ3_M GGUF o el checkpoint de precision completa para investigar el impacto de NVFP4/MXFP8.
- Pruebas de modelos sin censura en entornos aislados: estudios de seguridad o red-teaming con un modelo que no rechaza instrucciones.
- Delegacion desde un equipo con mas VRAM: usar este paquete como sub-agente ligero mientras las sesiones largas de 128K corren en un Mac con el build oQ4e MLX.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad y una prueba de cordura, no benchmarks estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks academicos en la informacion disponible.

| Configuracion (RTX 5060 Ti 16 GB, PCIe 3.0 x8, Linux) | Chat (tok/s) | Edicion de codigo (tok/s) | Cordura | Tokens de pensamiento |
|---|---:|---:|---:|---:|
| llama.cpp b12776 + IQ3_M GGUF | 61,0 | — | 12/12 | — |
| Strata + IQ3_M GGUF, todos los expertos en GPU + DFlash 2 | 96,8 | 110,6 | 12/12 | 524 |
| SQ-20 base Inkling, COMPACT + DFlash 2 | 116,0 | 153,0 | 12/12 | 1006 |
| Este SQ-20, COMPACT + DFlash 2 | 117,7 | 159,2 | 12/12 | 527 |
| Este SQ-20, COMPACT + DFlash 2, `--kv k8v4` | 118,5 | — | 12/12 | 502 |

Chat es la media de 4 ejecuciones greedy en dos prompts de ~400 y ~700 tokens (rango 103-134 tok/s). La edicion de codigo reescribe un archivo Python de 146 lineas (~2.700 tokens de salida).

## Requisitos de hardware

- VRAM: COMPACT necesita unos 15,5 GB libres en la GPU al arrancar; Strata rechaza el modo con menos.
- GPU recomendadas: RTX 5060 Ti 16 GB (probado); tarjetas RTX 50 de 16 GB en general. No cabe en consumer GPU de menos VRAM.
- Sistema operativo: Linux sin nada mas usando la RTX (el escritorio Hyprland con 371 MB o incluso la pantalla de login SDDM con 186 MB impedian el arranque); no funciona en Windows porque WDDM reserva ~1,1 GB.
- Contexto rapido en VRAM: 12.800 tokens en FP8 por defecto; 17.400 tokens con `--kv k8v4`. El resto del KV cache va a RAM del sistema y se lee por PCIe: en un prompt de 24K con `--kv k8v4`, prefill de 2.300 tok/s y decode de 23 tok/s; en 96K con FP8, prefill de 11 minutos y decode de 3 tok/s. En PCIe 5.0 x8 se estima ~4x mas rapido (no medido).
- Concurrencia: COMPACT deja hueco para una sola ranura, asi que los sub-agentes paralelos se encolan.
- Despliegue: motor Strata 0.2.23 con Inkling engine 0.1.71 en modo COMPACT + DFlash 2; el autor recomienda para 16 GB la version GGUF en PolyStrata (128K de contexto, ~122 tok/s) y para Mac el build oQ4e MLX.
- Prompt inicial del harness pi: 9.317 tokens por defecto; 1.626 con `pi -nc -ns -ne --no-mcp`; 1.026 con `--tools read,bash`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (RTX 5060 Ti, chat) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este SQ-20 (Unbound v3 + Fast + pi) | no disponible (base ~26B segun nombre) | 128K permitidos; 12,8K-17,4K rapidos | 117,7 tok/s | Apache 2.0 | `.strata`, superado por GGUF final |
| SQ-20 base Inkling (Strata) | no disponible | idem | 116,0 tok/s | Apache 2.0 | `.strata` |
| IQ3_M GGUF (mismo autor) | no disponible | no disponible | 61,0 tok/s (llama.cpp) / 96,8 (Strata) | Apache 2.0 | GGUF |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF | no disponible | 128K | ~122 tok/s, 2,26-2,48 s por turno pi | Apache 2.0 | GGUF en PolyStrata |

La comparativa con modelos de otros autores de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura (Unbound): elimina los rechazos y sigue instrucciones daninas; la responsabilidad de uso recae en el usuario.
- Paquete superado: el autor recomienda usar la version GGUF final con 128K de contexto en PolyStrata; este repo se mantiene solo por reproducibilidad.
- Pruebas limitadas: una RTX 5060 Ti 16 GB, 12 preguntas de cordura, un test de edicion de codigo y una prueba de recuerdo en contexto largo.
- Contexto rapido reducido: solo 12.800-17.400 tokens en VRAM; mas alla, la decodificacion cae a 3-23 tok/s por PCIe 3.0.
- Requiere la GPU practicamente vacia en Linux y no funciona en Windows.
- Una sola ranura de concurrencia en modo COMPACT.
- El adaptador pi incluido es la version "preview", con menos contexto rapido que la final.
- Riesgo de alucinacion y sesgos: no hay informacion disponible.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sin censura puede incumplir politicas de proveedores o normativa segun el caso de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-Strata-SQ20
- Version final GGUF 16GB 128K: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF
- Version final oQ4e MLX: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Variante IQ3_M GGUF: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF
- Build oQ4e MLX intermedio: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e
- Unbound v3: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Fast (Lucebox): https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- LoRA pi (harness-hub): https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- Motor Strata: https://github.com/Niko1221/Strata
- PolyStrata: https://github.com/simplexai-labs/PolyStrata
- Agente pi: https://github.com/earendil-works/pi
- Extension de sub-agentes de pi: https://github.com/earendil-works/pi/tree/main/packages/coding-agent/examples/extensions/subagent
