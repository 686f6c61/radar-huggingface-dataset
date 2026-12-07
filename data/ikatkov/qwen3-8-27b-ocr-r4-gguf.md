# ikatkov/Qwen3.8-27B-OCR-r4-GGUF

## Resumen

Qwen3.8-27B-OCR-r4 es un ajuste fino del modelo vision-lenguaje Qwen/Qwen3.8-27B, desarrollado por el usuario ikatkov y publicado en Hugging Face bajo licencia Apache 2.0. Está especializado en OCR de alta precision sobre texto plano en documentos tecnicos: revistas escaneadas, libros de electronica, hojas de datos, tablas y esquematicos de circuitos. El autor lo ha probado con material en ingles, ruso y polaco que abarca desde la decada de 1920 hasta la de 2020.

El modelo parte de una arquitectura transformer multimodal de 27.320.697.856 parametros (unos 27,3 mil millones) y se distribuye en formato GGUF, con un repo de 30,0 GB que incluye el archivo Q8_0 y un adaptador de vision mmproj en BF16. La innovacion principal es la preservacion de la cabeza de prediccion multi-token (MTP) del modelo base, lo que permite decodificacion especulativa integrada en llama.cpp y LM Studio, con velocidades de 28-30 tok/s en un Apple M1 Max de 64 GB.

El modelo resuelve dos problemas concretos del Qwen3.8-27B original: la tendencia a inventar listas de componentes secuenciales falsas en esquematicos y los bucles infinitos de repeticion en paginas con puntos de relleno, anuncios clasificados o lineas de rejilla. En un conjunto de 36 paginas problematicas, el 72% termina sin bucles frente al 22% del modelo base, y en paginas tecnicas escaneadas reduce la tasa de error de palabra en torno al 59% en ingles y a la mitad en ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (base Qwen3.8-27B) con cabeza de prediccion multi-token (MTP) |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en llama-server con `-c 32768`) |
| Tipos de cuantizacion | GGUF Q8_0 (29,0 GB); variantes del proyecto: FP8 block (30,9 GB), MLX 8-bit (29,5 GB), LoRA rank=16 alpha=32 (446 MB) |
| Idiomas soportados | no disponible oficialmente; probado en ingles, ruso y polaco |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0) + mmproj BF16 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA (rank=16, alpha=32) sobre Qwen/Qwen3.8-27B, un transformer multimodal que procesa imagenes y texto. El autor fusiono el adaptador shard a shard para conservar intacta la cabeza `mtp.*` del modelo base, lo que habilita decodificacion especulativa nativa sin necesidad de un modelo borrador separado. El adaptador de vision se distribuye como `mmproj` en BF16 para preservar precision en la lectura de caracteres pequenos.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que el ajuste se centro en material de revistas y manuales de servicio tecnicos en ingles, ruso y polaco, con enfasis en esquematicos de circuitos, tablas y listas de componentes. El objetivo del entrenamiento fue triple: mejorar la lectura de designadores de componentes y valores, eliminar bucles de repeticion y forzar una salida en texto plano sin Markdown, negritas, bloques de codigo ni subindices LaTeX rotos. La decodificacion recomendada es greedy (temperatura 0, penalizacion de repeticion desactivada) y sin modo de razonamiento.

## Capacidades

- Transcripcion OCR de texto plano en orden de lectura, columna por columna, sin Markdown ni formato adicional.
- Lectura de esquematicos de circuitos y disenos de PCB: designadores (`R12`, `C5`, `DD1`, `U3`), valores (`4.7k`, `100nF`) y numeros de pin de circuitos integrados.
- Procesamiento de tablas, listas de componentes, indices y campos de formulario.
- Deteccion y supresion de bucles de repeticion en paginas con puntos de relleno, anuncios clasificados o lineas de rejilla.
- Mantenimiento del idioma original sin traduccion ni resumen.
- Capacidad multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- Soporte de decodificacion especulativa integrada (MTP) en llama.cpp 2.84+ y LM Studio.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de revistas tecnicas: el modelo transcribe paginas de 300 DPI a unas 1.700 paginas por hora en una H100 con FP8, y hasta 2.730 con decodificacion especulativa MTP k=2, lo que permite procesar fondos documentales completos en horas.
- Extraccion de datos de hojas de datos de componentes electronicos: lee tablas de caracteristicas, valores de resistencias y condensadores y numeros de pin sin inventar listas secuenciales falsas, algo critico para ingenieria inversa y catalogacion.
- Lectura de esquematicos y manuales de servicio: captura designadores como `R12` o `U3` y valores como `4.7k` o `100nF`, util para mantenimiento de equipos y reconstruccion de documentacion tecnica.
- Procesamiento de documentacion historica multilingue: probado con material en ruso, ingles y polaco de 1920 a 2020, adecuado para archivos y bibliotecas que conservan manuales antiguos.
- Digitalizacion de anuncios clasificados e indices: el modelo evita los bucles infinitos que afectan al modelo base en paginas con puntos de relleno, con un 72% de finalizacion limpia frente al 22% del original.
- OCR en estaciones de trabajo locales: la variante GGUF Q8_0 cabe en unos 31 GB de RAM o VRAM, por lo que funciona en un Mac con 64 GB de memoria unificada o en una GPU consumer de gama alta con suficiente VRAM, sin depender de la nube.
- Integracion en pipelines de gestion documental: la salida en texto plano sin Markdown ni LaTeX roto simplifica el postprocesado y la indexacion en motores de busqueda o bases de datos.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados en numeros de revista excluidos del entrenamiento con una NVIDIA H100 SXM de 80 GB y 32 peticiones concurrentes.

