# kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix-GGUF

## Resumen
Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix-GGUF es una cuantizacion de 4 bits del modelo multimodal Agnes-3.0-Flash (Agnes-AI), publicada por el usuario kingjones777. Se trata de archivos GGUF calibrados con matriz de importancia (imatrix) y codificados en ROCmFP4, un formato de 4 bits disenado especificamente para GPUs AMD, orientado al chip Strix Halo (gfx1151, Ryzen AI Max+ 395 con GPU Radeon 8060S). El modelo base es un transformador denso de 33B parametros con ventana de contexto de 262.144 tokens y capacidad texto + imagen.

La publicacion resulta relevante porque permite ejecutar un modelo de 33B con contexto largo en un SoC AMD con memoria unificada, combinando cuantizacion de 4 bits nativa para ROCm, decodificacion especulativa mediante una cabeza MTP integrada y un proyector de vision BF16. El repositorio incluye dos niveles de cuantizacion (STRIX_LEAN de 18,05 GB y COHERENT de 19,06 GB) y el archivo mmproj para la torre de vision.

El autor reporta, sobre Ryzen AI Max+ 395 con 128 GB, 446,3 tok/s de procesamiento de prompt (p1k), 25,5 tok/s de generacion (p1k) y 32,6 tok/s en generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas de delta-rule y capas globales (72 capas de tronco) y cabeza MTP para decodificacion especulativa; proyector de vision multimodal |
| Parametros totales | 33B (dato declarado en la model card del modelo base; recuento de parametros del repo GGUF sin verificar) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 262.144 tokens en el modelo base; 131.072 tokens cargados en la medicion reportada |
| Tipos de cuantizacion | ROCmFP4 (4,25 a 4,5 bits por peso), Q6_K (6,56 bits), Q5_K (5,5 bits); normas y escalas en FP32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / ggml); mmproj BF16 de 0,93 GB |

## Arquitectura y entrenamiento
El modelo base Agnes-3.0-Flash emplea un transformador denso de 33B parametros con 72 capas de tronco: 54 capas de delta-rule (8 matrices por capa) y 18 capas globales (7 matrices por capa), según la cobertura del imatrix descrito. Incluye una cabeza MTP (multi-token prediction) integrada que actua como drafter para decodificacion especulativa, y una torre de vision separada (mmproj en BF16) que habilita la entrada image-text-to-text.

La cuantizacion ROCmFP4 usa 4,25 bits/peso con una escala por cada 32 pesos (variante LEAN) o 4,5 bits/peso con dos escalas por cada 32 pesos (variante COHERENT). Con `--imatrix`, la escala de cada bloque se elige mediante busqueda exhaustiva minimizando el error ponderado por la importancia de las activaciones de calibracion; se calibro sobre BF16 GGUF con 129 fragmentos de 512 tokens usando el conjunto `bartowski calibration_datav3.txt`, cubriendo 558 entradas (todas las matrices de los 72 layers, salvo proyeccion de salida y bloque MTP). No se dispone de informacion sobre datos de preentrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO del modelo base.

