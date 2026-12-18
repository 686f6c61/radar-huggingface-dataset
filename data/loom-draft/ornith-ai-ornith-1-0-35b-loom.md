# loom-draft/ornith-ai-Ornith-1.0-35B-loom

## Resumen

Ornith-ai-Ornith-1.0-35B-loom es un paquete de despliegue para el runtime AMD Loom, publicado por el usuario loom-draft, que empaqueta el checkpoint GGUF sin modificar ornith-ai/Ornith-1.0-35B-GGUF (fichero `ornith-1.0-35b-Q4_K_M.gguf`). No es un modelo nuevo: es una conversión del GGUF base a programas `.loom` y una tarjeta `model.json`, generada automaticamente con la herramienta loom-port sin intervencion de un LLM en el bucle.

El interes practico reside en que permite servir el modelo de 35B en GPU AMD Strix Halo (APU con memoria unificada) mediante el servidor `loom-serve`, con una API compatible con OpenAI (`/v1/chat/completions`). Segun las mediciones del autor, el rendimiento de decodificacion es practicamente identico al de llama.cpp ROCm (71,7 tok/s en prompt corto) y el prefill mejora entre un 3 % y un 20 % segun el tamano del documento.

Es un artefacto en estado de borrador ("draft runtime"): depende de un commit concreto de loom-port y no funciona con la version publicada de hrx-loom 0.3.0 ni con Lemonade sin recompilar. El repositorio ocupa 0,0 GB y no incluye pesos; solo el paquete de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GGUF; se infiere transformer, sin confirmar) |
| Parametros totales | 35B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) + programas `.loom` y `model.json` (paquete Loom) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Ornith-1.0-35B: no se indican tipo de atencion, numero de capas, dimensiones ni si emplea mezcla de expertos. Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas del modelo original.

Lo que si documenta la model card es la capa de despliegue: el paquete se genera con loom-port (commit `c78994a957`), compilado contra ROCm/hrx-system (`4804a0259e`) con backports del runtime. Los programas `.loom` se ejecutan en `loom-serve` con dos opciones relevantes: `completion_spin_ns=4294967295`, que activa espera activa en las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado en lugar de crecer de forma elastica. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional a traves de una API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Concurrencia limitada a 1 peticion simultanea en el preset incluido.
- Limite de 4.096 tokens de salida (`max_tokens` del preset).
- Tool calling: estado no determinado en la model card.
- Razonamiento / modo thinking: estado no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la admite segun la propia tarjeta.
- Entrada y salida de audio: no aplicable.
- Muestreo: estado no determinado.
- Decodificacion especulativa: no aplicable (sin drafter ni cabeza MTP).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servir un modelo de 35B en equipos con APU AMD Strix Halo: el paquete esta afinado para esa plataforma y ofrece un servidor HTTP local con API compatible con OpenAI, util para prototipos de IA generativa en hardware de consumo de gama alta sin GPU dedicada.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill medido de 1.181 tok/s en documentos de 32k, el modelo es adecuado para resumir, extraer informacion o responder preguntas sobre informes extensos en local.
- Evaluacion comparativa de runtimes: el paquete incluye metodologia y datos frente a llama.cpp ROCm, por lo que sirve como banco de pruebas reproducible para medir el rendimiento de Loom en Strix Halo.
- Asistente conversacional de un solo usuario: la concurrencia de 1 peticion y el limite de 4.096 tokens de salida encajan con uso interactivo personal (chat, redaccion, borradores) servido en `127.0.0.1:8080`.
- Integracion en Lemonade: el paquete se puede descargar con `lemonade pull`, lo que facilita incorporarlo a un entorno de servidor local gestionado, siempre que se resuelva la dependencia del runtime en borrador.
- Investigacion sobre el ecosistema Loom: el repositorio documenta el flujo completo de generacion con loom-port, los requisitos de compilacion de `loom-serve` y las puertas de correccion previstas, lo que resulta util para quienes desarrollan o auditan el runtime.

