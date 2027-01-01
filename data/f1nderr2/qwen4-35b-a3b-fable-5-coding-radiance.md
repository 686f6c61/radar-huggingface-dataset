# F1nderr2/Qwen4-35B-A3B-Fable-5-Coding-Radiance

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Radiance es una familia de cuantizaciones en formato Radiance RAD2 del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros del equipo Qwen, sobre el que se ha fusionado el ajuste fino Fable-5 Coding Distilled de banyohavlusu23. Lo publica el usuario F1nderr2 en Hugging Face con el objetivo de hacer practicable un modelo de 35B en hardware de consumo, conservando la capacidad de vision y la decodificacion especulativa nativa mediante Multi-Token Prediction (MTP) de Qwen4.

El modelo resuelve el problema de desplegar localmente un MoE de 35B con 256 expertos enrutados (8 activos por token) que, ademas, procesa imagenes y texto y esta especializado en generacion y depuracion de codigo. Al no estar en GGUF sino en archivos `.rad`, requiere el runtime Radiance en lugar de llama.cpp u Ollama. El repositorio ofrece seis niveles de cuantizacion (IQ2R-V1 a IQ8R-V1) que van de 31,72 GiB a 54,52 GiB, lo que permite ajustar el modelo a la VRAM disponible.

La relevancia actual radica en que combina tres elementos poco frecuentes a la vez: arquitectura MoE eficiente en computo por token, capacidad vision-language y decodificacion especulativa nativa MTP2 sin necesidad de un drafter externo, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mixture-of-experts), con vision y bloque MTP nativo para decodificacion especulativa |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 8 expertos activos por token de 256 expertos enrutados en total (parametros activos exactos: no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2R-V1, IQ3R-V4, IQ4R-V4, IQ5R-V1, IQ6R-V1, IQ8R-V1 (formato Radiance RAD2) |
| Idiomas soportados | ingles y polaco (segun metadatos del repositorio); la model card lista solo ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Radiance RAD2 (`.rad`); no son archivos GGUF |

Tabla de variantes y tamanos:

| Archivo | Cuantizacion | Tamano |
|---|---|---:|
| `...-IQ2R-V1.rad` | IQ2R-V1 | 31,72 GiB |
| `...-IQ3R-V4.rad` | IQ3R-V4 | 36,10 GiB |
| `...-IQ4R-V4.rad` | IQ4R-V4 | 39,66 GiB |
| `...-IQ5R-V1.rad` | IQ5R-V1 | 44,48 GiB |
| `...-IQ6R-V1.rad` | IQ6R-V1 | 48,45 GiB |
| `...-IQ8R-V1.rad` | IQ8R-V1 | 54,52 GiB |

## Arquitectura y entrenamiento

El modelo parte del checkpoint BF16 original Qwen4-35B-A3B y le fusiona el adaptador LoRA BF16 de Fable-5 Coding Distilled (banyohavlusu23). La fusion se verifico contra el checkpoint original: se modificaron los 250 pares de pesos objetivo del LoRA, los tensores de vision permanecieron intactos y se conservaron el tokenizador y los archivos de compatibilidad. No se realizo ningun ajuste fino adicional ni fusion de vectores de tarea durante la conversion.

La arquitectura es un transformer MoE con 256 expertos enrutados de los que se activan 8 por token, mas un bloque MTP (Multi-Token Prediction) hibrido nativo con cabeza de borrador, incorporado desde la revision `e45bb95` del modelo base. La conversión a Radiance RAD2 emplea recetas personalizadas con datos de calibracion locales (RADGRAM2, `calibration/radgram2/bf16-grams`) y, en la variante IQ2R-V1, cuantizacion GPTQ Trellis U2 con transformadas TCQ15/MAD y FWHT128 sobre los pesos gate/up y down de los expertos enrutados, reteniendo diez valores atipicos en BF16. El conjunto de datos de referencia del ajuste fino es `DSFFGFG456/fable-5-coding-and-debugging-traces`, derivado de las trazas de agente de codigo y depuracion de Claude Fable 5. No se ha publicado informacion sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto y codigo, con enfasis en tareas de programacion y depuracion, heredado del ajuste Fable-5 Coding Distilled.
- Razonamiento multi-paso y modos de razonamiento (el repositorio incluye la etiqueta `reasoning`).
- Vision-language: procesa pares imagen-texto, con la capacidad de vision del modelo base intacta tras la fusion del LoRA.
- Decodificacion especulativa nativa mediante MTP2 de Qwen4, sin drafter externo.
- Soporte de pipeline `image-text-to-text`.
- Multilingue limitado a los idiomas declarados (ingles y polaco en los metadatos).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes ni modo thinking.

## Casos de uso

- Asistente de programacion local en estacion de trabajo: con el nivel IQ4R-V4 (39,66 GiB) o IQ3R-V4 (36,10 GiB) se despliega un modelo de codigo de 35B MoE con activacion dispersa que opera sin depender de la nube, adecuado para entornos con requisitos de privacidad del codigo fuente.
- Depuracion asistida a partir de capturas de pantalla: la capacidad vision-language permite pasar capturas de errores, diagramas de trazas o fragmentos de IDE renderizados y obtener explicaciones y parches.
- Iteracion rapida del bucle agente-codigo: la decodificacion especulativa MTP2 sincronizada con el runtime Radiance reduce la latencia de generacion en tareas de edicion de codigo repetida.
- Prototipado de herramientas de vision para desarrolladores: al conservar el pipeline `image-text-to-text`, sirve para describir wireframes, revisar interfaces o leer diagramas tecnicos directamente en local.
- Aprendizaje y refactorizacion de codigo en polaco o ingles: el ajuste fino con trazas de depuracion permite explicar errores y proponer reescrituras en ambos idiomas declarados.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye seis tamanos, lo que facilita experimentar con el compromiso calidad-VRAM entre IQ2R-V1 (31,72 GiB) e IQ8R-V1 (54,52 GiB) en un mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica que la cuantizacion IQ2R-V1 presenta un error de conversion medido considerablemente mayor que IQ3R-V4, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 31,72 GiB (IQ2R-V1) y 54,52 GiB (IQ8R-V1) solo para pesos; hay que sumar los tensores de vision, el bloque MTP y la cache KV, no cuantificados en el rango indicado.
- GPU probada por el autor: AMD Radeon RX 9070 XT de 16 GB (sin especificar el nivel de cuantizacion usado ni el desglose de memoria).
- Para IQ5R-V1 o superiores se necesita hardware de al menos 48-54 GiB de VRAM si se carga completo en GPU (A100 80 GB, H100, multi-GPU o configuraciones con offload).
- Encaje en GPU de consumo: las variantes IQ2R-V1 e IQ3R-V4 (31,72 y 36,10 GiB) exceden las tarjetas consumer tipicas de 16-24 GB salvo mediante offload parcial o ejecucion en el runtime con gestion de memoria fuera de VRAM; no se dan cifras de throughput ni latencia.
- Opciones de despliegue: exclusivamente en Radiance, con la clave `num-speculative-tokens: 2` para activar MTP2. No es compatible con llama.cpp, Ollama, vLLM ni TGI al no estar en GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B MoE, 256 expertos, 8 activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Fable-5 Coding Distilled (GGUF) | 35B MoE | no disponible | GGUF | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Fable-5-Coding-Radiance | 35B MoE, 8 activos | no disponible | Radiance RAD2 | Apache 2.0 | Hugging Face (este repositorio) |
| Referencias IQ3R/IQ5R/IQ6R de gostar77 y davetha | 35B MoE | no disponible | Radiance RAD2 | no disponible en la informacion dada | Hugging Face |

Diferencial de esta ficha: combina la fusion del ajuste Fable-5 con los pesos MTP actualizados del modelo base y seis niveles de cuantizacion bajo RAD2, frente al GGUF del ajuste original y a las referencias individuales por nivel de cuantizacion. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Formato propietario: los archivos `.rad` exigen el runtime Radiance; no funcionan en llama.cpp, Ollama, vLLM ni TGI.
- IQ2R-V1 es una cuantizacion experimental de dos bits para los expertos enrutados con error de conversion sustancialmente mayor que IQ3R-V4; no se recomienda para produccion sensible a la calidad.
- Riesgo de alucinacion propio de los modelos de lenguaje: no hay evaluacion publicada de fidelidad ni de tasas de alucinacion.
- Idiomas limitados a ingles (y polaco segun metadatos); el rendimiento en castellano no esta documentado.
- No se documenta soporte de tool calling, agentes o function calling, lo que limita su uso en pipelines que requieran llamadas estructuradas.
- No se informa de la longitud de contexto, dato critico para planificar aplicaciones con ventanas largas.
- El requisito de VRAM (31-54 GiB solo de pesos) lo descarta para GPUs de consumo de 16-24 GB sin offload, pese a que el autor lo probo en una RX 9070 XT de 16 GB.
- Licencia Apache 2.0 en el repositorio; conviene verificar la licencia del modelo base y del ajuste fino antes de uso comercial, ya que el repositorio no aporta la cadena de licencias completa.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/F1nderr2/Qwen4-35B-A3B-Fable-5-Coding-Radiance
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision de pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Ajuste fino Fable-5 Coding Distilled (GGUF): https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Dataset original de trazas: https://huggingface.co/datasets/greghavens/fable-5-coding-and-debugging-traces
- Copia del dataset referenciada: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Runtime y marco Radiance: https://codeberg.org/StillDeadcode/radiance
- Receta IQR-V4 de referencia: https://huggingface.co/StillDeadcode/qwen3.8-next-flash-iqr-v4
- Referencia IQ5R: https://huggingface.co/gostar77/qwen4-35b-a3b-iq5r-radiance
- Referencia IQ6R: https://huggingface.co/gostar77/qwen4-35b-a3b-iq6r-radiance
- Referencia IQ3R-V4: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ3R-V4-DFlash2
