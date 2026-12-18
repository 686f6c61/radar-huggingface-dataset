# loom-draft/bartowski-Qwen2.5-0.5B-Instruct-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-0.5B-Instruct-loom` es un paquete de ejecucion para el runtime AMD Loom (proyecto `hrx-system` de ROCm) que empaqueta el checkpoint GGUF sin modificar `bartowski/Qwen2.5-0.5B-Instruct-GGUF`, en su cuantizacion Q4_K_M (`Qwen2.5-0.5B-Instruct-Q4_K_M.gguf`). No es un modelo entrenado desde cero ni un fine-tuning: es una distribucion en formato `.loom` (programas y una tarjeta `model.json`) generada automaticamente con la herramienta `loom-port`, sin ningun LLM en el bucle de generacion.

El paquete esta orientado a dos familias de hardware AMD concretas: el SoC AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y las GPU Radeon de clase gfx1201 con 16 GB de VRAM (RX 9070 XT y RX 9070). El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer denso de 0,5 mil millones de parametros de Alibaba Qwen, con licencia MIT y ventana de contexto de 32 768 tokens.

Su relevancia es de infraestructura mas que de modelado: permite servir un modelo pequeno de chat sobre GPU AMD con un runtime alternativo a llama.cpp, con mediciones publicadas de throughput frente a llama.cpp ROCm en Strix Halo. El estado es de borrador: el runtime publicado (`hrx-loom 0.3.0`) y Lemonade todavia no pueden servir estos programas sin compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5 mil millones (500 M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32 768 tokens (segun contexto de Qwen2.5; el paquete incluye preset de 32k) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom empaqueta ese checkpoint |
| Idiomas soportados | no disponibles en la ficha de Hugging Face; el modelo base Qwen2.5 declara soporte multilingue (chino, ingles y otros) |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de paquete Loom (`.loom` + `model.json`) |
| Modelo base | bartowski/Qwen2.5-0.5B-Instruct-GGUF |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); Radeon gfx1201 16 GB (RX 9070 XT, RX 9070) |
| Generador | loom-port (commit `c78994a957`), sobre ROCm/hrx-system `4804a0259e` |
| Descargas / likes | 65 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-15 / 2026-12-17 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5 mil millones de parametros, ajustado por instrucciones por Alibaba Qwen. No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineamiento (RLHF/DPO) empleadas; esos datos corresponden al modelo base y no se reproducen aqui.

El valor diferencial del paquete no esta en el entrenamiento sino en el empaquetado: `loom-port` traduce el GGUF a programas `.loom` ejecutables por el runtime Loom de ROCm, con dos presets de memoria distintos (`chat` para Strix Halo y `chat-16gb` para gfx1201 16 GB). El paquete incluye ajustes de servido como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo), `--pool_backing=fixed` (reserva fija del pool de memoria) y, en gfx1201, presupuesto de memoria de 15 GB con slabs de 4 MiB para estado y 64 MiB para pesos. No hay decodificacion especulativa: la model card indica que no existe cabecera MTP en el GGUF ni drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional en formato chat (endpoint `/v1/chat/completions` compatible con la API de OpenAI).
- Razonamiento basico y respuesta a instrucciones, heredados de Qwen2.5-0.5B-Instruct.
- Generacion de codigo y matematicas sencillas, limitada por el tamano de 0,5B.
- Capacidades multilingues del modelo base Qwen2.5 (no detalladas en la ficha del paquete).
- Servido con contexto de hasta 32 768 tokens segun las mediciones publicadas (decode a 2k y 32k de contexto).
- Soporte de peticiones concurrentes: la model card mide un escenario de 4 streams agregados.
- No consta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Servido local de chat en equipos con Ryzen AI Max+ 395: el paquete `chat` se despliega con `loom-serve` y expone una API compatible con OpenAI en `127.0.0.1:8080`, adecuada para prototipos de asistente personal en un portatil o mini-PC Strix Halo.
- Pruebas de rendimiento de runtimes AMD: las mediciones publicadas (decode de 288,5 tok/s en prompt corto, prefill de 17 912 tok/s en documento de 1k) permiten comparar Loom frente a llama.cpp ROCm en el mismo hardware y con el mismo GGUF.
- Clasificacion y extraccion de texto en local: con 0,5B y Q4_K_M, el modelo cabe holgadamente en 16 GB y puede ejecutar tareas de etiquetado, resumen corto o extraccion de campos en lotes sin salir del equipo.
- Generacion asistida en pipelines de documentacion: prefill de 12 570 tok/s en documentos de 16k y 8 121 tok/s en 32k lo hacen viable para procesar documentos largos en un solo paso antes de generar una respuesta corta.
- Evaluacion de cuantizacion Q4_K_M en GPU Radeon gfx1201: el preset `chat-16gb` con presupuesto de 15 GB permite medir el impacto de la cuantizacion en calidad y latencia sobre RX 9070 XT y RX 9070.
- Base para portar otros GGUF a Loom: el flujo `loom-port` + `loom-fetch` documentado sirve como plantilla reproducible para empaquetar checkpoints de bartowski en el runtime Loom.
- Chat multi-turno ligero en entornos sin conexion: el modelo base esta ajustado para instrucciones y la ventana de 32k permite mantener historiales largos, aunque la calidad de un 0,5B limita el uso a tareas acotadas.