## Benchmarks y rendimiento

Mediciones del autor frente a llama.cpp ROCm `llamacpp-rocm/b1411` en runners AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts. Valores como mediana de 3 sesiones; margen frente al mejor llama.cpp (ROCm o Vulkan):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 71,7 | +1 % |
| Decode tok/s, contexto 2k | 69,3 | -1 % |
| Decode tok/s, contexto 32k | 50,7 | -12 % |
| Prefill tok/s, documento 1k | 1397,2 | +6 % |
| Prefill tok/s, documento 2k | 1674,7 | +20 % |
| Prefill tok/s, documento 8k | 1700,3 | +18 % |
| Prefill tok/s, documento 16k | 1465,8 | +11 % |
| Prefill tok/s, documento 32k | 1181,4 | +3 % |
| 4 flujos, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`, sin barrido de ajuste en ninguno de los dos motores; Loom se sirvio con espera activa y su preset por defecto. El margen se calcula como (Loom / max(ROCm, Vulkan) - 1) x 100 %. La roofline no se calculo. Mediciones del 2026-12-18 en un runner X2-LA03-S01-D08. No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: AMD Strix Halo (APU con memoria unificada), ejecutada en runners DevLab Dispatch con limite de potencia de 85 W.
- VRAM estimada: no disponible de forma explicita; el checkpoint es un Q4_K_M de 35B y la ejecucion se realiza sobre memoria unificada con `--pool_backing=fixed`.
- GPU recomendadas: AMD Strix Halo; no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en APUs Strix Halo con memoria unificada suficiente; no hay datos para GPUs de consumo discretas.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`, o compilado desde loom-port `c78994a957` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade mediante `lemonade pull`. No se menciona soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: decode de 71,7 tok/s en prompt corto y 50,7 tok/s con contexto de 32k; prefill entre 1.181 y 1.700 tok/s segun el documento (Strix Halo a 85 W).
- Nota importante: la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ornith-ai-Ornith-1.0-35B-loom (este paquete) | 35B | 40.960 tokens (preset Loom) | 71,7 tok/s decode, 1.700 tok/s prefill (Strix Halo, 85 W) | MIT | Paquete Loom en borrador; requiere loom-serve compilado |
| ornith-ai/Ornith-1.0-35B-GGUF (modelo base) | 35B | no disponible | No medido en la informacion disponible | MIT (segun el paquete derivado) | GGUF publico en Hugging Face |
| llama.cpp ROCm b1411 sobre el mismo GGUF | 35B | 65.536 tokens configurados (`-c 65536`) | Decode y prefill de referencia (Loom esta entre -12 % y +20 % respecto a este) | MIT | Runtime ampliamente disponible |

No se dispone de datos de otros modelos comparables de 35B en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron contra un commit concreto de loom-port (`c78994a957`) y no funcionan con hrx-loom 0.3.0 ni con Lemonade sin recompilar `loom-serve`.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay verificacion publicada de que las salidas coincidan con la referencia de llama.cpp.
- Concurrencia de 1 peticion: el preset no soporta varios usuarios simultaneos.
- Limite de salida de 4.096 tokens, que puede ser insuficiente para tareas de generacion larga.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Entrada de imagen no soportada por Loom, aunque el modelo original si la admite; el paquete no expone esa capacidad.
- Tool calling, razonamiento y muestreo sin determinar: no se debe asumir su funcionamiento en produccion.
- El rendimiento en contexto de 32k cae un 12 % respecto al mejor llama.cpp, por lo que en documentos muy largos el margen se invierte.
- Repositorio de 0,0 GB: no contiene pesos; hay que descargar el GGUF base por separado.
- Licencia MIT declarada por el autor del paquete; conviene verificar la licencia del modelo base antes de uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ornith-ai-Ornith-1.0-35B-loom
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-35B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50220260576
- Fichero de metricas: `info.json` dentro del repositorio de Hugging Face
