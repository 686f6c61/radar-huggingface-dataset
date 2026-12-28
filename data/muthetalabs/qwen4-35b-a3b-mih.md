# MuThetaLabs/Qwen4-35B-A3B-Mih

## Resumen
Qwen4-35B-A3B-Mih es una coleccion de pesos cuantizados del modelo MoE multimodal Qwen/Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos), publicada por MuThetaLabs el 23 de diciembre de 2026. El modelo base combina una columna troncal de atencion y proyecciones recurrentes lineales con enrutadores de mezcla de expertos, y conserva intacta la torre de vision en BF16 nativo (`visual.*`).

La contribucion real del repositorio no es el modelo base, sino el formato de cuantizacion propietario `MIH1` (`TQT-c2`, "zero-LUT") y su runtime asociado, Haro Engine v1.1.0, que sirven contexto de 64K a 4M tokens con 7,97-15,47 GiB de pesos en GPUs de consumo de 8 a 24 GB y Apple Silicon de 16 GB. Los cuatro niveles publicados cubren desde un perfil Lite de 2,125 bits por peso hasta un Ultra de 15,47 GiB con un 96,34 % en QuantMark v1.0.

Es relevante porque demuestra una via de despliegue de un MoE de 35B con vision y contexto largo en hardware de consumo, con receipts de evaluacion abiertos (GPQA Diamond, AIME 2024+2025, LiveCodeBench-v6, RULER-13, MMMU, OCRBench). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con columna troncal de atencion y proyecciones recurrentes lineales (segun la model card del base); vision BF16 nativa |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | 64K a 4M tokens (soportado por el runtime Haro con Splat-KV); evaluado en RULER-13 a 64K, 128K y 256K |
| Tipos de cuantizacion | MIH1 (TQT-c2) en cuatro niveles: kv=8 (15,47 GiB), kv=6 / 2,833 bpw (11,72 GiB), kv=5 / 2,625 bpw (9,84 GiB), kv=4 / 2,125 bpw (7,97 GiB); capas no-expertas y vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.mih` (formato propietario MIH1, no safetensors ni GGUF) |

## Arquitectura y entrenamiento
El modelo base es un MoE disperso: de los 35B de parametros solo 3B se activan por token, de modo que el coste de inferencia por token se aproxima al de un modelo densidad-3B mientras la capacidad representacional corresponde a 35B. La model card describe una columna troncal con atencion y proyecciones recurrentes lineales, routers, normas, expertos compartidos y una torre de vision en BF16. Durante la cuantizacion, los embeddings, las proyecciones de atencion y de la columna troncal, los routers, las normas, los expertos compartidos y `visual.*` permanecen sin tocar: solo los expertos enrutados se codifican en formato MIH1.

MIH1 es un formato de trellis sin LUT (zero-LUT) con bits efectivos de 2,125 a 3,5 bpw segun nivel, resuelto con un solver Damped-TAP. La model card cita adaptacion de las matematicas offline de Fisher-probe y LDLQ de Kronecker bilateral de FITQ 2.0 (Apache-2.0, Morrowmake), sin redistribuir codigo ni formato de FITQ. El soporte de contexto largo se llama Two-Tier Splat-KV: en un test comparativo de 13 tareas de RULER a 64K sobre Qwen3-8B BF16 (RTX PRO 6000 96 GB), Splat-KV obtiene 96,15 % con 500,8 MiB de KV en GPU (18,40x menor) frente a 93,85 % y 9.216 MiB en BF16. El runtime incluye ademas Split-MoE con espejo de expertos en RAM de host y pesos de drafter especulativo externos DFlash2.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF/DPO del modelo base; el repositorio publica pesos cuantizados, no un reentrenamiento.

## Capacidades
- Razonamiento con modo thinking (etiquetas think) activado en todos los benchmarks publicados, con `max_tokens` de 131.072 en los runs de referencia.
- Codigo: LiveCodeBench-v6 con 119/175 (68,00 %) en el nivel Pro y 41/80 en la division Hard.
- Matematicas: MATH-500 con 489/500 (97,80 %) y AIME 2024+2025 con 54/60 (90,0 %) en el nivel Pro.
- Vision multimodal nativa en BF16: MMMU val con 632/900 (70,2 %) y OCRBench v1 con 872/1.000, sin recapturas, sobre una RTX 3090.
- Contexto largo con RULER-13: 89,81 % a 64K, 90,00 % a 128K y 95,00 % a 256K en Pro-24GB con Splat-KV.
- Decodificacion especulativa con drafter externo DFlash2.
- Generacion de texto general y conocimiento cientifico (GPQA Diamond 169/198 en Ultra; desglose por dominio en Balanced: fisica 79/86, quimica 71/93, biologia 12/19).
- Tool calling / function calling y soporte de agentes: no disponible (no se menciona en la informacion proporcionada).
- Idiomas soportados: no disponible.

## Casos de uso
- Analisis de repositorios y documentos largos: con contexto de 64K a 256K verificado en RULER-13, el modelo puede recibir varios ficheros completos o un acta extensa en una sola pasada; la cuantizacion a 9,84 GiB lo permite en una GPU de 16 GB sin caché KV en host.
- Asistentes de codigo con razonamiento: el 68 % en LiveCodeBench-v6 y el 90 % en AIME lo hacen util para depuracion de algoritmos y problemas de matematicas competitiva en entornos con GPU de consumo.
- Procesamiento OCR y extraccion de datos de facturas, formularios e informes escaneados: OCRBench v1 con 872/1.000 y MMMU con 70,2 % permiten pipelines documentales sin depender de un modelo de vision separado, con la torre visual a BF16 completo.
- Razonamiento cientifico asistido: GPQA Diamond con 84,34-85,35 % segun nivel, con desglose por dominio publicado, es adecuado para triaje y generacion de hipotesis en preguntas de posgrado, siempre con revision humana.
- Despliegue en estaciones de trabajo Apple Silicon de 16 GB: el nivel Lite (7,97 GiB) se ejecuta en Mac Mini M4 con mas de 40 tok/s, sin swap, util para analisis personal de documentos e inferencia offline.
- Servicio multi-usuario en un solo servidor: el nivel Ultra usa 15,47 GiB y alcanza 269,9 tok/s en GPQA y 353,6 tok/s en AIME sobre una RTX 3090 a 250 W; un servidor con dos 3090 o una 4090 de 24 GB puede atender peticiones concurrentes de razonamiento y vision.
- Evaluacion de agentes de razonamiento largo: el ahorro de tokens —2,75M en Ultra frente a 5,06M en Balanced para las mismas 198 preguntas de GPQA— reduce el coste por consulta en entornos donde el pensamiento expandido es la partida principal.

## Benchmarks y rendimiento

| Nivel | QuantMark v1.0 (70/70) | GPQA Diamond (198) | AIME 2024+2025 (60) | LiveCodeBench-v6 (175) |
|---|---|---|---|---|
| Ultra-24GB (kv=8, 15,47 GiB) | 96,34 % (KL 0,0373) | 169/198 (85,35 %) a 269,9 tok/s, 250 W RTX 3090 | 52/60 (86,67 %) a 353,6 tok/s | en ejecucion |
| Pro-24GB (kv=6, 11,72 GiB) | 93,51 % (KL 0,0672) | 168/198 (84,85 %) a 330,1 tok/s en 3090; 167/198 (84,34 %) a 143,6 tok/s en 4090 | 54/60 (90,0 %) en 4090 a 80 W; 53/60 (88,3 %) en 3090 a 250 W | 119/175 (68,00 %), Hard 41/80 |
| Balanced-16GB (kv=5, 9,84 GiB) | fast70 87,26 % (KL 0,1363) | 162/198 (81,82 %) a 154,9 tok/s, 5,06M tokens | 51/60 (85,0 %) a 181,2 tok/s | encolado |
| Lite-8GB (kv=4, 7,97 GiB) | fast70 79,85 % (KL 0,2250) | en ejecucion | 46/60 (76,67 %) a 185,9 tok/s, 100 % VRAM | encolado |

Comparaciones de referencia citadas en la model card: Pro-24GB con 92,24 % en QuantMark y 13,34 GiB frente a FITQ 2.0; RULER-13 con Pro-24GB + Splat-KV a 64K/128K/256K con 89,81 %/90,00 %/95,00 %; MMMU 632/900 y OCRBench 872/1.000. Los runs usan decodificacion greedy (temperatura 0, semilla 0), thinking activado y limites de potencia impuestos por hardware; los datos de Lite en Mac Mini M4 estan pendientes.

## Requisitos de hardware
- VRAM para pesos: 7,97 GiB (Lite), 9,84 GiB (Balanced), 11,72 GiB (Pro) y 15,47 GiB (Ultra); a eso se suma la KV cache, comprimida por Splat-KV (500,8 MiB por cada 64K en la prueba con Qwen3-8B) y las activaciones.
- GPU recomendadas por perfil: Ultra para 24 GB (RTX 3090, 4090, 5090); Pro para 24 GB y modos Split-MoE de 8-16 GB; Balanced para 16 GB; Lite para GPUs de 8-12 GB y Apple Silicon de 16 GB.
- Compatibilidad con GPU de consumo: si, todos los niveles caben en tarjetas de consumo; Lite ocupa el 100 % de la VRAM en GPUs de 12-16 GB.
- Apple Silicon: Lite y Balanced validados para 16 GB de memoria unificada (Mac Mini M4 por encima de 40 tok/s, sin swap).
- Opciones de despliegue: Haro Engine v1.1.0 (kernels CUDA propios para sm_75, sm_86, sm_89 y sm_120, y kernels Metal); no hay soporte anunciado para vLLM, llama.cpp, Ollama ni TGI con el formato `.mih`.
- Rendimiento medido: 269,9-362,8 tok/s en RTX 3090 a 250 W segun tarea y nivel; 143,6-185,9 tok/s en RTX 4090 a 80 W; 40+ tok/s en Mac Mini M4 con Lite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Mih (Pro-24GB) | 35B totales / 3B activos | 64K-4M declarados; 256K evaluados | QuantMark 93,51 %; GPQA 84,85 %; AIME 90,0 %; MMMU 70,2 % | Apache-2.0 | `.mih` |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B / 3B | no disponible en la informacion | no disponible (solo resultados de variantes cuantizadas) | no disponible | no disponible |
| FITQ 2.0 sobre el mismo base | 35B / 3B | no disponible | QuantMark 92,24 % con 13,34 GiB | Apache-2.0 (formato FITQ) | FITQ |
| Qwen3-8B (usado como baseline RULER) | 8B densos | 64K en la prueba | RULER 13 tareas a 64K: 93,85 % en BF16 | no disponible | safetensors BF16 |

La alternativa directa mas cercana es FITQ 2.0 sobre el mismo peso base: MIH1 Pro ocupa 11,72 GiB frente a 13,34 GiB y obtiene 93,51 % frente a 92,24 % en QuantMark.

## Limitaciones y advertencias
- Requiere el runtime Haro Engine: el formato `.mih` no es compatible con llama.cpp, vLLM, Ollama ni TGI, asi que la portabilidad de las herramientas existentes es nula.
- El modelo base se distribuye en BF16 y sus resultados no aparecen en la informacion; las cifras publicadas corresponden a variantes cuantizadas, no a la capacidad teorica del BF16.
- La degradacion por cuantizacion es medible: QuantMark cae de 96,34 % a 79,85 % entre Ultra y Lite, y GPQA de 85,35 % a 81,82 % entre Ultra y Balanced; el nivel Lite reduce ademas el AIME a 76,67 %.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de seguridad; el modo thinking con hasta 131.072 tokens no implica exactitud.
- Sesgos e idiomas: no hay informacion sobre sesgos ni sobre los idiomas cubiertos; la model card no lista idiomas soportados.
- Los datos de LiveCodeBench del nivel Ultra y de GPQA del nivel Lite estaban aun en ejecucion en la informacion disponible; las cifras de Mac Mini M4 para AIME tambien estan pendientes.
- Licencia Apache-2.0 sin restricciones de uso comercial explicitas en el repositorio, pero la evaluacion de condiciones de tercera parte (por ejemplo, las dependencias de kernels CUDA) no se detalla.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta, y el formato y los resultados los publica el propio autor: no hay validacion independiente.

## Enlaces
- Hugging Face: https://huggingface.co/MuThetaLabs/Qwen4-35B-A3B-Mih
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Haro (v1.1.0): https://github.com/MuThetaLabs/haro/tree/v1.1.0
- Codec y pruebas Lean 4 (v1.1.0): https://github.com/MuThetaLabs/mih/tree/v1.1.0
- Documentacion y explorador: https://muthetalabs.github.io/haro/
- Articulos: https://github.com/MuThetaLabs/papers
- Receipts de evaluacion: https://huggingface.co/datasets/MuThetaLabs/open-eval-receipts
- Calculadora de capacidad: https://huggingface.co/spaces/MuThetaLabs/haro-capacity-calculator
