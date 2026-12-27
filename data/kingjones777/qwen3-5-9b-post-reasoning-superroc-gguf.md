# kingjones777/Qwen3.5-9B-Post-Reasoning-SuperRoc-GGUF

## Resumen

Qwen3.5-9B-Post-Reasoning-SuperRoc-GGUF es una cuantizacion GGUF en formato ROCm-FP4 del modelo richmondsin/Qwen3.5-9B-Post-Reasoning, publicada por el usuario kingjones777. Se trata de un derivado de la familia Qwen3.5 de 9B orientado a razonamiento, con soporte multimodal imagen-texto (pipeline image-text-to-text) segun los metadatos del repositorio, empaquetado especificamente para el motor de inferencia local Super Roc sobre hardware AMD Strix Halo (Ryzen AI Max+ 395, gfx1151).

El aporte del repositorio no es un modelo nuevo sino una build optimizada en precision mixta de 4 y 6 bits (media de 4,78 bits por peso, 5,35 GB) para GPUs AMD que emplea el formato ROCmFP4 de 4,25 bits por peso con una escala por cada 32 pesos, junto con un proyector multimodal BF16 de 0,92 GB. La relevancia inmediata es el rendimiento medido en el chip para el que esta afinado: 1878,1 tok/s de procesamiento de prompt a 1K y 40,61 tok/s de generacion, con 131072 tokens de contexto cargados y perplexidad de 8,30 frente a 8,20 del Q4_K_M estandar.

La licencia Apache 2.0 permite uso comercial sin restricciones de atribucion no habituales en modelos abiertos, lo que facilita su integracion en entornos de produccion sobre hardware AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (ficha base no accesible; citas a "recurrent layers" y "feed-forward layers" sugieren posible arquitectura hibrida recurrent-transformer, sin confirmar) |
| Parametros totales | 9B segun el nombre del modelo; recuento no verificado en la model card |
| Parametros activos | No disponible |
| Longitud de contexto | 131072 tokens (ejemplo de lanzamiento de Super Roc; contexto medido para perplexidad: 4096) |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso) en feed-forward, atencion y capas recurrentes; Q6_K (6,56 bits) en output head e input embedding; Q8_0 (8,5 bits) en capas recurrentes; FP32 en normas y escalas; media 4,78 bits/peso; proyector BF16 |
| Idiomas soportados | No disponibles (la descripcion menciona documento tecnico en ingles para la metrica de perplexidad) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (precision mixta ROCmFP4, Q6_K, Q8_0, FP32) + proyector mmproj GGUF BF16 |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base ni su proceso de entrenamiento. Los metadatos apuntan a la familia Qwen3.5 de 9.000 millones de parametros y el fragmento de precision o distribuido diferencia explicitamente "feed-forward layers", "attention" y "recurrent layers", lo que sugiere una arquitectura hibrida con componentes recurrentes, aunque no hay confirmacion en la informacion disponible. El pipeline declarado es image-text-to-text, y la build incluye un proyector multimodal (`mmproj-Qwen3.5-9B-Post-Reasoning-BF16.gguf`) que confirma capacidad de vision.

En cuanto al proceso de ajuste, el sufijo "Post-Reasoning" y la existencia de un modo de pensamiento controlado mediante `chat_template_kwargs.enable_thinking` (etiquetas think) indican que el modelo expone razonamiento explicito opcional. El autor de la cuantizacion no aporta numero de tokens de entrenamiento, composicion del dataset ni detalles sobre RLHF/DPO. La build emplea una cuantizacion "imatrix" (matriz de importancia), visible en el nombre del archivo principal, y no usa drafter especulativo (drafter: off en las metricas).

## Capacidades