### Precision (F1 a nivel de palabra)

| Conjunto de prueba | Qwen3.8-27B original | r4 (BF16) | r4-FP8 |
|---|---:|---:|---:|
| Paginas de revista limpias (ingles) | 99,7% | 99,8% | 99,8% |
| Paginas tecnicas y esquematicos escaneados (ingles, 26 paginas) | 96,2% | 98,5% | 98,5% |
| Paginas tecnicas y esquematicos escaneados (ruso, 12 paginas) | 96,8% | 98,4% | 98,5% |
| Paginas de revista aleatorias (40 paginas) | no disponible | 97,2% | 97,2% |
| Paginas problematicas con bucles (36 anuncios, indices, listas) | 22% finalizadas (FP8) | 72% finalizadas | 69% finalizadas |

### Rendimiento en 1x NVIDIA H100 (80 GB)

| Configuracion | Escaneos 300 DPI (2550x3300 px) | Escaneos 4200 px | Aceleracion vs. BF16 original |
|---|---:|---:|---:|
| Qwen3.8-27B original (BF16) | ~1.100 paginas/hora | ~760 paginas/hora | 1,0x |
| Qwen3.8-27B-FP8 original | ~1.635 paginas/hora | ~1.180 paginas/hora | 1,5x |
| r4 (BF16) | ~1.130 paginas/hora | ~800 paginas/hora | 1,0x |
| r4-FP8 (Block-FP8) | ~1.700 paginas/hora | ~1.180 paginas/hora | 1,5x |
| r4-FP8 + MTP k=2 | ~2.730 paginas/hora | ~1.720-1.860 paginas/hora | 2,3x-2,5x |

En Apple M1 Max de 64 GB, la variante GGUF con MTP alcanza 28-30 tok/s frente a 11,5 tok/s de `mlx-vlm`, con una aceptacion de tokens borrador del 94% en OCR.

## Requisitos de hardware

- VRAM estimada: unos 31 GB de RAM o VRAM para la variante GGUF Q8_0 (29,0 GB de pesos + 931 MB de mmproj BF16); unos 32 GB para la variante FP8.
- GPU recomendadas: NVIDIA H100 SXM de 80 GB para produccion con vLLM; A100 de 80 GB como alternativa; GPUs de 48-80 GB para la variante FP8.
- GPU consumer: cabe en tarjetas con 32 GB o mas de VRAM (por ejemplo, RTX 5090 de 32 GB); en configuraciones de 24 GB habria que recurrir a cuantizaciones menores no incluidas en el repo.
- Apple Silicon: funciona en Mac con 48-64 GB de memoria unificada; el autor reporta 28-30 tok/s en un M1 Max de 64 GB.
- Opciones de despliegue: LM Studio (recomendado para escritorio), llama.cpp (`llama-server`), vLLM (variante FP8), `mlx-vlm` (variante MLX 8-bit).
- Latencia y throughput: aproximadamente 1.700 paginas por hora en H100 con FP8 y 2.730 con MTP k=2; en M1 Max, 28-30 tok/s con MTP y 11,5 tok/s sin decodificacion especulativa.
- Configuracion recomendada en llama.cpp: `-ngl 99 -c 32768 --temp 0`, sin penalizacion de repeticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-OCR-r4 | 27,3 mil millones | 32.768 tokens | OCR tecnico especializado | Apache 2.0 | GGUF, FP8, MLX, LoRA |
| Qwen/Qwen3.8-27B (base) | 27,3 mil millones | no disponible | Vision-lenguaje general | Apache 2.0 | BF16, FP8 |
| Qwen/Qwen3.8-27B-FP8 (base) | 27,3 mil millones | no disponible | Vision-lenguaje general cuantizado | Apache 2.0 | FP8 |

La comparativa con otros modelos OCR especializados de la misma categoria (por ejemplo, familias tipo olmOCR, GOT-OCR o Nougat) no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia medible esta en la F1 de paginas tecnicas (98,5% frente a 96,2% en ingles) y en la tasa de finalizacion sin bucles (72% frente a 22%).

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para OCR de texto plano; no se recomienda usarlo para descripcion de imagenes, resumen o traduccion, y el prompt debe pedir explicitamente la transcripcion literal.
- No se documentan los sesgos del modelo base ni del ajuste fino; al heredar Qwen3.8-27B, puede reproducir sesgos presentes en los datos originales.
- Riesgo de alucinacion residual en esquematicos muy densos o con texto de muy baja resolucion, aunque el ajuste reduce la invencion de listas de componentes.
- La evaluacion se limita a ingles, ruso y polaco; el comportamiento en otros idiomas o alfabetos no esta verificado.
- El contexto maximo documentado es de 32.768 tokens; paginas de muy alta resolucion pueden requerir ajustes.
- Requiere configuracion especifica (temperatura 0, sin penalizacion de repeticion, sin system prompt) para obtener los resultados publicados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre precision en dominios no evaluados.
- El repo tiene 0 likes y 1.702 descargas en el momento de la consulta, por lo que la validacion por parte de la comunidad es todavia limitada.
- La fecha de creacion indicada (2026-12-03) es la registrada en Hugging Face y puede resultar anomala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-GGUF
- Variante FP8: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-FP8
- Variante MLX 8-bit: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-MLX-8bit
- Adaptador LoRA: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai/
- vLLM: https://github.com/vllm-project/vllm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
