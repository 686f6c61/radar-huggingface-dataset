# loom-draft/bartowski-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom

## Resumen

`loom-draft/bartowski-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom` es un paquete de inferencia para la plataforma Loom (entorno de ejecucion de AMD basado en ROCm/hrx-system) que empaqueta el checkpoint GGUF `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Q4_K_M.gguf`, publicado originalmente por bartowski. No es un modelo nuevo ni un fine-tune: es una traduccion del GGUF a programas `.loom` y una tarjeta `model.json`, generada automaticamente con la herramienta `loom-port` (commit `c78994a957`) sin intervencion de un LLM en el bucle.

El modelo subyacente es un Nemotron 3.5 Lightning de NVIDIA con nomenclatura 30B-A3B, lo que sugiere una arquitectura Mixture-of-Experts de aproximadamente 30.000 millones de parametros totales y unos 3.000 millones activos por token; sin embargo, la model card del paquete no detalla arquitectura, contexto de entrenamiento ni composicion del dataset. La relevancia de este repositorio es operativa: permite ejecutar el modelo en GPUs AMD (en concreto Strix Halo, gfx1151) a traves de una API compatible con OpenAI (`/v1/chat/completions`), con un contexto configurado de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida.

El estado del paquete es claramente de borrador: el propio autor advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo, que las mediciones de rendimiento en Strix Halo no se han vuelto a medir y que todas las puertas de correctitud aparecen sin evidencia registrada. El repositorio ocupa 0,0 GB y tiene 22 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del checkpoint sugiere MoE; no confirmado en la model card) |
| Parametros totales | no disponible (el identificador indica 30B) |
| Parametros activos | no disponible (el identificador indica A3B, es decir, ~3B activos) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card) |
| Tipos de cuantizacion | Q4_K_M (checkpoint GGUF de origen); el paquete Loom usa pesos `weights.loom` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen, Q4_K_M) y programas `.loom` + `weights.loom` (destino) |
| Modelo base | `bartowski/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Generador | `loom-port` commit `c78994a957`, contra ROCm/hrx-system `4804a0259e` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento: no indica numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineamiento. Lo unico deducible es lo que sugiere el nombre del checkpoint (`30B-A3B`), que apunta a un transformer con capas MoE de aproximadamente 30.000 millones de parametros totales y unos 3.000 millones activos por token. Cualquier afirmacion mas concreta sobre atencion, capas o innovaciones del modelo original requeriria consultar la model card de NVIDIA o de bartowski, no disponible en la informacion proporcionada.

Lo que si documenta esta ficha es la capa de ejecucion: `loom-port` genera programas `.loom` a partir del GGUF sin modificar los pesos, junto con `tokenizer.json`, `llm_config.json` e `info.json`. El runtime `loom-serve` expone una API compatible con OpenAI y permite dos ajustes relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo y que es la configuracion usada en las mediciones de la tarjeta) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico). No hay decodificacion especulativa ni procesamiento de imagen o audio: la propia tabla de caracteristicas los marca como "not applicable".

## Capacidades

- Generacion de texto via API OpenAI-style (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos largos y conversaciones multi-turno extensas.
- Maximo de 4.096 tokens de salida por peticion (valor del preset `max_tokens`).
- Tool calling / function calling: estado "not determined" en la model card; no hay evidencia de que funcione.
- Modo de razonamiento / thinking: estado "not determined"; el campo `reasoning effort` figura como "not applicable".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Vision: no soportada ("not applicable").
- Audio: no soportado ("not applicable").
- Decodificacion especulativa: no aplicable.
- Multilingue: no disponible; la model card no declara idiomas.
- Concurrencia: limitada a 1 peticion simultanea.
- API compatible con OpenAI, lo que facilita integrarla con clientes y frameworks existentes.

## Casos de uso

- Evaluacion de inferencia en GPUs AMD: el proposito principal del paquete es medir y validar la ejecucion de un GGUF de ~30B en hardware AMD (Strix Halo, gfx1151) mediante `loom-serve`, comparando comportamiento frente a llama.cpp. Es util para equipos que quieren portar cargas de trabajo de NVIDIA a ROCm.
- Prototipado local de asistentes conversacionales: con 40.960 tokens de contexto y una API OpenAI-style, se puede levantar un endpoint local (`http://127.0.0.1:8080/v1/chat/completions`) y conectar cualquier cliente compatible con OpenAI para pruebas de chat multi-turno.
- Procesamiento de documentos largos en un solo paso: la ventana de 40.960 tokens permite pasar articulos, contratos o informes completos en una peticion, siempre que la salida se mantenga por debajo de 4.096 tokens.
- Banco de pruebas de correctitud de kernels: las puertas `kernel_tests`, `golden`, `compare`, `kl`, `sampling` y `logits` de loom-benchmark estan disenadas para validar que los kernels generados reproducen las salidas de llama.cpp; este paquete sirve como caso de prueba para desarrolladores del runtime.
- Integracion en pipelines de generacion de texto por lotes: con concurrencia 1 y maximo de 4.096 tokens de salida, es adecuado para tareas secuenciales (resumen, clasificacion, extraccion) donde no se requiere paralelismo alto.
- Investigacion sobre cuantizacion Q4_K_M: al partir de un GGUF Q4_K_M de bartowski, permite estudiar el impacto de la cuantizacion en un modelo MoE de ~30B ejecutado en un runtime alternativo a llama.cpp.
- Demostraciones y evaluaciones internas en Lemonade: el flujo `lemonade pull loom-draft/...` esta documentado, aunque el autor advierte que la version publicada de Lemonade aun no puede servir estos programas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados en Strix Halo (gfx1151) "not yet re-measured" y que todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured", es decir, sin evidencia registrada. Tampoco hay datos de MMLU, HumanEval, GSM8K ni similares para el modelo subyacente en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia orientativa, un checkpoint Q4_K_M de un modelo de ~30B parametros suele requerir del orden de 18-20 GB de pesos, mas overhead de contexto y runtime; esta cifra es una estimacion general y no un dato publicado para este paquete.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- Compatibilidad con GPU NVIDIA (A100, H100, RTX 4090): no disponible; el paquete esta generado contra ROCm/hrx-system y no se documenta soporte CUDA.
- Cabe en GPU de consumo: no confirmado; Strix Halo es un APU con memoria unificada, no una GPU discreta de consumo al uso.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/...`), y descarga con `loom-fetch huggingface:loom-draft/bartowski-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom:chat`. vLLM, llama.cpp, Ollama y TGI no se mencionan para este paquete; llama.cpp se usa solo como referencia de comparacion.
- Nota critica de despliegue: el autor advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom` | ~30B totales / ~3B activos (segun identificador) | 40.960 tokens | Sin mediciones (puertas sin evidencia) | MIT | Paquete Loom en HF, runtime en borrador |
| `bartowski/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF` | ~30B totales / ~3B activos (segun identificador) | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | GGUF en HF |
| Modelo original NVIDIA Nemotron 3.5 Lightning 30B-A3B | ~30B totales / ~3B activos (segun identificador) | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de la misma categoria (por ejemplo, otros MoE de ~30B como Qwen3-30B-A3B o Mixtral 8x7B): no hay benchmarks publicados para este paquete ni para el checkpoint base en la documentacion disponible. La comparativa se limita, por tanto, a las tres variantes del mismo modelo.