- Generacion de texto y razonamiento con el modo de pensamiento activable o desactivable por peticion.
- Capacidad multimodal imagen-texto mediante el proyector mmproj BF16.
- Generacion de codigo, con un throughput medido especificamente para prompts de codigo (41,2 tok/s de media en dos prompts).
- Tool calling y function calling: la model card reporta 7/8 llamadas correctas en modo "required" y 7/8 en modo "auto".
- Contexto largo de hasta 131072 tokens cargados en el motor de inferencia.
- Cache de prompt eficiente: 6961 de 6986 tokens reutilizados en el segundo turno.
- No se documenta capacidad de agentes multi-paso ni de audio en la informacion disponible.

## Casos de uso

- Atencion al cliente sobre hardware AMD: el modelo puede gestionar conversaciones multi-turno largas gracias a la ventana de 131072 tokens y a la cache de prompt observada (mas del 99% de tokens reutilizados entre turnos), reduciendo el coste de reprocesado por mensaje.
- Agente local de codigo en estaciones Strix Halo: con 41,2 tok/s en generacion de codigo y soporte de tool calling (7/8 en pruebas), el modelo puede invocarse desde una CLI o un IDE local sin depender de la nube, aprovechando el motor Super Roc y la integracion documentada con Lemonade.
- Analisis de documentos tecnicos largos combinado con imagenes: el pipeline image-text-to-text permite procesar capturas, diagramas o PDFs renderizados como imagen junto a texto largo, con perplexidad verificada de 8,30 sobre un documento tecnico en ingles de 11K tokens (contexto 4096).
- Razonamiento en servidor privado sobre Ryzen AI Max+ 395: un servicio HTTP en local (superroc serve en 127.0.0.1:8080) expuesto a intranet para tareas de resumen, extraccion estructurada y respuesta a preguntas sobre corpus propios, con la licencia Apache 2.0 habilitando uso comercial.
- Prototipado rapido de aplicaciones multimodales en equipos sin GPU NVIDIA: el preview de Super Roc cubre RDNA 3, RDNA 3.5 y RDNA 4, lo que permite probar funcionalidad aunque el rendimiento no este medido en esas gamas.
- Evaluacion de cuantizaciones en produccion: al documentar bits por peso por bloque (4,25 para FFN/atencion, 6,56 para embedding y head) y SHA256 por archivo, el repositorio sirve como base reproducible para comparar ROCmFP4 frente a Q4_K_M (perplexidad 8,30 frente a 8,20) en despliegues AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay cifras de MMLU, HumanEval, GSM8K ni equivalentes). Si se documentan metricas operativas y de calidad de cuantizacion:

| Metrica | Valor | Contexto |
|---|---:|---|
| Perplexidad ROCmFP4 | 8,30 | Documento tecnico en ingles de 11K tokens, contexto 4096 |
| Perplexidad Q4_K_M (referencia) | 8,20 | Mismo modelo base y documento |
| Prompt processing (p1k) | 1878,1 tok/s | Ryzen AI Max+ 395, Super Roc 0.20.2 |
| Prompt processing (p8k) | 1957,7 tok/s | Mismo hardware |
| Generacion (p1k) | 40,61 tok/s | Peticion unica |
| Generacion (p8k) | 114,29 tok/s | Peticion unica |
| Generacion de codigo | 41,2 tok/s | Media de dos prompts |
| Tool calls (required / auto) | 7/8 / 7/8 | — |
| Tiempo de carga | 7 s | — |
| Cache de prompt turno 2 | 6961 / 6986 tokens | — |
| Vision | pass | Prueba basica |
| Contexto cargado | 131072 tokens | — |

## Requisitos de hardware

