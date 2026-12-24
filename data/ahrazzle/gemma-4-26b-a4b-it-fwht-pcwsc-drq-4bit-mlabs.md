# ahrazzle/Gemma-4-26B-A4B-it-FWHT-PCWSC-DRQ-4bit-mlabs

## Resumen
Gemma-4-26B-A4B-it-FWHT-PCWSC-DRQ-4bit-mlabs es una cuantizacion experimental publicada por el usuario ahrazzle (bajo el sello Moissanite Labs) del modelo `google/gemma-4-26B-A4B-it` de Google, un modelo de mezcla de expertos (MoE) multimodal de 26.000 millones de parametros totales y unos 4.000 millones activos por token. El checkpoint comprime los pesos originales en BF16 (48,07 GiB) hasta 14,5902 GiB residentes en VRAM, con un pico de 15,0461 GiB durante decodificacion autorregresiva de 64 tokens, lo que permite cargar el modelo multimodal completo en una unica GPU de consumo de 16 GB.

La tecnica combina cuatro tecnicas propias: rotacion online mediante transformada rapida de Walsh-Hadamard (FWHT) en FP32 sobre las activaciones, blanqueado de pesos precondicionado por las estadisticas de entrada (PC-WSC), refinamiento de redondeo por damping (DRQ) y asignacion de precision por sensibilidad (expertos a 4 bits, proyecciones de atencion y vision a 5 bits, routers, MLPs densos, embeddings y normas en BF16). El autor indica que el objetivo es ofrecer una alternativa ejecutable en hardware asequible, no un nuevo modelo ni un benchmark de razonamiento: la etiqueta `research-iteration` en la model card indica que es un checkpoint preservado para reproducibilidad y superado por las publicaciones principales del autor.

Las metricas declaradas mantienen fidelidad alta frente al original: perplejidad de 58,8972 en WikiText-2 frente a 57,9034 del modelo en 16 bits, divergencia KL de 0,064847, acuerdo top-1 de tokens del 90,82%, y un 12/12 tanto en pruebas exactas de prompt como en tareas de OCR de alta resolucion. La decodificacion alcanza 8,23 tok/s en H200 con kernel Triton, el 94 % de la velocidad del modelo original (8,76 tok/s). La licencia es Apache 2.0 vinculada a la licencia de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) multimodal con vision y texto (vision-language model) |
| Parametros totales | 26.000 millones en el modelo original (metadatos del Hub: 14.159.440.894 parametros en pesos empaquetados) |
| Parametros activos | ~4.000 millones por token |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits en expertos MoE (3840 expertos en 30 capas, grupo 128), 5 bits en proyecciones de atencion de texto y vision (305 lineales, grupo 128), BF16 en routers MoE (30), MLPs densos (90), embeddings y normas |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 (Gemma 4 License) |
| Formato de pesos | safetensors, empaquetado en bits (uint8 con dos nibbles a 4 bits y octetos a 5 bits), con escalas fp16, ceros uint8 y signos int8; requiere `trust_remote_code=True` y kernels de Triton incluidos |

## Arquitectura y entrenamiento
El modelo base es un MoE multimodal con 30 capas de expertos (3840 expertos en total), 30 routers lineales, 90 proyecciones MLP densas paralelas y una torre de vision. Esta cuantizacion no reentrena los pesos: parte del checkpoint `google/gemma-4-26B-A4B-it` (commit `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`) y aplica una transformada de Walsh-Hadamard Kronecker-factorizada (dimensiones 2816=[2048,512,256], 704=[512,128,64], y 1152, 4096, 4304, 8192) combinada con blanqueado en espacio de pesos y refinamiento de redondeo DRQ (beta 0,10, alpha 0,30, dos rondas). Los expertos se empaquetan como `FwhtAsymInt4Experts` y las proyecciones de atencion y vision como `FwhtAsymInt5Linear`.

La innovacion principal es evitar plegar la rotacion en pesos BF16: en lugar de rotar y redondear de vuelta, las activaciones se rotan online en FP32, lo que evita un suelo de divergencia KL de 0,006018 y un 1,641 % de cambios en selecciones de router medido en un ablation previo. La rotacion de pesos queda fija en los pesos cuantizados y se aplica a cada entrada en FP32. Los routers, embeddings, normas y MLPs densos se mantienen sin cuantizar porque errores pequeños en esos componentes pueden enrutar mal un token. El kernel Triton fusionado multiplica pesos empaquetados de 4 y 5 bits contra activaciones sin desempaquetarlos, con 2,46 veces la velocidad de la implementacion PyTorch de referencia.

## Capacidades
- Generacion de texto y comprension de imagenes (entrada y salida de imagen mas texto; pipeline `image-text-to-text`).
- Razonamiento multi-turno conversacional (`it`, instruccion ajustada en el modelo base).
- OCR de alta resolucion: 12/12 en pruebas de OCR declaradas por el autor.
- Seguimiento de instrucciones: 12/12 en el conjunto de prompts exactos.
- Capacidad multilingue (etiqueta `multilingual`, sin listado completo de idiomas).
- Extraccion de rasgos (`feature-extraction`) en tags del Hub, aunque el pipeline principal es imagen-texto.
- Uso con `transformers` mediante `trust_remote_code=True` para cargar los modulos personalizados de cuantizacion.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Modo thinking explicito: no confirmado en la informacion disponible (el checkpoint deriva del modelo instructivo base).

