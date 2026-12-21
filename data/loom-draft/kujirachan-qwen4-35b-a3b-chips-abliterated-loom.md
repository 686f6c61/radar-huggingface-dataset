# loom-draft/Kujirachan-Qwen4-35B-A3B-CHiPS-Abliterated-loom

## Resumen

Kujirachan-Qwen4-35B-A3B-CHiPS-Abliterated-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `Kujirachan/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF`, en su variante de cuantizacion UD-Q4_K_XL. No es, por tanto, un modelo entrenado de nuevo: es un artefacto de empaquetado orientado al runtime Loom sobre GPUs AMD, con soporte declarado para Strix Halo.

El modelo subyacente pertenece a la familia Qwen4 en configuracion MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B), y llega con una ventana de contexto de 40.960 tokens por peticion en la configuracion servida. La relevancia de este paquete concreto es de infraestructura: permite ejecutar ese GGUF sobre el stack ROCm/hrx-system con un servidor compatible con la API de OpenAI, compitiendo con llama.cpp ROCm en velocidad de decodificacion.

El autor publica mediciones comparativas frente a llama.cpp ROCm b1412 en runners Strix Halo a 85 W, con ventajas de entre el 6 % y el 13 % en decodificacion pero una desventaja muy marcada en prefill (hasta un 78 % por debajo). El paquete se marca explicitamente como draft runtime y su generacion de kernels no cuenta con evidencia de validacion de correctitud, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base se denomina Qwen4-35B-A3B, lo que sugiere transformer MoE; no se detalla en la informacion proporcionada) |
| Parametros totales | 35B (segun nomenclatura del checkpoint base) |
| Parametros activos | 3B aproximados (segun nomenclatura A3B del checkpoint base) |
| Longitud de contexto | 40.960 tokens por peticion (preset servido); llama.cpp se ejecuto con `-c 65536` |
| Tipos de cuantizacion | UD-Q4_K_XL (unica variante empaquetada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base), empaquetado como programas `.loom` y `model.json` |
| Tamano en disco | no disponible (GGUF dividido en 2 ficheros, `00001-of-00002`) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna, los datos de entrenamiento ni el proceso de ajuste del modelo base. Lo unico deducible de la nomenclatura es que se trata de un modelo de la familia Qwen4 con 35B parametros totales y unos 3B activos, lo que corresponde a un diseno de mezcla de expertos (MoE) donde solo una fraccion de los parametros se activa por token. El sufijo "CHiPS-Abliterated" indica que el checkpoint base es un derivado de la comunidad con modificaciones no documentadas en la informacion proporcionada.

