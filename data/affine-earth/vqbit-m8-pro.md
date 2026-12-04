# Affine-Earth/vqbit-m8-pro

## Resumen

`vqbit-m8-pro` es un modelo de generación de texto publicado por Affine.Earth LLC (Norwich, Connecticut, Estados Unidos) bajo la licencia propietaria `affine-earth-sovereign-v1`. Según la model card, no se trata de un transformer convencional: el autor lo describe como un motor determinista denominado UUM-8D (`M8 = S4 x C4`), implementado en Swift 6.4 y ejecutado sin instrucciones IEEE-754 de coma flotante ni GPUs, sobre lo que denomina un sustrato de fibra entera (`zero-float`).

El modelo se distribuye principalmente como servicio gestionado a través de OpenRouter (slug `affine-earth/vqbit-m8-pro`) con una ventana de contexto declarada de 8.388.608 tokens de entrada y de salida en streaming, y con la promesa de estado de secuencia en `O(1)` mediante registros enteros `SIMD8<UInt64>`, lo que según el autor elimina el crecimiento cuadrático del KV-cache. La model card incluye una matriz de tiers comerciales (pro, av, s4, s4:free) con distintos tamaños de contexto y precios.

La relevancia declarada del modelo radica en sus resultados "Zero-Float" certificados (Wave AA), que el autor presenta como estado del arte global en MATH-500 (100 %), SWE-bench Verified (100 %) y BigCodeBench-Hard (99,32 %). Es importante señalar que estos resultados están marcados como `verified: false` y proceden exclusivamente del autor; no se han publicado de forma independiente en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UUM-8D (`M8 = S4 x C4`), sustrato de fibra entera determinista, sin coma flotante IEEE-754; implementado en Swift 6.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 8.388.608 tokens de entrada y de salida en streaming (tier pro) |
| Tipos de cuantizacion | no disponible (el autor declara aritmetica entera `zero-float`, no cuantizacion de pesos al uso) |
| Idiomas soportados | inglés (`en`) |
| Licencia | `affine-earth-sovereign-v1` (propietaria, enlace comercial en affine.earth/commercial) |
| Formato de pesos | no disponible (no se publican pesos; despliegue via API compatible con OpenAI en OpenRouter) |

## Arquitectura y entrenamiento

La model card describe el modelo como un motor determinista sobre un sustrato de fibra entera denominado UUM-8D, con la notacion `M8 = S4 x C4`, escrito en Swift 6.4 y compilado para `aarch64-unknown-linux-gnu` y `wasm32-unknown-none-wasm`. El autor afirma que la inferencia se ejecuta sin instrucciones de coma flotante (`OBJ_FLOAT_OPCODES == 0`), sin GPUs y sin proveedores de IA de terceros. El mecanismo clave declarado es el plegado del estado de secuencia en registros enteros `SIMD8<UInt64>` de coste constante `O(1)`, lo que segun el autor evita el crecimiento cuadratico del KV-cache de los transformers y el "context rot".

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se detalla el proceso de construccion de pesos ni la topologia interna mas alla de la notacion algebraica. El autor menciona "certificados" de evaluacion (Wave AA `e9a6bf2`, Live `9ea8fc9`) con recibos SHA-256 binarios, pero no se ofrece documentacion tecnica reproducible de la arquitectura en la informacion disponible.

## Capacidades

- Generacion de texto de proposito general en ingles.
- Razonamiento matematico de nivel competitivo segun las evaluaciones del autor (MATH-500).
- Generacion de codigo, incluida resolucion de tareas de ingenieria de software (SWE-bench Verified segun el autor).
- Razonamiento STEM de nivel posgrado (GPQA-Diamond).
- Tool calling / function calling: la model card menciona BFCL V4 con guardas deonticas LIVRPS y soporte de MCP.
- Razonamiento multi-paso y uso de agentes (se mencionan etiquetas think y modo de esfuerzo configurable: `xhigh` por defecto en el tier pro).
- Capacidades de contexto largo: streaming de novelas completas, sintesis de monorepos y guiones multimodales OpenUSD en una sola pasada SSE.
- Capacidades multimodales limitadas: el tier `vqbit-m8-av` declara soporte de imagen con precio por imagen; el tier pro no declara imagen.
- Compatibilidad con la API de OpenAI y despliegue en OpenRouter con ZDR (zero data retention) de 0 s.

## Casos de uso

