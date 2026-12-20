# BoldingBuilds/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-ShimQuant-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-ShimQuant-GGUF es una cuantización de 3,07 bits por peso del modelo Nemotron-3.5-Lightning-30B-A3B de NVIDIA, publicada por el usuario BoldingBuilds. Se trata de un modelo de arquitectura híbrida Mamba-Transformer (etiqueta `nemotron_h`) con mezcla de expertos (MoE) que, según los metadatos del Hub, cuenta con 35.184.768.576 parámetros totales y 30B-A3B en su denominación (30.000 millones totales, 3.000 millones activos). El archivo pesa 11,77 GiB (12,63 GB) y está pensado para ejecutarse en tarjetas de consumo de 16 GB con hasta 262.144 tokens de contexto.

La particularidad de esta publicación es que aplica una técnica propia llamada ShimQuant, que rellena con ceros las filas de los tensores hasta el siguiente múltiplo de 256 para que los tipos de cuantización de bajo bit (k-quant e i-quant) puedan aplicarse legalmente. Según el autor, las dimensiones del modelo original (`n_embd = 2688`, anchuras de experto de 1856 y 3712) no son divisibles entre 256, lo que impide aplicar esos formatos y provoca que las cuantizaciones de bajo bit publicadas por otras vías midan en realidad unos 4,70 bpw independientemente de su etiqueta.

