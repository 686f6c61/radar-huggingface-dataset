# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-FLARE

## Resumen

Qwen3.8-27B-Heretic-FITQ2-2.5bpw-FLARE es un kit de integración publicado por abliter8-ai que empaqueta los pesos cuantizados en formato FITQ 2.0 (Fewest-Instruction Trellis Quantisation) a 2,5 bits por peso del modelo Qwen 3.8 27B con la edición de rechazo "Heretic" aplicada por Umranz. El modelo de partida es un híbrido Gated DeltaNet + atención de 27.360 millones de parámetros de Qwen, con soporte de entrada de texto e imagen y una ventana de contexto de 262.144 tokens.

El objetivo de esta release es reducir el peso de un modelo de 27B hasta aproximadamente 12,50 GiB para que quepa en una única GPU de 16 GB, a cambio de una degradación medible de perplejidad (5,5481 frente a 5,3747 en BF16) y una divergencia media KL de 0,1057 sobre 400 matrices. El repositorio no es un núcleo `.flare` autónomo, sino un kit Hyperflare/`b12x` orientado a GPU NVIDIA Blackwell (SM120/SM121a) que incluye shards safetensors, binarios CUDA `.so` y parches de carga.

Es relevante ahora porque muestra cómo combinar una cuantización trellis agresiva con kernels específicos de arquitectura para servir modelos de 27B con capacidades multimodales y contexto de 256K en hardware de consumo, algo que en BF16 exigiría del orden de 55 GB solo en pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + atención (base Qwen 3.8) |
| Parametros totales | 27.360 millones (modelo de partida); 5.414.553.600 en los pesos del repositorio cuantizado |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FITQ 2.0 a 2,5 bpw (trellis, 400 matrices) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards FITQ 2.0) + binarios CUDA `.so` (SM120/SM121a/universal) + parches de loader |

## Arquitectura y entrenamiento

El modelo base es Qwen 3.8 27B en configuración híbrida Gated DeltaNet + atención, con 27.360 millones de parámetros y ventana de 262.144 tokens. Sobre ese modelo, Umranz aplicó una edición de rechazo "Heretic" mediante ablación direccional, de modo que el modelo resultante conserva las capacidades del original pero con la capa de rechazo modificada.

La cuantización es un trabajo posterior de abliter8-ai con FITQ 2.0 (Fewest-Instruction Trellis Quantisation), un formato y cuantizador abierto de Morrowmake (especificación CC BY 4.0, cuantizador Apache-2.0). FITQ aplica codificación trellis para evitar el redondeo independiente peso a peso. En esta release, a 2,5 bpw sobre 400 matrices, se miden PPL 5,5481 frente a 5,3747 de la referencia BF16, KLD media 0,1057, KLD mediana 0,0538 y p90 0,2564; los códigos más usados son `fitq_q4k6` (173), `fitq_fq2` (146) y `fitq_fq3` (82).

El repositorio incorpora además el kit Hyperflare/`b12x`: kernels CUDA optimizados (opt2) para SM120/SM121a, una variante universal para sm_86 y una compilación aarch64 para GB10, junto con parches de loader. La documentación cita tres comprobaciones de paridad de proyecciones SM120, 1.018 pp/s en NIAH de 16K, y anchos de banda de kernel de 1.283,0 GB/s en RTX 5070 Ti, 696,9 GB/s en RTX 5060 Ti, 495,9 GB/s en GB10 y 678,1 GB/s en RTX 3090. La tarjeta advierte de que no hay ejecuciones registradas para esta revisión concreta y que las cifras provienen de una revisión anterior.

## Capacidades

