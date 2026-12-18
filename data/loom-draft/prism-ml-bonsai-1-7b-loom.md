# loom-draft/prism-ml-Bonsai-1.7B-loom

## Resumen

Bonsai-1.7B-loom es un paquete de ejecucion para el runtime AMD Loom (parte del ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `prism-ml/Bonsai-1.7B-gguf` en su variante cuantizada Q1_0. Lo publica el usuario loom-draft y se genera con la herramienta `loom-port`, que traduce el GGUF a programas `.loom` y una tarjeta `model.json` sin intervencion de un LLM en el proceso. No es, por tanto, un modelo nuevo ni un fine-tune: es una distribucion de inferencia optimizada para GPUs AMD, en concreto Strix Halo.

El modelo subyacente es Bonsai-1.7B, un transformer de 1.700 millones de parametros en formato GGUF con cuantizacion Q1_0, pensado para ejecucion local en hardware de consumo. La relevancia de este paquete radica en que ofrece un servidor compatible con la API de OpenAI (`/v1/chat/completions`) sobre hardware AMD, con mediciones publicadas frente a llama.cpp ROCm en el mismo equipo y con el mismo GGUF.

El paquete se publica como borrador de runtime: requiere una version concreta de `loom-serve` compilada desde un commit de loom-port, y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo. El repositorio ocupa 0,0 GB y acumula 108 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Bonsai-1.7B; detalles de capas y atencion no disponibles) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q1_0 (GGUF `Bonsai-1.7B-Q1_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` (paquete Loom) |
| Modelo base | prism-ml/Bonsai-1.7B-gguf |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Bonsai-1.7B mas alla de su tamano (1,7B parametros) y su distribucion en GGUF con cuantizacion Q1_0. No se detallan el numero de capas, el tipo de atencion, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica del modelo base.

Lo que si se documenta es la capa de ejecucion: `loom-port` (commit `c78994a957`) genera programas `.loom` a partir del GGUF sin modificar los pesos, compilados contra ROCm/hrx-system (`4804a0259e`) con backports de runtime. El paquete se sirve con `loom-serve` y admite dos ajustes relevantes de rendimiento: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo, y `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado en lugar de crecer de forma elastica. No hay cabezal MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 32.768 tokens por peticion, con hasta 4.096 tokens de salida.
- Soporte de tool calling: no determinado en la informacion disponible.
- Razonamiento o modo thinking: no determinado; el campo de esfuerzo de razonamiento no aplica.
- Decodificacion especulativa: no aplicable (sin cabezal MTP ni drafter publicado).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Capacidades multilingues: no disponibles.
- Concurrencia: 1 peticion concurrente.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD Strix Halo: el paquete expone un endpoint compatible con OpenAI, de modo que clientes existentes pueden apuntar a `http://127.0.0.1:8080/v1/chat/completions` sin adaptar el codigo de integracion.
- Procesamiento de documentos de hasta 32k tokens: con 2.388 tok/s de prefill a 32k y 43,7 tok/s de decode tras ese contexto, es viable resumir o extraer informacion de documentos largos en una sola pasada.
- Evaluacion comparativa de runtimes de inferencia en AMD: el paquete incluye metodologia y mediciones frente a llama.cpp ROCm b1411 sobre el mismo GGUF y el mismo runner, lo que permite reproducir la comparativa en un entorno controlado.
- Prototipado de aplicaciones de chat en local sin dependencia de la nube: al ser un modelo de 1,7B en Q1_0 y con licencia MIT, se puede desplegar en un equipo de desarrollo para pruebas de integracion de prompts y flujos de conversacion.
- Servicio de generacion de texto de baja latencia en un unico flujo: 273,8 tok/s de decode con prompt corto permiten respuestas interactivas en un solo usuario, aunque no cargas concurrentes.
- Banco de pruebas para el desarrollo de `loom-port` y hrx-loom: al ser un paquete de borrador con gates de correccion aun sin evidencia, sirve como caso de prueba para validar kernels generados y comparar salidas greedy frente a la referencia de llama.cpp.

## Benchmarks y rendimiento

Mediciones del paquete en AMD DevLab Dispatch Strix Halo a 85 W, comparadas con llama.cpp ROCm `llamacpp-rocm/b1411` usando el mismo GGUF, runner, job y prompts. La comparativa se expresa como margen frente al mejor llama.cpp (ROCm o Vulkan) y como porcentaje del roofline de Loom.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp | Loom % del roofline |
|---|---|---|---|
| Decode, prompt corto | 273,8 | -5 % | no medido |
| Decode, contexto de 2k | 219,6 | +1 % | no medido |
| Decode, contexto de 32k | 43,7 | -14 % | no medido |
| Prefill, documento de 1k | 4.941,0 | -14 % | no medido |
| Prefill, documento de 2k | 4.985,9 | -11 % | no medido |
| Prefill, documento de 8k | 3.779,0 | -14 % | no medido |
| Prefill, documento de 16k | 3.055,1 | -4 % | no medido |
| Prefill, documento de 32k | 2.388,2 | +7 % | no medido |
| 4 streams, decode agregado | no registrado | no registrado | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica | no aplica |

Notas de metodologia: valores medianos de 6 sesiones (mediana de muestras por sesion: 3 muestras para decode_32k y prefill_8k, 4 para decode_2k, 1 para el resto). Loom se cronometra en el cliente y llama.cpp en su servidor. Ambos motores se ejecutan con sus ajustes por defecto; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Sin barrido de tuning en ninguno de los dos. Un margen dentro de +-3 % se considera empate. Medido el 2026-12-18 en el runner X2-LA03-S01-D02 con Linux, hrx-loom `loom-serve` del commit `c78994a957` de loom-port y hrx-system `4804a02`. El roofline no se calculo.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1,7B parametros en Q1_0 el peso del modelo es muy reducido, pero la informacion proporcionada no da una cifra de memoria.
- GPU objetivo: AMD Strix Halo (probado en runners AMD DevLab Dispatch, dispositivo X2-LA03-S01-D02). El paquete esta etiquetado con `strix-halo` y `gguf`.
- Compatibilidad con GPU de consumo: no disponible; el runtime documentado es ROCm/hrx-system sobre `amdgpu://`.
- Opciones de despliegue: `loom-serve` (con `hrx-loom[hf]==0.3.0` para descarga y `loom-fetch` para descomprimir), Lemonade (`lemonade pull loom-draft/prism-ml-Bonsai-1.7B-loom`), aunque la model card advierte que las versiones publicadas de Lemonade y hrx-loom 0.3.0 no pueden servirlo todavia y hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: ver tabla de benchmarks; 273,8 tok/s de decode con prompt corto, 219,6 tok/s a 2k de contexto y 43,7 tok/s a 32k, con prefill entre 2.388 y 4.986 tok/s segun longitud del documento.
- Concurrencia maxima: 1 peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bonsai-1.7B-loom (este paquete) | 1,7B | 32.768 | MIT | Paquete Loom en Hugging Face, runtime en borrador | Medido en Strix Halo a 85 W: 273,8 tok/s decode corto |
| prism-ml/Bonsai-1.7B-gguf | 1,7B | no disponible | no disponible | GGUF en Hugging Face | Checkpoint base sin modificar del que deriva este paquete |
| llama.cpp ROCm b1411 sobre el mismo GGUF | 1,7B | 65.536 configurado (`-c 65536`) | MIT (llama.cpp) | Runtime generico | Referencia de la comparativa: Loom queda entre -14 % y +7 % segun metrica |

No se dispone de datos de otros modelos de 1,7B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `c78994a957` y requieren `loom-serve` compilado desde ese commit; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos todavia.
- Gates de correccion sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay validacion publicada de que las salidas coincidan con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion; no es adecuado para cargas con varios usuarios simultaneos.
- Decodificacion especulativa no disponible (sin cabezal MTP ni drafter para este modelo).
- Caida de rendimiento con contexto largo: el decode pasa de 273,8 tok/s con prompt corto a 43,7 tok/s a 32k de contexto.
- Tool calling, razonamiento y muestreo figuran como "not determined": no hay garantia documentada de su funcionamiento.
- Idiomas soportados no disponibles; no se puede asumir calidad multilingue.
- Licencia MIT declarada en el paquete, pero la licencia y condiciones del modelo base no aparecen en la informacion proporcionada; conviene verificarlas antes de uso comercial.
- El paquete esta etiquetado para Strix Halo y el flujo documentado usa `amdgpu://`; no hay evidencia de funcionamiento en otras GPU o en CPU.
- Tamano del repositorio de 0,0 GB y 108 descargas: senal de un artefacto muy reciente y poco validado por la comunidad.
- No se han publicado benchmarks de calidad del modelo; las unicas cifras disponibles son de rendimiento de inferencia.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/prism-ml-Bonsai-1.7B-loom
- Modelo base GGUF: https://huggingface.co/prism-ml/Bonsai-1.7B-gguf
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50224242404
