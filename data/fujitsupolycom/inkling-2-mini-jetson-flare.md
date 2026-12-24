# FujitsuPolycom/Inkling-2-Mini-Jetson-Flare

## Resumen

Inkling-2-Mini-Jetson-Flare es una cuantizacion y empaquetado especifico para hardware del modelo multimodal thinkingmachines/Inkling-2-Mini, publicado por FujitsuPolycom. Se trata de un nucleo transformer MoE con atencion en bucle (looped-transformer) que procesa vision y texto, preparado para ejecutarse de forma nativa en una NVIDIA Jetson Orin Nano de 8 GB (arquitectura Orin, SM87 / ga10b) mediante el runtime `flare`, sin dependencias de Python ni PyTorch en tiempo de ejecucion.

El paquete aplica cuantizacion ternaria FWHT-128 a los expertos MoE, bloques `block_ptq1_0`, atencion, vision y el modulo MTP DSpark en `Q4_0`, una cache KV paginada sin perdida `K4V8` y una cache de embeddings `Q4_0` en GPU de 16.384 entradas delante de embeddings descargados a NVMe. El repositorio ocupa 7,5 GB y se distribuye bajo licencia Apache 2.0, con tres variantes (ga10b, c2 y text-only) que comparten pesos mediante deduplicacion Xet/LFS.

Su relevancia radica en que demuestra inferencia multimodal con decodificacion especulativa y contexto efectivo de decenas de miles de tokens (hasta 53.0K en la variante ga10b con `--memory-limit 0.95`) en un dispositivo de borde de 8 GB de memoria unificada, un escenario historicamente limitado a modelos mucho mas pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion en bucle (looped-transformer), multimodal vision + texto; modulo MTP DSpark para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 53.0K tokens en `ga10b` (37.1K en `c2`, 66.9K en `text-only`) con `--memory-limit 0.95` y `#1272`; con `flare` stock, 24.2K / 27.1K / 44.2K respectivamente |
| Tipos de cuantizacion | Expertos MoE ternarios FWHT-128 (QAD), `block_ptq1_0`; atencion, vision y DSpark MTP en `Q4_0`; cache KV paginada `K4V8`; cache de embeddings en `Q4_0` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos empaquetados para el runtime `flare` (variantes `ga10b`, `c2`, `text-only`); no disponible el listado de formatos estandar (safetensors, GGUF) |
| Modelo base | thinkingmachines/Inkling-2-Mini (revision `c9d028302cd0f035fdf8e7e91f089a4ce94d2195`) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 7,5 GB (~6,4 GiB de descarga) |
| Hardware objetivo | NVIDIA Jetson Orin Nano 8 GB (SM87 / ga10b); compatible con AGX Orin 32/64 GB en JetPack stock |
| Runtime | CLI `flare` stock (commit `651d2b764989` o posterior) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con mezcla de expertos y atencion en bucle: el mismo bloque se reutiliza en varias iteraciones para aumentar la profundidad efectiva sin incrementar el numero de parametros almacenados. El empaquetado de FujitsuPolycom mantiene esa estructura y aplica compresion agresiva: los expertos MoE se cuantizan a ternario mediante QAD con transformada FWHT-128, mientras que la atencion, la torre de vision y el modulo MTP DSpark se mantienen en `Q4_0` para preservar calidad. La cache KV usa un esquema `K4V8` paginado que no degrada la precision de las claves.

La innovacion principal del paquete es la combinacion de decodificacion especulativa DSpark con MTP (multi-token prediction) bajo un presupuesto de memoria muy ajustado en la Jetson. Se incluye una cache de embeddings `Q4_0` de 16.384 entradas en GPU que reduce entre un 70 % y un 91 % las lecturas de NVMe, y soporte para `tailskip` con longitud minima 2. No hay informacion en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento estructurado: el servidor expone `TMLv0` con razonamiento controlado mediante el parametro `reasoning_effort`.
- Entrada multimodal de vision: acepta imagenes PNG, JPEG y WebP como data-URI, hasta 4.096 parches y 4 imagenes por peticion en `ga10b` y `c2`.
- Llamada a funciones y herramientas: soporta OpenAI tool calling y reutilizacion de prefijo en conversaciones multi-turno.
- Modo de concurrencia: la variante `c2` atiende dos peticiones simultaneas en vision y texto; `ga10b` y `text-only` son de concurrencia 1.
- Capacidad de contexto largo: supera la prueba de aguja en un pajar (NIAH) hasta 33,6K tokens en `ga10b`, 25,1K en `c2` y 49,6K en `text-only`.
- Servidor compatible con la API de OpenAI: streaming SSE, cache de prefijo, y modelo servido bajo el nombre `Inkling-2-Mini`.
- Reconocimiento de texto en imagenes (OCR): 4 de 4 aciertos en ~915 ms segun la model card.
- Capacidad de decodificacion especulativa configurable con distinto numero de tokens borrador (`D=3` en `ga10b`, `D=5` en `text-only`).