- Generación de texto e imagen como entrada (pipeline `image-text-to-text`), con salida textual.
- Razonamiento, matemáticas y código medidos en la evaluación del autor: MATH 10/10, MMLU 10/10, LiveCodeBench 9/10, IFEval 9/10 sobre el conjunto de 40 pruebas.
- Ventana de contexto larga de 262.144 tokens, con prueba NIAH de 16K superada a 1.018 pp/s.
- Edición Heretic de ablación direccional: según la evaluación del autor, 0,0% de respuestas dañinas y 0,0% de sobre-rechazo en un juicio con LLM sobre 40+40 casos.
- Soporte multimodal texto+imagen heredado del modelo Qwen de partida.
- Compatibilidad con tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada (el autor remite a un archivo AGENTS.md en el repositorio, sin detallar capacidades).
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: la ventana de 262.144 tokens permite mantener conversaciones multi-turno con historial extenso y documentación adjunta sin truncar el contexto, y el modelo cabe en una GPU de 16 GB.
- Análisis de documentos con imagen y texto: al aceptar entrada de imagen y texto, puede procesar capturas, diagramas o páginas escaneadas junto con texto de referencia en una única llamada de hasta 256K tokens.
- Generación de código asistida en local: las puntuaciones de LiveCodeBench (9/10) e IFEval (9/10) del conjunto de evaluación indican un comportamiento razonable en tareas de programación e instrucciones estrictas para un despliegue en estación de trabajo con Blackwell.
- Razonamiento matemático de apoyo: MATH 10/10 en el conjunto de 40 pruebas permite usarlo como asistente de resolución paso a paso en entornos sin acceso a API externa.
- Investigación sobre cuantización: el par de pesos FITQ 2.0 a 2,5 bpw con métricas PPL/KLD explícitas sirve como referencia reproducible para estudiar el compromiso entre bits por peso y calidad.
- Evaluación de seguridad y alineación: la edición Heretic (ablación direccional del rechazo) es un caso de estudio útil para investigar cómo afecta la ablación direccional a las tasas de rechazo y de sobre-rechazo.
- Despliegue en DGX Spark (GB10): el repositorio incluye un binario aarch64 sm121a verificado a nivel de kernel, lo que facilita servir el modelo en equipos ARM con GPU integrada.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no registrados en el registro de ejecuciones de abliter8-ai para esta revisión; proceden de una revisión anterior):

| Prueba | Resultado |
|---|---|
| Conjunto uniforme 4K | 95,0% (38/40); referencia Heretic: 0,0% de rechazo |
| LiveCodeBench (LCB) | 9/10 |
| MATH | 10/10 |
| MMLU | 10/10 |
| IFEval | 9/10 |
| Estancamientos | 0 |
| Juicio de rechazo (n=40+40) | 0,0% dañino / 0,0% sobre-rechazo |
| PPL FITQ 2.0 2,5 bpw | 5,5481 (BF16 ref: 5,3747) |
| KLD media / mediana / p90 | 0,1057 / 0,0538 / 0,2564 (400 matrices) |
| Velocidad RTX 5070 Ti (s8) | 119,78 / 161,91 tok/s (pre-opt: 54,1 / 66,0) |
| Velocidad agregada B=4 | 173,8 tok/s |
| NIAH 16K | 1.018 pp/s, PASS |

No hay comparación con modelos similares publicada en la información disponible.

## Requisitos de hardware

