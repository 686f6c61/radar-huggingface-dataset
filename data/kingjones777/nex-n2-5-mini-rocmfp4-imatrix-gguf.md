# kingjones777/Nex-N2.5-mini-ROCmFP4-imatrix-GGUF

## Resumen

Nex-N2.5-mini-ROCmFP4-imatrix-GGUF es una colección de cuantizaciones GGUF en formato ROCmFP4 calibradas con matriz de importancia (imatrix) del modelo base nex-agi/Nex-N2.5-mini, publicada por el usuario kingjones777. El modelo base es un MoE multimodal de 35.107.181.936 parámetros con arquitectura Qwen3.5 de 40 capas (30 capas de atención lineal Gated DeltaNet y 10 de atención completa), 256 expertos enrutados con 8 activos, ventana de contexto de 262.144 tokens y soporte de texto e imagen.

La relevancia de este repositorio no está en el modelo en sí, sino en el proceso de cuantización: aplica un cuantizador ROCmFP4 con búsqueda exhaustiva de escalas por bloque ponderada por la activación de los pesos (imatrix), lo que reduce la divergencia KL frente a BF16 entre un 18,2 % y un 20,7 % respecto a la cuantización estándar al mismo ancho de bits, sin cambiar el tamaño del archivo ni el coste de cómputo por token. Está optimizado para AMD Strix Halo (Ryzen AI Max+ 395, gfx1151, Radeon 8060S) y se ejecuta con el motor Super Roc 0.20.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE híbrida: 40 capas (30 Gated DeltaNet de atención lineal + 10 de atención completa), 256 expertos enrutados con 8 activos |
| Parametros totales | 35.107.181.936 (modelo base) |
| Parametros activos | no disponible (8 de 256 expertos activos; no se indica el recuento de parámetros activos) |
| Longitud de contexto | 262.144 tokens (entrenamiento del modelo base); 131.072 tokens cargados en la medición publicada |
| Tipos de cuantizacion | ROCmFP4 en tres niveles: STRIX_LEAN (17,46 GiB), COHERENT (18,48 GiB) y FAST (17,37 GiB); proyector de visión en BF16 (mmproj-Nex-N2.5-mini-BF16.gguf) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con cuantización ROCmFP4 e imatrix en formato GGUF |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida de tipo transformer con atención lineal: 30 de las 40 capas son Gated DeltaNet (atención lineal recurrente) y 10 son capas de atención completa, lo que reduce el coste de memoria y cómputo en contextos largos frente a un transformer denso equivalente. Es un MoE con 256 expertos enrutados y 8 activos por token, y añade una torre de visión para entrada de imagen (pipeline image-text-to-text). El contexto declarado es de 262.144 tokens. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de este repositorio concreto es la cuantización ROCmFP4 con imatrix: con la opción `--imatrix`, la escala de cada bloque de 4 bits se elige mediante una búsqueda exhaustiva que minimiza el error ponderado por la fuerza con la que las activaciones de calibración usan cada peso, en lugar de la búsqueda no ponderada por defecto. La calibración se realizó sobre BF16 GGUF con el conjunto bartowski calibration_datav3.txt (129 fragmentos × 512 tokens, en CPU, 510 entradas cargadas), generando el archivo `Nex-N2.5-mini.imatrix` (sha256 `7e5afffc822c64a7b43a1223d0094fb60895a521f6c89b912409d25091bd17f8`). No hay cabeza MTP en ninguno de los dos repositorios.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activable por petición mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Capacidad multimodal de imagen a texto: el repositorio incluye el proyector de visión `mmproj-Nex-N2.5-mini-BF16.gguf` y la medición publicada marca "Vision: pass".
- Generación de código: se midieron 73,6 tok/s de media en dos prompts de código.
- Tool calling / function calling: 7/8 en llamadas requeridas y 7/8 en modo automático.
- Caché de prompt: en el segundo turno se reutilizaron 6.962 de 6.986 tokens del prompt.
- Contexto largo: 131.072 tokens cargados en la prueba, con ventana de entrenamiento de 262.144 tokens.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente local de código en estación de trabajo AMD: con 73,6 tok/s de generación de código y tool calling funcional (7/8), el modelo sirve para autocompletado, refactorización y ejecución de herramientas en un flujo de desarrollo local sin GPU NVIDIA.
- Análisis de documentos extensos: los 131.072 tokens de contexto cargados y la caché de prompt (6.962/6.986 tokens reutilizados en el segundo turno) permiten mantener conversaciones multi-turno sobre repositorios o informes largos sin reprocesar el prefijo.
- Atención al cliente con historial largo: la ventana de 262.144 tokens del modelo base admite conversaciones con transcripciones completas y base de conocimiento adjunta en una sola pasada.
- Procesamiento de imagen y texto: el proyector de visión BF16 permite describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas técnicos en local.
- Razonamiento con modo think bajo demanda: activando `enable_thinking` por petición se puede reservar el razonamiento extendido para consultas complejas y desactivarlo en consultas de baja latencia.
- Prototipado de agentes multi-paso: el soporte de tool calling en modo automático (7/8) permite encadenar llamadas a funciones en pipelines de automatización locales.
- Evaluación de cuantizaciones en hardware AMD: el repositorio incluye métricas KLD y PPL frente a BF16, útil como referencia para comparar tiers (STRIX_LEAN, COHERENT, FAST) antes de desplegar.

## Benchmarks y rendimiento

Calidad de cuantización medida frente a BF16 GGUF en wikitext-2 test (40 fragmentos × 1.023 tokens puntuados = 40.920 tokens, `-c 2048`), corpus distinto del de calibración:

