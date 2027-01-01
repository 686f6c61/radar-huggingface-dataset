# karwin7664/BX-Gemma-4-31B-it-NVFP4-VTQ

## Resumen

BX-Gemma-4-31B-it-NVFP4-VTQ es una cuantización nativa en formato GGUF del modelo google/gemma-4-31B-it, publicada por el usuario karwin7664 dentro del ecosistema CUDAXceed / BlackwellXceed-Dense. Se compone de pesos cuantizados a NVFP4 (FP4 E2M1) y a una variante híbrida NVFP4 + VTQ (cuantización vectorial/lattice VTQ 1.0) pensada para GPU Blackwell (sm_100a/103a/120a/121a), con ficheros de 16,10 GiB y 13,98 GiB respectivamente. Incluye además un drafter de decodificación especulativa DFlash de 5 capas y bloque 16 (NVFP4 y VTQ_T4) derivado de z-lab/gemma-4-31B-it-DFlash.

El modelo resuelve el problema de ejecutar un LLM denso de unos 30 697 millones de parámetros en GPU de consumo de 16 GB (RTX 5070 Ti, RTX 5080) y de 32 GB (RTX 5090) manteniendo el modelo completo en VRAM, algo que un checkpoint en BF16/FP16 (unos 61 GB) hace inviable. Es relevante porque combina cuantización FP4 nativa a nivel de tensor core, VTQ sin calibración y decodificación especulativa para reducir latencia en un mismo paquete de pesos y herramienta de inferencia.

El repositorio ocupa 34,0 GB en el Hub y acumula 3 692 descargas desde su publicación el 21 de diciembre de 2026. No es un modelo entrenado desde cero: la modelación (arquitectura, datos de entrenamiento y alineamiento) corresponde íntegramente a Gemma 4 31B IT de Google, y la contribución del autor se limita a cuantización, empaquetado y verificación de integridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base google/gemma-4-31B-it); la cuantización se distribuye como blackwellxceed-dense / GGUF |
| Parametros totales | 30.697.345.751 (según metadatos del Hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la model card menciona configuración de 64K KV para RTX 5090) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1) nativa; Win16G híbrido NVFP4 (atención, FFN global y cabeza) + VTQ_T3P5 (FFN local); drafter en NVFP4 y VTQ_T4 |
| Idiomas soportados | no disponibles en metadatos; la verificación reporta generación coherente en inglés y coreano |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (v3 para la variante VTQ); tamaño de repo 34,0 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 31B IT: un transformer denso de 30,7 millares de millones de parámetros, propiedad de Google, sobre el que no se dispone en esta fuente de detalles de número de capas, cabezas, composición del dataset ni etapas de RLHF/DPO. La contribución del publicador es exclusivamente de cuantización: conversión directa del checkpoint oficial a GGUF con pesos en NVFP4 E2M1 para ejecución nativa en tensor cores Blackwell, y una variante "Win16G" que mantiene en NVFP4 la atención, la FFN global y la cabeza de salida, y cuantiza la FFN local con VTQ_T3P5 (cuantizador vectorial/lattice VTQ 1.0 sin calibración, formato GGUF v3).

La innovación destacable del paquete es la decodificación especulativa integrada: se incluyen dos drafter DFlash de 5 capas y bloque 16, uno en NVFP4 nativo (824 MiB) y otro en VTQ_T4 (756 MiB), derivados de z-lab/gemma-4-31B-it-DFlash, con verificación sin pérdida declarada por el autor ("lossless speculative verification"). Todos los artefactos se verifican con sumas SHA256 recogidas en SHA256SUMS.txt.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Gemma 4 31B IT.
- Modo instructivo (etiquetas de chat propias de Gemma, con etiquetas think si la versión base las emplea; la model card de esta cuantización no las detalla).
- Generación de código y tareas técnicas generales: no hay resultados de benchmark publicados en esta ficha que cuantifiquen su nivel, pero la base es un modelo instructivo generalista de 31B.
- Multiidioma: la verificación del autor cubre inglés y coreano; el listado oficial de idiomas soportados no está disponible en los metadatos.
- Decodificación especulativa con drafter DFlash incluido (bloque 16, 5 capas), activable para reducir la latencia de generación.
- Ejecución configurada para GPU Blackwell (sm_100a/103a/120a/121a); compatible declarada con Ada (sm_89, puente NVFP4→FP8 QMMA) y Hopper (sm_90a, W4A8-FP8 WGMMA).
- Tool calling / function calling: no confirmado en la información proporcionada para esta conversión; depende de la plantilla de chat del modelo base.
- Modo agente y razonamiento multi-paso: no documentado específicamente en esta ficha.