## Limitaciones y advertencias

- Estado de borrador: el autor indica que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de correctitud: todas las puertas de validacion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay garantia publicada de que las salidas coincidan con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo.
- Tool calling y razonamiento: estado "not determined"; no se debe asumir que funcionen en produccion.
- Muestreo: estado "not determined"; el comportamiento de temperature, top_k, seed y penalizaciones no esta verificado.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de trabajo con paralelismo alto.
- Maximo de 4.096 tokens de salida por peticion, inferior al contexto de 40.960 tokens de entrada.
- Sin soporte de vision ni audio.
- Idiomas soportados no declarados; no se puede asumir calidad multilingue.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al no haber benchmarks publicados, no hay estimacion de fiabilidad.
- Sesgos conocidos: no disponibles.
- Licencia MIT declarada en la model card del paquete; conviene verificar la licencia del checkpoint base de NVIDIA antes de uso comercial, ya que no se detalla en la informacion proporcionada.
- Repositorio con 0,0 GB de tamano y 22 descargas: el paquete puede estar incompleto o los pesos residen en el checkpoint base referenciado, no en este repositorio.
- Dependencia de hardware AMD ROCm: no se documenta funcionamiento en NVIDIA CUDA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/bartowski-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: las busquedas web devolvieron resultados sobre Loom (herramienta de grabacion de pantalla de Atlassian) y la marca de ropa Loom, no relacionados con este paquete de inferencia.
