# loom-draft/ego-ai-Gemma-4-31B-Persona-Voice-loom

## Resumen

`loom-draft/ego-ai-Gemma-4-31B-Persona-Voice-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `ego-ai/Gemma-4-31B-Persona-Voice-GGUF` (cuantizacion Q4_K_M). No es un modelo nuevo: es un artefacto de runtime que empaqueta el GGUF sin modificar para ejecutarlo con `loom-serve`, el servidor de inferencia de ROCm/hrx-system, sobre GPU AMD Strix Halo (APU integrada con memoria unificada).

El paquete lo publica `loom-draft` y se genera con `loom-port` (solo el generador, sin LLM en el bucle). Su relevancia es acotada pero tecnica: demuestra un runtime alternativo a llama.cpp ROCm sobre hardware AMD de consumo con memoria unificada, con mejoras medidas de hasta +41 % en prefill a 1k tokens y +8 % en decode a 2k de contexto, a cambio de un estado de calidad sin verificar (las cuatro puertas de correccion del autor aparecen sin evidencia) y de un runtime en estado de borrador.

El modelo subyacente es Gemma-4 de 31B en una variante "Persona-Voice" con capacidades de imagen y audio en el modelo original, aunque el runtime Loom no las soporta. El repo ocupa 0,1 GB, lo que confirma que contiene solo los programas y metadatos, no los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente Gemma-4; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 31B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` (repo de 0,1 GB, sin pesos) |
| Modelo base | ego-ai/Gemma-4-31B-Persona-Voice-GGUF |
| Runtime | hrx-loom 0.3.0 / loom-serve (compilacion de loom-port `c78994a957`) |
| Hardware objetivo | AMD Strix Halo (ROCm) |
| API | OpenAI-style `/v1/chat/completions` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura del modelo Gemma-4 subyacente en los datos proporcionados: no se especifica si es transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o cabezas de atencion. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF, DPO u otra fase de alineamiento. El nombre "Persona-Voice" sugiere un ajuste orientado a personaje y voz, pero no hay confirmacion tecnica en la informacion disponible.

Lo que si esta documentado es la capa de runtime: el paquete Loom traduce el GGUF a programas `.loom` ejecutables por `loom-serve`, con un preset que fija contexto de 40.960 tokens, `max_tokens` de 4.096 y concurrencia de 1. El preset usa `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto efectivo de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones extensas.
- Tool calling / function calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado en la informacion disponible.
- Razonamiento multi-paso y agentes: no determinado.
- Capacidades multilingues: no disponibles.
- Vision (entrada de imagen): el modelo original la soporta, pero Loom no la implementa.
- Audio (entrada/salida): el modelo original lo soporta, pero Loom no lo implementa.
- Decodificacion especulativa: no aplica (sin cabecera MTP ni drafter).
- Muestreo: no determinado.

## Casos de uso

- Asistente conversacional local en un equipo con APU AMD Strix Halo: el paquete se sirve con `loom-serve` y expone un endpoint OpenAI, de modo que cualquier cliente compatible (Lemonade, librerias OpenAI) puede consumirlo sin reescribir codigo; encaja en entornos donde no se quiere depender de GPU NVIDIA ni de servicios en la nube.
- Procesado de documentos largos de hasta 40k tokens: informes, contratos o transcripciones que caben en una sola peticion, aprovechando el prefill medido de 210,6 tok/s a 32k tokens, el mejor margen relativo del paquete frente a llama.cpp en documentos grandes.
- Experimentacion con runtimes alternativos de inferencia sobre ROCm: util para ingenieros que comparan `loom-serve` frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones, usando las cifras del autor como referencia de partida.
- Chat de personaje con contexto largo: el nombre "Persona-Voice" indica un ajuste orientado a personaje; con 40k de contexto se pueden mantener perfiles extensos y memoria de conversacion, aunque las capacidades de voz no estan disponibles en Loom.
- Generacion de codigo y texto en un flujo de trabajo de un solo usuario: con 4.096 tokens de salida maxima y una sola peticion concurrente, es adecuado para asistencia interactiva individual, no para servir a varios usuarios.
- Banco de pruebas de cuantizacion Q4_K_M en memoria unificada: permite medir el impacto de la cuantizacion de un modelo de 31B en un APU con memoria compartida y decidir si la calidad es aceptable antes de invertir en hardware dedicado.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del runtime (no de calidad del modelo) en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1410` con el mismo GGUF y las mismas peticiones:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 11,4 | +4 % |
| Decode tok/s, contexto 2k | 10,8 | +8 % |
| Decode tok/s, contexto 32k | 9,1 | +6 % |
| Prefill tok/s, documento 1k | 379,5 | +41 % |
| Prefill tok/s, documento 2k | 387,8 | +34 % |
| Prefill tok/s, documento 8k | 342,2 | +22 % |
| Prefill tok/s, documento 16k | 282,7 | +13 % |
| Prefill tok/s, documento 32k | 210,6 | +3 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion del autor (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia", por lo que la fidelidad numerica frente a llama.cpp no esta verificada.

## Requisitos de hardware

- GPU objetivo documentada: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch a 85 W de limite de potencia.
- VRAM estimada: no disponible de forma explicita; un modelo de 31B en Q4_K_M ronda los 18-19 GB de pesos, mas overhead de contexto y pool fijo, lo que exige una APU o GPU con al menos 24 GB de memoria unificada o dedicada.
- GPU recomendadas: Strix Halo (unico hardware validado por el autor). No hay validacion publicada en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en APUs Strix Halo con memoria unificada suficiente; no hay datos para RTX 4090 ni otras consumer GPU.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilacion de loom-port `c78994a957`), Lemonade (`lemonade pull loom-draft/ego-ai-Gemma-4-31B-Persona-Voice-loom`), y `loom-fetch` para descargar el paquete. llama.cpp no consume el paquete Loom, aunque si puede cargar el GGUF base.
- Latencia y throughput: decode de 9,1-11,4 tok/s y prefill de 210,6-387,8 tok/s segun longitud, medidos en Strix Halo a 85 W.
- Nota de despliegue: el autor advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas; hay que compilar `loom-serve` desde el commit indicado de loom-port.

