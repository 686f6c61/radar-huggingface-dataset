# iamkrazee/Bonsai-2-27b-Frankenlooped-PQ2-GGUF

## Resumen

Bonsai-2-27b-Frankenlooped-PQ2-GGUF es una variante experimental del modelo Ternary-Bonsai-2-27B, publicada por el usuario iamkrazee en Hugging Face. Se construye mediante una tecnica de "frankenloop": se duplican ocho bloques transformer de la zona media del backbone (capas 28 a 35), pasando de 64 a 72 capas y anadiendo aproximadamente 4000 millones de parametros, hasta un total de 29.940.148.032 parametros segun los safetensors del repositorio. El objetivo declarado es combinar la eficiencia de memoria de la cuantizacion ternaria PQ2_0 con una mayor profundidad de razonamiento en cadena.

El modelo parte de la familia Qwen 3.5 (arquitectura hibrida de atencion y SSM, con embedding_dim de 5120) y hereda el caracter "abliterated" y sin censura de sus modelos base. Se distribuye unicamente en formato GGUF con cuantizacion Polar de 2 bits (PQ2_0) y transformada de Hadamard, lo que reduce el peso del fichero a unos 7,5 GB, permitiendo su ejecucion en GPU de consumo como una RTX 3060 o una Intel Arc B580. La longitud de contexto nativa es de 262.144 tokens, aunque el autor recomienda operar entre 65.536 y 131.072 tokens.

Su relevancia actual reside en la propuesta de un modelo de casi 30.000 millones de parametros que cabe en menos de 8 GB de VRAM y mantiene velocidades de generacion superiores a las de un 27B denso en Q4 sobre el mismo hardware. Es, sin embargo, un artefacto de nicho: un merge comunitario sin evaluacion estandarizada, orientado a experimentacion con cuantizacion extrema y despliegue en GPUs Intel Arc mediante SYCL o Vulkan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido atencion/SSM (backbone Qwen 3.5), con 8 capas medias duplicadas (frankenloop) |
| Parametros totales | 29.940.148.032 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; recomendado 65.536-131.072 |
| Tipos de cuantizacion | PQ2_0 (Polar Quantization de 2 bits con transformada de Hadamard) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 8,9 GB; fichero principal ~7,5 GB) |
| Capas | 72 (64 base + 8 ciclos duplicados) |
| Dimension de embedding | 5120 |
| Plantilla de prompt | ChatML |
| Vision | Si, mediante `Ternary-Bonsai-2-27B-mmproj-F16.gguf` |
| Alineacion | Uncensored / abliterated (Heretic v2) |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado desde cero: es un merge de pesos construido sobre `prism-ml/Ternary-Bonsai-2-27B-gguf`, con `mradermacher/Qwen3.8-27B-Uncensored-v3-GGUF` como referencia comparativa y `DavidAU/Qwen3.8-31B-Looping-Transformer-Ablit-Heretic-ARA-Uncensored` como inspiracion arquitectonica. La operacion de frankenloop consiste en duplicar los bloques 28 a 35, introduciendo un ciclo de recurrencia en la zona media del stack antes de la consolidacion final de la representacion. Segun el autor, esto anade profundidad de razonamiento multi-paso a costa de un incremento de parametros de aproximadamente 4.000 millones.

La cuantizacion PQ2_0 aplica una transformada de Hadamard seguida de cuantizacion polar a 2 bits, un esquema poco habitual que busca preservar la informacion direccional de los pesos con un coste de almacenamiento minimo. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron fases de RLHF o DPO en los modelos de origen; el autor tampoco documenta el proceso de abliteration mas alla de indicar que elimina los rechazos. No se mencionan innovaciones como decodificacion especulativa ni atencion lineal mas alla de la propia arquitectura hibrida heredada.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento multi-paso reforzado por la duplicacion de capas medias, orientado a cadenas de pensamiento densas.
- Seleccion de herramientas y llamadas a funciones, segun el autor con mejor comportamiento que el Bonsai ternario original.
- Procesamiento de imagenes mediante el proyector multimodal mmproj en F16.
- Capacidad multilingue limitada al ingles.
- Modo sin censura: el ajuste abliterated elimina rechazos y respuestas moralizantes.
- Contexto largo de hasta 262.144 tokens, con KV cache cuantizable a q4_0 para mantenerlo en VRAM.
- No se documenta soporte explicito de agentes autonomos, audio ni modo thinking con etiquetas especificas.

## Casos de uso

- Razonamiento en cadena sobre documentos largos: con 128k tokens de contexto efectivo y KV cache en q4_0, el modelo puede analizar contratos, informes o bases de codigo extensas sin recuperacion externa.
- Despliegue en estaciones de trabajo con GPU Intel Arc: el soporte SYCL y Vulkan del backend llama.cpp-prism permite ejecutarlo en tarjetas Battlemage de 24 GB con amplio margen de VRAM.
- Prototipado en GPU de consumo: con 7,5 GB de huella, cabe en una RTX 3060 de 12 GB o una RTX 4060, dejando espacio para el contexto y otros procesos.
- Asistentes conversacionales sin filtros editoriales: util para investigacion sobre comportamiento de modelos sin alineacion o para generar contenido creativo sin restricciones de rechazo.
- Analisis de imagenes combinado con texto: el proyector mmproj permite describir capturas, diagramas o documentos escaneados junto a instrucciones textuales.
- Evaluacion de tecnicas de cuantizacion extrema: sirve como banco de pruebas para comparar PQ2_0 frente a Q4_K_M o Q2_K en tareas de razonamiento.
- Experimentacion con arquitecturas looped: investigadores pueden medir el efecto de duplicar capas medias sobre la calidad frente al Bonsai ternario de 64 capas.

