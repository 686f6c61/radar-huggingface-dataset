# local-inference-lab/ERNIE-5.5-Flash-Preview-FLARE

## Resumen

ERNIE-5.5-Flash-Preview-FLARE es un paquete de inferencia empaquetado y firmado para el runtime nativo Flare de NVIDIA, construido a partir del checkpoint `baidu/ERNIE-5.5-Flash-Preview` (revision `ace1100dcde7bf4eb06add6ae11ce4f43a11ddfe`) bajo licencia Apache-2.0. No es un modelo nuevo ni un fine-tune: es una redistribucion optimizada del checkpoint original preparada por `local-inference-lab` para servir en dos GPU mediante tensor parallelism (TP2).

El checkpoint base es un transformer hibrido de 43 capas que combina 37 capas de atencion comprimida hibrida (VHA) con 6 capas de atencion dispersa MQA-DSA, con una anchura oculta de 4.096, 64 cabezas de atencion y una ventana de contexto de 1.048.576 tokens. El bloque MoE enruta 512 expertos SiTU mas 1 experto compartido con routing sigmoide top-10 por caracteristicas divididas, y el vocabulario es de 201.216 entradas.

La relevancia practica del paquete esta en el formato: solo Flare puede cargarlo. Transformers, vLLM, SGLang y llama.cpp no pueden leer este formato, de modo que el repositorio sirve exclusivamente para despliegues locales sobre DGX o sistemas GPU con el runtime Flare, con verificacion de firma del publicador antes de cargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 37 capas Hybrid Compressed Attention (VHA) + 6 capas MQA-DSA sparse attention |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 512 expertos enrutados + 1 compartido, top-10) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (escalas de expertos comprimidas sin perdida CSF), FP8 (pesos de transicion Markov), NVFP4 (cabezas del draft) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete Flare firmado: `model.safetensors` como primario de metadatos, ficheros companion direccionados por contenido y `publisher.json`; ~167 GB (156 GiB) por revision |
| Anchura oculta | 4.096 |
| Cabezas de atencion | 64 |
| Vocabulario | 201.216 entradas |
| Revision de pesos base | `ace1100dcde7bf4eb06add6ae11ce4f43a11ddfe` |
| Plataforma | Linux x86-64, 2x RTX PRO 6000 Blackwell 96 GB (SM120) en un solo host |
| Huella por GPU | 78,87 GiB/GPU fijo (C16) |
| Pool de cache | 29,1 GiB totales (14,56 GiB/GPU) = 2.494.336 tokens KV logicos y 426 snapshots de estado compartido |

## Arquitectura y entrenamiento

El checkpoint base emplea una arquitectura hibrida que alterna dos mecanismos de atencion: 37 capas de Hybrid Compressed Attention (VHA) y 6 capas de atencion dispersa MQA-DSA. Sobre esa columna vertebral se situa un bloque MoE con 512 expertos SiTU enrutados mas un experto compartido, con routing sigmoide top-10 sobre caracteristicas divididas. El modelo incorpora calibracion de logits MultiMax y un borrador especulativo DSpark empaquetado con tamano de bloque 7, lo que permite decodificacion especulativa sin un modelo draft externo.

