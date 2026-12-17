# Bibek/Qwen4-35B-A3B-Korean-Language-Fix-BF16

## Resumen

Este checkpoint es un merge comunitario de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal de la familia Qwen4, publicado por el usuario Bibek. El objetivo concreto del merge es reducir la aparicion no intencionada de caracteres chinos y los cambios de idioma en respuestas en coreano, un problema observado durante pruebas de Qwen4 en aplicaciones coreanas. Para ello se fusionan dos adaptadores LoRA: uno de Baguvics que actua sobre las capas de atencion y otro de LPFchan que modifica la cabeza de salida.

El resultado es un unico checkpoint en BF16 que no requiere adaptadores adicionales en tiempo de inferencia. Segun la evaluacion interna del autor, sobre 2.800 generaciones (1.600 en coreano y 1.200 en ingles) no se detecto mezcla no intencionada de chino, con solo dos respuestas coreanas que usaron hanja de forma contextualmente adecuada. El modelo conserva la licencia Apache 2.0 del modelo base y esta pensado para despliegues multilingues que necesiten coherencia de idioma en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), con atencion lineal y atencion completa alternadas |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint almacenado en BF16); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponibles en metadatos; evaluado en coreano e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 archivos de pesos, 113,7 GB de repo) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE multimodal con pipeline image-text-to-text. La arquitectura de lenguaje tiene 40 capas: cada cuarta capa usa atencion completa (10 capas) y las tres restantes usan atencion lineal (30 capas), un patron que se repite diez veces. Esto da 150 matrices de atencion lineal y 40 de atencion completa, mas la cabeza de salida.

El merge combina dos adaptadores LoRA aplicados sobre el modelo base: Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA, un adaptador de rango 16 sobre 190 matrices de proyeccion de atencion, y LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA, una actualizacion de rango 37 sobre la cabeza de salida. Ambos se aplicaron con su escala original de 1.0, calculando la actualizacion LoRA y sumandola al peso base en FP32, con un unico redondeo final a BF16. En total se modificaron 191 matrices; las otras 1.275 tensores se conservaron byte a byte respecto al modelo original. No se realizo entrenamiento adicional ni RLHF/DPO en este paso: es exclusivamente una fusion de pesos.

## Capacidades

- Generacion de texto y razonamiento en modo estandar y con modo thinking (etiquetas think), segun las pruebas del autor con thinking activado y desactivado.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text heredado del modelo base).
- Coherencia de idioma mejorada en coreano: sin mezcla no intencionada de chino en 1.600 generaciones coreanas evaluadas.
- Capacidades multilingues heredadas de Qwen4-35B-A3B, incluido ingles (1.200 generaciones evaluadas sin mezcla).
- Comprension y generacion de chino conservadas de forma deliberada (hanja, nombres propios, citas).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en coreano: el modelo mantiene respuestas integramente en coreano sin deriva a caracteres chinos, lo que reduce correcciones post-proceso en sistemas de chat multi-turno.
- Generacion de contenido editorial en coreano: articulos, resumenes y fichas tecnicas donde la mezcla de alfabetos seria un defecto visible para el usuario final.
- Traduccion y localizacion ingles-coreano: al conservar capacidades multilingues y coherencia por idioma, es adecuado para pipelines de traduccion con control de calidad automatico.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer y describir contenido de imagenes en aplicaciones coreanas (formularios, capturas, material agricola o tecnico).
- Asistentes con modo thinking para tareas de razonamiento en coreano: el autor verifico coherencia de idioma tanto con thinking activado como desactivado.
- Sistemas de clasificacion y extraccion de informacion en coreano: la cabeza de salida ajustada reduce la probabilidad de tokens chinos espurios en etiquetas y campos estructurados.
- Despliegue self-hosted con licencia permisiva: Apache 2.0 permite uso comercial sin restricciones de atribucion adicionales mas alla de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta una evaluacion interna de consistencia de idioma:

