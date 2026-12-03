# fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-Strata-SQ20

## Resumen

Inkling-2-Mini-Unbound-v3-Fast-pi-Strata-SQ20 es un empaquetado cuantizado del modelo Thinking Machines Inkling-2-Mini, publicado por el usuario fritskarl en Hugging Face. Combina cuatro modificaciones sobre el modelo base: la variante Unbound v3 de nokeepai (que elimina los rechazos y añade el complemento Prime para forzar la acción frente a la deliberación), el ajuste Fast de Lucebox (que reduce aproximadamente a la mitad los tokens de razonamiento), un adaptador LoRA RL afinado para el agente de programación pi de harness-hub, y el formato de empaquetado Strata SQ-20. El resultado es un modelo de 26.000 millones de parámetros con arquitectura MoE, orientado a tareas de agente de código en tarjetas consumer de 16 GB.

La relevancia de esta ficha reside en su enfoque de despliegue: el paquete SQ-20 es un reempaquetado byte a byte sin pérdida del checkpoint de precisión completa, con expertos en NVFP4 (capas 0-19), MXFP8 (capas 20-23) y tronco en BF16/F32. Según el autor, todos los tensores son bit-idénticos al checkpoint original, lo que permite ejecutar el modelo en modo COMPACT con todos los expertos en la tarjeta y el drafter DFlash 2, alcanzando 117,7 tok/s en chat y 159,2 tok/s en edición de código sobre una RTX 5060 Ti de 16 GB.

El modelo está pensado para sesiones cortas de agente, subagentes de pi y tareas individuales, no para sesiones largas con contexto masivo, dado que el modo COMPACT deja solo entre 12.800 y 17.400 tokens de caché KV en VRAM. La licencia es Apache 2.0, aunque el modelo es explícitamente uncensored y el autor advierte de que sigue instrucciones dañinas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, con drafter especulativo DFlash 2 |
| Parametros totales | 26B (según el nombre del modelo base LuceLoop-26B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 128K (solo 12.800-17.400 tokens de caché KV en VRAM en modo COMPACT) |
| Tipos de cuantizacion | SQ-20 Strata: NVFP4 (expertos capas 0-19), MXFP8 (capas 20-23), BF16/F32 (tronco); también disponible IQ3_M GGUF y oQ4e MLX en otros repos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (SQ-20); también GGUF y MLX en repos hermanos |

## Arquitectura y entrenamiento

El modelo subyacente es Inkling-2-Mini de Thinking Machines, un transformer con mezcla de expertos (MoE) de 26.000 millones de parámetros. Sobre él se aplican tres capas de modificación: el ajuste Unbound v3 de nokeepai, que elimina los rechazos mediante entrenamiento y añade el complemento Prime para que el modelo actúe en lugar de deliberar; el ajuste Fast de Lucebox, que recorta aproximadamente la mitad de los tokens de razonamiento (de 1006 a 527 tokens en las 12 preguntas de sanidad del autor); y un adaptador LoRA afinado con RL por harness-hub para el agente de programación pi, que reduce el número de llamadas a herramientas para un mismo resultado.

El empaquetado Strata SQ-20 no es una cuantización con pérdida: es un reempaquetado byte a byte del checkpoint de precisión completa, verificado capa por capa contra la release original. Los expertos de las capas 0-19 usan NVFP4, los de las capas 20-23 usan MXFP8, y el tronco se mantiene en BF16/F32. El paquete incluye además el drafter DFlash 2 para decodificación especulativa, que según el autor rinde más cuando la respuesta repite la entrada (por ejemplo, en edición de código con reescritura de ficheros).

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking mode), reducido a la mitad respecto al modelo base gracias al ajuste Fast.
- Edición y generación de código, con especial énfasis en tareas de agente de programación (el adaptador pi está afinado con RL para reducir llamadas a herramientas).
- Soporte de tool calling y function calling, integrado con el agente pi de earendil-works.
- Capacidades de agente multi-paso, incluyendo subagentes (scout, reviewer, ediciones pequeñas) lanzados en modo ligero.
- Recuperación de contexto largo: el autor verificó que recupera correctamente un código oculto a 48K y 96K tokens, aunque con latencia degradada por PCIe.
- Modelo uncensored: elimina los rechazos y sigue instrucciones dañinas (ver limitaciones).
- Capacidades multilingües: no disponible.

