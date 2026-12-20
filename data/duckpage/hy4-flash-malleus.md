# duckpage/hy4-flash-malleus

## Resumen

`duckpage/hy4-flash-malleus` es una conversion cuantizada a 4 bits del modelo multimodal `tencent/Hy4-flash`, empaquetada en el formato MLS4 del motor de inferencia Malleus, desarrollado por duckpage y orientado especificamente a APUs AMD RDNA 3.5 (gfx1150 / gfx1151). El modelo acepta entrada de texto e imagen y conserva la ventana de contexto nativa de 1 millon de tokens del modelo base, con una columna vertebral de texto de 42 capas, un tower de vision en bf16 y un draft model DFly2 de 5 capas para decodificacion especulativa.

La relevancia de esta ficha radica en que demuestra que un modelo MoE multimodal de gran tamano puede servirse en hardware de consumo AMD (APU con memoria unificada) mediante una combinacion de cuantizacion GPTQ calibrada en espacio rotado, lectura por filas de la tabla Engram (32 GB) desde el page cache en lugar de cargarla en dispositivo, y decodificacion especulativa verificada. El archivo pesa 115,50 GB en disco y el repo 93,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion latente (MLA), expertos compartidos, capa densa y tabla Engram; tower de vision ViT en bf16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MLS4 (4 bits, GPTQ calibrado en 542/611 tensores); round-to-nearest en proyecciones Engram y draft DFly2 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (Tencent Hy License 1.0, Apache-2.0 con terminos adicionales de MaaS) |
| Formato de pesos | MLS4 (formato propio de Malleus) |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4-flash` es un MoE multimodal con atencion latente (MLA), expertos compartidos y una capa densa, mas una tabla Engram de 32 GB que actua como memoria de recuperacion por filas. La conversion a MLS4 mantiene una unica copia de pesos de 115,50 GB que incluye el backbone de texto de 42 capas, el tower de vision bf16 y el draft DFly2 de 5 capas. La cuantizacion GPTQ se aplico en espacio rotado sobre 542 de los 611 tensores MLS4 (MLA, MoE latente, expertos compartidos, capa densa y proyecciones value/key de Engram); las proyecciones Engram y el draft DFly2 permanecen en round-to-nearest porque una pasada GPTQ sobre Engram degradaba el recall en contexto largo.

La decodificacion especulativa con DFly2 (`malleus spec-exact`) garantiza que cada fila verificada y cada token confirmado sean bit-identicos al paso serial. El modelo razona por defecto mediante etiquetas think; para respuestas directas se envia `chat_template_kwargs: {"enable_thinking": false}`.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto (etiquetas think).
- Entrada de imagen a traves del tower de vision bf16 y del endpoint de chat compatible con OpenAI.
- Contexto largo verificado hasta 1.037.046 tokens en pruebas needle a profundidad 0.5.
- Decodificacion especulativa con draft DFly2 de 5 capas.
- Servidor compatible con OpenAI (`/v1/chat/completions`, `/v1/models`, `/health`) en el puerto 8090.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; solo se menciona prosa en italiano en las pruebas de velocidad.

## Casos de uso

- Analisis de documentos extensos: el modelo recupera hechos plantados hasta 1.037.046 tokens, por lo que puede procesar contratos, expedientes o libros completos en una sola pasada sin chunking.
- Asistente multimodal local en APU AMD: con entrada de imagen y texto via endpoint compatible con OpenAI, se puede desplegar en un equipo gfx1151 sin GPU dedicada.
- Generacion de codigo asistida con decodificacion especulativa: DFly2 `--spec 5` alcanza ~27,9 tok/s en codigo frente a ~20,6 tok/s en modo serial, adecuado para autocompletado interactivo.
- Procesamiento de imagenes con contexto largo: combinar capturas o escaneos con un historial de 1M tokens permite tareas de auditoria visual sobre corpus documentales.
- Servicio de chat con razonamiento controlado: el modo think por defecto y su desactivacion por peticion permiten alternar entre respuestas razonadas y directas en el mismo despliegue.
- Investigacion sobre cuantizacion 4 bits en MoE: el archivo sirve como referencia reproducible de GPTQ calibrado en espacio rotado con metricas KL frente a round-to-nearest.

## Benchmarks y rendimiento

Calidad frente a golden bf16 de 21 prompts (`duckpage/malleus-golden`), mismo archivo, gfx1151:

| Metrica | Sin calibrar | Este archivo |
|---|---|---|
| Top-1 ultimo token | 13/21 | 17/21 |
| Argmax en todas las posiciones | 82,10 % | 87,28 % |
| Peor KL | 4,05 | 1,79 |

Rendimiento en gfx1151 (`bench --depth`, `--chunk 8192 --decode 16`):

| Metrica | Valor |
|---|---|
| pp8192 | 396-408 tok/s |
| tg16 | 18,2-18,6 tok/s (plano hasta 131k) |
| Prefill a 1M | ~292-310 tok/s |
| DFly2 `--spec 5` en codigo | ~27,9 tok/s |
| DFly2 `--spec 5` en prosa italiana | ~22,3 tok/s |
| Serial de referencia | ~20,6 tok/s |

Recall needle a profundidad 0.5: 46k, 180k, 305k, 355k, 802k y 1.037.046 tokens, todos recuperados. El peor KL de este archivo (1,79) sigue lejos del de Qwen3.8-Flash-Next (0,225); el autor no reclama paridad.

## Requisitos de hardware

- VRAM/memoria unificada: el archivo ocupa 115,50 GB en disco; el estado de sesion a 1M tokens requiere ~18,4 GiB adicionales.
- GPU objetivo: APUs AMD RDNA 3.5 gfx1150 / gfx1151; no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en consumer GPU dedicada: no disponible; el diseno apunta a memoria unificada de APU.
- Despliegue: motor Malleus (`malleus serve`), con pre-flight que comprueba pesos, estado y working set; API OpenAI-compatible en el puerto 8090.
- Latencia y throughput: ver tabla de benchmarks; el watchdog de peticiones se eleva a 2 h para el contexto de 1M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| duckpage/hy4-flash-malleus | no disponible (base MoE) | 1M | MLS4 4 bits | tencent-hy-license | AMD RDNA 3.5 gfx1150/1151 |
| tencent/Hy4-flash | no disponible | 1M | bf16 (original) | Tencent Hy License 1.0 | GPU generica |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de la referencia a Qwen3.8-Flash-Next por su peor KL (0,225) citada en la model card; el resto de datos comparativos no esta disponible.

## Limitaciones y advertencias

- La calidad cuantizada no alcanza paridad con bf16: peor KL de 1,79 frente a 0,225 del modelo de referencia citado; el autor lo declara explicitamente como mejora sobre round-to-nearest, no como paridad.
- Las proyecciones Engram y el draft DFly2 no estan calibradas con GPTQ, lo que puede afectar al recall en contexto muy largo.
- El modelo razona por defecto (etiquetas think); sin desactivarlo, las respuestas incluyen trazas de razonamiento.
- Licencia Tencent Hy License 1.0 con terminos adicionales de MaaS: es necesario revisar `LICENSE` y `NOTICE` del modelo base antes de uso comercial.
- Dependencia exclusiva del motor Malleus y del formato MLS4; no hay pesos GGUF ni safetensors en este repo.
- Hardware restringido a APUs AMD RDNA 3.5; no se documenta funcionamiento en otras GPU.
- Idiomas soportados no disponibles; no hay evaluacion multilingue publicada.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- El contexto de 1M exige ~18,4 GiB de estado y un watchdog de 2 h, lo que limita el despliegue en entornos con memoria ajustada.

## Enlaces

- Hugging Face: https://huggingface.co/duckpage/hy4-flash-malleus
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Motor Malleus: https://github.com/duckpage/malleus
- Golden de evaluacion: https://huggingface.co/duckpage/malleus-golden
