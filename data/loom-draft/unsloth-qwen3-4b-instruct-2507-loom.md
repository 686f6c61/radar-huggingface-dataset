# loom-draft/unsloth-Qwen3-4B-Instruct-2507-loom

## Resumen

`loom-draft/unsloth-Qwen3-4B-Instruct-2507-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3-4B-Instruct-2507-GGUF`, en su variante `Qwen3-4B-Instruct-2507-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y esta pensado para GPUs AMD de clase 16 GB: el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y las Radeon gfx1201 16 GB (RX 9070 XT y RX 9070). El paquete se ha generado con la herramienta `loom-port`, sin ningun LLM en el bucle de generacion.

El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros de la familia Qwen3, en su version instruct de julio de 2025. La relevancia de este paquete concreto no esta en el modelo en si, sino en el runtime: ofrece una alternativa a llama.cpp ROCm para servir el mismo GGUF en hardware AMD, con mediciones publicadas de decode y prefill frente a `llamacpp-rocm/b1413`.

Es un artefacto experimental y de borrador: el propio autor advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo y que es necesario compilar `loom-serve` desde un commit concreto de `loom-port`. El repo ocupa 0,0 GB y registra 85 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Instruct-2507); empaquetado como programa Loom sobre GGUF |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; el preset para gfx1201 16 GB con `--memory_bytes=15000000000` sirve hasta 76.800 tokens por peticion |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unsloth dynamic quant); otros tipos no disponibles |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en programas `.loom` y `model.json`; runtime `hrx-loom` / `loom-serve` |
| Modelo base | unsloth/Qwen3-4B-Instruct-2507-GGUF |
| Hardware objetivo | AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo) y Radeon gfx1201 16 GB (RX 9070 XT, RX 9070) |
| Generador | loom-port commit `85a695125d`, contra ROCm/hrx-system `cffb8e5e85` |
| Fecha de publicacion | Creado el 2026-12-15; actualizado el 2026-12-20 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros entrenado por el equipo Qwen (Alibaba). La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card original de Qwen3-4B-Instruct-2507 y no aparecen en la documentacion de este paquete.

La innovacion tecnica de este repositorio no reside en el modelo, sino en el runtime Loom. `loom-port` genera programas `.loom` ejecutables por `loom-serve`, un servidor compatible con la API de chat completions de OpenAI (`/v1/chat/completions`). El paquete incluye dos presets: `chat` para Strix Halo y `chat-16gb` para gfx1201 16 GB, con parametros de gestion de memoria (`--memory_bytes`, `--state_slab_bytes`, `--weight_slab_bytes`, `--pool_backing=fixed`) y la opcion `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU. No hay decodificacion especulativa activada en las mediciones: el drafter DFlash de Qwen3-4B se entreno para Qwen3-4B, no para la variante Instruct-2507.

## Capacidades

- Generacion de texto y conversacion multi-turno en el modelo base Qwen3-4B-Instruct-2507.
- Razonamiento, codigo y matematicas heredados del modelo base; no hay benchmarks especificos publicados en este paquete.
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve`.
- Gestion de contexto largo: hasta 262.144 tokens nativos y hasta 76.800 tokens por peticion en el preset de 16 GB.
- Soporte multi-stream: las mediciones incluyen una fila de 4 streams en paralelo.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Servicio local de chat en un Ryzen AI Max+ 395: el preset `chat` permite levantar un endpoint compatible con OpenAI en un equipo de escritorio con iGPU Strix Halo, con 73,5 tok/s de decode en prompt corto y 65,7 tok/s con 2k de contexto, suficiente para asistentes interactivos.
- Procesamiento de documentos largos en GPU de 16 GB: el preset `chat-16gb` admite hasta 76.800 tokens por peticion, lo que permite resumir o analizar documentos extensos en una RX 9070 XT sin trocear en exceso.
- Comparativa de runtimes en hardware AMD: el paquete incluye mediciones frente a `llamacpp-rocm/b1413` con el mismo GGUF y los mismos prompts, util para decidir entre Loom y llama.cpp en un despliegue ROCm.
- Integracion en pipelines con cliente HTTP: al exponer `/v1/chat/completions`, se puede conectar cualquier cliente compatible con OpenAI sin adaptadores especificos.
- Evaluacion de cuantizacion UD-Q4_K_XL: permite medir en hardware real el impacto de la cuantizacion dinamica de unsloth en calidad y velocidad frente a otras cuantizaciones del mismo modelo.
- Despliegue en estaciones de trabajo con multiples peticiones concurrentes: la fila de 4 streams del benchmark valida el comportamiento agregado con cuatro peticiones en paralelo, aunque el valor medido no se recogio en la tabla publicada.

## Benchmarks y rendimiento

Rendimiento de Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1413`) en Strix Halo (gfx1151), limite de potencia de 85 W, mismo GGUF y mismos prompts. Margen calculado como (Loom / mejor llama.cpp - 1) x 100; un margen dentro de +-3 % se considera empate.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 73,5 | +3 % |
| Decode tok/s, contexto 2k | 65,7 | +0 % |
| Decode tok/s, contexto 32k | 26,8 | -8 % |
| Prefill tok/s, documento 1k | 1595,8 | -30 % |
| Prefill tok/s, documento 2k | 1188,5 | -46 % |
| Prefill tok/s, documento 8k | 449,2 | -76 % |
| Prefill tok/s, documento 16k | 231,8 | -84 % |
| Prefill tok/s, documento 32k | 111,1 | -89 % |
| 4 streams, decode agregado tok/s | No registrado | No registrado |
| Decodificacion especulativa, tokens aceptados | No aplica | No aplica |