El componente diferencial de este repositorio no es el entrenamiento sino el empaquetado: los programas `.loom` se generan con `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`), sin ningun LLM en el bucle de generacion. El runtime resultante soporta espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y asignacion fija del pool de memoria (`--pool_backing=fixed`), parametros con los que se obtuvieron las mediciones publicadas. No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion en el preset servido, con resultados medidos hasta 32k tokens.
- Salida acotada a 4.096 tokens por respuesta (valor del preset `max_tokens`).
- Tool calling: no determinado.
- Razonamiento y modo thinking: no determinado.
- Esfuerzo de razonamiento configurable: no determinado.
- Entrada de imagen: no determinado.
- Entrada o salida de audio: no determinado.
- Estrategia de muestreo: no determinada.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete esta pensado para ejecutarse con `loom-serve` sobre `amdgpu://` con el pool de memoria fijado, ofreciendo una alternativa a llama.cpp ROCm en entornos donde el stack hrx-loom ya esta desplegado.
- Asistente conversacional de contexto largo en local: la ventana de 40.960 tokens permite mantener conversaciones extensas o procesar documentos medianos en una sola peticion, siempre que la carga se limite a un usuario simultaneo.
- Evaluacion comparativa de runtimes: el repositorio incluye metodologia detallada y resultados frente a llama.cpp ROCm b1412, por lo que sirve como banco de pruebas reproducible para medir decodificacion y prefill en Strix Halo a 85 W.
- Servicio de chat autohospedado con interfaz OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes existentes (scripts, SDK de OpenAI, frontends) sin adaptadores propios, con 4.096 tokens maximos de salida.
- Prototipado de aplicaciones sobre modelos MoE de 35B en hardware integrado: permite validar cargas de trabajo de generacion de texto con un modelo grande en un equipo de consumo profesional AMD antes de invertir en GPUs dedicadas.
- Integracion en Lemonade: el paquete se distribuye tambien via `lemonade pull`, lo que facilita desplegarlo desde el gestor de modelos de Lemonade en entornos de desarrollo ya basados en esa herramienta.
- Experimentacion con cuantizacion UD-Q4_K_XL: util para medir el compromiso entre calidad y velocidad de una cuantizacion dinamica de 4 bits en un MoE de 35B servido con un runtime nuevo.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm b1412 con el mismo GGUF, mismos prompts y mismo runner. Medianas de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,0 | +6 % |
| Decode tok/s, contexto 2k | 46,1 | +6 % |
| Decode tok/s, contexto 32k | 46,3 | +13 % |
| Prefill tok/s, documento 1k | 249,1 | -76 % |
| Prefill tok/s, documento 2k | 249,6 | -77 % |
| Prefill tok/s, documento 8k | 253,0 | -78 % |
| Prefill tok/s, documento 16k | 258,4 | -77 % |
| Prefill tok/s, documento 32k | 258,1 | -76 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Notas de metodologia: llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom sirvio el preset del paquete con espera activa. Un margen dentro de +-3 % se considera empate. Medicion del 2026-12-20 en runner X2-LA05-S01-D05, Linux, hrx-loom `loom-serve` desde loom-port `85a695125d`. El roofline no se calculo.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 35B parametros totales en cuantizacion Q4_K_XL (aproximadamente 4,5 bits por peso), la estimacion habitual ronda los 20-22 GB de pesos, mas cache KV para 40.960 tokens; el paquete usa pool de memoria fijo (`--pool_backing=fixed`), por lo que reserva la memoria por adelantado.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), validada en runners DevLab Dispatch a 85 W de limite de potencia.
- GPU recomendadas: no hay datos para A100, H100 ni RTX 4090; el paquete esta construido contra ROCm/hrx-system y no declara soporte para GPUs NVIDIA ni para consumer GPU de escritorio.
- Despliegue: `loom-serve` desde `hrx-loom[hf]==0.3.0` con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`, o mediante Lemonade (`lemonade pull loom-draft/Kujirachan-Qwen4-35B-A3B-CHiPS-Abliterated-loom`). La version publicada hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia: hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Throughput medido: 47,0 tok/s de decodificacion en prompt corto, 46,3 tok/s con 32k de contexto y 249-258 tok/s de prefill segun longitud del documento, en Strix Halo a 85 W.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kujirachan-Qwen4-35B-A3B-CHiPS-Abliterated-loom | 35B totales, ~3B activos | 40.960 tokens (preset) | 47,0 tok/s decode, 249-258 tok/s prefill en Strix Halo 85 W | MIT | Paquete Loom en Hugging Face (78 descargas) |
| Kujirachan/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF | 35B totales, ~3B activos | no disponible | Referencia GGUF sin empaquetar; sirve con llama.cpp | no disponible | Hugging Face |
| Qwen4-35B-A3B (familia base) | 35B totales, ~3B activos | no disponible | no disponible | no disponible | no disponible |
| llama.cpp ROCm b1412 sobre el mismo GGUF | 35B totales, ~3B activos | 65.536 tokens (`-c 65536`) | Decode ~44 tok/s y prefill ~1.100 tok/s estimados a partir de los margenes publicados | MIT (herramienta) | GitHub |

La comparativa se limita al mismo checkpoint servido por dos runtimes distintos; no hay datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Draft runtime: los programas se generaron con loom-port `85a695125d` y requieren compilar `loom-serve` desde ese commit; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", es decir, no se ha verificado que los kernels generados reproduzcan fielmente la salida de llama.cpp ni las probabilidades exactas del modelo.
- Prefill muy lento: entre un 76 % y un 78 % por debajo de llama.cpp ROCm en documentos de 1k a 32k tokens, lo que penaliza cargas con prompts largos.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens, insuficiente para escenarios de alto trafico o respuestas muy extensas.
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo.
- Capacidades no verificadas: tool calling, razonamiento, vision, audio y muestreo figuran como "not determined".
- Idiomas soportados no disponibles, por lo que no se puede garantizar cobertura multilingue.
- El checkpoint base es un derivado de comunidad ("CHiPS-Abliterated") sin documentacion de entrenamiento, ajuste o sesgos en la informacion proporcionada; el riesgo de alucinacion y sesgos del modelo subyacente no esta caracterizado.
- Licencia MIT declarada en el paquete, pero la licencia y condiciones del checkpoint base figuran como no disponibles, lo que conviene verificar antes de uso comercial.
- Mediciones realizadas en un unico tipo de hardware (Strix Halo a 85 W) y con runners distintos entre sesiones; no hay datos para otras GPUs.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Kujirachan-Qwen4-35B-A3B-CHiPS-Abliterated-loom
- Checkpoint base GGUF: https://huggingface.co/Kujirachan/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50572537179
- `info.json` con throughput y fuentes de medida: fichero dentro del repositorio de Hugging Face
