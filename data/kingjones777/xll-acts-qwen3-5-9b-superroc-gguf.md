# kingjones777/XLL-Acts-Qwen3.5-9B-SuperRoc-GGUF

## Resumen

XLL-Acts-Qwen3.5-9B-SuperRoc-GGUF es una cuantización GGUF en formato ROCm-FP4 del modelo thurstonpowers/xll-acts-qwen3.5-9b, publicada por el usuario kingjones777 y optimizada para el motor de inferencia local Super Roc sobre el chip AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151). El modelo base es un Qwen3.5 de 9B de parámetros con pipeline image-text-to-text, es decir, capacidad multimodal de visión e imagen, y está orientado a ejecución local en hardware AMD.

El paquete combina una cuantización mixta de 4 y 6 bits con una media de 4,81 bits por peso (5,38 GB) y un proyector multimodal mmproj en BF16 (0,92 GB). El total del repositorio es de 6,3 GB. La motivación principal es habilitar inferencia multimodal con contexto de hasta 131.072 tokens en una APU con memoria unificada, donde una cuantización tradicional Q4_K_M no aprovecharía las instrucciones FP4 específicas de ROCm.

Su relevancia radica en que demuestra la viabilidad de modelos multimodales de 9B con contexto largo en hardware AMD de consumo profesional (Strix Halo), con velocidades medidas de 1899,8 tok/s de prompt processing y 46,92 tok/s de generación. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5; cuantizacion GGUF de tipo transformer con capas recurrentes segun la tabla de precision) |
| Parametros totales | no disponible (el alcance del recuento de parametros no esta verificado; no se infiere del tamano de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (contexto cargado segun las mediciones del autor) |
| Tipos de cuantizacion | ROCmFP4 (4,25-4,5 bits/peso para feed-forward, atencion y capas recurrentes), Q6_K (6,56 bits/peso para output head e input embedding), Q8_0 (8,5 bits/peso para capas recurrentes), FP32 (normas y escalas); media de 4,81 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ROCmFP4, Q6_K, Q8_0, FP32) + mmproj BF16 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base thurstonpowers/xll-acts-qwen3.5-9b mas alla de su nombre (Qwen3.5, 9B de parametros) y su pipeline image-text-to-text. La model card de esta cuantizacion indica que el modelo contiene capas de feed-forward, atencion y capas recurrentes, lo que sugiere una arquitectura hibrida con componentes recurrentes, pero no se especifica el diseno exacto.

Sobre el entrenamiento del modelo base no hay datos disponibles: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion. Lo que si documenta la model card es el proceso de cuantizacion: el autor aplico una cuantizacion imatrix (se observa el sufijo "imatrix" en el archivo) con formatos ROCmFP4, Q6_K, Q8_0 y FP32, optimizada para GPUs AMD. Se reporta una perplejidad de 9,68 en un documento tecnico en ingles de 11.000 tokens con contexto de 4096, frente a 9,49 del Q4_K_M stock del mismo modelo, lo que refleja una perdida marginal de calidad frente a la cuantizacion estandar.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles (idiomas adicionales no confirmados).
- Capacidad multimodal image-text-to-text: procesamiento de imagenes junto con texto mediante el proyector mmproj BF16 (la prueba de vision figura como "pass" en las mediciones del autor).
- Tool calling / function calling: se reporta un acierto de 7/8 en llamadas requeridas y 7/8 en llamadas automaticas.
- Modo de razonamiento ("thinking") activable por peticion mediante chat_template_kwargs.enable_thinking; por defecto desactivado en el comando de ejemplo.
- Contexto largo de hasta 131.072 tokens con cache de prompt (se midio un reuso de 6961 de 6985 tokens en el segundo turno).
- Generacion de codigo (medida especifica de 41,6 tok/s en prompts de codigo).
- Prompt lookup y decodificacion con drafter desactivado por defecto.

## Casos de uso

- Asistente de programacion local en Strix Halo: el modelo soporta tool calling y generacion de codigo a 41,6 tok/s, lo que permite integrarlo en entornos de desarrollo sin conexion a la nube sobre una APU con 128 GB de memoria unificada.
- Analisis de documentos tecnicos extensos: con 131.072 tokens de contexto y una perplejidad de 9,68 en documentos tecnicos, puede resumir, responder preguntas o extraer informacion de manuales y especificaciones largas en una sola pasada.
- Procesamiento de imagenes con descripcion textual: el pipeline image-text-to-text con proyector mmproj BF16 permite describir capturas, diagramas o documentos escaneados acompanados de instrucciones en texto.
- Automatizacion de agentes con llamadas a herramientas: el 7/8 de acierto en tool calling requerido y automatico lo hace util para flujos de agente que consultan APIs o ejecutan funciones.
- Chatbot multilingue o de atencion al cliente en local: la ventana de 131K permite mantener historiales muy largos; la calidad multilingue no esta confirmada, por lo que su uso principal seria en ingles.
- Inferencia privada sin nube en equipos AMD: al ejecutarse con Super Roc o Lemonade sobre ROCm, permite desplegar un modelo multimodal sin enviar datos a servicios externos.
- Evaluacion de cuantizaciones ROCmFP4 en investigacion: sirve como referencia para medir el impacto de la cuantizacion de 4 bits especifica de AMD frente a Q4_K_M en calidad (perplejidad) y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones de inferencia y perplejidad del autor:

