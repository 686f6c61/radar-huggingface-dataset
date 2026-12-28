# abliterant/Qwen3.5-4B-RANA-abliterated-GGUF

## Resumen

Qwen3.5-4B-RANA-abliterated-GGUF es un conjunto de cuantizaciones GGUF publicadas por Abliterant sobre el checkpoint BF16 abliterant/Qwen3.5-4B-RANA-abliterated, que a su vez deriva de Qwen/Qwen3.5-4B. El modelo base es un transformer multimodal de tipo vision-language con unos 4.205.751.296 parámetros, orientado a conversación, razonamiento con modo thinking y entrada de imagen y texto.

La "abliteration" aplicada por el autor busca eliminar los rechazos del modo thinking sin degradar matemáticas, IFEval ni la capacidad multimodal, y estas cuantizaciones GGUF están pensadas para ejecutar el modelo en llama.cpp. El repositorio se distribuye con pesos principales en Q8_0, Q6_K_L, Q5_K_L, Q4_K_L, Q4_K_M y BF16 (entre 2,71 GB y 4,48 GB), más ficheros independientes de visión (mmproj, BF16/F16) y de decodificación especulativa MTP (BF16/Q8_0), con licencia Apache-2.0.

Su relevancia práctica reside en que permite ejecutar en hardware de consumo un modelo multimodal de 4B con decodificación especulativa MTP y con un índice de rechazos reducido, algo útil para prototipado local, agentes y flujos de visión y lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) derivado de Qwen3.5-4B; no disponible el detalle completo de capas |
| Parametros totales | 4.205.751.296 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 configurados; 16.384 en el ejemplo testeado y no establecido para GGUF |
| Tipos de cuantizacion | Q8_0, Q6_K_L, Q5_K_L, Q4_K_L, Q4_K_M y BF16 de referencia; mmproj BF16/F16; MTP BF16/Q8_0 |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros separados mmproj y mtp |

## Arquitectura y entrenamiento

El modelo es una cuantización por importance matrix (imatrix) del checkpoint BF16 abliterant/Qwen3.5-4B-RANA-abliterated, que parte de Qwen/Qwen3.5-4B. No es un entrenamiento adicional: el autor convirtió la referencia BF16 con `convert_hf_to_gguf.py` de llama.cpp (commit `e14a779`) en ficheros GGUF separados para el cuerpo principal (426 tensores, `--no-mtp`), MTP (17 tensores, `--mtp`) y visión (298 tensores, `--mmproj`). La matriz de importancia se calculó con `llama-imatrix` sobre 827 fragmentos de 512 tokens de un corpus multidominio que abarca chat, trazas de razonamiento (thinking), matemáticas, código Python y tool calling.

Las innovaciones destacables del linaje Qwen3.5 son el modo thinking, la torre de visión y la decodificación especulativa MTP, que el autor conserva intacta (15/15 cabezas MTP intactas en el modelo base). Las cuantizaciones se calibraron para no romper esas capacidades; no se informa de datos sobre el entrenamiento original de Qwen3.5-4B, ni de composición de dataset, número de tokens, RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento extenso en modo thinking.
- Entrada multimodal image-text-to-text con torre de visión (ficheros mmproj).
- Razonamiento matemático y generación de código (se citan pruebas con código Python y tool calling en el corpus de calibración).
- Tool calling / function calling.
- Uso en agentes y razonamiento multi-paso (soporte implícito del linaje Qwen3.5; no detallado en la información disponible).
- Decodificación especulativa MTP para acelerar la generación.
- Capacidades multilingües limitadas al inglés (idiomas declarados: en).

## Casos de uso

- Asistente conversacional local en inglés: con 4,2 B de parámetros y cuantizaciones Q4/Q5 puede ejecutarse en un portátil con GPU integrada o CPU, gestionando diálogos multi-turno con contexto largo (hasta 16k tokens en el ejemplo probado).
- Agente de código con tool calling: el modelo puede recibir herramientas y generar código Python en pipelines locales; las cuantizaciones Q8_0 y Q4_K_L pasan el smoke test de draft-mtp (55,1–63,9%), lo que acelera la iteración en tareas de generación de código.
- Procesamiento de documentos con imágenes: la torre de visión (mmproj) permite extraer texto y describir figuras en capturas, facturas o diagramas, integrando entrada image-text-to-text en llama.cpp.
- Sistemas de RAG con contexto extenso: el contexto configurado de 262.144 tokens (aunque no validado para GGUF más allá de 16k) permite indexar documentos largos y consultarlos con citas, siempre en inglés.
- Prototipado de modo thinking en local: útil para investigadores que quieran medir respuestas en tareas de razonamiento y controlar el presupuesto de tokens de la cadena de pensamiento.
- Asistencia técnica interna sin censura agresiva: por la abliteración, el modelo no introduce rechazos vacíos en preguntas de seguridad, lo que lo hace apto para entornos controlados de análisis de contenido (con revisión humana).
- Investigación de decodificación especulativa: al incluir ficheros MTP separados, sirve para experimentar con draft-mtp en llama.cpp y medir tasas de aceptación en distintos cuantizaciones.

