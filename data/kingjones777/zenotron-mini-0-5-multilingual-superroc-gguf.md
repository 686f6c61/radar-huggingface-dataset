# kingjones777/Zenotron-Mini-0.5-Multilingual-SuperRoc-GGUF

## Resumen
Zenotron-Mini-0.5-Multilingual-SuperRoc-GGUF es una cuantizacion GGUF en formato ROCm-FP4 del modelo open-zzrl/Zenotron-Mini-0.5-Multilingual, publicada por el usuario kingjones777. La variante esta optimizada para ejecutarse en el motor de inferencia local Super Roc sobre el chip AMD Strix Halo (Ryzen AI Max+ 395, gfx1151), con soporte de vision a traves de un proyector multimodal BF16 separado (image-text-to-text).

El paquete ofrece un equilibrio de precision y velocidad orientado a GPUs AMD con memoria unificada de gran capacidad (hasta 128 GB en la plataforma medida). Segun la model card, alcanza 1760,7 tok/s de procesamiento de prompt y 158,13 tok/s de generacion (188,72 tok/s con p8k) en Super Roc 0.20.2, con una perplejidad de 7,32 sobre un documento tecnico en ingles de 11K tokens con contexto de 4096.

Su relevancia radica en que demuestra una ruta practica para desplegar modelos multimodales en hardware AMD de consumo mediante cuantizacion de 4 bits mexclando formatos ROCmFP4, Q8_0, Q6_K y FP32, algo poco habitual en el ecosistema GGUF dominado por CUDA. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio indica capas de expertos, atencion, capas recurrentes y expertos compartidos; sugiere arquitectura MoE con componentes recurrentes) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 131.072 tokens (configurado y cargado segun la model card) |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso), Q8_0, Q6_K, FP32 (segun tabla de precision) |
| Idiomas soportados | No disponible (el nombre sugiere multilingue, sin listado oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con shard principal MTP-Q4_0-ROCmFP4 y proyector mmproj BF16) |

Datos adicionales del archivo principal (extraidos de la model card):

| Componente | Formato | Bits por peso | Tamano |
|---|---|---:|---:|
| Expertos, atencion, capas recurrentes, expertos compartidos | ROCmFP4 | 4,25 | 17,86 GB |
| Cabeza drafter integrada | Q8_0 | 8,5 | 0,90 GB |
| Cabeza de salida y embedding de entrada | Q6_K | 6,56 | 0,83 GB |
| Routers, capas recurrentes y drafter | FP32 | 32 | 91 MB |

Bits por peso medios declarados: 4,44 (19,69 GB). Tamano total del repositorio: 20,6 GB.

## Arquitectura y entrenamiento
El repositorio describe el contenido del archivo como una combinacion de expertos, atencion, capas recurrentes, expertos compartidos, routers y una cabeza drafter integrada; esta composicion es compatible con una arquitectura MoE que incorpora capas recurrentes en lugar de atencion pura en todos los niveles, aunque la model card no detalla la arquitectura del modelo base. La presencia de routers seleccionando expertos y de expertos compartidos confirma el uso de mezcla de expertos.

La cuantizacion se ha realizado en fichero GGUF usando una mezcla de formatos: principalmente ROCmFP4 (4,25 bits por peso, un escala cada 32 pesos) para expertos, atencion, capas recurrentes y expertos compartidos, con Q8_0 para el drafter, Q6_K para cabeza de salida y embeddings, y FP32 para routers y capas criticas. Un fichero mmproj en BF16 (0,9 GB) aporta el soporte multimodal. No se detalla informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO; el modelo base fue entrenado y publicado en open-zzrl/Zenotron-Mini-0.5-Multilingual, pero su model card no esta recogida aqui.

La innovacion destacable es la interaccion con Super Roc, motor que admite decodificacion especulativa basada en MTP (multi-token prediction) con drafter integrado y prompt-lookup, logrando 1760,7 tok/s de prompt processing y 158,13 tok/s de generacion (hasta 188,72 tok/s con prompt de 8K). La perplejidad medida es de 7,32 frente a 7,39 del control STRIX_LEAN sin proteccion, lo que indica una degradacion minima por la cuantizacion.

