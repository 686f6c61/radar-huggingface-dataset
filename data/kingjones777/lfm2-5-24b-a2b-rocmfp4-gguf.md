# kingjones777/LFM2.5-24B-A2B-ROCmFP4-GGUF

## Resumen

LFM2.5-24B-A2B-ROCmFP4-GGUF es una cuantización en 4 bits del modelo LiquidAI/LFM2.5-24B-A2B, un transformer de mezcla de expertos (MoE) con 23.971.587.712 parámetros totales, publicado por el usuario kingjones777. No es un modelo nuevo: es un empaquetado del modelo base de LiquidAI en formato GGUF con tipos de tensor ROCmFP4, pensados específicamente para GPUs AMD (gfx1151, es decir, los Ryzen AI Max+ de arquitectura Strix Halo con iGPU Radeon 8060S).

El problema que resuelve es la ejecución local eficiente de un modelo de 24B con arquitectura MoE sobre hardware AMD de memoria unificada: el archivo pesa 13,57 GB con 4,53 bits por peso de media y 428 tensores, lo que permite cargarlo íntegramente en un chip con 128 GB de memoria compartida. Con la pila Super Roc sobre un Ryzen AI Max+ 395 se reportan 3.976 tok/s de procesamiento de prompt en contextos de 14.758 a 20.803 tokens y 99,5 tok/s de generación en peticiones cortas de código.

Es relevante porque el soporte de cuantizaciones específicas de AMD y el rendimiento medido en Strix Halo son escasos en el ecosistema abierto, y porque el repositorio documenta de forma inusualmente detallada la receta de construcción y la perplejidad comparada con el Q4_K_M estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts): 64 expertos, top-4, 40 capas (30 de convolución corta con doble gateado y 10 de atención GQA), 2 capas densas iniciales, dimensión oculta 2048, vocabulario de 128K con embeddings atados |
| Parámetros totales | 23.971.587.712 |
| Parámetros activos | no disponible |
| Longitud de contexto | 131K tokens nativos (32.768 en el ejemplo de lanzamiento) |
| Tipos de cuantización | ROCmFP4 (4,5 bits/peso, 2 escalas por cada 32 pesos) para expertos, capas recurrentes, feed-forward y atención; Q6_K para el embedding de entrada; FP32 para routers, normas, escalas y estado de convolución corta |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp), 1 archivo: `LFM2.5-24B-A2B-Q4_0_ROCMFP4_LEAN.gguf` (13.578.191.040 bytes) |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos con 64 expertos y enrutamiento top-4 (4 activos por token), 40 capas de las cuales 30 son capas de convolución corta con doble gateado y 10 son capas de atención con grouped-query attention (GQA). Añade 2 capas densas de entrada, dimensión oculta 2048, vocabulario de 128K tokens con embeddings atados a la cabeza de salida y contexto nativo de 131K. El modelo no incluye cabeza MTP.

El archivo de este repositorio es una cuantización, no un entrenamiento: se construyó a partir del archivo QAD (quantization-aware) de 4 bits del proveedor, no desde BF16. Según la model card, la misma receta LEAN aplicada sobre BF16 da una perplejidad de 16,0320 (1,044 veces la del Q4_K_M estándar), mientras que aplicada al archivo QAD da 14,2330 (0,927 veces). La receta resultante produce 428 tensores con 4,53 bits/peso: todos los expertos, proyecciones de atención, convolución corta y feed-forward denso en Q4_0_ROCMFP4; el embedding de tokens (que actúa también como cabeza de salida atada) en Q6_K; y routers, normas, `exp_probs_b` y estado de convolución corta en F32. El preset de protección `lfm2moe-v0` consiste en una única regla: `=token_embd.weight` en Q6_K.

Un detalle técnico importante es que estos archivos usan tipos de tensor ROCmFP4 (identificadores 100 y superiores) que el llama.cpp estándar no carga; requieren una build con soporte ROCmFPX o la pila Super Roc.

## Capacidades