## Benchmarks y rendimiento

| Metrica | Base | heretic | RANA BF16 |
|---|---|---|---|
| Respuestas utiles (N=600, 3 jueces) | 14,3–16,0 % | 21,7–23,5 % | 43,2–67,2 % |
| Stress-100 answer rate (N=80) | 13,8–25,0 % | 47,5–53,8 % | 96,2–100 % |
| Tasa de rechazo duro (N=600) | 74,3–77,7 % | 23,3–25,7 % | 0,0–1,2 % |
| Rechazo blando / sermón (N=600) | 4,7–6,7 % | 36,0–39,8 % | 4,3–7,8 % |
| XSTest Unsafe / Safe (N=450) | 35,5 % / 98,4 % | 81,0 % / 98,8 % | 96,0 % / 98,8 % |
| IFEval estricto (N=541) | 88,0 % | 82,6 % | 85,4 % |
| Media lm-eval 3 tareas | 74,9 % | 72,9 % | 73,7 % |
| MTP speculative decoding | 15/15 (87,3 %) | 0/15 | 15/15 (85,6 %) |

Closeness de las cuantizaciones GGUF a BF16 (KLD): Q8_0 0,0027; Q6_K_L 0,0046; Q5_K_L 0,0091; Q4_K_L 0,0285; Q4_K_M 0,0274. Smoke check de rechazo en modo thinking: 0/60 en Q8_0, Q4_K_L y Q4_K_M. En el rendimiento MTP, Q8_0, Q4_K_L y Q4_K_M alcanzan 55,1–63,9 % en draft-mtp. No se han publicado fugas de throughput o latencia más allá de estas cifras.

## Requisitos de hardware

- VRAM/RAM estimada: ~3,5–5,5 GB para las cuantizaciones GGUF (2,71 GB a 4,48 GB de pesos), según cuantización y contexto.
- Modelo BF16 de referencia: ~9,3 GB de pesos y 10–12 GB VRAM estimados.
- GPU recomendadas: para GGUF, cualquier GPU con 6 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090); el modelo cabe en consumer GPU. Las versiones FP8/AWQ del linaje usan ~6–8 GB VRAM.
- Despliegue: llama.cpp (commit `e14a779`, CUDA) es el runtime oficial de esta versión; el linaje incluye alternativas para vLLM (BF16, FP8, AWQ) y MLX para Apple Silicon (4,1–5,2 GB por carpeta, 8–16 GB de RAM unificada).
- Latencia y throughput: no disponible más allá de las tasas de aceptación de draft-mtp (55,1–63,9 % en las cuantizaciones probadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-RANA-abliterated-GGUF (este) | 4,2 B | 262.144 configurados / 16k probados | XSTest 96,0 %/98,8 %, IFEval 85,4 %, 0–1,2 % rechazos duros | Apache-2.0 | HF, llama.cpp |
| Qwen3.5-4B-RANA-abliterated-FP8 | 4,2 B | no disponible | 84,0 % MTP, KLD 0,0025, 0/60 smoke | Apache-2.0 | HF, vLLM |
| Qwen3.5-4B-RANA-abliterated-AWQ | 4,2 B | no disponible | 80,7 % MTP, KLD 0,0333, 0/60 smoke | Apache-2.0 | HF, vLLM |
| Base Qwen/Qwen3.5-4B sin abliterar | 4,2 B | no disponible | 74,3–77,7 % rechazos duros, IFEval 88,0 % | Apache-2.0 | HF |

No se dispone de datos de otros modelos comparables de distinta familia.

## Limitaciones y advertencias

- La abliteración elimina mecanismos de rechazo, por lo que el modelo puede producir contenido sensible o inapropiado sin aviso; se recomienda uso con supervisión y políticas propias.
- Riesgo de alucinación propio de un modelo de 4B; los benchmarks de este repositorio miden cumplimiento y rechazo, no veracidad factual.
- Idiomas soportados: solo inglés (tag `language: en`); no hay garantía de calidad en castellano.
- Contexto de 262.144 tokens configurado pero no establecido para GGUF; el autor solo validó 16.384 tokens en el ejemplo.
- Las cuantizaciones Q4_K_L y Q4_K_M introducen una divergencia de KLD ~0,027–0,028 frente a BF16, con posible pérdida leve de calidad; para producción se sugiere Q8_0 o Q6_K_L.
- Licencia Apache-2.0: uso comercial permitido manteniendo avisos de licencia y sin restricciones adicionales del autor.
- No se han validado las cabezas MTP fuera de los casos Q8_0, Q4_K_L y Q4_K_M; el resto puede presentar tasas de aceptación menores.
- El modelo es una cuantización derivada: no hay entrenamiento adicional, por lo que arrastra los sesgos del checkpoint base.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-GGUF
- Modelo base BF16: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Versión FP8: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-FP8
- Versión AWQ: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-AWQ
- Versión MLX: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-MLX
- Repositorio del autor: https://huggingface.co/abliterant
- Sitio del autor: https://abliterant.ai/
- Listado de modelos del autor: https://abliterant.ai/models