## Capacidades
- Generacion de texto, razonamiento y codigo (la model card reporta velocidad de generacion de codigo de 128,8 tok/s).
- Capacidades multimodales de tipo image-text-to-text mediante el proyector mmproj BF16.
- Modo de pensamiento (thinking) controlable por peticion mediante chat_template_kwargs.enable_thinking; la ejecucion medida usa el modo desactivado.
- Tool calling / function calling: la model card reporta 7/8 en condiciones required y 7/8 en auto.
- Cache de prompt y reutilizacion de contexto: turno 2 con 6961 tokens en cache sobre 6985.
- Ventana de contexto larga de 131.072 tokens cargados.
- Decodificacion especulativa MTP con drafter integrado para acelerar la generacion.
- Compatibilidad con ecosistema Lemonade y Super Roc.
- Multilingue segun el nombre del modelo base; el listado concreto de idiomas no esta disponible.

## Casos de uso
- Asistente local multimodal en escritorio: ejecutar el modelo con el proyector BF16 en un equipo con Ryzen AI Max+ 395 permite describir imagenes, responder preguntas sobre capturas y mantener contexto conversacional de hasta 131K tokens sin salir del ordenador.
- Generacion de codigo en entornos de desarrollo: la combinacion de 128,8 tok/s de generacion de codigo, tool calling (7/8) y ventana de 131K lo hace util para asistentes de IDE que leen archivos de proyecto y proponen parches.
- Automatizacion de agentes locales: con soporte de tool calling y decodificacion especulativa MTP, un agente on-device puede encadenar varias llamadas a herramientas (busqueda en ficheros, ejecucion de scripts, consulta HTTP) con baja latencia en un solo equipo.
- Analisis de documentos tecnicos largos: la perplejidad de 7,32 sobre un documento de 11K tokens y el contexto de 131K permiten resumen y preguntas sobre manuales, informes o contratos extensos en local.
- Prototipado de pipelines image-text-to-text: investigadores pueden usar el modelo con Super Roc como referencia para evaluar tareas VLM en GPUs AMD sin depender de CUDA ni de servicios en la nube.
- Evaluacion de cuantizacion ROCmFP4: dado que la model card reporta comparativa de perplejidad frente a STRIX_LEAN, sirve como banco de pruebas para medir el impacto de tecnicas de cuantizacion de 4 bits en hardware AMD.
- Servicio de chat en local con Lemonade: la integracion documentada con `lemonade chat` permite desplegar un endpoint OpenAI-compatible sobre `127.0.0.1:8080` para aplicaciones internas.

## Benchmarks y rendimiento
La model card reporta metricas de velocidad y perplejidad en Ryzen AI Max+ 395 (128 GB) con Super Roc 0.20.2, ejecucion medida el 2026-11-24:

| Metrica | Valor |
|---|---:|
| Prompt tok/s (p1k) | 1.760,7 |
| Prompt tok/s (p8k) | 1.862,6 |
| Generacion tok/s (p1k) | 158,13 |
| Generacion tok/s (p8k) | 188,72 |
| Generacion de codigo tok/s | 128,8 (media de 1 prompt) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6.961 / 6.985 tokens |
| Contexto cargado | 131.072 tokens |
| Tiempo de carga | 2 s |
| Vision | pass |
| Drafter | mtp |
| Perplejidad (documento tecnico EN, 11K tokens, ctx 4096) | 7,32 (control STRIX_LEAN: 7,39) |

No se han publicado resultados de benchmarks del tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM/ memoria unificada estimada: entorno a 20 GB para el shard principal mas 0,9 GB del proyector mmproj (la model card indica 19,69 GB para el GGUF principal y 0,83-0,90 GB de proyector).
- Hardware de referencia: Ryzen AI Max+ 395 (gfx1151), 128 GB de memoria unificada en Strix Halo.
- GPUs compatibles en modo preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), via AMD Preview 1 de Super Roc.
- GPUs CUDA: no soportadas por el motor Super Roc ni por el formato ROCmFP4; serian necesarias herramientas alternativas (llama.cpp con cuantizacion estandar) o el modelo base en otro formato.
- Encaje en GPU de consumo: la cuantizacion de ~4,44 bits/peso (~20 GB) es demasiado grande para GPUs consumer de 8-16 GB sin offloading parcial en memoria del sistema, que la model card advierte que reduce la velocidad. Funciona en plataformas con memoria unificada grande, como Strix Halo.
- Opciones de despliegue: Super Roc (`superroc serve ...`), Lemonade (configurando `llamacpp.rocm_bin=/opt/superroc/lemonade`), y llama.cpp/ggml subyacente. vLLM, TGI y Ollama no estan documentados para este artefacto.
- Latencia y throughput: los valores medidos figuran en la seccion de benchmarks; la model card no publica datos para GPUs AMD distintas de Strix Halo (solo preview).