| Metrica | Valor |
|---|---|
| Perplejidad (documento tecnico ingles de 11K tokens, contexto 4096) | 9,68 (Q4_K_M stock del mismo modelo: 9,49) |
| Tiempo de carga | 2 s |
| Prompt processing (p1k) | 1899,8 tok/s |
| Prompt processing (p8k) | 1982,7 tok/s |
| Generacion (p1k) | 46,92 tok/s |
| Generacion (p8k) | 129,9 tok/s |
| Generacion de codigo | 41,6 tok/s (media de 2 prompts) |
| Tool calls (requerido / automatico) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / tokens de prompt) | 6961 / 6985 |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | off |

Estas mediciones se realizaron en un Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.3, una peticion a la vez, el 24 de noviembre de 2026.

## Requisitos de hardware

- VRAM/memoria: el archivo principal ocupa 5,38 GB y el mmproj BF16 0,92 GB, lo que suma aproximadamente 6,3 GB de pesos. Con cache KV para 131.072 tokens, el requisito real de memoria es mayor, pero no se detalla en la model card.
- GPU objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151), chip para el que Super Roc esta optimizado.
- Otras GPUs AMD (preview): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante la build AMD Preview 1; sin velocidades publicadas.
- Si la GPU tiene menos memoria que el modelo, Super Roc puede mantener algunas capas en memoria del sistema a menor velocidad.
- Opciones de despliegue: Super Roc (motor principal, con soporte de servidor via superroc serve) y Lemonade (integracion con llamacpp.rocm_bin apuntando a /opt/superroc/lemonade). No se menciona soporte para vLLM, Ollama, llama.cpp estandar ni TGI, aunque el trasfondo tecnico es llama.cpp/ggml.
- Latencia y throughput: 1899,8 tok/s de prompt processing (p1k) y 46,92 tok/s de generacion (p1k) en Strix Halo; 129,9 tok/s de generacion con p8k.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| XLL-Acts-Qwen3.5-9B-SuperRoc-GGUF | GGUF ROCmFP4 (este) | 5,38 GB + 0,92 GB mmproj | 131.072 | Apache 2.0 | Optimizado para Strix Halo; perplejidad 9,68 |
| thurstonpowers/xll-acts-qwen3.5-9b (base, Q4_K_M stock) | GGUF Q4_K_M | no disponible | no disponible | no disponible | Perplejidad 9,49; sin accelerated FP4 AMD |
| Otros modelos multimodales de ~9B en GGUF | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos de modelos comparables adicionales en la informacion proporcionada; la unica referencia solida es el propio modelo base en cuantizacion Q4_K_M estandar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos de lenguaje; no hay evaluaciones publicadas de fidelidad en esta ficha.
- Idiomas: la model card no lista idiomas soportados; las mediciones se hicieron en ingles, por lo que el rendimiento en castellano u otros idiomas no esta verificado.
- La cuantizacion ROCmFP4 es experimental y especifica de AMD: requiere motores que la soporten (Super Roc o builds de ROCmFPX); en llama.cpp estandar u otros engines puede no cargar o no ejecutarse correctamente.
- El rendimiento en GPUs AMD distintas de Strix Halo es solo vista previa y sin velocidades publicadas; pueden aparecer fallos.
- Si la memoria de la GPU es insuficiente, parte de las capas se almacenan en memoria del sistema con penalizacion de velocidad.
- El label de Hugging Face puede mostrar un tamano distinto al real porque no reconoce los tipos de tensor ROCmFP4; los datos de la tabla de precision se leen de las cabeceras de los archivos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base deberia verificarse por separado por si tuviera restricciones adicionales no reflejadas aqui.
- El alcance del recuento de parametros no esta verificado; el tamano nominal de 9B no debe usarse para inferir requisitos de VRAM.
- La model card indica que las mediciones se hicieron con una sola peticion simultanea; el rendimiento bajo carga concurrente no esta caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/XLL-Acts-Qwen3.5-9B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/thurstonpowers/xll-acts-qwen3.5-9b
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes en GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
