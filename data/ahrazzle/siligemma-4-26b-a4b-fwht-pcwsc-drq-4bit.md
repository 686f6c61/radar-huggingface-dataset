# ahrazzle/SiliGemma-4-26B-A4B-FWHT-PCWSC-DRQ-4bit

## Resumen
SiliGemma-4-26B-A4B-FWHT-PCWSC-DRQ-4bit es un checkpoint cuantizado de `google/gemma-4-26B-A4B-it`, un modelo vision-lenguaje de mezcla de expertos (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. Lo publica el usuario `ahrazzle` (Moissanite Labs) como iteracion de investigacion, con el objetivo de comprimir los pesos originales en BF16 (48,07 GiB) hasta unos 14,59 GiB en memoria, de modo que el modelo multimodal completo quepa en una unica GPU de consumo de 16 GB.

La compresion combina cuatro tecnicas: rotacion ortogonal online mediante Fast Walsh-Hadamard Transform (FWHT) en FP32 sobre las activaciones, blanqueado en espacio de pesos (PC-WSC), refinamiento de cuantizacion con amortiguacion (DRQ) y asignacion de precision por sensibilidad. Los expertos MoE se almacenan en 4 bits, las proyecciones de atencion y vision en 5 bits, y los routers, MLP densos, embeddings y normas permanecen en BF16/FP32 sin cuantizar. Incluye kernels Triton fusionados para acelerar la decodificacion.

Es relevante porque demuestra que un MoE multimodal de 26B puede ejecutarse en hardware de consumo con una perdida de calidad medida y pequena (perplejidad WikiText-2 de 58,8972 frente a 57,9034 del original en 16 bits), lo que facilita la investigacion y el despliegue local de modelos gemma4 sin infraestructura de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (gemma4), con atencion y proyecciones de vision |
| Parametros totales | 26B (metadatos del Hub: 14.159.440.894 parametros de pesos) |
| Parametros activos | ~4B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (expertos MoE), 5-bit (atencion y vision), BF16/FP32 (routers, MLP densos, embeddings, normas) |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 (Gemma 4 License) |
| Formato de pesos | safetensors, con codigo personalizado (`trust_remote_code=True`) y kernels Triton |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos con 30 capas MoE que contienen 3.840 expertos en total, junto con 90 proyecciones MLP densas paralelas y proyecciones de atencion y vision. El checkpoint cuantizado no se ha reentrenado: parte de los pesos de `google/gemma-4-26B-A4B-it` (commit `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`) y aplica un pipeline de compresion.

Las innovaciones tecnicas del proceso de cuantizacion son: (1) rotacion FWHT factorizada de Kronecker aplicada online en FP32 sobre las activaciones, en lugar de rotar los pesos y redondearlos de vuelta a BF16, lo que evita un suelo de divergencia KL de 0,006018 y un 1,641% de cambios en las selecciones del router; (2) blanqueado PC-WSC con `a_rel = 0,15`, que reescala cada matriz segun las estadisticas de sus entradas antes del redondeo; (3) refinamiento DRQ con `beta = 0,10`, `alpha = 0,30` y 2 rondas, que reduce el error de calibracion un 3,87% en expertos y un 4,18% en atencion y vision; y (4) kernels Triton fusionados W4A16 y W5A16 que multiplican pesos empaquetados contra activaciones sin desempaquetarlos, logrando 2,46 veces la velocidad de PyTorch plano. Los routers se mantienen en BF16 porque un error minimo ahi puede enviar un token al experto equivocado.

## Capacidades
- Generacion de texto conversacional y extraccion de caracteristicas (`feature-extraction`).
- Procesamiento de imagen y texto (`image-text-to-text`), con tareas de OCR de alta resolucion (12/12 en el conjunto de prueba del autor).
- Razonamiento multimodal y respuesta a instrucciones (variante `-it`).
- Soporte multilingue (etiqueta `multilingual`), con ingles como idioma principal.
- Ejecucion en transformers con `trust_remote_code=True` y kernels Triton para decodificacion rapida.
- Despliegue en una unica GPU de 16 GB con 14,5902 GiB residentes y 15,0461 GiB de pico durante decodificacion autorregresiva de 64 tokens.
- No se documentan en la informacion disponible capacidades explicitas de tool calling, agentes o modo de razonamiento extendido.

## Casos de uso
- Inferencia local de un VLM de 26B en una RTX 4090 o similar de 16 GB: el checkpoint cabe en memoria con 14,59 GiB residentes, lo que permite ejecutar el modelo completo sin offloading a CPU ni a disco.
- OCR y extraccion de texto de documentos: el modelo mantiene 12/12 en las tareas de OCR de alta resolucion, por lo que es adecuado para digitalizar facturas, formularios o capturas de pantalla en entornos con GPU unica.
- Asistentes multimodales en estaciones de trabajo: al soportar image-text-to-text y conversacion multi-turno, puede gestionar consultas sobre imagenes en aplicaciones de escritorio o prototipos de investigacion.
- Investigacion reproducible de cuantizacion: el checkpoint esta preservado como iteracion de investigacion con metricas de perplejidad, divergencia KL y acuerdo top-1, util para comparar tecnicas FWHT/PC-WSC/DRQ frente a otras aproximaciones.
- Evaluacion de kernels Triton en produccion: los kernels W4A16 y W5A16 fusionados ofrecen 8,23 tok/s en H200 frente a 3,34 tok/s del fallback de PyTorch, lo que sirve para medir el impacto de kernels personalizados en pipelines de inferencia.
- Prototipado de pipelines multimodal en entornos con presupuesto de VRAM limitado: al reducir el peso de 48,07 GiB a 14,59 GiB (3,29x), permite iterar sobre tareas de vision-lenguaje sin GPUs de datacenter.
- Extraccion de caracteristicas para sistemas de recuperacion multimodal: la etiqueta `feature-extraction` y el pipeline `image-text-to-text` habilitan su uso como encoder para busqueda o clasificacion de imagenes.

## Benchmarks y rendimiento

| Metrica | Este checkpoint (4/5-bit) | Original 16-bit |
|---|---|---|
| Perplejidad WikiText-2 | 58,8972 | 57,9034 |
| Divergencia KL | 0,064847 | referencia |
| Acuerdo top-1 de tokens | 90,82% | referencia |
| Reemplazo de router (Jaccard top-8 medio) | 0,03828 (0,9329) | referencia |
| Prompts exactos | 12/12 | 12/12 |
| OCR de alta resolucion | 12/12 | 12/12 |
| Velocidad de decodificacion (H200) | 8,23 tok/s (Triton) / 3,34 tok/s (PyTorch) | 8,76 tok/s |
| VRAM residente | 14,5902 GiB | 48,07 GiB |
| VRAM pico (decode 64 tokens) | 15,0461 GiB | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 14,5902 GiB residentes y 15,0461 GiB de pico durante decodificacion de 64 tokens; cabe en una GPU de 16 GB.
- GPU recomendadas: una GPU de consumo de 16 GB (por ejemplo, RTX 4090 o equivalente); el autor reporta 8,23 tok/s en H200 con kernels Triton y 3,34 tok/s con el fallback de PyTorch.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores.
- Opciones de despliegue: transformers con `trust_remote_code=True` y kernels Triton incluidos; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 8,23 tok/s en H200 con Triton (94,0% de los 8,76 tok/s del modelo en 16 bits); 3,34 tok/s con el fallback de PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SiliGemma-4-26B-A4B-FWHT-PCWSC-DRQ-4bit | 26B totales / ~4B activos | no disponible | Apache 2.0 | Hugging Face (87 descargas) |
| google/gemma-4-26B-A4B-it (original BF16) | 26B totales / ~4B activos | no disponible | Apache 2.0 (Gemma 4 License) | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con el modelo base muestra una reduccion de VRAM de 48,07 GiB a 14,59 GiB (3,29x) con una perdida de perplejidad de 0,9938 puntos y un 90,82% de acuerdo top-1. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Es una iteracion de investigacion: el autor indica que el checkpoint esta preservado para reproducibilidad y puede estar superado por o ser distinto de sus releases de consumo principales.
- Perdida de calidad medible: la perplejidad WikiText-2 empeora de 57,9034 a 58,8972 y la divergencia KL es de 0,064847, con un 9,18% de tokens en los que el top-1 no coincide con el original.
- El reemplazo de router tiene un Jaccard top-8 medio de 0,9329, por lo que algunos tokens pueden enrutarse a expertos distintos.
- Requiere `trust_remote_code=True` y codigo personalizado con kernels Triton, lo que implica revisar el codigo antes de ejecutarlo en produccion.
- Licencia Apache 2.0 con enlace a la Gemma 4 License; conviene verificar las condiciones especificas de uso comercial de la licencia de Gemma 4.
- Idiomas: el modelo esta etiquetado como ingles y multilingue, pero no se detalla la cobertura por idioma ni el rendimiento fuera del ingles.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que la evaluacion de capacidades de razonamiento y codigo es limitada.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion en la model card.

## Enlaces
- Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-4-26B-A4B-FWHT-PCWSC-DRQ-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