## Casos de uso

- Atencion al cliente en dispositivo: el servidor compatible con OpenAI permite desplegar un asistente multi-turno en local con contexto efectivo de hasta 53.0K tokens, manteniendo las conversaciones dentro del dispositivo y sin coste de nube.
- Inspeccion visual en fabrica: vision + texto con hasta 4 imagenes por peticion y 4.096 parches permite clasificar o describir componentes en linea de produccion; las 6,24 GiB de huella encajan en una Jetson Orin Nano montada junto a la camara.
- Extraccion de datos de documentos: OCR con 4/4 de acierto en ~915 ms y NIAH hasta 33,6K tokens lo hacen apto para digitalizar formularios o albaranes con tablas largas.
- Asistente de campo offline: la variante `text-only` con contexto de 66,9K tokens y 44,8 tok/s de decode sirve para consulta de manuales tecnicos o guias extensas sin conexion en vehiculos o equipos moviles.
- Agente con tool calling en robótica de borde: soporte de function calling y decodificacion especulativa con latencia de 46,3 tok/s permiten ejecutar agentes multi-paso que invocan APIs locales (control de motores, lectura de sensores) en el propio robot.
- Preprocesado en gateway de borde: dos flujos concurrentes en `c2` con 67,7 tok/s agregados permiten filtrar, resumir o enrutar peticiones antes de enviarlas a un modelo mayor en la nube.
- Prototipado de bajo consumo: 19,3-20,7 W medios medidos en `VDD_IN` facilitan el despliegue en instalaciones con presupuesto energético reducido donde no hay GPU de centro de datos.

## Benchmarks y rendimiento

| Variante | Prefill en frio (2K / 8K / 16K) | Decode en caliente | Contexto maximo KV | NIAH | OCR |
|---|---|---|---|---|---|
| `ga10b` (C=1, vision + texto) | 753 / 795 / 761 tok/s | 46,3 tok/s (pico 56) | 53,0K tokens | 33,6K PASS | 4/4 (915 ms) |
| `c2` (C=2, vision + texto) | 765 / 794 / 765 tok/s | 46,8 tok/s (C=1) / 67,7 tok/s (C=2) | 37,1K tokens | 25,1K PASS | 4/4 (903 ms) |
| `text-only` (C=1) | 767 / 793 / 762 tok/s | 44,8 tok/s (pico 49) | 66,9K tokens | 49,6K PASS | no aplica |

Medido en Jetson Orin Nano Super 8 GB (SM87, 8 SMs), cuantizacion con chunk de prefill de 2.048 tokens, `cached_tokens=0` en prefill en frio, decodificacion en caliente sobre 14 prompts con `T=1.0` y 0 bloqueos de NVMe. La capacidad maxima de KV corresponde a `--memory-limit 0.95` con recorte de heap `#1272`. No se han publicado resultados de benchmarks en la informacion disponible sobre MMLU, HumanEval, GSM8K u otros.

Capacidades de KV por nivel de memoria (`flare` stock / `#1272 -400M` / `#1272 -150M` / `#1272 0.95`):

| Variante | Stock | `-400M` | `-150M` o `-100M` | `0.95` |
|---|---|---|---|---|
| `ga10b` | 24,2K | 19,6K | 43,0K | 53,0K |
| `c2` | 27,1K | 11,4K | 29,4K | 37,1K |
| `text-only` | 44,2K | 36,0K | 64,1K | 66,9K |

## Requisitos de hardware