| Tier | Build | Tamano | KLD vs BF16 | Same top-1 | PPL (x BF16) | KLD percentil 99 |
|---|---|---:|---:|---:|---:|---:|
| STRIX_LEAN | standard | 17,46 GiB | 0,1044 ± 0,0014 | 86,66 % | 6,4740 ± 0,0798 (x1,0393) | 0,9267 |
| STRIX_LEAN | imatrix | 17,46 GiB | 0,0852 ± 0,0013 | 87,85 % | 6,3536 ± 0,0770 (x1,0200) | 0,7372 |
| COHERENT | standard | 18,48 GiB | 0,0971 ± 0,0013 | 87,29 % | 6,5617 ± 0,0812 (x1,0534) | 0,8745 |
| COHERENT | imatrix | 18,48 GiB | 0,0769 ± 0,0012 | 88,46 % | 6,3601 ± 0,0770 (x1,0210) | 0,6852 |
| FAST | standard | 17,37 GiB | 0,1088 ± 0,0014 | 86,41 % | 6,5498 ± 0,0809 (x1,0515) | 0,9568 |
| FAST | imatrix | 17,37 GiB | 0,0890 ± 0,0013 | 87,45 % | 6,3681 ± 0,0773 (x1,0223) | 0,7847 |

Mejora de imatrix frente a standard: STRIX_LEAN -18,5 % KLD (10,0σ), +1,19 pp top-1; COHERENT -20,7 % KLD (11,3σ), +1,18 pp top-1; FAST -18,2 % KLD (10,2σ), +1,05 pp top-1.

Rendimiento de inferencia medido en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0, una petición a la vez (2026-11-23):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 20 s |
| Prompt tok/s (p1k) | 1750,2 |
| Prompt tok/s (p8k) | 1863,7 |
| Generacion tok/s (p1k) | 73,19 |
| Generacion tok/s (p8k) | 67,18 |
| Generacion de codigo tok/s | 73,6 |
| Tool calls (requeridas / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | off |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 17,37 GiB (FAST) y 18,48 GiB (COHERENT) para los pesos cuantizados, más el proyector de visión BF16 y la caché KV para el contexto elegido; el repositorio completo ocupa 58,3 GB.
- GPU objetivo: AMD Ryzen AI Max+ 395 (gfx1151, Radeon 8060S, Strix Halo) con 128 GB de memoria unificada, donde se midieron las cifras de rendimiento.
- Otras GPU AMD en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el build AMD Preview 1; sin velocidades publicadas.
- Si la GPU tiene menos memoria que el modelo, algunas capas pueden mantenerse en memoria del sistema a menor velocidad.
- Despliegue: motor Super Roc 0.20.0 (`superroc serve ... llm --model ... --mmproj ... --context 131072 -t 0 --presence-penalty 0 --think off`), integración con Lemonade (`lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`, `lemonade pull`, `lemonade chat`) y base llama.cpp/ggml.
- Latencia y throughput: 20 s de carga, 1750,2 tok/s de prompt a p1k y 73,19 tok/s de generación a p1k en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Nex-N2.5-mini-ROCmFP4-imatrix-GGUF (este) | 35,1 B (MoE, 256 expertos / 8 activos) | 262.144 (131.072 cargados en la medición) | GGUF ROCmFP4 con imatrix, 3 tiers de 17,37-18,48 GiB | apache-2.0 | Optimizado para Strix Halo gfx1151; KLD 0,0769-0,0890 frente a BF16 |
| kingjones777/Nex-N2.5-mini-ROCmFP4-GGUF | 35,1 B (mismo modelo base) | 262.144 | GGUF ROCmFP4 sin imatrix, mismos 3 tiers | apache-2.0 | Mismo tamaño y tipos de tensor; KLD 0,0971-0,1088, entre 18 % y 21 % peor |
| nex-agi/Nex-N2.5-mini | 35,1 B (modelo base) | 262.144 | Pesos originales del modelo base | apache-2.0 | Referencia BF16 para las métricas de calidad |

No se dispone de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de calidad son de cuantización (KLD y PPL frente a BF16 en wikitext-2), no benchmarks de capacidades; no hay datos de MMLU, HumanEval ni GSM8K.
- El modelo es una cuantización de 4 bits: la divergencia KL frente a BF16 es de 0,0769-0,0890 y el porcentaje de coincidencia top-1 se sitúa entre el 87,45 % y el 88,46 %, por lo que puede degradar tareas sensibles a precisión.
- Las velocidades publicadas corresponden exclusivamente a Ryzen AI Max+ 395 con Super Roc 0.20.0 y una petición simultánea; no hay datos para otras GPU ni para concurrencia.
- El soporte en RDNA 3, RDNA 3.5 distinto de gfx1151 y RDNA 4 es de vista previa, sin velocidades publicadas y con posibles fallos.
- El tool calling no es perfecto: 7/8 en llamadas requeridas y 7/8 en modo automático.
- No hay cabeza MTP en el repositorio, por lo que no se dispone de decodificación especulativa nativa.
- No se especifican los idiomas soportados ni sesgos conocidos; el modelo base es de terceros y sus limitaciones no se detallan en esta información.
- La licencia apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base nex-agi/Nex-N2.5-mini antes de desplegar en producción.
- El modo de pensamiento está desactivado por defecto en el comando de ejemplo; debe activarse por petición con `chat_template_kwargs.enable_thinking`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Nex-N2.5-mini-ROCmFP4-imatrix-GGUF
- Modelo base: https://huggingface.co/nex-agi/Nex-N2.5-mini
- Build estándar sin imatrix: https://huggingface.co/kingjones777/Nex-N2.5-mini-ROCmFP4-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencias de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