## Casos de uso

- Despliegue local de un modelo de 31B en RTX 5070 Ti / 5080 de 16 GB: el fichero Win16G NVFP4-VTQ (13,98 GiB) junto con el drafter VTQ_T4 (756 MiB) permite cargar el modelo completo en VRAM, algo imposible con el checkpoint oficial en FP16/BF16 (~61 GB).
- Servicio de chat en Windows (WDDM): el binario VTQ_T4 está etiquetado explícitamente para WDDM de 16 GB, un escenario habitual en estaciones de trabajo con una sola GPU de consumo donde la gestión de memoria del driver es más restrictiva.
- Generación interactiva de baja latencia: activando el drafter DFlash (5 capas, bloque 16) se aprovecha decodificación especulativa con verificación sin pérdida declarada, útil para asistentes con respuesta en streaming y muchas llamadas cortas.
- Análisis de documentos largos: la model card indica que la configuración NVFP4 de 16,10 GiB admite 64K de KV en RTX 5090, lo que permite resumir contratos, informes o logs extensos sin trocear el contexto.
- Prototipado de pipelines de CI/CD con GPU Blackwell: el paquete incluye el motor CUDAXceed y forka dedicados (BlackwellXceed-Dense, HopperXceed-Dense, AdaXceed-Dense), lo que facilita reproducir un entorno de inferencia fijo por arquitectura en builds automatizados.
- Investigación y benchmarking de cuantización FP4: el repositorio publica configuraciones verificadas en silicio (EN y KO) y el cuantizador VTQ 1.0 sin calibración, siendo un banco de pruebas reproducible para comparar NVFP4 pura frente a híbridos NVFP4+VTQ.
- Evaluación de despliegue en cloud: la model card enlaza una plantilla de un clic para Vast.ai y RunPod, pensada para pruebas puntuales de una GPU de 16-32 GB sin infraestructura propia.

## Benchmarks y rendimiento

La información disponible no incluye resultados de benchmarks de conocimiento o código (MMLU, HumanEval, GSM8K, etc.). El autor publica únicamente verificaciones de funcionamiento en hardware físico con el conjunto `sparkDash` en inglés y `sparkDash-KO` en coreano, con la afirmación de coherencia y verificación especulativa sin pérdida, así como una tabla de rendimiento cuyo contenido cuantitativo (tok/s y E[tau]) aparece truncado en la fuente.