## Casos de uso

- Subagentes de programación en pi: lanzar subagentes scout, reviewer o de ediciones pequeñas con un prompt de sistema de ~1.026-1.626 tokens, dejando ~15K tokens de margen rápido en VRAM. El adaptador pi reduce las llamadas a herramientas para un mismo resultado.
- Edición de código en producción sobre ficheros medianos: el autor midió 159,2 tok/s reescribiendo un fichero Python de 146 líneas con renombrado y docstrings (~2.700 tokens de salida), un caso donde el drafter DFlash 2 aporta la mayor ganancia.
- Asistente de chat de sesión corta en hardware consumer: 117,7 tok/s en chat con prompts de ~400-700 tokens sobre una RTX 5060 Ti de 16 GB, adecuado para consultas puntuales y tareas únicas.
- Automatización de tareas de refactorización localizadas: el modelo puede reescribir funciones o módulos completos con contexto de hasta ~12.800 tokens en VRAM, suficiente para ficheros individuales de tamaño medio.
- Recuperación de contexto en bases de código: con hasta 128K de contexto permitido y recall verificado a 48K y 96K, útil para localizar fragmentos de código en repositorios, aunque con latencia degradada fuera de la ventana de VRAM.
- Prototipado de agentes de código sin censura en entornos controlados: para investigación sobre comportamiento de agentes, evaluación de robustez o generación de código ofensivo en laboratorio, dado que el modelo no rechaza instrucciones.
- Despliegue en Mac vía MLX: el autor remite a su build oQ4e MLX para sesiones de agente largas con 128K de contexto en hardware Apple.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Los únicos datos de rendimiento son medidas de velocidad y pruebas de sanidad propias:

| Configuracion | Chat (tok/s) | Edicion de codigo (tok/s) | Sanidad | Tokens de pensamiento |
|---|---:|---:|---:|---:|
| llama.cpp b12776 + IQ3_M GGUF | 61,0 | — | 12/12 | — |
| Strata + IQ3_M GGUF, expertos en tarjeta + DFlash 2 | 96,8 | 110,6 | 12/12 | 524 |
| Strata SQ-20 base Inkling, COMPACT + DFlash 2 | 116,0 | 153,0 | 12/12 | 1006 |
| Este SQ-20, COMPACT + DFlash 2 | 117,7 | 159,2 | 12/12 | 527 |
| Este SQ-20, COMPACT + DFlash 2, `--kv k8v4` | 118,5 | — | 12/12 | 502 |

Medido en RTX 5060 Ti 16 GB, PCIe 3.0 x8, Linux, Strata 0.2.23 / Inkling engine 0.1.71. El chat es la media de 4 ejecuciones greedy sobre dos prompts de ~400 y ~700 tokens; el drafter introduce variabilidad (103-134 tok/s). La edición de código corresponde a la reescritura de un fichero Python de 146 líneas (~2.700 tokens de salida).

Rendimiento con contexto largo (modo COMPACT, caché KV parcial en RAM sobre PCIe 3.0):

| Formato KV | Contexto rápido en VRAM | Prompt 24K | Prompt 48K | Prompt 96K |
|---|---:|---|---|---|
| FP8 (por defecto) | 12.800 tokens | — | prefill 365 tok/s, decode 6 tok/s | prefill 11 min, decode 3 tok/s |
| `--kv k8v4` | 17.400 tokens | prefill 2.300 tok/s, decode 23 tok/s | — | — |

El autor estima que un slot PCIe 5.0 x8 sería aproximadamente 4 veces más rápido en contexto largo, pero no lo ha medido.

## Requisitos de hardware