El paquete FLARE no entrena el modelo: prepara el checkpoint para la plataforma `gb202` manteniendo escalas MXFP4 de expertos comprimidas sin perdida en formato CSF, pesos de transicion Markov en FP8, pesos NVFP4 para la cabeza del draft y prefill con DMA PCIe particionado por filas para 2 GPU SM120 de 96 GB. El modelo base no publica en esta informacion datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de hasta 1.048.576 tokens por peticion.
- Modo de razonamiento con etiquetas think: el runtime extrae el razonamiento de las etiquetas `ernie:think` del modelo.
- Tool calling mediante XML con etiquetas `ernie:tool_call`, expuesto a traves de la API compatible con OpenAI bajo el nombre de modelo `ERNIE-5.5-Flash-Preview`.
- Decodificacion especulativa integrada con el borrador DSpark (bloque de 7) para reducir latencia de generacion.
- Servicio tensor-parallel TP2 en un host o entre hosts mediante Orbit.
- Verificacion de firma del publicador antes de cargar los pesos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat de contexto muy largo: con 1.048.576 tokens de ventana y 2.494.336 tokens KV logicos en cache, el modelo puede mantener conversaciones o procesar documentos completos (contratos, expedientes, bases de codigo) sin truncar, algo inviable en modelos de contexto estandar.
- Analisis de repositorios completos: el contexto de un millon de tokens permite cargar arboles de codigo enteros y hacer preguntas de arquitectura o refactorizacion sobre el conjunto, no solo sobre ficheros aislados.
- Agentes con tool calling: el soporte nativo de `ernie:tool_call` en XML y la API compatible con OpenAI permiten integrar el modelo como planificador en pipelines de agentes que invocan funciones externas y encadenan varios pasos.
- Razonamiento con traza auditable: la extraccion de etiquetas think separa el razonamiento interno de la respuesta final, util en entornos donde se necesita registrar o revisar el proceso de decision.
- Despliegue local en DGX o estacion de trabajo con 2 GPU: para equipos que deben mantener los datos en instalaciones propias, el paquete firmado evita compilacion en tiempo de ejecucion y reduce el riesgo de pesos manipulados.
- Evaluacion de latencia en produccion: la decodificacion especulativa DSpark y los grafos de ejecucion capturados permiten servir con latencia baja y estable en hardware SM120, adecuado para cargas interactivas.
- Procesamiento por lotes de documentos largos: el prefill con DMA PCIe particionado por filas y el pool de cache de 426 snapshots de estado compartido facilitan reutilizar prefijos comunes en tareas de resumen o extraccion masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 78,87 GiB por GPU en configuracion TP2 sobre SM120, con huella fija; el paquete completo ocupa ~167 GB (156 GiB).
- GPU recomendadas: 2x NVIDIA RTX PRO 6000 Blackwell 96 GB (SM120) en un mismo host Linux x86-64. Es el unico perfil de plataforma publicado (`gb202`).
- GPU de consumo: no cabe en GPU consumer; el requisito minimo documentado es de dos aceleradores de 96 GB.
- Opciones de despliegue: exclusivamente el runtime Flare de NVIDIA (contenedor `ghcr.io/local-inference-lab/flare:release` o binario `flare` instalado desde el repositorio APT firmado). Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- Requisito de version: build de Flare que incluya NVIDIA/hyperflare-inference PR #500 (parser XML de tool/think de ERNIE), mas PR #498 y #499 para reconstruccion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-FLARE | no disponible (MoE 512+1 expertos) | 1.048.576 | Paquete Flare firmado, solo runtime Flare | Apache-2.0 | Hugging Face, revision `gb202` |
| baidu/ERNIE-5.5-Flash-Preview | no disponible | 1.048.576 | Checkpoint original (formato estandar) | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de terceros no esta disponible en la informacion proporcionada. La diferencia clave frente al checkpoint base es el formato: FLARE anade pesos preparados por plataforma, kernels compilados, grafos de ejecucion capturados y firma, a cambio de perder portabilidad fuera de Flare.

## Limitaciones y advertencias

- El formato es propietario del runtime Flare: no se puede cargar en Transformers, vLLM, SGLang ni llama.cpp, lo que bloquea su uso en la mayoria de stacks de inferencia habituales.
- Requiere hardware muy especifico: 2x RTX PRO 6000 Blackwell 96 GB (SM120). No hay revisiones publicadas para otras plataformas.
- Requiere un build concreto de Flare (PR #500 y, para reconstruccion, #498 y #499); versiones anteriores no soportan el parser XML de tool/think de ERNIE.
- Los ficheros del paquete deben mantenerse juntos con sus nombres originales: renombrar o mezclar ficheros entre revisiones invalida la verificacion de firma.
- El repositorio tiene 0 descargas y 5 likes en el momento de la consulta, sin historial de uso publicado; no hay evidencia de despliegues en produccion.
- No hay datos publicados de benchmarks, parametros totales ni activos, idiomas soportados ni sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; debe medirse antes de uso en produccion.
- La licencia Apache-2.0 del checkpoint base permite uso comercial, pero el paquete exige aceptar tanto al publicador como la licencia del modelo durante la carga.
- El contexto de 1.048.576 tokens es el maximo por peticion; el pool de cache real (2.494.336 tokens KV logicos) limita cuantas peticiones concurrentes largas se pueden mantener simultaneamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/local-inference-lab/ERNIE-5.5-Flash-Preview-FLARE
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Guia de plataforma `gb202`: https://huggingface.co/local-inference-lab/ERNIE-5.5-Flash-Preview-FLARE/blob/gb202/README.md
- Runtime Flare (NVIDIA): https://github.com/NVIDIA/flare-local-inference
- Repositorio hyperflare-inference: https://github.com/NVIDIA/hyperflare-inference
- PR #500 (parser XML tool/think de ERNIE): https://github.com/NVIDIA/hyperflare-inference/pull/500
- PR #498: https://github.com/NVIDIA/hyperflare-inference/pull/498
- PR #499: https://github.com/NVIDIA/hyperflare-inference/pull/499
- Imagen de contenedor: `ghcr.io/local-inference-lab/flare:release`