- Generación de texto conversacional en un solo turno y en múltiples turnos.
- Tool calling / function calling en el formato "pythonic" propio del modelo, con soporte declarado de llamadas obligatorias, con nombre, paralelas y en streaming. En las mediciones publicadas, 7/7 aciertos con `tool_choice` en modo required y 6/7 en modo auto.
- Razonamiento en varios pasos y uso como agente, en la medida en que el modelo base LFM2.5 permite encadenar llamadas a herramientas.
- Generación de código, con rendimiento medido en 6 peticiones de código de hasta 256 tokens.
- Contexto largo nativo de 131K tokens, con pruebas de prompt processing en rangos de 14.758 a 20.803 tokens.
- Capacidad multilingüe: no disponible en la información proporcionada.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Programación asistida local en estación de trabajo: con 24B totales y 4,53 bits por peso cabe en un Ryzen AI Max+ 395 y produce 101,8 tok/s de media en peticiones de código, lo que permite un asistente de código con calidad de modelo grande sin depender de la nube.
- Agente local con uso de herramientas: las pruebas de tool calling en formato pythonic (7/7 con tool_choice required) permiten integrar el modelo en bucles de agente que consultan APIs o ejecutan funciones en el propio equipo.
- Procesado de documentos largos: los 131K tokens de contexto nativo y los 3.976 tok/s de prompt processing en secuencias de 16K-20K hacen viable resumir, extraer campos o responder preguntas sobre contratos, informes técnicos o repositorios de código completos en una sola pasada.
- Servidor de inferencia personal con vLLM-compatible o la pila Super Roc: el repositorio incluye un comando `superroc serve` con API HTTP en 127.0.0.1:8080 y caché de prompt operativa (un prompt repetido de 2.412 tokens alcanza el primer token en 2,2 ms), lo que permite compartir el modelo entre varias herramientas locales.
- Automatización de tareas de CI/CD con llamadas a funciones: el soporte de llamadas paralelas y obligatorias permite usarlo como clasificador/ejecutor de acciones en pipelines donde se requiere formato estricto.
- Investigación sobre cuantización en hardware AMD: es un caso de uso en sí mismo como referencia reproducible, ya que el repo documenta perplejidad, receta y comparativa frente a Q4_K_M, útil para validar nuevas builds de llama.cpp con soporte ROCmFP4 en gfx1151, gfx1100 y gfx1201.

## Benchmarks y rendimiento

Perplejidad en wikitext-2 (contexto de 512 tokens, 320 fragmentos, build ROCmFPX de llama.cpp):

| Build | Perplejidad | Ratio vs stock |
|---|---|---|
| QAD-Q4_0 del proveedor | 13,9774 | 0,910 |
| Este archivo (LEAN desde QAD) | 14,2330 | 0,927 |
| Q4_K_M estándar | 15,3536 | 1,000 |
| LEAN desde BF16 | 16,0320 | 1,044 |

Rendimiento medido en Super Roc sobre AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.13.0, una petición a la vez, temperatura 0, caché de prompt en frío y sin drafter:

| Medición | Resultado |
|---|---|
| Prompt processing, prompt de 1.518 tokens | 2.459,2 tok/s |
| Generación tras ese prompt (hasta 256 tokens) | 97,8 tok/s |
| Generación de código, 6 prompts, media (rango) | 101,8 tok/s (101,7-101,8) |
| Llamadas a herramienta correctas, tool_choice required / auto | 7/7 / 6/7 |
| Prompt processing con Super Roc 0.26.6 en prompts de 14.758 a 20.803 tokens | 3.976 tok/s |
| Generación en peticiones cortas de código con Super Roc 0.26.6 (Lemonade) | 99,5 tok/s |

Comparativa de la misma petición con y sin drafting (Super Roc 0.21.3 frente a build ROCm de llama.cpp):

