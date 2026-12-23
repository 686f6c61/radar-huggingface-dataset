# loom-draft/lmstudio-community-gemma-4-26B-A4B-it-loom

## Resumen

`loom-draft/lmstudio-community-gemma-4-26B-A4B-it-loom` no es un modelo de lenguaje entrenado desde cero, sino un paquete de despliegue en formato Loom (`.loom` más una tarjeta `model.json`) que empaqueta el checkpoint GGUF `gemma-4-26B-A4B-it-Q4_K_M.gguf` publicado por `lmstudio-community`, a su vez derivado del modelo Gemma 4 26B A4B instruct de Google. El paquete lo genera la herramienta `loom-port` (commit `85a695125d`) contra el runtime ROCm/hrx-system (`cffb8e5e85`), sin bucle de LLM en el proceso de conversión.

El interés del artefacto es de infraestructura más que de modelado: demuestra la ejecución de un Gemma 4 de 26B totales con 4B activos (arquitectura MoE, según la nomenclatura A4B) cuantizado en Q4_K_M sobre GPU AMD Strix Halo, con un servidor compatible con la API de OpenAI (`/v1/chat/completions`) y métricas comparadas frente a llama.cpp ROCm `b1412`. El paquete es un borrador de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo sin recompilar `loom-serve` desde el commit indicado.

El repositorio ocupa 0.0 GB y tiene 129 descargas y 0 likes en el momento de la consulta; la licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (el nombre del checkpoint indica MoE con 26B totales y 4B activos) |
| Parametros totales | 26B (segun el identificador del modelo) |
| Parametros activos | 4B (segun el identificador del modelo) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom); llama.cpp se ejecuto con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `model.json` |
| Tamano del repositorio | 0.0 GB |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

El paquete no incluye informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si hubo RLHF o DPO. Lo unico deducible del identificador `gemma-4-26B-A4B-it` es que se trata de un modelo Gemma 4 instruct de 26.000 millones de parametros totales con 4.000 millones activos, lo que corresponde a un transformer con mezcla de expertos (MoE). El checkpoint base es `lmstudio-community/gemma-4-26B-A4B-it-GGUF`, que a su vez es una conversion a GGUF del modelo original de Google.

La innovacion tecnica del artefacto esta en el runtime, no en el modelo: `loom-port` compila el grafo del checkpoint a programas `.loom` que ejecuta `loom-serve` sobre ROCm/hrx-system. El paquete activa espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en vuelo) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria del preset por adelantado en lugar de crecer de forma elastica. No se usa decodificacion especulativa: el paquete no emplea todavia el borrador clasificado `dflash`.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Tool calling: estado "no determinado" en la tabla de caracteristicas del paquete.
- Razonamiento / modo thinking: estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la tiene.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo original si las tiene.
- Capacidades multilingues: no disponible.
- Concurrencia: 1 peticion simultanea.
- Decodificacion especulativa: no aplicable en este paquete.

## Casos de uso