## Comparativa con modelos similares
Dado que la informacion proporcionada solo incluye el modelo cooperativo del que deriva (open-zzrl/Zenotron-Mini-0.5-Multilingual) y el control STRIX_LEAN, se presentan las comparativas disponibles:

| Modelo | Formato | Contexto | Rendimiento | Licencia | Notas |
|---|---|---:|---|---|---|
| SuperRoc-GGUF (ROCm-FP4, este repo) | GGUF ROCmFP4 + mmproj BF16 | 131K | Prompt 1760,7 tok/s; gen 158,13-188,72 tok/s; perplejidad 7,32 | Apache 2.0 | Optimizado para Super Roc/Strix Halo |
| STRIX_LEAN (control de la model card) | GGUF, sin proteccion | No disponible | Perplejidad 7,39 | Apache 2.0 (heredada) | Peor perplejidad que la variante cuantizada de este repo |
| open-zzrl/Zenotron-Mini-0.5-Multilingual | Como lo publique el autor (no disponible) | No disponible | No disponible | Apache 2.0 | Modelo base |

No hay datos de comparativas frente a otros modelos de 0,5 B en la informacion disponible.

## Limitaciones y advertencias
- El formato ROCmFP4 no es reconocido por Hugging Face, por lo que la etiqueta automatica del repositorio puede no reflejar los bits por peso reales (la model card indica 4,44 bits/peso reales y una etiqueta distinta por parte del Hub).
- La unicidad del motor: las metricas de velocidad son especificas de Super Roc en Strix Halo; el rendimiento en otras GPUs (RDNA 3, RDNA 3.5, RDNA 4) solo esta en modo preview y sin cifras publicadas.
- Offloading a memoria del sistema penaliza la velocidad cuando la GPU no puede alojar todo el modelo; la model card lo menciona pero no cuantifica el impacto.
- El soporte CUDA no esta documentado; usuarios con GPUs NVIDIA necesitarian convertir a formatos GGUF estandar y perderian el beneficio de ROCmFP4.
- No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) publicados en el repositorio; no se puede validar la calidad del modelo base mas alla de la perplejidad.
- El model card no detalla sesgos, riesgos de alucinacion, ni limitaciones linguisticas concretas para el modelo base; queda pendiente revisar la model card de open-zzrl/Zenotron-Mini-0.5-Multilingual.
- Las capacidades de tool calling reportan 7/8: un 12,5% de fallos en las pruebas, lo que exige validacion en produccion.
- El modo thinking existe (chat_template_kwargs.enable_thinking) pero la ejecucion medida lo desactivaba; su impacto en calidad no esta documentado aqui.
- La licencia Apache 2.0 permite uso comercial, pero el stack de inferencia Super Roc y llama.cpp/ggml deben verificarse por separado (llama.cpp se declara MIT en los creditos; Super Roc no especifica licencia en el extracto).
- El repositorio es una cuantizacion de terceros (kingjones777) sobre un modelo de open-zzrl; la responsabilidad de calidad y actualizaciones recae en el publicador y en la model card original.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kingjones777/Zenotron-Mini-0.5-Multilingual-SuperRoc-GGUF
- Modelo base: https://huggingface.co/open-zzrl/Zenotron-Mini-0.5-Multilingual
- Motor de inferencia Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1 (RDNA 3, RDNA 3.5, RDNA 4): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issue #4 (pruebas en otras GPUs AMD): https://github.com/kingjones30/superroc/issues/4
- Proyecto ROCmFPX (formatos ROCm-FP4): https://github.com/charlie12345/ROCmFPX
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