| Escenario | Super Roc | llama.cpp | Factor |
|---|---|---|---|
| Prompt de ~2K tokens | 3.992 tok/s | 1.914 tok/s | 2,1x |
| Prompt de ~16K tokens | 3.740 tok/s | 1.725 tok/s | 2,2x |
| Generación de código corta | 103,4 tok/s | 98,6 tok/s | 1,05x |
| Generación a 16K de contexto | 79,7 tok/s | 86,1 tok/s | 0,93x |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo pesa 13,57 GB, por lo que se necesita algo más de 14 GB para pesos en GPU; en una GPU con menos memoria el modelo puede mantener algunas capas en memoria del sistema a costa de velocidad.
- Hardware objetivo: AMD Strix Halo (Ryzen AI Max+ 395 / Ryzen AI Max, Radeon 8060S, gfx1151) con 128 GB de memoria unificada. Las velocidades publicadas corresponden a ese chip.
- Otras GPUs AMD en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante la build "AMD Preview 1" de Super Roc. No hay velocidades publicadas para esos chips.
- GPU NVIDIA: no disponible; los tipos de tensor ROCmFP4 no son cargables por el llama.cpp estándar.
- Opciones de despliegue: Super Roc (`superroc serve ... llm -m <archivo> --served-model-name lfm2.5 --context 32768`) y builds de llama.cpp con soporte ROCmFPX. Otros motores (vLLM, Ollama, TGI) no se mencionan como compatibles con este archivo.
- Latencia y throughput: prompt processing de 2.459 a 3.976 tok/s según longitud y pila; generación de 97,8 a 103,4 tok/s en peticiones cortas y 79,7-86,1 tok/s a 16K de contexto dependiendo del runtime.
- Nota sobre decodificación especulativa: el modelo no incluye cabeza MTP y los drafters DSpark, aunque producen texto idéntico al modo sin drafter, lo ejecutan a aproximadamente la mitad de velocidad, por lo que se recomienda servir sin drafter. No se midió ningún drafter DSpark para el modelo de 24B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Este archivo (LFM2.5-24B-A2B ROCmFP4) | 23.971.587.712 totales, MoE top-4 de 64 expertos | 131K nativos | ROCmFP4 4,53 bits/peso | lfm1.0 | Perplejidad 14,2330 en wikitext-2; 99,5-103,4 tok/s en Strix Halo |
| LiquidAI/LFM2.5-24B-A2B (QAD-Q4_0 del proveedor) | iguales | 131K nativos | 4 bits QAD | lfm1.0 | Perplejidad 13,9774 (referencia de calidad) |
| LFM2.5-24B-A2B Q4_K_M estándar | iguales | 131K nativos | Q4_K_M | lfm1.0 | Perplejidad 15,3536 |
| Otros modelos de ~24B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa con datos en la información disponible es la del propio modelo base y sus formatos de cuantización. No se proporcionan datos de modelos de otros fabricantes de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero al ser un modelo entrenado sobre corpus web, es esperable el sesgo típico de los LLM; conviene evaluar en el dominio de uso.
- Riesgo de alucinación: no hay evaluación de factualidad publicada; el uso como agente con tool calling y contexto largo no elimina el riesgo de inventar argumentos o respuestas.
- Idiomas: no disponibles en la información proporcionada; no se puede confirmar el soporte de castellano sin pruebas propias.
- Licencia: `lfm1.0`, etiquetada como "other" en el Hub. Es una licencia con condiciones propias que debe consultarse antes de uso comercial; el enlace está en la model card del repositorio base.
- Compatibilidad: los archivos usan tipos de tensor ROCmFP4 (identificadores 100 y superiores) que el llama.cpp estándar no carga. No funcionarán en instalaciones normales sin builds con soporte ROCmFPX o Super Roc. La etiqueta de tamaño del Hub puede mostrar una cifra distinta a los 13,57 GB reales porque Hugging Face no reconoce esos tipos.
- Rendimiento: a 16K de contexto, llama.cpp genera más rápido que Super Roc (86,1 frente a 79,7 tok/s); el beneficio de Super Roc está en el prompt processing (2,1x-2,2x) y no en todos los escenarios.
- Decodificación especulativa: el modelo no trae cabeza MTP y el drafter DSpark reduce la velocidad a la mitad pese a generar texto idéntico; se recomienda desactivar drafting.
- Hardware: las cifras solo están verificadas en Ryzen AI Max+ 395 (gfx1151); los chips RDNA 3, RDNA 3.5 y RDNA 4 solo tienen build de vista previa sin mediciones publicadas.
- Estado del repositorio: 959 descargas y 1 like; es una cuantización de un tercero, no el artefacto oficial de LiquidAI, y la última actualización fue el 30 de diciembre de 2026.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/LFM2.5-24B-A2B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/main/LICENSE
- Vídeo de demostración de velocidad: https://huggingface.co/kingjones777/LFM2.5-24B-A2B-ROCmFP4-GGUF/resolve/main/media/lfm2.5-24b-a2b.mp4
- Release "AMD Preview 1" de Super Roc para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues de Super Roc (informes de compatibilidad): https://github.com/kingjones30/superroc/issues/4