- Evaluacion de runtimes alternativos en AMD Strix Halo: el paquete sirve para medir el rendimiento de Loom frente a llama.cpp ROCm con el mismo GGUF, el mismo runner y los mismos prompts, tal como se hizo en el benchmark publicado.
- Servicio local de chat para un unico usuario: `loom-serve` expone un endpoint compatible con OpenAI en `127.0.0.1:8080`, suficiente para asistentes personales o prototipos con una peticion a la vez.
- Procesamiento de documentos largos de hasta 32k tokens: el prefill medido alcanza 1.154,6 tok/s con 16k y 864,8 tok/s con 32k, por lo que es viable resumir o extraer informacion de documentos extensos en una sola pasada.
- Desarrollo de integraciones con el SDK de OpenAI: al respetar el esquema `/v1/chat/completions`, los clientes existentes pueden apuntar al servidor local sin cambios de codigo, util para probar pipelines antes de llevarlos a un proveedor en la nube.
- Pruebas de portabilidad de kernels: el paquete incluye puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) pensadas para validar los kernels generados contra llama.cpp y contra el calculo exacto en f32; util para quien contribuya al runtime.
- Reproduccion de benchmarks en hardware AMD: el paquete documenta el setup exacto (Strix Halo a 85 W, argumentos de llama.cpp `-ngl 99 -cram 0 -c 65536 -np 1`) y permite repetir la comparativa en otros equipos.
- No es adecuado para cargas de produccion multiusuario: la concurrencia esta limitada a una peticion y el runtime es un borrador que requiere compilacion manual.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom con llama.cpp ROCm `b1412` usando el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 62,4 | +3 % |
| Decode tok/s, contexto 2k | 58,0 | +12 % |
| Decode tok/s, contexto 32k | 43,8 | +0 % |
| Prefill tok/s, documento 1k | 1515,4 | +12 % |
| Prefill tok/s, documento 2k | 1546,7 | +8 % |
| Prefill tok/s, documento 8k | 1411,4 | -3 % |
| Prefill tok/s, documento 16k | 1154,6 | -7 % |
| Prefill tok/s, documento 32k | 864,8 | -12 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: valores medianos de 3 sesiones (cada sesion es la mediana de sus muestras: 4 muestras para `decode_2k`, una muestra para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin ajuste de parametros en ninguno de los dos motores; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) x 100 %`. Un margen dentro de +-3 % se considera empate. Medido el 2026-12-20 en el runner X2-LA03-S03-D01 con `loom-serve` del commit `85a695125d` y hrx-system `cffb8e5`. El techo roofline no se calculo.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (APU con memoria unificada); el paquete esta generado contra ROCm/hrx-system y no se documenta soporte para NVIDIA ni para GPUs de escritorio convencionales.
- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 26B totales, y el preset reserva el pool de memoria por adelantado con `--pool_backing=fixed`.
- GPU recomendadas: AMD Strix Halo; no se mencionan A100, H100 ni RTX 4090 en la documentacion del paquete.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), con la salvedad de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia y hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Descarga del paquete: `loom-fetch huggingface:loom-draft/lmstudio-community-gemma-4-26B-A4B-it-loom:chat --output=gemma-4-26B-A4B-it`, o `lemonade pull loom-draft/lmstudio-community-gemma-4-26B-A4B-it-loom` (sujeto a la limitacion anterior).
- Latencia y throughput: 62,4 tok/s de decode en prompt corto y 58,0 tok/s con 2k de contexto; prefill entre 864,8 y 1546,7 tok/s segun la longitud del documento.
- Consumo: 85 W de limite de potencia en el equipo de medida.
- Estado de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran sin evidencia en el momento de la publicacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Loom Gemma 4 26B A4B (este paquete) | 26B totales / 4B activos | 40.960 tokens | `.loom` + GGUF Q4_K_M | MIT | Solo AMD Strix Halo, runtime en borrador |
| llama.cpp ROCm `b1412` con el mismo GGUF | 26B / 4B | 65.536 configurado | GGUF | MIT | Referencia de rendimiento: Loom gana hasta +12 % en prefill corto y pierde hasta -12 % en prefill de 32k |
| `lmstudio-community/gemma-4-26B-A4B-it-GGUF` | 26B / 4B | no disponible | GGUF | MIT | Checkpoint de origen, sin empaquetado Loom |

No se dispone de datos para comparar con otros modelos de la misma categoria fuera del ecosistema Gemma 4.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` no tienen resultados publicados, por lo que no hay garantia documentada de que la salida coincida con la de llama.cpp.
- Concurrencia limitada a una peticion simultanea y salida maxima de 4.096 tokens, lo que restringe su uso en produccion.
- Sin soporte de imagen ni audio en Loom, aunque el modelo original si los tiene; tool calling y modo de razonamiento sin determinar.
- Contexto efectivo de 40.960 tokens en el preset de Loom, inferior a los 65.536 configurados en llama.cpp.
- Rendimiento de prefill inferior a llama.cpp en documentos de 8k, 16k y 32k (hasta -12 %), por lo que para cargas de documentos largos llama.cpp puede ser preferible.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en equipos con CPU limitada puede penalizar.
- El paquete no documenta sesgos, idiomas soportados ni comportamiento de alucinacion del modelo subyacente.
- Licencia MIT declarada por el empaquetador; conviene verificar los terminos del modelo Gemma 4 original de Google antes de uso comercial.
- Tamano del repositorio de 0.0 GB y 129 descargas: el artefacto tiene muy poca validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-26B-A4B-it-loom
- Checkpoint base GGUF: https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50580376351