- Tamaño en disco: 5,35 GB el GGUF principal (`Qwen3.5-9B-Post-Reasoning-Q4_0-ROCmFP4-FAST-imatrix.gguf`, 5.362.721.504 bytes) mas 0,92 GB del proyector BF16 (921.704.384 bytes); repositorio total de 6,3 GB.
- VRAM: no hay cifra explicita de huella en memoria. Con 131072 tokens de contexto cargados el consumo puede superar ampliamente el tamaño de los pesos; se recomienda un chip con al menos 128 GB de memoria unificada como el Ryzen AI Max+ 395 usado en las mediciones.
- Hardware principal soportado: Strix Halo (Ryzen AI Max+ 395, gfx1151) es la plataforma objetivo y la unica con rendimiento medido.
- Preview adicional: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) en AMD Preview 1. No hay velocidades publicadas para estas GPUs; el autor solicita datos en el issue #4. Si la GPU tiene menos memoria que el modelo, Super Roc mantiene capas en memoria del sistema con menor rendimiento.
- GPUs NVIDIA y consumer CUDA: no soportadas de forma documentada, porque ROCmFP4 es un formato 4 bits especifico de AMD. El GGUF no es interoperable con llama.cpp estandar sin recompilar; Hugging Face no reconoce aun los tipos de tensor de ROCmFP4.
- Motores de despliegue: Super Roc (CLI `superroc serve`), integracion via Lemonade; el proyecto se apoya en llama.cpp/ggml (MIT).
- Latencia y throughput: ver tabla de benchmarks; mediciones con una peticion simultanea el 2026-11-24, sin drafter especulativo.

## Comparativa con modelos similares

| Aspecto | Este modelo | Q4_K_M estandar del mismo base | Modelos AMD-free (Qwen3.5-9B sin cuantizar) |
|---|---|---|---|
| Formato | ROCmFP4 mixto 4,78 b/p | GGUF Q4_K_M (~4,5 b/p) | Safetensors BF16 (~18 GB, estimado) |
| Perplexidad (mismo test) | 8,30 | 8,20 | No disponible |
| Hardware objetivo | AMD Strix Halo / RDNA | CPU + GPU genericas via llama.cpp | NVIDIA / CUDA y AMD generica |
| Medido en Ryzen AI Max+ 395 | 40,61 tok/s gen (p1k) | No disponible | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Contexto | 131072 | No disponible en esta ficha | No disponible en esta ficha |

Comparativa completa retirada: la model card no ofrece resultados de otros modelos de 9B (Llama, Mistral, Gemma) que permitan una confrontacion cuantitativa; la unica referencia numerica es el Q4_K_M del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion ROCmFP4 pierde calidad frente al Q4_K_M estandar: perplexidad 8,30 frente a 8,20 (1,2% peor).
- Requiere hardware AMD y el motor Super Roc; no funciona directamente en llama.cpp estandar ni en GPUs NVIDIA. El propio autor marca como preview los chips RDNA 3, 3.5 y 4, sin velocidades verificadas.
- Hugging Face no reconoce los tipos de tensor ROCmFP4: el tamaño reportado en la plataforma puede ser impreciso y la integracion con otras herramientas puede fallar.
- Con memorias VRAM inferiores al modelo, Super Roc reintroduce capas en memoria del sistema desde memoria del sistema del host, con degradacion de velocidad.
- No hay informacion sobre sesgos, composicion del dataset ni idiomas soportados; la unica evaluacion de calidad se limita a un documento tecnico en ingles, por lo que el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion no cuantificado; el uso de tool calling mostro 7/8 aciertos en las pruebas reportadas (12,5% de fallos), a considerar en flujos criticos.
- Los numeros de rendimiento se obtuvieron con una sola peticion simultanea; el throughput bajo concurrencia no esta medido.
- La licencia Apache 2.0 no impone restricciones comerciales, pero debe verificarse la licencia del modelo base (Qwen3.5) por separado; el repositorio no la detalla.
- El modo de pensamiento (enable_thinking) debe activarse explicitamente por peticion; por defecto el comando de ejemplo lo desactiva, lo que cambia el perfil de calidad y latencia.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-9B-Post-Reasoning-SuperRoc-GGUF
- Modelo base: https://huggingface.co/richmondsin/Qwen3.5-9B-Post-Reasoning
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para GPUs AMD preview: https://github.com/kingjones30/superroc/issues/4
- Documentacion Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Proyecto ROCmFPX (formato ROCm-FP4): https://github.com/charlie12345/ROCmFPX