## Capacidades
- Generacion de texto conversacional con soporte de razonamiento activable por peticion mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`) mediante el proyector `mmproj-Agnes-3.0-Flash-Preview-BF16.gguf`.
- Generacion de codigo (el autor reporta 32,6 tok/s en dos prompts de codigo).
- Soporte de tool calling / function calling: el autor reporta 7/8 llamadas correctas en los modos required y auto.
- Decodificacion especulativa integrada con cabeza MTP (`--speculative mtp -d 3`).
- Cache de prompt: se reporta 6961 tokens cacheados de 6986 en el segundo turno.
- Ventana de contexto larga (131.072 tokens cargados en la medicion; 262.144 en el modelo base).
- Capacidades multilingues: no disponible (no se declaran idiomas).

## Casos de uso
- Asistente local de vision en un portatil o mini-PC con Ryzen AI Max+ 395: el modelo puede describir imagenes, extraer texto de capturas y responder preguntas sobre documentos escaneados usando el mmproj BF16 y hasta 131.072 tokens de contexto.
- Generacion de codigo asistida sin conexion externa: con 32,6 tok/s en prompts de codigo y soporte de tool calling, se puede integrar en editores o scripts de refactorizacion local en una maquina con memoria unificada de 128 GB.
- Analisis de repositorios o documentos extensos: la ventana de 131.072 tokens cargados y la cache de prompt (6961 de 6986 tokens reutilizados en el segundo turno) permiten iterar sobre el mismo documento sin reprocesar el prefijo.
- Agentes multi-paso con herramientas: el soporte de function calling (7/8 correctas en la medicion del autor) permite construir flujos de razonamiento con llamadas a APIs locales o herramientas del sistema.
- Chat multimodal interactivo en local: conversaciones multi-turno con imagenes y texto, util en entornos con requisitos de privacidad en los que no se quiere enviar datos a la nube.
- Prototipos de razonamiento con modo thinking: activando `enable_thinking` por peticion, el modelo puede generar trazos de razonamiento antes de responder, util para tareas de matematicas o analisis de codigo.
- Despliegue de servidor compatible estilo OpenAI local: `superroc serve` expone el modelo en `127.0.0.1:8080` y el repo esta marcado como `endpoints_compatible`, por lo que puede conectarse a clientes con cliente OpenAI.

## Benchmarks y rendimiento

El autor publica mediciones de inferencia (no de benchmarks academicos) sobre Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0, una peticion a la vez, 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 4 s |
| Prompt tok/s (p1k) | 446,3 |
| Prompt tok/s (p8k) | 440,5 |
| Generacion tok/s (p1k) | 25,5 |
| Generacion tok/s (p8k) | 34,86 |
| Generacion de codigo tok/s | 32,6 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt, turno 2 (cacheado / prompt) | 6961 / 6986 |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | mtp |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: 18,05 GB (STRIX_LEAN) o 19,06 GB (COHERENT) para los pesos del LLM, mas 0,93 GB para el mmproj BF16.
- Hardware de referencia del autor: Ryzen AI Max+ 395 (gfx1151, GPU Radeon 8060S) con 128 GB de memoria unificada.
- GPUs AMD soportadas en preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); sin velocidades publicadas para estos chips.
- Si la GPU tiene menos memoria que el modelo, es posible descargar capas a memoria del sistema a costa de menor velocidad.
- No cabe en GPUs consumer con menos de ~19 GB de VRAM; encaja en GPUs con 24 GB o mas, si bien ROCmFP4 esta orientado a AMD.
- Opciones de despliegue: Super Roc (motor local del autor), integracion con Lemonade (`lemonade pull Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix`). No hay soporte documentado para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput reportados: 446,3 tok/s de prompt (p1k) y 25,5-34,86 tok/s de generacion segun contexto, en Strix Halo con una peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Discrepancia |
|---|---|---|---|---|---|
| Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix-GGUF (este repo) | 33B denso | 262.144 (131.072 cargados) | apache-2.0 | GGUF, ROCmFP4 para AMD | Cuantizacion imatrix del base |
| Agnes-3.0-Flash-Preview-MTP-ROCmFP4-GGUF | 33B denso | 262.144 | apache-2.0 | GGUF, ROCmFP4 para AMD | Variante no imatrix, mismo autor |
| Agnes-AI/Agnes-3.0-Flash (base) | 33B denso | 262.144 | apache-2.0 | pesos originales | Referencia BF16 |
| Otros modelos de ~30B para consumidor (p. ej. series Qwen 30B) | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la informacion disponible |

## Limitaciones y advertencias
- Cuantizacion de 4 bits: introduce perdidas de calidad frente al modelo base BF16; el autor recomienda la variante COHERENT (19,06 GB) para mayor fidelidad.
- El tamano de repositorio (38,1 GB) incluye varias variantes y archivos auxiliares; no indica el tamano de los pesos individuales.
- Compatibilidad limitada: ROCmFP4 es un formato propietario para AMD y requiere Super Roc (o builds compatibles de llama.cpp / ROCmFPX); Hugging Face no reconoce los tipos de tensor y puede mostrar etiquetas incorrectas.
- El soporte para GPUs AMD distintas de Strix Halo es experimental (preview) y sin velocidades publicadas.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- No hay datos de sesgos, alucinacion ni evaluacion de seguridad en la informacion disponible.
- El modelo base es "Preview": puede cambiar y no hay compromiso de estabilidad de la version.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base Agnes-AI/Agnes-3.0-Flash antes de uso comercial.
- Las etiquetas del repositorio declaradas por el autor incluyen "qwen3.5"; se trata de una etiqueta de referencia y no de una garantia de compatibilidad con motores Qwen.
- Las mediciones de rendimiento son de una sola maquina y una peticion concurrente; no hay datos de throughput multi-peticion ni de latencia bajo carga.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.0-Flash
- Variante estandar (no imatrix): https://huggingface.co/kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Builds AMD preview: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues de Super Roc (reportes de GPUs AMD): https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