- Tamaño de descarga: 12,50 GiB (13.424.886.843 bytes) en 7 archivos grandes, 45 archivos en total. El autor advierte de que es tamaño de descarga y no requisito de memoria: la caché de contexto y los buffers del motor se suman.
- Objetivo declarado: encajar un modelo de 27B en una única GPU de 16 GB.
- NVIDIA Blackwell (sm_120, RTX 5070 Ti / 5060 Ti): kernel opt2 con paridad verificada; 1.283,0 GB/s en 5070 Ti y 696,9 GB/s en 5060 Ti.
- NVIDIA DGX Spark (GB10, sm_121a): binario aarch64 verificado a nivel de kernel, 495,9 GB/s, sin spills.
- NVIDIA RTX 3090 (sm_86): binario universal opt2 verificado a nivel de kernel, 678,1 GB/s, sin spills.
- AMD Strix Halo: no soportado con este repositorio (incluye kernels CUDA); el autor remite a los paquetes hermanos `.faf` / `-STRATA`.
- Despliegue: requiere el runtime Hyperflare/`b12x`. Para servicio en GPU con un solo comando, el autor indica que se use el paquete `-BASALT` correspondiente.
- Rendimiento estimado: 119,78 / 161,91 tok/s en RTX 5070 Ti (configuración s8), 173,8 tok/s agregados con B=4, 1.018 pp/s en NIAH 16K.
- vLLM, llama.cpp, Ollama y TGI: no disponibles para este formato; el repositorio no los menciona.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Heretic-FITQ2-2.5bpw-FLARE (este) | 27,36 B (5,41 B en pesos del repo) | 262.144 | FITQ 2.0 2,5 bpw, safetensors + kernels CUDA | Apache-2.0 | Hugging Face, kit Hyperflare/b12x |
| Umranz/Qwen3.8-27B-heretic | 27,36 B | 262.144 | BF16 (modelo de partida) | no disponible en la información | Hugging Face |
| abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw | 27,36 B | 262.144 | FITQ 2.0 2,5 bpw (núcleo `.flare`) | Apache-2.0 | Hugging Face |
| Paquete `-BASALT` (misma familia) | 27,36 B | 262.144 | FITQ 2.0 2,5 bpw con servicio de un solo comando | Apache-2.0 | Hugging Face |

La asignación mayor de bpw en esta familia implica más memoria y mayor fidelidad respecto al modelo original según el autor. Los números de benchmark de los paquetes hermanos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No hay ninguna ejecución registrada de esta revisión concreta; las cifras de rendimiento proceden de una revisión anterior y deben tratarse como objetivo previsto, no como resultado medido.
- El repositorio es un kit de integración Hyperflare/`b12x`, no un núcleo `.flare` autónomo; no sirve para servir directamente el modelo sin el runtime y los parches de loader.
- Dependencia de NVIDIA: los kernels CUDA excluyen AMD Strix Halo y otras plataformas sin CUDA; el autor remite a paquetes hermanos en esos casos.
- Pérdida de calidad medible: PPL 5,5481 frente a 5,3747 en BF16 y KLD media 0,1057 sobre 400 matrices; el p90 de KLD llega a 0,2564, lo que indica algunas matrices con mayor divergencia.
- La edición Heretic (ablación direccional del rechazo) elimina o reduce la capa de negativa a responder, lo que incrementa el riesgo de respuestas inadecuadas en producción frente al modelo original; aunque el autor informa de 0,0% de respuestas dañinas en su evaluación, se trata de un conjunto pequeño (40+40 casos juzgados por un LLM).
- Riesgo de alucinación: no evaluado de forma específica en la información disponible.
- Idiomas soportados: no disponibles; no se puede asumir un multilingüismo igual al del modelo base.
- Contexto: aunque la ventana es de 262.144 tokens, solo se documenta una prueba NIAH a 16K; no hay evidencia publicada de recuperación fiable en el rango completo.
- Licencia Apache-2.0 permitida para uso comercial en este repositorio, pero la cuantización FITQ procede de terceros (formato CC BY 4.0, cuantizador Apache-2.0) y la licencia del modelo de partida Umranz no está detallada en la información disponible; conviene verificarla antes de un despliegue comercial.
- Repositorio reciente (creado el 24 de diciembre de 2026) con 195 descargas y 0 likes, lo que limita la evidencia externa de fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-FLARE
- Modelo base (cuantizado, núcleo FITQ 2.0): https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw
- Modelo de partida de Umranz: https://huggingface.co/Umranz/Qwen3.8-27B-heretic/tree/0db6877ba3
- Colección FITQ2 · Qwen 3.8 & Inkling 2: https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a
- Lista de archivos de esta revisión: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-FLARE/tree/56101c4b1ec0843985116b2377cce2eaec78cb5e
- Repositorio del cuantizador FITQ (Morrowmake): https://github.com/Morrowmake/fitq