| Dato | Resultado disponible |
|---|---|
| Benchmarks de conocimiento (MMLU, GSM8K, HumanEval) | no disponible |
| Throughput medido (tok/s) | tabla presente en la model card, valores no reproducibles en la información proporcionada |
| E[tau] (factor de aceptación especulativa) | no disponible (tabla truncada) |
| Suite de evaluación | sparkDash (EN) + sparkDash-KO (KO), best-of-3, temperaturas 0.0 y 0.7 |
| Hardware de verificación | Blackwell sm_120a: RTX 5070 Ti 16 GB, RTX 5080 16 GB, RTX 5090 32 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: 16,10 GiB (NVFP4 nativo) y 13,98 GiB (Win16G NVFP4 + VTQ_T3P5); añadir 824 MiB o 756 MiB si se usa el drafter DFlash. El KV cache de 64K exige margen adicional (la model card lo asigna a RTX 5090 de 32 GB).
- GPU objetivo principal: Blackwell (B200, B300 Ultra, RTX PRO 6000, serie RTX 50, DGX Spark), con kernels nativos NVFP4 en sm_100a/103a/120a/121a.
- GPU compatibles: Ada Lovelace (RTX 40, L40S, RTX 6000 Ada, sm_89) con puente NVFP4→FP8 QMMA; Hopper (H100 SXM5/PCIe/NVL, H200, GH200, sm_90a) con W4A8-FP8 WGMMA nativo.
- Cabe en GPU de consumo: sí, en RTX 5070 Ti 16 GB y RTX 5080 16 GB con la variante Win16G; en RTX 5090 32 GB con la NVFP4 completa más drafter y 64K de KV.
- Opciones de despliegue: motores CUDAXceed v1.1.0 y forks BlackwellXceed-Dense, AdaXceed-Dense, HopperXceed-Dense; cuantizador VTQ 1.0 para reproducir la conversión. No se documenta compatibilidad con vLLM, TGI, llama.cpp ni Ollama estándar.
- Latencia y throughput: no disponibles de forma cuantitativa en la información proporcionada.
- Plantillas cloud: Vast.ai (template_id f6573c917af02626ce43018beaf2dbfd) y RunPod, orientadas a verificación de requisitos de hardware en cinco segundos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Gemma-4-31B-it-NVFP4-VTQ (este) | 30,7 B (denso) | no disponible (64K KV sugerido en RTX 5090) | GGUF: NVFP4 y NVFP4+VTQ, + drafter DFlash | gemma | Hub de Hugging Face, motores CUDAXceed |
| google/gemma-4-31B-it (modelo base) | 30,7 B (denso) | no disponible en esta ficha | safetensors en BF16/FP16 (no confirmado) | gemma | Hub oficial de Google |
| z-lab/gemma-4-31B-it-DFlash (drafter de referencia) | 5 capas, bloque 16 (drafter) | no disponible | pesos del drafter citado por la model card | no disponible | Hub de Hugging Face |
| Otras cuantizaciones GGUF de Gemma 4 31B (Q4/Q5) | 30,7 B | dependiente del motor | GGUF estándar (llama.cpp) | gemma | ecosistema llama.cpp / Ollama |

La comparativa se limita a los elementos referenciados en la fuente; no hay datos de rendimiento ni de contexto para el modelo base ni para el drafter, y no se dispone de benchmarks que permitan ordenar estas variantes por calidad o velocidad.

## Limitaciones y advertencias

- Licencia Gemma: el uso comercial está sujeto a los términos de Google (Gemma Terms of Use) y a la política de uso prohibido; conviene revisarla antes de producción.
- Exclusividad de motor: el paquete no declara compatibilidad con runtimes estándar (llama.cpp, vLLM, TGI, Ollama); fuera del ecosistema CUDAXceed los GGUF NVFP4/VTQ probablemente no sean interpretables.
- Dependencia de arquitectura: el fichero NVFP4 nativo requiere GPU Blackwell; en Ada o Hopper la ejecución depende del puente a FP8/WGMMA, con impacto de rendimiento no publicado.
- Riesgo de alucinación: el modelo base es de tipo instructivo sin verificación de hechos; la cuantización a 4 bits puede ampliar el deterioro en tareas numéricas y de código, aunque no se publican métricas que lo cuantifiquen.
- Idiomas: solo se confirma inglés y coreano en las pruebas del autor; el resto del multilingüismo de Gemma 4 no está acreditado para esta conversión.
- Sesgos: no se documentan evaluaciones de sesgo o seguridad para esta cuantización; los sesgos del base no se atenúan con la cuantización.
- Integridad: el aislamiento de la precisión queda supeditado a la verificación SHA256 (SHA256SUMS.txt); conviene comprobar las sumas tras la descarga.
- Datos incompletos: no hay contexto oficial ni resultados de benchmarks cuantificados; el repositorio no tiene "likes" ni ficha de pipeline en el Hub.
- Fecha y autoría: repositorio publicado por un usuario individual (karwin7664), no por Google; la cadena de custodia del modelo cuantizado no está auditada por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-31B-it-NVFP4-VTQ
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Drafter especulativo: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Motor unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Discusiones y benchmarks del ecosistema: https://github.com/wjsghk7664/Discussions
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Plantilla y control de hardware en cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Plantilla Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd
- RunPod: https://runpod.io
- Perfil en X: https://x.com/CudaXceed
- Patrocinio del proyecto: https://github.com/sponsors/wjsghk7664