## Casos de uso
- Despliegue local de un modelo multimodal en una sola GPU de consumo de 16 GB: el checkpoint usa 14,5902 GiB residentes y 15,0461 GiB de pico, por lo que cabe en tarjetas como RTX 4080, 4090 o 5070 Ti con suficiente margen para el contexto y buffers de activacion en el limite del perfil.
- OCR de documentos y capturas en resolucion alta: el autor reporta 12/12 en tareas OCR de alta resolucion identico al modelo original, lo que lo hace util para digitalizacion on-premise.
- Asistente conversacional multimodal en entornos sin nube: al no requerir mas de una GPU de 16 GB, es viable en estaciones de trabajo de desarrollo o portatiles con GPU dedicada para prototipos que combinan texto e imagen.
- Extraccion de informacion de imagenes (facturas, formularios, graficos): el pipeline `image-text-to-text` con soporte vision permite transformar imagenes en texto estructurado en escenarios internos.
- Experimentacion en investigacion sobre cuantizacion MoE: el checkpoint se preserva explicitamente para reproducibilidad (`research-iteration`), util para comparar tecnicas FWHT/PC-WSC/DRQ frente a otros esquemas.
- Evaluacion comparativa de calidad cuantizada: sirve como linea base para medir perplejidad, divergencia KL y acuerdo top-1 frente al modelo BF16 en entornos academicos.
- Integracion via `transformers` en notebooks de exploracion: con `trust_remote_code=True` y kernels Triton, permite ejecutar el modelo en un solo proceso en Linux con CUDA.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad WikiText-2 (este checkpoint) | 58,8972 |
| Perplejidad WikiText-2 (modelo BF16 original) | 57,9034 |
| Divergencia KL | 0,064847 |
| Acuerdo top-1 de tokens | 90,82 % |
| Sustitucion de router (mean top-8 Jaccard) | 0,03828 (0,9329) |
| Prompts exactos | 12/12 (igual que 16 bits) |
| OCR alta resolucion | 12/12 (igual que 16 bits) |
| Reduccion de error de calibracion (DRQ) | 3,87 % en expertos, 4,18 % en atencion y vision |
| Decodificacion en H200 (Triton) | 8,23 tok/s |
| Decodificacion en H200 (fallback PyTorch) | 3,34 tok/s (2,46x mas lento) |
| Decodificacion en H200 (modelo BF16 original) | 8,76 tok/s (este checkpoint: 94,0 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 14,5902 GiB residentes y 15,0461 GiB de pico para decodificacion de 64 tokens en el modelo cargado.
- GPU recomendado: una unica GPU de consumo de 16 GB es el objetivo declarado (por ejemplo RTX 4080, RTX 4090, RTX 5070 Ti o superiores). Para evaluacion completa, H200 reportado por el autor; no se ofrecen datos de A100 ni H100.
- Cabe en GPU de consumo: si, siempre que disponga de al menos 16 GB de VRAM; en tarjetas de 12 GB no cabe con los pesos y buffers descritos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y kernels Triton incluidos como via principal. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: 8,23 tok/s en H200 con Triton; 3,34 tok/s con fallback PyTorch. No se reportan datos en GPU de consumo.
- Nota sobre el empaquetado: los pesos usan formatos personalizados (`FwhtAsymInt4Experts`, `FwhtAsymInt5Linear`) no compatibles con cargadores estandar, por lo que requiere cargar codigo remoto y disponer de Triton y CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it-FWHT-PCWSC-DRQ-4bit-mlabs | 26B totales, ~4B activos (MoE) | No disponible | Perplejidad 58,8972; 8,23 tok/s H200 | Apache 2.0 (Gemma 4 License) | Hugging Face, 90 descargas |
| google/gemma-4-26B-A4B-it (BF16 original) | 26B totales, ~4B activos | No disponible | Perplejidad 57,9034; 8,76 tok/s H200 | Apache 2.0 (Gemma 4 License) | Hugging Face |
| Otros esquemas de cuantizacion del mismo base (por ejemplo 4-bit estandar) | 26B totales, ~4B activos | No disponible | No disponible | Depende del autor | No disponible |

No se dispone de otros modelos cuantizados comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Es un checkpoint de investigacion (`research-iteration`) preservado para reproducibilidad, no un lanzamiento principal de Moissanite Labs.
- Degradacion medible frente al modelo BF16: perplejidad +0,9938, divergencia KL 0,064847 y acuerdo top-1 del 90,82 %, con cambios en la seleccion de router.
- Dependencia de kernels Triton y de carga con `trust_remote_code=True`; sin Triton (o en CPU) la decodificacion cae a 3,34 tok/s segun el autor.
- Requiere al menos 16 GB de VRAM en GPU; no entra en tarjetas de 12 GB con el modelo completo.
- Riesgo de alucinacion no evaluado en la informacion disponible; el autor advierte explicitamente que no es un benchmark de razonamiento.
- El modelo base solo declara ingles y multilingue sin listado detallado; la calidad en castellano no esta verificada.
- Licencia Apache 2.0 vinculada a la Gemma 4 License (`https://ai.google.dev/gemma/docs/gemma_4_license`): deben revisarse las condiciones de uso comercial de la licencia de Gemma 4 antes de produccion.
- El formato de pesos es propietario y no es interoperable con herramientas de inferencia comunes (vLLM, llama.cpp, Ollama).
- El numero de parametros en metadatos del Hub (14.159.440.894) corresponde a pesos empaquetados, no a los 26B nominales del modelo original.
- No se han publicado benchmarks estandar de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/ahrazzle/Gemma-4-26B-A4B-it-FWHT-PCWSC-DRQ-4bit-mlabs
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