| Idioma | Thinking | Generaciones | Respuestas con caracteres han | Mezcla no intencionada de chino |
|---|---|---:|---:|---:|
| Coreano | Off | 800 | 0 | 0 |
| Coreano | On | 800 | 2 | 0 |
| Ingles | Off | 600 | 0 | 0 |
| Ingles | On | 600 | 0 | 0 |
| Total | | 2.800 | 2 | 0 |

Las dos respuestas con hanja corresponden a la misma pregunta coreana bajo dos semillas distintas y se clasificaron como uso contextualmente adecuado (el caracter 株 aclara la unidad coreana 주 para contar plantas). La evaluacion cubrio 200 prompts agricolas en coreano y 150 en ingles, con cuatro semillas por modo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el checkpoint pesa 113,7 GB en disco (33 archivos safetensors), por lo que la inferencia completa en BF16 requiere del orden de 115-130 GB de VRAM considerando pesos y overhead de activaciones.
- GPU recomendadas: configuraciones multi-GPU de clase H100 80 GB (2 GPU) o A100 80 GB (2 GPU) para BF16; una unica H100/A100 de 80 GB no es suficiente en BF16 sin cuantizacion.
- Cabe en GPU consumer: no en BF16; requeriria cuantizacion a 8 o 4 bits (no disponible en este repo) para acercarse a GPUs de 24-48 GB.
- Opciones de despliegue: transformers con soporte de Qwen4 MoE (runtime recomendado por el autor); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bibek/Qwen4-35B-A3B-Korean-Language-Fix-BF16 | 56,8B totales (MoE) | no disponible | Merge LoRA para coherencia de idioma en coreano | Apache 2.0 | Hugging Face, 8 descargas |
| Qwen/Qwen4-35B-A3B | 56,8B totales (MoE) | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face (oficial) |
| Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA | Adaptador LoRA rango 16 | no disponible | Correccion de atencion | no disponible | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | Adaptador LoRA rango 37 | no disponible | Correccion de cabeza de salida | no disponible | Hugging Face |

La ventaja frente al base y a los adaptadores por separado es que este checkpoint integra ambas correcciones en un unico modelo sin necesidad de cargar LoRAs adicionales.

## Limitaciones y advertencias

- El modelo sigue comprendiendo y generando chino: pueden aparecer hanja, nombres propios, citas o texto chino solicitado explicitamente.
- Los resultados de consistencia de idioma corresponden al conjunto de prueba interno del autor; en otros prompts sigue siendo posible la mezcla no intencionada de idiomas y las repeticiones.
- La cabeza de salida esta almacenada en BF16 aunque las pruebas se calcularon con proyeccion final en FP32; los resultados pueden variar segun el motor de inferencia, la precision, la plantilla de chat y los parametros de decodificacion.
- La evaluacion mide solo consistencia de idioma; la retencion de capacidades generales requiere una evaluacion separada que no se ha publicado.
- El modelo es un merge comunitario con 8 descargas y 0 likes: no hay validacion independiente de terceros.
- Requiere un runtime con soporte de Qwen4 MoE; conviene revisar el codigo incluido antes de habilitar ejecucion remota de codigo, y leer las notas del tokenizer (README-tokenizer.md) antes de elegir entre tokenizer de referencia y de compatibilidad.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones estandar de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bibek/Qwen4-35B-A3B-Korean-Language-Fix-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Baguvics: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Adaptador LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Detalle de modificaciones: https://huggingface.co/Bibek/Qwen4-35B-A3B-Korean-Language-Fix-BF16/blob/main/MODIFICATIONS.md
- Checksums de pesos: https://huggingface.co/Bibek/Qwen4-35B-A3B-Korean-Language-Fix-BF16/blob/main/SHA256SUMS
- Notas del tokenizer: https://huggingface.co/Bibek/Qwen4-35B-A3B-Korean-Language-Fix-BF16/blob/main/README-tokenizer.md
- Revision del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Revision del adaptador Baguvics: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA/tree/7a6aac2b46415f6058193c5b953793ccaa2b018f
- Revision del adaptador LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/tree/b34eb577a3a488f593a992c8f7a2f82cbf940a67
