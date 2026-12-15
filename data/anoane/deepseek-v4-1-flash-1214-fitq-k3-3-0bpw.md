# anoane/DeepSeek-V4.1-Flash-1214-fitq-k3-3.0bpw

## Resumen

DeepSeek-V4.1-Flash-1214-fitq-k3-3.0bpw es una cuantizacion de los expertos enrutados del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario anoane. Se trata de una compilacion de codigos FITQ 1.0 a 3,0 bits por peso (bpw) para las 40 capas MoE del modelo base, generada con el codificador in-tree de Anemone. Los tensores no expertos y las capas MTP conservan los pesos originales de DeepSeek (MXFP4 en el caso de los expertos MTP).

El repositorio no contiene un modelo autonomo en formato convencional: incluye los ficheros de capa cuantizados, un mapa de servicio (`fitq.exl3map`) y una receta de instalacion (`anemone-tp4-fitq-k3-1214-v0.0.14-beta.zip`) para servir el modelo mediante Anemone sobre los pesos originales de 1214. La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de gran tamano en un split TP4 sobre cuatro GPU CMP 170HX (sm_80), reduciendo el espacio de almacenamiento de los expertos a 3,0 bpw a costa de perdida de calidad (split marcado como R&D, opt-in y lossy).

El modelo base es DeepSeek-V4.1-Flash-1214, de arquitectura MoE con 40 capas de expertos enrutados, contexto de 1.048.576 tokens y modo de razonamiento configurable (`--reasoning_effort`). La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (40 capas de expertos enrutados) sobre transformer; incluye capas MTP |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FITQ 1.0, 3,0 bpw, todos los expertos en t3 (gate/up y down); expertos MTP en MXFP4 original |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (40 ficheros de capa) + `fitq.exl3map` + descriptor; empaquetado `.anemone` para los pesos originales |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura Mixture-of-Experts con 40 capas de expertos enrutados y capas MTP (multi-token prediction). Esta publicacion no reentrena ni modifica la arquitectura: recodifica unicamente los tensores de expertos enrutados de las 40 capas MoE a codigos FITQ 1.0 con ancho t3 (3,0 bits por peso) tanto en las matrices gate/up como en las down. Los tensores no expertos se mantienen identicos a los oficiales, y los expertos enrutados de las capas MTP conservan la cuantizacion MXFP4 de DeepSeek.

La codificacion la realiza el encoder in-tree de Anemone. El despliegue se apoya en el motor Anemone, que sirve el mapa `fitq.exl3map` sobre los pesos originales empaquetados en `original.anemone` mediante el split `tp4_fitq` (`--placement=tp4_fitq`). El modelo incluye tablas de n-gramas Engram de 195,32 GiB que pueden residir en RAM del host o leerse desde disco; Anemone ofrece un modo `autotune` en dos etapas (carga y lecturas de filas Engram) para perfilar el almacenamiento. Existe una variante hibrida con anchos mixtos y seis capas sin recodificar publicada como `anoane/DeepSeek-V4.1-Flash-1214-fitq-hybrid-3.0bpw`.

## Capacidades

