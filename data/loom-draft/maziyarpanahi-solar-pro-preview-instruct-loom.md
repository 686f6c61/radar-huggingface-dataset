# loom-draft/MaziyarPanahi-solar-pro-preview-instruct-loom

## Resumen

`loom-draft/MaziyarPanahi-solar-pro-preview-instruct-loom` es un paquete de despliegue para la plataforma AMD Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `solar-pro-preview-instruct.Q4_K_M.gguf` de MaziyarPanahi, derivado a su vez del modelo Solar Pro Preview Instruct de Upstage. No es un modelo nuevo ni un fine-tuning: es una conversión de formato que traduce un GGUF existente a programas `.loom` y una tarjeta `model.json` mediante la herramienta `loom-port`, sin intervención de ningun LLM en el proceso de generacion.

El paquete esta pensado para ejecutar inferencia sobre GPUs AMD Strix Halo (APUs con memoria unificada) usando el runtime `hrx-loom`. Su relevancia es acotada pero especifica: permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) en hardware AMD donde las alternativas habituales basadas en CUDA no estan disponibles. El autor advierte que se trata de un runtime en estado de borrador ("draft runtime") y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

La informacion disponible sobre el modelo subyacente (arquitectura, parametros, datos de entrenamiento) es muy limitada: la model card solo documenta el empaquetado, los comandos de ejecucion, las metricas de rendimiento frente a llama.cpp y una tabla de caracteristicas del runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente Solar Pro Preview Instruct; arquitectura no documentada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens por peticion (contexto nativo segun la model card) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo subyacente (Solar Pro Preview Instruct) en la documentacion proporcionada: no se detalla si es un transformer denso o MoE, ni el numero de capas, cabezas de atencion o dimensiones ocultas. Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si documenta la model card es el proceso de conversion: `loom-port` (commit `40c6eb6cf9`) genera los programas `.loom` a partir del GGUF original sin modificar los pesos, compilado contra ROCm/hrx-system (`4804a0259e`) con backports del runtime. El paquete expone una API estilo OpenAI, con un maximo de 4.096 tokens de salida (`max_tokens` del preset) y una sola peticion concurrente. No incluye cabeza MTP ni drafter, por lo que la decodificacion especulativa no esta soportada.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 4.096 tokens por peticion.
- Concurrencia de 1 peticion simultanea.
- Maximo de 4.096 tokens de salida configurado en el preset.
- Tool calling / function calling: no aplicable segun la tabla de caracteristicas.
- Razonamiento o modo thinking: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter publicado para este modelo exacto).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- **Asistente conversacional local en APUs AMD Strix Halo**: el paquete permite levantar un endpoint compatible con OpenAI en una APU con memoria unificada, suficiente para prototipos y asistentes personales con contexto de 4.096 tokens.
- **Evaluacion de la plataforma Loom frente a llama.cpp**: el autor publica un benchmark reproducible contra llama.cpp ROCm `b1408` con el mismo GGUF y las mismas peticiones, util para decidir que motor usar en un despliegue AMD.
- **Integracion en pipelines con Lemonade**: el comando `lemonade pull` descarga el paquete directamente, lo que facilita incorporarlo a flujos de despliegue gestionados por Lemonade una vez que el runtime compatible este publicado.
- **Prototipado de aplicaciones con API OpenAI-compatible**: el endpoint `/v1/chat/completions` permite reutilizar clientes y SDK existentes sin cambios de codigo, con la limitacion de una sola peticion concurrente.
- **Inferencia en entornos ROCm sin CUDA**: para equipos con GPU AMD donde no hay soporte de CUDA, este paquete ofrece una ruta de ejecucion del GGUF Q4_K_M con `loom-serve`.
- **Investigacion sobre runtimes de inferencia**: el paquete incluye metricas detalladas de prefill y decode, metodologia y enlaces a la ejecucion de CI que las genero, util como caso de estudio de portabilidad de GGUF a un runtime nuevo.

## Benchmarks y rendimiento

La model card publica comparativas de rendimiento frente a llama.cpp ROCm `b1408` en AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia. Valores medianos de 3 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 14,5 | -10 % |
| Decode tok/s, contexto 2k | 14,7 | -3 % |
| Decode tok/s, contexto 32k | n/a | n/a |
| Prefill tok/s, documento 1k | 250,1 | -45 % |
| Prefill tok/s, documento 2k | 222,4 | -50 % |
| Prefill tok/s, documento 8k | n/a | n/a |
| Prefill tok/s, documento 16k | n/a | n/a |
| Prefill tok/s, documento 32k | n/a | n/a |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Las filas marcadas como n/a corresponden a contextos superiores al contexto nativo de 4.096 tokens del modelo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- **GPU objetivo**: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch con limite de potencia de 85 W.
- **VRAM estimada**: no disponible; el paquete esta orientado a memoria unificada de APU, no a GPU discreta con VRAM separada.
- **GPU recomendadas**: AMD Strix Halo. No hay datos para A100, H100 ni RTX 4090.
- **Consumer GPU**: no hay informacion sobre compatibilidad con GPUs de consumo NVIDIA o AMD discretas.
- **Despliegue**: `loom-serve` desde `hrx-loom[hf]==0.3.0`, o `lemonade pull` con Lemonade. El runtime publicado (hrx-loom 0.3.0) no puede servir estos programas todavia: hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- **Opciones de servidor**: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- **Throughput medido**: 14,5 tok/s de decode en prompt corto y 250,1 tok/s de prefill con documento de 1k tokens, en Strix Halo a 85 W.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparativa publicada es frente a llama.cpp ROCm `b1408` ejecutando el mismo GGUF, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- **Runtime en estado de borrador**: los programas se generaron con loom-port `40c6eb6cf9` contra ROCm/hrx-system `4804a0259e` con backports; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia.
- **Correctitud no verificada**: las puertas `kernel_tests`, `golden` y `compare` figuran como "no evidence" en la model card; no hay evidencia de que la salida coincida token a token con la referencia de llama.cpp.
- **Contexto limitado a 4.096 tokens**: los documentos de 8k, 16k y 32k no son aplicables y no se pudieron medir.
- **Sin soporte de tool calling, razonamiento, vision, audio ni decodificacion especulativa** segun la tabla de caracteristicas.
- **Muestreo no determinado**: la fila de sampling figura como "not determined".
- **Concurrencia de 1 peticion**: no apto para cargas con multiples usuarios simultaneos sin escalado horizontal.
- **Rendimiento inferior a llama.cpp en prefill**: entre un 45 % y un 50 % por debajo en documentos de 1k y 2k tokens.
- **Licencia MIT**: permite uso comercial, pero la informacion sobre el modelo subyacente (Solar Pro Preview Instruct) y sus terminos propios no esta disponible en la documentacion proporcionada.
- **Sesgos y alucinaciones**: no hay informacion publicada en la model card; al tratarse de un modelo de lenguaje, cabe esperar alucinaciones y sesgos no caracterizados.
- **Idiomas**: no se especifican los idiomas soportados.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-solar-pro-preview-instruct-loom
- GGUF base: https://huggingface.co/MaziyarPanahi/solar-pro-preview-instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de CI con el benchmark: https://github.com/loom-fun/loom-port/actions/runs/49548897825