Metodologia: valores medianos de 3 sesiones (cada sesion es la mediana de sus muestras: 4 muestras para decode_2k, una muestra para el resto). Loom se cronometra desde el cliente y llama.cpp desde su servidor. Sin barrido de ajuste en ninguno de los dos motores. Argumentos de llama.cpp ROCm: `-ngl 99 -cram 0 -c 65536 -np 1`. Medido el 2026-12-20 en runners AMD DevLab Dispatch Strix Halo (X2-LA03-S03-D01), Linux, con `loom-serve` de loom-port `85a695125d` y hrx-system `cffb8e5`.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el preset `chat-16gb` fija un presupuesto de 15.000.000.000 bytes (unos 14 GB) para gfx1201 16 GB; el preset de Strix Halo no declara cifra explicita.
- GPU objetivo: AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo) y Radeon gfx1201 16 GB (RX 9070 XT, RX 9070).
- No hay soporte documentado para GPUs NVIDIA ni para GPUs AMD de menos de 16 GB.
- Despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/unsloth-Qwen3-4B-Instruct-2507-loom`), aunque el autor advierte de que Lemonade y hrx-loom 0.3.0 publicados no pueden servir estos programas todavia.
- Compilacion manual alternativa: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit `85a695125d5336f3c8181ad08d9732ee4263f94f` de loom-port.
- Throughput medido en Strix Halo a 85 W: 73,5 tok/s de decode en prompt corto, 65,7 tok/s a 2k y 26,8 tok/s a 32k; prefill de 1595,8 tok/s con 1k y 111,1 tok/s con 32k.
- Latencia y throughput en gfx1201 16 GB: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| loom-draft/unsloth-Qwen3-4B-Instruct-2507-loom | 4B denso | 262.144 nativos; 76.800 por peticion en 16 GB | MIT | Paquete Loom para AMD gfx1151 y gfx1201 | Runtime experimental; requiere `loom-serve` de un commit concreto |
| unsloth/Qwen3-4B-Instruct-2507-GGUF | 4B denso | 262.144 | MIT | GGUF estandar | Mismo checkpoint; se sirve con llama.cpp, Ollama u otros motores GGUF |
| Qwen3-4B-Instruct-2507 (original) | 4B denso | 262.144 | MIT (segun el paquete) | Pesos safetensors y GGUF | Modelo base sin empaquetado Loom; no verificado en la informacion disponible |

La comparativa se limita al mismo modelo en distintos formatos de empaquetado; no se dispone de datos de otros modelos de 4B en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit indicado.
- Solo funciona en AMD gfx1151 (Strix Halo) y gfx1201 16 GB (RX 9070 XT, RX 9070); no hay soporte documentado para NVIDIA ni para GPUs AMD con menos memoria.
- En gfx1201 16 GB el contexto efectivo por peticion baja a 76.800 tokens frente a los 262.144 nativos, por el limite de `--memory_bytes=15000000000`.
- El prefill de Loom es entre un 30 % y un 89 % mas lento que llama.cpp ROCm segun el tamano del documento; para cargas con prompts muy largos, llama.cpp es mas rapido.
- No se han publicado benchmarks de calidad del modelo base en esta ficha; las cifras disponibles son solo de rendimiento.
- Riesgo de alucinacion y sesgos del modelo base Qwen3-4B-Instruct-2507: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del modelo base Qwen3-4B-Instruct-2507 antes de uso comercial.
- Repo de 0,0 GB y 85 descargas: ecosistema muy pequeno, sin soporte comunitario documentado.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-4B-Instruct-2507-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50669014522
- `info.json` del paquete: disponible en el propio repositorio de Hugging Face