- VRAM/unified RAM estimada: 6,24 GiB en `ga10b` y `c2`, 6,04 GiB en `text-only`. La model card recomienda la imagen `local-inference-lab/jetson-orin-slim` para disponer de 7.940 MiB completos.
- GPU soportadas: NVIDIA Jetson Orin Nano 8 GB (SM87 / ga10b) como objetivo principal; AGX Orin de 32 y 64 GB funciona con JetPack stock.
- No cabe en GPU de consumo de sobremesa estandar: los pesos estan empaquetados para el runtime `flare` en Tegra/Orin, no para CUDA de escritorio.
- Almacenamiento: NVMe local obligatorio (~6,4 GiB de descarga); se desaconsejan microSD y recursos de red por el offload de embeddings a disco.
- Despliegue: CLI `flare` (`flare run FujitsuPolycom/Inkling-2-Mini-Jetson-Flare@ga10b ...`), exportable mediante `ignition export`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode 46,3 tok/s en `ga10b` (pico 56), 67,7 tok/s agregados con concurrencia 2 en `c2` y 44,8 tok/s en `text-only`. Prefill en torno a 795 tok/s a 8K.
- Consumo: 19,3-19,4 W medios en prefill y 20,6-20,7 W en decode en perfil `MAXN_SUPER`; arranque en frio de 8,0-8,6 s.
- Ajustes recomendados: pasar `@ga10b` de forma explicita hasta que llegue la autodeteccion Tegra NVML, vaciar caches de pagina antes del arranque y usar `--embedding-table-storage disk --embedding-table-cache-size 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ejecucion en Orin Nano 8 GB | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Jetson-Flare | no disponible | 53,0K (`ga10b`) | Apache 2.0 | Si, mediante `flare` | Cuantizacion ternaria MoE + DSpark, 795 tok/s prefill |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Apache 2.0 | No especificada | Requiere stack de inferencia general; el paquete Flare esta optimizado para Orin |
| Otros modelos ligeros en Orin (p. ej., cuantizaciones GGUF de 3-7B) | no disponible en la busqueda | no disponible | variable | Si, con llama.cpp | Habitualmente solo texto; sin vision integrada ni MTP especulativo en el propio paquete |

No hay datos de benchmarks comunes entre estas alternativas, por lo que la comparacion de rendimiento no esta disponible.

## Limitaciones y advertencias

- La documentacion no detalla el numero de parametros ni los datos de entrenamiento; a efectos tecnicos, eso impide dimensionar el coste de fine-tuning y la calidad intrinseca frente a otros MoE de tama en^{\circ} similar.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K), solo pruebas propias del paquete (NIAH y OCR). La calidad en razonamiento o codigo no es verificable con los datos disponibles.
- El uso en produccion exige gestionar explicitamente la memoria: con `flare` stock, el contexto efectivo en `ga10b` baja a 24,2K tokens frente a los 53,0K con `--memory-limit 0.95` y el recorte de heap `#1272`. Sin el commit adecuado del runtime, el maximo de KV se reduce entre un 55 % y un 60 %.
- Riesgo de alucinacion presente como en cualquier modelo generativo; los resultados NIAH solo garantizan recuperacion de informacion, no veracidad.
- La variante `c2` reduce el contexto maximo (37,1K en NVMe, 25,1K NIAH) al servir dos peticiones simultaneas y usa `D=3` en lugar de `D=5` para el modulo borrador.
- No se especifican idiomas soportados; la evaluacion multilingue no esta documentada en la model card.
- Requiere pasar `@ga10b` de forma explicita porque la autodeteccion NVML en Tegra no esta aun en el `flare` stock; la falta del flag puede provocar arranques fallidos.
- El offload de embeddings a disco depende de NVMe local; en microSD o recursos de red puede degradar seriamente el rendimiento o fallar.
- Licencia Apache 2.0: sin restricciones de uso comercial, pero las condiciones del modelo base deben verificarse en su propia model card.
- El repositorio tiene 0 descargas y 0 likes en el momento del analisis, creado el 20-12-2026: no existe validacion comunitaria independiente sobre este empaquetado concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FujitsuPolycom/Inkling-2-Mini-Jetson-Flare
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revision del modelo base: `c9d028302cd0f035fdf8e7e91f089a4ce94d2195`
- `publisher.json` en la rama `main` del repositorio
- Imagen recomendada (referenciada en la model card): `local-inference-lab/jetson-orin-slim`
- Cualquier otro enlace (paper, blog o demo) no disponible en la informacion proporcionada.
