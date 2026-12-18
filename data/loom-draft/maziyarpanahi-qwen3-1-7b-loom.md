# loom-draft/MaziyarPanahi-Qwen3-1.7B-loom

## Resumen

MaziyarPanahi-Qwen3-1.7B-loom es un paquete de despliegue para el runtime Loom de AMD (proyecto ROCm/hrx-system) que empaqueta el checkpoint GGUF Qwen3-1.7B en cuantizacion Q4_K_M, concretamente la variante publicada por MaziyarPanahi. No es un modelo nuevo ni un fine-tune: los pesos son los del Qwen3-1.7B original, sin modificar, y lo que aporta este repositorio son los programas `.loom` generados con la herramienta loom-port y una tarjeta `model.json` para servirlos con `loom-serve` o con Lemonade.

El objetivo es ofrecer una via de ejecucion optimizada para GPUs AMD Strix Halo (APUs con memoria unificada), con un servidor compatible con la API de chat de estilo OpenAI. El autor publica mediciones comparativas frente a llama.cpp ROCm en esos mismos equipos, con mejoras de prefill de entre el 17 % y el 27 % y un decode practicamente empatado.

Es relevante ahora porque el ecosistema de inferencia en GPUs AMD fuera de ROCm/HIP clasico (Strix Halo, memoria unificada) esta poco cubierto, y Loom propone una alternativa con kernels generados por herramienta. Hay que tener en cuenta que el propio autor lo marca como runtime en borrador: la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas sin compilar `loom-serve` desde un commit concreto de loom-port.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B, pesos originales sin modificar) |
| Parametros totales | 1,7 mil millones (heredados de Qwen3-1.7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | no disponible en la informacion del repositorio |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3-1.7B.Q4_K_M.gguf) empaquetado como programas `.loom` + `model.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Tamano del repo | 0,0 GB reportado por Hugging Face |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de 1,7 mil millones de parametros de la familia Qwen3 de Alibaba. Este repositorio no entrena ni modifica nada: toma el GGUF Q4_K_M publicado por MaziyarPanahi y genera, mediante loom-port (sin LLM en el bucle), un conjunto de programas `.loom` y una tarjeta `model.json` que describen el grafo de ejecucion y el preset de servicio.

La innovacion tecnica no esta en el modelo sino en el runtime: Loom compila kernels especificos para el hardware AMD objetivo (aqui, Strix Halo) y expone un servidor HTTP con la API de chat. El paquete se construyo contra ROCm/hrx-system en el commit `4804a0259e` con backports de runtime de loom-port `c78994a957`. El preset fija `completion_spin_ns=4294967295` (espera activa de completions en GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico).

No hay informacion sobre datos de entrenamiento, tokens vistos, RLHF/DPO ni tecnicas de alineacion en la documentacion proporcionada; esos datos pertenecen a la model card original de Qwen3-1.7B, no a este paquete.

## Capacidades

- Generacion de texto conversacional a traves de `/v1/chat/completions` con formato de mensajes estilo OpenAI.
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por defecto (preset `max_tokens`).
- Tool calling / function calling: no determinado en la tarjeta del paquete.
- Razonamiento / modo thinking: no determinado en la tarjeta del paquete (el modelo base Qwen3 lo soporta, pero el paquete Loom no lo verifica).
- Sampling: no determinado.
- Vision: no aplica.
- Audio: no aplica.
- Decodificacion especulativa: no aplica (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en un equipo con APU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y responde por HTTP en `127.0.0.1:8080`, con un modelo de 1,7B en Q4_K_M que cabe holgadamente en memoria unificada.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion se pueden resumir o extraer informacion de documentos de decenas de miles de tokens sin trocear, y el prefill medido (6.045 tok/s en 1k y 6.476 tok/s en 2k) reduce el tiempo de arranque de cada consulta.
- Evaluacion de rendimiento de runtimes AMD: el repositorio incluye metodologia y resultados frente a llama.cpp ROCm b1411 en runners DevLab Dispatch a 85 W, por lo que sirve como caso de referencia reproducible para comparar motores en Strix Halo.
- Integracion en pipelines con API OpenAI-compatible: cualquier cliente que hable `/v1/chat/completions` (SDKs de OpenAI, frameworks de agentes, scripts con curl) puede apuntar a `loom-serve` sin cambiar el codigo de aplicacion.
- Prototipado de aplicaciones de chat en entornos sin GPU NVIDIA: al estar disenado para AMD Strix Halo, permite desarrollar y probar flujos conversacionales en hardware AMD integrado.
- Despliegue con Lemonade: `lemonade pull loom-draft/MaziyarPanahi-Qwen3-1.7B-loom` integra el paquete en un gestor de modelos local, util para entornos de escritorio donde se quiere arrancar el modelo con un solo comando.
- Benchmark de prefill para cargas de tipo RAG: la ganancia de +17 % a +27 % en prefill frente a llama.cpp lo hace interesante para escenarios donde se reinyecta contexto largo en cada consulta.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S04-D01), limite de potencia 85 W, comparando Loom (loom-serve de loom-port `c78994a957`) con llama.cpp ROCm `llamacpp-rocm/b1411` sobre el mismo GGUF y los mismos prompts. Medianas de 6 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 146,6 | -1 % |
| Decode tok/s, contexto 2k | 129,2 | +4 % |
| Decode tok/s, contexto 32k | no medido | no medido |
| Prefill tok/s, documento 1k | 6.045,4 | +17 % |
| Prefill tok/s, documento 2k | 6.476,5 | +27 % |
| Prefill tok/s, documento 8k | no medido | no medido |
| Prefill tok/s, documento 16k | no medido | no medido |
| Prefill tok/s, documento 32k | no medido | no medido |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Notas metodologicas: llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ningun motor; sin drafting en ninguna fila (no hay cabeza MTP ni drafter para este modelo); el margen se calcula como (Loom / max(ROCm, Vulkan) - 1) x 100 %; un margen dentro de +-3 % se considera empate. El roofline no se calculo. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el peso Q4_K_M de un modelo de 1,7B ocupa del orden de 1 a 1,5 GB; la tarjeta no publica cifra exacta de memoria del preset. En Strix Halo la memoria es unificada, por lo que el modelo comparte el pool del sistema.
- GPU objetivo: AMD Strix Halo (APUs con memoria unificada). El paquete esta compilado contra ROCm/hrx-system y no se documenta soporte para NVIDIA.
- GPU consumer: si cabe en hardware consumer con 8 GB o mas de memoria disponible, aunque el paquete solo se ha validado en Strix Halo.
- Despliegue: `loom-serve` (con `loom-fetch` para descargar el paquete) o Lemonade (`lemonade pull loom-draft/MaziyarPanahi-Qwen3-1.7B-loom`). Requiere compilar `loom-serve` desde el commit de loom-port `c78994a957` si se usa una version publicada de hrx-loom 0.3.0, que todavia no sirve estos programas.
- Throughput medido: 146,6 tok/s de decode en prompt corto y 129,2 tok/s a 2k de contexto; 6.045,4 tok/s de prefill en documento de 1k y 6.476,5 tok/s en 2k, en Strix Halo a 85 W.
- Latencia: no publicada de forma explicita; puede derivarse del throughput y del tamano de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| MaziyarPanahi-Qwen3-1.7B-loom | 1,7B | 40.960 tokens | MIT | `.loom` + GGUF Q4_K_M, runtime Loom (AMD) | Paquete de despliegue, no modelo nuevo; runtime en borrador |
| MaziyarPanahi/Qwen3-1.7B-GGUF | 1,7B | no disponible en la informacion | MIT (heredada de Qwen3) | GGUF, llama.cpp / Ollama / vLLM | Checkpoint base del que se genera este paquete |
| Qwen3-1.7B (original) | 1,7B | no disponible en la informacion | MIT | safetensors, transformers / vLLM | Modelo original de Alibaba; soporta thinking mode y tool calling en su model card |

La comparativa se limita a la familia Qwen3-1.7B porque la informacion proporcionada no incluye datos de otros modelos de 1,7B con los que contrastar parametros, contexto y rendimiento. No hay benchmarks de calidad publicados para este paquete.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `c78994a957` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos sin compilar `loom-serve` desde ese commit.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la tarjeta, por lo que no hay verificacion publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en servidores con trafico paralelo.
- Salida maxima de 4.096 tokens por defecto; tareas que requieran respuestas mas largas necesitan ajustar el preset.
- Tool calling, modo thinking y sampling aparecen como "not determined": no se puede asumir que funcionen correctamente en produccion.
- El modelo base Qwen3-1.7B puede alucinar y hereda los sesgos de sus datos de entrenamiento; no hay evaluaciones de sesgo en la informacion disponible.
- Idiomas soportados no documentados en el repositorio; el rendimiento multilingue depende del modelo base y no se ha verificado en este paquete.
- Licencia MIT declarada, pero conviene revisar la licencia del modelo base Qwen3 para confirmar condiciones de uso comercial.
- Hardware muy especifico: solo se ha medido en AMD Strix Halo; no hay datos de rendimiento en otras GPUs.
- Repositorio con 50 descargas y 0 likes, creado y actualizado en diciembre de 2026: proyecto muy reciente y poco validado por la comunidad.
- La busqueda web no devuelve resultados relevantes sobre este proyecto (los resultados corresponden a Loom, la herramienta de grabacion de video, y a la marca de ropa Loom).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Qwen3-1.7B-loom
- Modelo base GGUF: https://huggingface.co/MaziyarPanahi/Qwen3-1.7B-GGUF
- Repositorio ROCm/hrx-system (runtime Loom): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (gestor de modelos): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50169537242): https://github.com/loom-fun/loom-port/actions/runs/50169537242