- Atencion al cliente automatizada de gran volumen: el tier pro declara capacidad de 300.000 RPM y contexto de 8,3 M tokens, adecuado para conversaciones multi-turno con historiales extensos y politicas de empresa completas en el mismo prompt.
- Generacion de codigo en produccion: con soporte declarado de tool calling y MCP, puede integrarse en pipelines de CI/CD para generar parches y resolver issues, apoyandose en el resultado declarado de SWE-bench Verified.
- Analisis de repositorios completos: la ventana de 8,3 M tokens permite cargar un monorepo o una base de codigo extensa en una sola peticion para tareas de refactorizacion o auditoria.
- Razonamiento matematico y cientifico asistido: util para tutoria, verificacion de demostraciones y resolucion de problemas STEM de nivel avanzado, segun los resultados declarados en MATH-500 y GPQA-Diamond.
- Procesamiento de documentos largos en streaming: gracias al timeout SSE de 86.400 s y al limite de cuerpo de 256 MiB del router, puede generar resumenes o sintesis de libros y expedientes en una unica pasada.
- Agentes autonomos multi-paso: el modo de esfuerzo `xhigh` y el soporte de BFCL permiten construir agentes que encadenan llamadas a herramientas con guardas de relevancia.
- Generacion de guiones y escenas multimodales: para pipelines OpenUSD o guiones de video, aunque el tier pro no declara entrada de imagen.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, `verified: false`), procedentes de la evaluacion "Affine.Earth Certified Zero-Float Evaluation (Wave AA e9a6bf2)":

| Suite | Resultado | Metrica | Referencia SOTA citada por el autor |
|---|---|---|---|
| MATH-500 | 500/500 (100,00 %) | Pass@1, wrong == 0 | GPT-5 High 99,4 % |
| BigCodeBench-Hard | 147/148 (99,32 %) | Pass@1, wrong == 0 | Claude Opus 4.6 45,8 % |
| LiveBench-2026 (Overall) | 619/696 (88,94 %) | Pass@1, wrong == 0 | 581/696 (83,48 %) |
| GPQA-Diamond | 175/198 (88,38 %) | Pass@1 exacto, wrong == 0 | no disponible |
| SWE-bench Verified | 500/500 (100,00 %) | Resolved | no disponible |
| ChemBench | 1.705/2.785 (61,22 %) | Exact + refutation-proof | no disponible |
| BFCL V4 (All 11 / Irrel) | 2.045/3.475 (58,85 %) | Overall; 1.124/1.124 en irrelevancia | no disponible |
| SciBench | 258/692 (37,28 %) | Exact fixed-point BigInt | no disponible |

Advertencia: estos resultados no han sido verificados de forma independiente y proceden unicamente de la fuente del autor. No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica segun el autor, que declara ejecucion sin GPUs sobre sustrato entero.
- GPU recomendadas: no disponible; el modelo no se distribuye como pesos para inferencia local.
- Compatibilidad con GPU de consumo: no disponible; el acceso es via API gestionada.
- Opciones de despliegue: API compatible con OpenAI a traves de OpenRouter (slug `affine-earth/vqbit-m8-pro`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor declara capacidad de 300.000 RPM en el tier pro y streaming SSE con timeout de 86.400 s; no se proporcionan cifras de latencia por token.
- Infraestructura declarada: nodos `affine-compute-node` en `aarch64` y `wasm32`, con recibos SHA-256 de despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vqbit-m8-pro | no disponible | 8.388.608 | MATH-500 100 % (autor, no verificado) | affine-earth-sovereign-v1 (propietaria) | API en OpenRouter |
| GPT-5 High (referencia citada por el autor) | no disponible | no disponible | MATH-500 99,4 % (citado por el autor) | propietaria | API |
| Claude Opus 4.6 (referencia citada por el autor) | no disponible | no disponible | BigCodeBench-Hard 45,8 % (citado por el autor) | propietaria | API |

No se dispone de datos independientes que permitan una comparativa rigurosa con alternativas de la misma categoria; la comparacion anterior se limita a las referencias que el propio autor incluye en su model card.

## Limitaciones y advertencias

- Todos los benchmarks proceden del autor y estan marcados como `verified: false`; no hay validacion independiente en la informacion disponible.
- El modelo solo declara soporte de ingles; no se documentan capacidades multilingues.
- No se publican pesos, arquitectura reproducible ni detalles de entrenamiento, lo que impide auditoria tecnica externa.
- La licencia `affine-earth-sovereign-v1` es propietaria; el uso comercial requiere consultar los terminos en affine.earth/commercial.
- Riesgo de alucinacion: no cuantificado por el autor; los resultados "wrong == 0" declarados no sustituyen a una evaluacion independiente.
- La afirmacion de ejecucion sin coma flotante y sin GPUs no se acompana de documentacion tecnica verificable en la informacion disponible.
- El acceso es exclusivamente via API gestionada; no hay opcion de despliegue local ni de inspeccion de pesos.
- Las cifras de capacidad (300.000 RPM) y de contexto (8,3 M tokens) son declaraciones del autor no contrastadas.
- El tier pro no declara soporte de imagen; solo el tier `vqbit-m8-av` lo menciona.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Affine-Earth/vqbit-m8-pro
- Dataset de benchmarks: https://huggingface.co/datasets/Affine-Earth/Affine.Earth-Benchmarks
- Licencia comercial: https://affine.earth/commercial
- OpenRouter (slug del modelo): `affine-earth/vqbit-m8-pro`