- VRAM: el modo COMPACT necesita ~15,5 GB libres en la tarjeta al arrancar. Strata rechaza el modo si hay menos.
- GPU recomendada: RTX 5060 Ti 16 GB (la probada por el autor). Cualquier GPU con 16 GB libres y soporte NVFP4 debería servir, aunque no está verificado.
- Linux sin nada más en la RTX: en el PC del autor, el escritorio Hyprland (371 MB) y hasta la pantalla de login SDDM (186 MB) impedían el modo COMPACT. Requiere escritorio en iGPU o arranque headless.
- No funciona en Windows: WDDM retiene ~1,1 GB de CUDA y Strata solo ve hasta 15.158 MB libres, por lo que COMPACT nunca cabe. En Windows hay que usar el IQ3_M GGUF con Strata o llama.cpp.
- Software: Strata 0.2.23 o superior, Inkling engine 0.1.71.
- Opciones de despliegue: Strata (modo COMPACT con expertos en tarjeta y DFlash 2), llama.cpp (con IQ3_M GGUF, 61,0 tok/s), MLX en Mac (build oQ4e).
- Throughput: 117,7 tok/s en chat y 159,2 tok/s en edición de código en la configuración probada. Una sola ranura de petición: los subagentes en paralelo hacen cola.
- Contexto largo: fuera de la ventana de VRAM, la decodificación cae a 6 tok/s (FP8) o 23 tok/s (k8v4) sobre PCIe 3.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este SQ-20 (COMPACT + DFlash 2) | 26B MoE | 128K (12.800-17.400 en VRAM) | 117,7 tok/s chat; 159,2 tok/s código | Apache 2.0 | Hugging Face |
| Strata SQ-20 base Inkling (COMPACT + DFlash 2) | 26B MoE | 128K | 116,0 tok/s chat; 153,0 tok/s código | Apache 2.0 | Hugging Face |
| IQ3_M GGUF de este build (llama.cpp) | 26B MoE | 128K | 61,0 tok/s chat | Apache 2.0 | Hugging Face |
| IQ3_M GGUF de este build (Strata + DFlash 2) | 26B MoE | 128K | 96,8 tok/s chat; 110,6 tok/s código | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar ni de comparaciones con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo uncensored: Unbound elimina los rechazos y sigue instrucciones dañinas. El autor declara explícitamente que la responsabilidad de uso recae en el usuario.
- Pruebas limitadas: el autor solo realizó 12 preguntas de sanidad, una prueba de edición de código y una de recall de contexto largo en una única RTX 5060 Ti. No hay evaluación sistemática.
- Contexto efectivo reducido en modo COMPACT: solo 12.800 tokens (FP8) o 17.400 tokens (k8v4) de caché KV caben en VRAM; más allá, la decodificación cae a 6-23 tok/s por el tráfico PCIe.
- Requisitos estrictos de entorno: Linux con la GPU completamente libre, sin escritorio ni login manager en la RTX. No funciona en Windows con el modo COMPACT.
- Una sola ranura de petición en COMPACT: los subagentes en paralelo se encolan.
- El adaptador pi incluido es la versión preview de harness-hub; el autor indica que existen builds con el adaptador final (IQ3_M GGUF y oQ4e MLX) pero no hay paquete Strata con él.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no hay evaluación multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el carácter uncensored puede incumplir políticas de plataforma o legislación según el caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-Strata-SQ20
- Modelo base Unbound v3 (nokeepai): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Ajuste Fast (Lucebox): https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Adaptador pi preview (harness-hub): https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- Modelo original (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Empaquetado Strata base: https://huggingface.co/strata-engine/Inkling-2-Mini-Strata
- Strata (repositorio y releases): https://github.com/Niko1221/Strata y https://github.com/Niko1221/Strata/releases
- Agente pi (earendil-works): https://github.com/earendil-works/pi
- Extensión de subagentes de pi: https://github.com/earendil-works/pi/tree/main/packages/coding-agent/examples/extensions/subagent
- Build IQ3_M GGUF de este modelo: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF
- Build IQ3_M GGUF con adaptador final: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Build oQ4e MLX con adaptador final: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Build oQ4e MLX: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e