- Generacion de texto en modo conversacional y de razonamiento, con esfuerzo de razonamiento configurable (`--reasoning_effort`).
- Endpoint compatible con OpenAI en `http://127.0.0.1:8321/v1`, con alias de modelo `DeepSeek-V4.1-Flash-1214`.
- Contexto completo de 1.048.576 tokens en los clientes incluidos (pi.dev y DeepSeek harness).
- Soporte de autenticacion por clave bearer por usuario mediante fichero de claves en modo 600.
- Modo de servicio con concurrencia configurable (`--concurrency=balanced`).
- Capacidades de vision: no disponibles en el split TP4_FITQ (solo texto); la vision requiere el despliegue PP5.
- Tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de generacion de texto autoalojado con contexto de un millon de tokens: el modelo puede atender conversaciones o tareas de analisis sobre documentos extensos gracias a su ventana de 1.048.576 tokens, servido mediante Anemone en un endpoint compatible con OpenAI.
- Despliegue en hardware de gama alta no convencional: el split TP4_FITQ esta disenado para cuatro GPU CMP 170HX (sm_80), lo que permite ejecutar un MoE de gran tamano en tarjetas de mineria reutilizadas; en otras tarjetas sm_80 como A100 hay que indicar `--card_order` en orden PCI.
- Evaluacion de cuantizacion agresiva: investigadores pueden comparar la calidad del modelo a 3,0 bpw frente a los pesos originales o a la variante hibrida, usando la receta de instalacion y los scripts de humo incluidos.
- Integracion en pipelines de cliente con API compatible OpenAI: las configuraciones de pi.dev y DeepSeek harness incluidas en el zip permiten conectar clientes existentes leyendo la clave de `ANEMONE_API_KEY`.
- Servicio gestionado con systemd: la receta instala una unidad `anemone-tp4-fitq-1214` habilitada al arranque, con usuario de servicio, fichero de claves y comprobacion de salud (`/health`), adecuada para entornos de laboratorio con arranque automatico.
- Ajuste de rendimiento de almacenamiento: el modo `autotune` en dos etapas permite perfilar la carga del modelo y las lecturas de filas Engram cuando las tablas de n-gramas de 195,32 GiB no caben en RAM del host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una medida de calidad de la release 54 golden row con Anemone v0.0.13-beta, pero el texto proporcionado esta truncado y no incluye cifras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el split TP4_FITQ reparte el modelo entre cuatro GPU CMP 170HX (sm_80). El tamano del repositorio es de 205,2 GB, pero no equivale directamente a VRAM requerida.
- GPU recomendadas: cuatro CMP 170HX para el split TP4 por defecto; en otras tarjetas sm_80 (A100 y similares) es necesario especificar `--card_order` con las cuatro tarjetas en orden PCI.
- Cabe en GPU de consumo: no disponible; el despliegue documentado requiere cuatro GPU sm_80.
- Opciones de despliegue: motor Anemone v0.0.14-beta (`anemone serve --placement=tp4_fitq`), con receta de compilacion, datos y servicio systemd; endpoint compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- RAM del host: las tablas de n-gramas Engram ocupan 195,32 GiB; si no caben en RAM, se leen desde disco y conviene ejecutar `autotune --stage=engram`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-fitq-k3-3.0bpw (este) | no disponible (MoE, 40 capas) | 1.048.576 | FITQ 1.0, 3,0 bpw (expertos) | MIT | Hugging Face, repo de 205,2 GB |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1.048.576 | pesos originales (MXFP4 en MTP) | no disponible | Hugging Face, `deepseek-ai/DeepSeek-V4.1-Flash-1214` |
| DeepSeek-V4.1-Flash-1214-fitq-hybrid-3.0bpw | no disponible | 1.048.576 | FITQ hibrido, anchos mixtos, 6 capas originales | no disponible | Hugging Face, `anoane/...-fitq-hybrid-3.0bpw` |

## Limitaciones y advertencias

- El split TP4_FITQ es R&D, opt-in y lossy: la recodificacion a 3,0 bpw introduce perdida de calidad frente a los pesos originales.
- Solo texto: el split TP4_FITQ no sirve imagenes; para vision hay que usar el despliegue PP5.
- Las claves de demostracion incluidas en el zip (`demo-pi`, `demo-dsh`, `demo-alice`, `demo-bob`) son publicas para cualquiera que tenga el zip; deben sustituirse antes de exponer el endpoint fuera de loopback.
- El repositorio no es un modelo autonomo: requiere los pesos originales empaquetados (`original.anemone`, en tres partes) y `tokenizer.bin` del repositorio `anoane/DeepSeek-V4.1-Flash-1214-anemone-pp5`.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamano de pesos ni VRAM a partir de el.
- Si las tablas Engram de 195,32 GiB no caben en RAM del host, el rendimiento depende de lecturas de disco; se recomienda ejecutar `autotune` con el servicio detenido.
- Idiomas soportados y sesgos conocidos: no disponible.
- Riesgo de alucinacion: no documentado en la informacion disponible.
- Licencia MIT declarada en el repositorio; la licencia del modelo base no se indica en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1214-fitq-k3-3.0bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Variante hibrida: https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1214-fitq-hybrid-3.0bpw
- Pesos originales empaquetados y tokenizer: https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1214-anemone-pp5
- Motor Anemone: https://github.com/anoane/anemone