## Benchmarks y rendimiento

Los unicos datos disponibles son mediciones de `llama-bench` realizadas por el autor en una estacion HP Z4 G4 con Intel Arc Pro B60 (24 GB GDDR6, bus PCIe Gen 3) usando la rama `llama.cpp-prism`. No hay resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones de calidad.

| Modelo | Backend | VRAM | pp512 (t/s) | tg64 (t/s) |
|---|---|---|---|---|
| Frankenloop 72L (este modelo) | SYCL | 7,46 GiB | 855,26 | 32,29 |
| Frankenloop 72L (este modelo) | Vulkan | 7,46 GiB | 394,28 | 24,27 |
| Ternary-Bonsai-2 27B vanilla (64L) | SYCL | 6,70 GiB | 956,42 | 36,43 |
| Ternary-Bonsai-2 27B vanilla (64L) | Vulkan | 6,70 GiB | 413,25 | 10,90 |
| Qwen 3.8 27B denso (Q4) | SYCL | 15,60 GiB | ~420,00 | ~14,20 |
| Qwen 3.8 27B denso (Q4) | Vulkan | 15,60 GiB | ~320,00 | ~13,50 |

El autor senala que la duplicacion de capas cuesta aproximadamente un 11 % de throughput en SYCL frente al Bonsai ternario original, y que el modelo es unas 2,3 veces mas rapido en generacion que un 27B denso en Q4 ocupando menos de la mitad de VRAM. No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: aproximadamente 7,5 GB para los pesos en PQ2_0; el KV cache para 128k tokens en q4_0 requiere varios GB adicionales, pero cabe en una tarjeta de 24 GB.
- GPU recomendadas: Intel Arc Pro B60 o B580 (backend SYCL con oneAPI Level-Zero o Vulkan con Mesa coopmat), RTX 3060/4060 de 12 GB u 8 GB, Apple Silicon con memoria unificada.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 8 GB (con contexto moderado) y Arc B580/B60.
- Opciones de despliegue: llama.cpp (rama `llama.cpp-prism`), Ollama y otros frontends compatibles con GGUF; no se documenta soporte en vLLM ni TGI para este formato de cuantizacion.
- Throughput medido: 32,29 t/s de generacion y 855,26 t/s de procesamiento de prompt en SYCL sobre Arc Pro B60; 24,27 t/s y 394,28 t/s en Vulkan.
- Para vision se necesita ademas el fichero `Ternary-Bonsai-2-27B-mmproj-F16.gguf`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Huella / cuantizacion | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Bonsai-2 27B Frankenlooped (este) | ~29,9 B | 262.144 | 7,5 GB / PQ2_0 2 bits | Apache 2.0 | 32,3 t/s (SYCL, Arc B60) |
| Ternary-Bonsai-2 27B vanilla | ~27 B | no disponible | 6,7 GB / ternario | Apache 2.0 (heredada) | 36,4 t/s (SYCL, Arc B60) |
| Qwen 3.8 27B denso | ~27 B | no disponible | 15,6 GB / Q4 | no disponible | ~14,2 t/s (SYCL, Arc B60) |
| Qwen3.8-27B-Uncensored-v3 | ~27 B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a datos de velocidad y huella de memoria; no hay evaluaciones de calidad que permitan contrastar razonamiento, codigo o matematicas entre estos modelos.

## Limitaciones y advertencias

- Modelo de merge comunitario sin evaluacion estandarizada: no hay datos de MMLU, HumanEval ni GSM8K que respalden las afirmaciones sobre mejora en razonamiento.
- Solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- El ajuste abliterated elimina los rechazos, lo que incrementa el riesgo de generar contenido danino, sesgado o ilegal sin filtros; requiere moderacion externa en produccion.
- Riesgo de alucinacion elevado por la cuantizacion a 2 bits, que degrada la fidelidad de los pesos frente a Q4 o Q8.
- La cuantizacion PQ2_0 depende de la rama `llama.cpp-prism`; la compatibilidad con versiones estandar de llama.cpp, Ollama o vLLM no esta garantizada.
- Los benchmarks proceden de un unico equipo con GPU Intel Arc y no se han replicado en CUDA o ROCm; el rendimiento en NVIDIA puede diferir.
- El contexto nativo de 256k es teorico: el autor recomienda no superar 131k y la calidad mas alla de esa marca no esta documentada.
- El repositorio tiene muy poca traccion (669 descargas, 1 like) y fue creado en noviembre de 2026; no hay garantia de mantenimiento ni soporte.
- La licencia Apache 2.0 se hereda de los modelos base, pero la cadena de merges y el origen de los datos de entrenamiento originales no estan completamente documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamkrazee/Bonsai-2-27b-Frankenlooped-PQ2-GGUF
- Modelo base principal: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Referencia comparativa: https://huggingface.co/mradermacher/Qwen3.8-27B-Uncensored-v3-GGUF
- Inspiracion arquitectonica: https://huggingface.co/DavidAU/Qwen3.8-31B-Looping-Transformer-Ablit-Heretic-ARA-Uncensored
- Repositorio de llama.cpp (rama prism, no enlazada explicitamente en la model card): https://github.com/ggml-org/llama.cpp