El archivo **no carga en llama.cpp estándar, LM Studio, Ollama ni ningún runtime sin parchear**: requiere el parche ShimQuant. El fallo es explícito al cargar (`check_tensor_dims` sobre `blk.0.ssm_in.weight`), no una corrupción silenciosa. La ficha se redacta a partir de la información disponible en la model card del autor; los datos sobre entrenamiento, idiomas y benchmarks del modelo base no están incluidos en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida SSM/Transformer con mezcla de expertos (etiqueta `nemotron_h`) |
| Parametros totales | 35.184.768.576 (metadatos del Hub) |
| Parametros activos | 3B (según la denominación 30B-A3B del modelo base; no detallado en la información disponible) |
| Longitud de contexto | 262.144 tokens (medido en RTX 5080 con el parche) |
| Tipos de cuantizacion | IQ3_XXS nominal (3,07 bpw medidos); receta real: base Q6_K con iq2_xxs en gate y up, iq2_s en down y q8_0 fijado en `blk.52` |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`, etiqueta `license: other`) |
| Formato de pesos | GGUF (librería `gguf`, orientado a llama.cpp con parche) |
| Tamano del archivo | 11,77 GiB (12,63 GB) |
| Tamano del repositorio | 25,3 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Runtime requerido | llama.cpp con parche ShimQuant (build `a41d55cb8` en las mediciones) |

## Arquitectura y entrenamiento

El modelo base Nemotron-3.5-Lightning-30B-A3B emplea una arquitectura híbrida en la que la mayoría de las capas son SSM (State Space Models) en lugar de atención, según se deduce de la model card al explicar que el contexto "es casi gratuito" porque no hay una caché KV que crezca con la longitud de la secuencia. La dimensión de embedding es `n_embd = 2688` y las anchuras de los expertos son 1856 y 3712. Los detalles sobre datos de entrenamiento, número de tokens, composición del dataset, RLHF/DPO u otras innovaciones del modelo base no están disponibles en la información proporcionada.

La innovación técnica de esta publicación es ShimQuant: un relleno con ceros escrito en tiempo de cuantización y recortado de las activaciones en tiempo de inferencia, que lleva cada fila de tensor afectada al siguiente múltiplo de 256. En este modelo, los bancos de expertos se rellenan de 1856 a 2048, lo que supone un 9,4% de sobrecarga. El autor advierte de que el shim por sí solo empeora la divergencia respecto a la referencia Q8_0 (KLD de 0,2541 para IQ3_XXS con shim frente a 0,0398 para el IQ3_XXS estándar); es la receta ajustada la que convierte el acceso a los tipos de bajo bit en un archivo utilizable (KLD de 0,1230). La etiqueta `IQ3_XXS` del archivo declara el presupuesto de bits, no los tipos reales de cada tensor, porque el formato GGUF no permite expresar la receta mixta.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Generación de código: en la evaluación HumanEval con decodificación greedy y pruebas ejecutadas sobre 164 problemas, obtiene un pass@1 del 91,5%, con un 5,5% de casos que agotan el límite de 6000 tokens y una precisión del 97,4% cuando se emite código.
- Contexto largo: hasta 262.144 tokens cargados en una GPU de 16 GB, con un coste de VRAM casi plano gracias a la arquitectura SSM.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Otras capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en estación de trabajo local: con 91,5% de pass@1 en HumanEval y 262.144 tokens de contexto, el modelo puede mantener el repositorio completo en ventana y generar funciones completas en una RTX 5080 de 16 GB, sin depender de API externa.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite analizar contratos, informes o expedientes completos en una sola pasada; el coste de VRAM apenas crece con la longitud gracias a las capas SSM, lo que lo hace viable en hardware de consumo.
- Chat multi-turno de larga duración: al no acumular caché KV proporcional a la secuencia, una conversación de cientos de miles de tokens mantiene el consumo de memoria estable (13.171 MiB a 65.536 tokens frente a 13.458 MiB a 262.144 tokens en la medición del autor).
- Inferencia en entornos con GPU de 16 GB: es el único archivo publicado que, según las mediciones del autor, ofrece un rendimiento utilizable por debajo de 18 GiB para este modelo; las alternativas de otros repositorios o bien no generan código parseable (AD-Q2_0, 0,0% pass@1) o bien pesan 7,02 GB más para igualar el resultado (AD-IQ4_NL).
- Evaluación e investigación de cuantización: el repositorio documenta la metodología de medición (KLD frente a Q8_0, HumanEval con harness común) y sirve como referencia reproducible para estudiar el efecto del shimming y del ajuste de receta en modelos con dimensiones no divisibles entre 256.
- Despliegue de bajo consumo en servidores con muchas instancias: al ocupar 12,63 GB por instancia, permite mayor densidad de modelos por GPU que las cuantizaciones estándar de 18 GB, siempre que el runtime esté parcheado.

## Benchmarks y rendimiento

HumanEval, decodificación greedy, pruebas ejecutadas, límite de 6000 tokens, 164 problemas, mismo harness y misma máquina para todas las filas:

| Build | Fabricante | Tamano | pass@1 | Agota limite de tokens |
|---|---|---:|---:|---:|
| AD-Q2_0 | AtomicChat | 11,39 GB | 0,0% | 59,8% |
| Este archivo (ShimQuant) | BoldingBuilds | 12,63 GB | 91,5% | 5,5% |
| AD-Q2_0_L | AtomicChat | 15,52 GB | 37,8% | 39,6% |
| AD-IQ4_NL | AtomicChat | 19,65 GB | 91,5% | 4,9% |

Divergencia frente a la referencia Q8_0 (KL media por token en nats, sobre un corpus fijo compartido):

| Build | bpw medidos | Tamano | KLD vs Q8_0 |
|---|---:|---:|---:|
| IQ3_XXS estándar | 4,70 | 18,01 GiB | 0,0398 |
| IQ2_M estándar | 4,70 | 18,00 GiB | 0,2722 |
| IQ3_XXS con shim | 3,58 | 13,71 GiB | 0,2541 |
| IQ2_M con shim | 3,13 | 12,01 GiB | 0,5229 |
| Este archivo (con shim y ajustado) | 3,07 | 11,77 GiB | 0,1230 |

Medición en RTX 5080 (16.303 MiB), descarga completa en GPU, build parcheado `a41d55cb8`:

| Metrica | Valor |
|---|---|
| Contexto máximo cargado | 262.144 tokens |
| VRAM pico a 262.144 tokens | 13.458 MiB de 16.303 |
| VRAM pico a 65.536 tokens | 13.171 MiB |

No se han publicado resultados de MMLU, GSM8K u otros benchmarks del modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,77 GiB de pesos más overhead de runtime; el autor mide 13.171 MiB de pico a 65.536 tokens de contexto y 13.458 MiB a 262.144 tokens en una RTX 5080 de 16.303 MiB con descarga completa en GPU.
- GPU recomendadas: RTX 5080 16 GB (medida por el autor); cualquier GPU con al menos 16 GB de VRAM debería poder cargar el archivo con descarga completa, aunque no hay mediciones publicadas en otras tarjetas.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más; no en tarjetas de 8 GB o 12 GB con descarga completa.
- Opciones de despliegue: exclusivamente llama.cpp con el parche ShimQuant (repositorio `JoshBolding/shimquant`); no carga en llama.cpp estándar, LM Studio, Ollama ni otros runtimes sin parchear. No hay soporte documentado para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | Tamano del archivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este archivo (ShimQuant) | 35,18B totales, 3B activos | 262.144 | 91,5% | 12,63 GB | OpenMDW 1.1 | Hugging Face, requiere parche |
| AtomicChat AD-Q2_0 | 35,18B totales, 3B activos | no disponible | 0,0% | 11,39 GB | no disponible | Hugging Face |
| AtomicChat AD-Q2_0_L | 35,18B totales, 3B activos | no disponible | 37,8% | 15,52 GB | no disponible | Hugging Face |
| AtomicChat AD-IQ4_NL | 35,18B totales, 3B activos | no disponible | 91,5% | 19,65 GB | no disponible | Hugging Face |

Comparativa con modelos de otras familias: no disponible en la información proporcionada. Las cifras de divergencia publicadas por AtomicChat se midieron sobre un corpus distinto y no son comparables con las de la tabla de KLD de esta ficha, según advierte el propio autor.

## Limitaciones y advertencias

- Requiere un runtime parcheado: llama.cpp con el parche ShimQuant. En cualquier otro runtime la carga falla de forma inmediata con un error de forma de tensor (`blk.0.ssm_in.weight`), no con corrupción silenciosa.
- La cuantización es más divergente que el IQ3_XXS estándar: KLD de 0,1230 frente a 0,0398, aproximadamente tres veces más, a cambio de 6,2 GiB menos de tamaño. No domina la escalera publicada; cubre el hueco por debajo de 18 GiB donde el cuantizador estándar no produce nada.
- La etiqueta `IQ3_XXS` del archivo no describe los tipos reales de los tensores (base Q6_K, iq2_xxs, iq2_s y q8_0 en `blk.52`); el formato GGUF no permite expresar la receta mixta.
- El shim introduce un 9,4% de sobrecarga en los bancos de expertos (1856 a 2048) y, por sí solo, empeora la divergencia respecto al cuantizador estándar.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; la divergencia frente a Q8_0 (KLD 0,1230) es un indicador indirecto de degradación.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el contexto medido es de 262.144 tokens en una RTX 5080, pero no hay datos de rendimiento a esa longitud en tareas de calidad.
- Restricciones de licencia: OpenMDW 1.1 (`license: other`); deben consultarse los términos en https://openmdw.ai/license/1-1/ antes de uso comercial.
- Caveat de producción: el repositorio tiene 460 descargas y 4 likes en el momento de la consulta; el ecosistema de herramientas compatible es mínimo y depende de un único mantenedor del parche.

## Enlaces

- Hugging Face: https://huggingface.co/BoldingBuilds/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-ShimQuant-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Parche ShimQuant: https://github.com/JoshBolding/shimquant
- Auditoría de cuantizaciones GGUF (ggufaudit): https://github.com/JoshBolding/ggufaudit
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio comparado (AtomicChat): https://huggingface.co/AtomicChat/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Discusión previa sobre el mecanismo en el modelo: https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF/discussions/1