## Benchmarks y rendimiento

La model card publica mediciones de throughput de Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1410`) en Strix Halo (gfx1151), a 85 W de limite de potencia, con el mismo GGUF, el mismo runner de AMD DevLab y los mismos prompts. Valores medianos de 6 sesiones; margen frente al mejor llama.cpp (ROCm o Vulkan):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 288,5 | +0 % |
| Decode tok/s, contexto de 2k | 276,1 | -6 % |
| Decode tok/s, contexto de 32k | 108,0 | -35 % |
| Prefill tok/s, documento de 1k | 17 912,2 | +19 % |
| Prefill tok/s, documento de 2k | 18 218,3 | +18 % |
| Prefill tok/s, documento de 8k | 15 933,2 | +25 % |
| Prefill tok/s, documento de 16k | 12 570,6 | +43 % |
| Prefill tok/s, documento de 32k | 8 121,7 | +45 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Notas de metodologia: Loom se sirve con espera activa (`completion_spin_ns=4294967295`); llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Sin decodificacion especulativa en ninguno de los dos motores. Medicion del 2026-12-17 en runner AMD DevLab Dispatch X2-LA03-S01-D08, Linux, `loom-serve` del commit `c78994a957` de loom-port sobre hrx-system `4804a02`. La seccion de gfx1201 16 GB aparece truncada en la model card y no contiene valores legibles.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_M de un modelo de 0,5B ocupa del orden de 0,4-0,5 GB en pesos; el preset para gfx1201 fija un presupuesto de servido de 15 GB (`--memory_bytes=15000000000`), muy por encima de lo necesario para el modelo, para dejar margen a estado y pools.
- GPU objetivo declaradas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- Cabe en GPU de consumo: si, en las Radeon gfx1201 de 16 GB objetivo y en el SoC Strix Halo; no hay datos para otras GPU consumer.
- Opciones de despliegue: `loom-serve` (hrx-loom) y Lemonade (`lemonade pull loom-draft/bartowski-Qwen2.5-0.5B-Instruct-loom`); el runtime publicado hrx-loom 0.3.0 y Lemonade no sirven estos programas todavia y requieren compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Throughput estimado en Strix Halo: 288,5 tok/s de decode en prompt corto, 276,1 tok/s a 2k de contexto y 108,0 tok/s a 32k; prefill entre 8 121 y 18 218 tok/s segun longitud del documento.
- Latencia y throughput en gfx1201 16 GB: no disponibles (seccion truncada en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| loom-draft/bartowski-Qwen2.5-0.5B-Instruct-loom | 0,5B denso | 32 768 | Paquete Loom (.loom + GGUF Q4_K_M) para AMD | MIT | 288,5 tok/s decode en Strix Halo; sin benchmarks de calidad |
| bartowski/Qwen2.5-0.5B-Instruct-GGUF | 0,5B denso | 32 768 | GGUF, servido con llama.cpp/Ollama | MIT | Referencia de comparacion en las mediciones de Loom |
| Qwen2.5-0.5B-Instruct (original) | 0,5B denso | 32 768 | safetensors, transformers/vLLM | MIT | no disponible en esta ficha |
| Qwen2.5-1.5B-Instruct | 1,5B denso | 32 768 | safetensors y GGUF | MIT | no disponible en esta ficha |

La comparativa relevante es de runtime, no de modelo: el paquete Loom ejecuta exactamente el mismo GGUF que bartowski/Qwen2.5-0.5B-Instruct-GGUF, con ventaja en prefill (+18 % a +45 % frente a llama.cpp) y desventaja en decode a contexto largo (-35 % a 32k) segun las mediciones del autor.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit concreto de `loom-port` (`c78994a957`) con backports de runtime; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos sin recompilar `loom-serve`.
- Hardware restringido: solo hay presets para Strix Halo (gfx1151) y Radeon gfx1201 de 16 GB; no hay soporte documentado para NVIDIA, otras GPU AMD ni CPU.
- Modelo de 0,5B: capacidad de razonamiento, codigo y matematicas muy limitada; riesgo alto de alucinacion en tareas abiertas y de seguir instrucciones complejas.
- Sin datos de calidad: no hay benchmarks de MMLU, HumanEval ni GSM8K en la informacion disponible; las unicas cifras publicadas son de throughput.
- Idiomas: la ficha del paquete no declara idiomas soportados; el multilingue depende del modelo base Qwen2.5 y no esta verificado en este empaquetado.
- Licencia MIT: permite uso comercial, pero el paquete no incluye garantias ni soporte; el aviso de runtime en borrador es un caveat operativo para produccion.
- Medidas de rendimiento con condiciones especificas: 85 W, espera activa de GPU, runner concreto de DevLab y sin decodificacion especulativa; los margenes frente a llama.cpp pueden variar con otra configuracion.
- La seccion de rendimiento en gfx1201 16 GB esta truncada en la model card, por lo que no hay cifras verificables para RX 9070 XT y RX 9070.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-0.5B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen2.5-0.5B-Instruct-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50002303914
- `info.json` del paquete (throughput y fuentes de medicion): referenciado en la model card, no disponible como URL directa en la informacion proporcionada.
