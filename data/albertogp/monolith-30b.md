# albertogp/Monolith-30B

## Resumen

Monolith-30B es un ajuste fino (*fine-tune*) especializado en programacion y razonamiento algoritmico sobre el modelo base Muse-Glimmer-1.5-30B de Meta, desarrollado por el usuario albertogp y publicado en Hugging Face con licencia Apache 2.0. El modelo mantiene la arquitectura multimodal de su base (entrada imagen-texto a texto) y ha sido entrenado mediante SFT con QLoRA de Unsloth sobre trazas de razonamiento de programacion competitiva y algoritmica curada.

El entrenamiento se realizo sobre 4000 muestras en total combinando los conjuntos `nvidia/OpenCodeReasoning` (3500 muestras) y `open-r1/codeforces-cots` (500 muestras), con enmascaramiento de perdida en respuestas y preservacion de los canales nativos de razonamiento del modelo base (etiquetas think y canales `to=self` / `to=user`). El resultado es un modelo orientado a generacion de codigo, resolucion de problemas de programacion competitiva y razonamiento paso a paso, con una longitud de contexto de 8192 tokens.

Es relevante porque ilustra el patron actual de especializacion de modelos abiertos de 30 mil millones de parametros mediante QLoRA sobre bases multimodales de ultima generacion, reduciendo el coste de entrenamiento y manteniendo la compatibilidad con infraestructura de inferencia estandar (transformers y vLLM con parsers dedicados de razonamiento y tool calling). El repositorio ocupa 59.6 GB en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base muse_glimmer, entrada image-text-to-text) |
| Parametros totales | 30B nominales (recuento no verificado; el ID del modelo indica 30 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | Base cargada en 4 bits (unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit) para QLoRA; pesos publicados en safetensors (no se detallan cuantizaciones GGUF en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Monolith-30B hereda la arquitectura de Muse-Glimmer-1.5-30B de Meta: un transformer multimodal que acepta texto e imagen y genera texto. El ajuste fino se realizo con QLoRA SFT usando Unsloth, con rango `r=32`, `lora_alpha=64`, `use_rslora=True` y el codificador de vision congelado, sobre el modelo base cargado en cuantizacion 4-bit (`unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit`).

El dataset de entrenamiento combina `nvidia/OpenCodeReasoning` (split_0, 3500 muestras) y `open-r1/codeforces-cots` (500 muestras), es decir, 4000 muestras de trazas de razonamiento algorítmico y de programacion competitiva. Se aplico enmascaramiento de perdida solo en respuestas (`train_on_responses_only`) y se preservaron los canales nativos de razonamiento del modelo base (etiquetas think y canales `to=self` / `to=user`). El entrenamiento se ejecuto una epoca con tasa de aprendizaje 0.0001 y programacion coseno.

## Capacidades

- Generacion de codigo y resolucion de problemas de programacion competitiva (el fin-tuning se centro explicitamente en trazas de razonamiento algorítmico y Competitive Programming).
- Razonamiento paso a paso con canales nativos de razonamiento (etiquetas think, `to=self` / `to=user`).
- Capacidades multimodales de entrada imagen-texto heredadas del modelo base (pipeline image-text-to-text).
- Soporte de tool calling y function calling a traves de los parsers de vLLM (`--enable-auto-tool-choice`, `--tool-call-parser muse_glimmer`).
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades de vision heredadas pero con codificador de vision congelado durante el ajuste, por lo que su rendimiento visual no se ha reforzado especificamente.

## Casos de uso

- **Resolucion de problemas de programacion competitiva**: el modelo fue entrenado con trazas de Codeforces y razonamiento algorítmico, por lo que puede usarse para generar soluciones paso a paso a problemas de algoritmos y estructuras de datos.
- **Asistente de programacion con razonamiento explicito**: al preservar los canales nativos de razonamiento (etiquetas think), puede exponer el proceso de analisis antes de la respuesta final, util en entornos de revision de codigo.
- **Integracion en pipelines de CI/CD para generacion de pruebas**: via tool calling en vLLM (`--enable-auto-tool-choice`), el modelo puede invocarse desde herramientas que le pasen fragmentos de codigo y errores de compilacion para sugerir correcciones.
- **Agentes de programacion multi-paso**: el soporte de canales `to=self` / `to=user` y de parsers de razonamiento permite encadenar reflexiones internas y respuestas al usuario, adecuado para agentes que planifican y verifican codigo.
- **Depuracion de fragmentos de codigo**: con 8192 tokens de contexto puede procesar archivos completos o varios fragmentos modestos junto con descripciones de error, aunque no es adecuado para repositorios grandes.
- **Chat tecnico especializado en algoritmos**: como modelo conversacional ajustado en dominio de programacion, sirve como base para tutores o asistentes de estudio de algoritmos.
- **Analisis de imagenes con texto asociado (uso residual)**: el pipeline image-text-to-text permite pasar capturas de codigo o diagramas, aunque el codificador de vision quedo congelado y no se ha evaluado su calidad en este dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 30B nominales, en FP16/BF16 se situa alrededor de 60 GB de VRAM o mas (solo pesos); en cuantizacion 4-bit se situa aproximadamente en 20-25 GB, aunque la modalidad multimodal anade sobrecarga del codificador de vision. Dado que el recuento de parametros no esta verificado, estas cifras son estimaciones orientativas basadas en el tamano nominal.
- **GPU recomendadas**: en precision completa, A100 80GB o H100 80GB; con cuantizacion 4-bit puede caber en RTX 4090 (24 GB) de forma justa, o en A100 40GB sin problemas.
- **Consumer GPU**: cabe en GPUs de 24 GB solo con cuantizacion agresiva (4-bit) y contexto reducido; no es viable en GPUs de 12 GB o menos.
- **Opciones de despliegue**: vLLM es el recomendado explicitamente por el autor, con `--reasoning-parser muse_glimmer`, `--enable-auto-tool-choice` y `--tool-call-parser muse_glimmer`. La libreria nativa es transformers.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento/Programacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Monolith-30B | 30B (nominal, no verificado) | 8192 | Fine-tune en OpenCodeReasoning y codeforces-cots | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | Base multimodal sin ajuste especifico de programacion | no disponible en la informacion | Hugging Face (meta-models) |
| Otros modelos coding 30B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con modelos de programacion de tamano similar no esta disponible en la informacion proporcionada; la unica referencia solida es el modelo base Muse-Glimmer-1.5-30B, del que Monolith-30B hereda arquitectura, contexto y licencia, pero que carece del ajuste especifico en trazas de razonamiento algorítmico.

## Limitaciones y advertencias

- Es un fine-tune con QLoRA y pocas muestras (4000), por lo que puede sufrir sobreajuste al dominio de programacion competitiva y degradar capacidades generales del modelo base.
- El recuento de parametros no esta verificado; el tamano de 30B es nominal segun el identificador del modelo, no por inspeccion de pesos.
- Los idiomas soportados no estan declarados; el rendimiento multilingue podria no ser uniforme.
- La longitud de contexto de 8192 tokens limita el uso con archivos de codigo extensos o repositorios.
- El codificador de vision quedo congelado durante el entrenamiento, por lo que las capacidades sobre imagenes provienen sin cambios del modelo base y no estan validadas en el dominio de codigo.
- Riesgo de alucinacion en soluciones de codigo: como en cualquier modelo generativo, las salidas deben verificarse y ejecutarse antes de usarse en produccion.
- Aunque la licencia es Apache 2.0 (apta para uso comercial), el modelo base tiene su propia licencia y condiciones que deben consultarse por separado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evaluaciones independientes publicadas.
- No hay benchmarks publicados que respalden afirmaciones de rendimiento.

## Enlaces

- [Modelo en Hugging Face: albertogp/Monolith-30B](https://huggingface.co/albertogp/Monolith-30B)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Dataset: nvidia/OpenCodeReasoning](https://huggingface.co/datasets/nvidia/OpenCodeReasoning)
- [Dataset: open-r1/codeforces-cots](https://huggingface.co/datasets/open-r1/codeforces-cots)
- [Unsloth: Muse-Glimmer-1.5-30B en 4-bit](https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit)