## Comparativa con modelos similares

No hay datos suficientes para comparar el modelo subyacente con alternativas de la misma categoria (no se dispone de benchmarks de calidad ni de especificaciones de arquitectura). La comparativa posible es de runtime, sobre el mismo GGUF:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1410 |
|---|---|---|
| Modelo cargado | Gemma-4-31B-Persona-Voice Q4_K_M | El mismo GGUF |
| Hardware | Strix Halo, 85 W | Strix Halo, 85 W |
| Decode (contexto corto) | 11,4 tok/s | ~11,0 tok/s (inferido del +4 %) |
| Prefill 1k | 379,5 tok/s | ~269 tok/s (inferido del +41 %) |
| Contexto por peticion | 40.960 tokens (preset) | 65.536 tokens (`-c 65536`) |
| Concurrencia | 1 | 1 (`-np 1`) |
| Estado de calidad | Sin evidencia en las puertas de correccion | Referencia del autor |
| Madurez | Runtime en borrador | Version estable |

## Limitaciones y advertencias

- Runtime en estado de borrador: el autor indica explicitamente que hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; requiere compilar `loom-serve` desde un commit concreto.
- Calidad sin verificar: las cuatro puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "sin evidencia", por lo que no hay garantia de que la salida coincida con la referencia de llama.cpp.
- Sin soporte de vision ni audio en Loom, aunque el modelo original si las tiene; el nombre "Voice" no implica capacidad de voz en este paquete.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens: no apto para servir a multiples usuarios ni para generaciones muy largas.
- Tool calling, razonamiento y muestreo no determinados: no se puede asumir su funcionamiento en produccion.
- Idiomas soportados no disponibles; no hay evaluacion multilingue publicada.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible, pero al ser un modelo de lenguaje de 31B en cuantizacion Q4_K_M cabe esperar degradacion respecto al checkpoint original y alucinaciones propias de la familia.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base Gemma-4 debe verificarse por separado antes de uso comercial, ya que las condiciones de Gemma pueden imponer restricciones adicionales.
- Hardware validado unico: Strix Halo; no hay evidencia de funcionamiento en otras GPU AMD o NVIDIA.
- Repo de 0,1 GB: no contiene los pesos; hay que descargar el GGUF base o usar `loom-fetch`.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ego-ai-Gemma-4-31B-Persona-Voice-loom
- Modelo base GGUF: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50072167409
