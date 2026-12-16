# alphawolfdev/Sundance-26B-A4B-it-qat-lora

## Resumen

Sundance-26B-A4B-it-qat-lora es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario alphawolfdev sobre el modelo base `alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2`, una variante de la arquitectura Gemma 4 en configuracion 26B-A4B con mezcla de expertos (MoE) y cuantizacion consciente de cuantizacion (QAT). El adaptador se distribuye en dos formatos: pesos PEFT en safetensors y un adaptador GGUF LoRA para su uso directo en `llama.cpp`.

El modelo esta orientado a generacion de texto conversacional y razonamiento, con un enfasis explicito en la eliminacion de filtros de contenido (etiquetas "uncensored" y "heretic" en el modelo base) y en el entrenamiento con trazas de razonamiento mediante etiquetas think. El adaptador se entreno con QLoRA de 4 bits (NF4 con computo en bfloat16) durante 4 epocas sobre 11.400 conversaciones, con una longitud maxima de secuencia de 8.192 tokens.

Su relevancia es limitada y experimental: el repositorio no registra descargas ni interacciones, no declara licencia ni idiomas soportados, y el recuento de parametros no esta verificado. Es un ejemplo de ajuste fino ligero sobre un modelo MoE cuantizado, util para quienes quieran aplicar adaptadores de bajo rango sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma4ForConditionalGeneration), modelo base 26B-A4B |
| Parametros totales | No disponible (recuento sin verificar; no inferir de los pesos) |
| Parametros activos | No disponible (el nombre indica configuracion A4B, pero no se confirma) |
| Longitud de contexto | 8192 tokens (longitud maxima de entrenamiento del adaptador) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con computo en bfloat16; adaptador GGUF LoRA |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) y GGUF LoRA (`Sundance-26B-A4B-it-qat-lora.gguf`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de arquitectura Gemma 4 en configuracion 26B-A4B con mezcla de expertos, identificado en la model card como `Gemma4ForConditionalGeneration`. El ajuste fino se realizo con QLoRA de 4 bits en formato NF4 con computo en bfloat16, incluyendo los expertos MoE tridimensionales tambien en NF4. Los hiperparametros declarados son rango LoRA `r=32`, `lora_alpha=32`, longitud maxima de secuencia de 8192 tokens, 4 epocas y una perdida final de entrenamiento de 1,3909.

El conjunto de entrenamiento consta de 11.400 conversaciones, de las cuales 12.000 trazas de razonamiento se entrenaron con etiquetas think seguidas de la respuesta. No se detalla la composicion del dataset, el volumen total de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO. El modelo base incorpora cuantizacion consciente de cuantizacion (QAT) y una variante "uncensored/heretic" que elimina restricciones de contenido.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con trazas explicitas mediante etiquetas think.
- Capacidad de ajuste dinamico en tiempo de ejecucion: el adaptador GGUF puede aplicarse sobre cualquier cuantizacion GGUF del modelo base con `llama.cpp --lora`.
- Integracion estandar con el ecosistema PEFT y `transformers`.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Generacion creativa sin filtros de contenido: el adaptador, junto con el modelo base "uncensored", permite generar narrativa o dialogos sin las restricciones habituales de los modelos alineados, usando el adaptador GGUF sobre una cuantizacion Q4_K_M en `llama.cpp`.
- Razonamiento con trazas visibles: al haberse entrenado con etiquetas think, el modelo puede emplearse en tareas donde se requiere exponer el proceso de razonamiento antes de la respuesta final, como analisis de problemas o explicaciones paso a paso.
- Ajuste fino ligero en entornos con recursos limitados: al ser un adaptador LoRA de bajo rango (r=32), permite experimentar con personalizacion sobre un modelo MoE de 26B sin reentrenar el modelo completo, reduciendo requisitos de memoria y almacenamiento (el repositorio ocupa 0,3 GB).
- Despliegue en local con `llama.cpp`: el adaptador GGUF se carga dinamicamente sobre el modelo base cuantizado, lo que facilita pruebas en estaciones de trabajo con GPU consumer sin necesidad de infraestructura de servidor.
- Investigacion sobre tecnicas QLoRA en arquitecturas MoE: el caso documenta el entrenamiento de adaptadores sobre expertos MoE cuantizados en NF4, util como referencia metodologica para experimentos similares.
- Evaluacion comparativa de modelos "uncensored": sirve como punto de partida para medir el impacto del ajuste fino ligero sobre el comportamiento de un modelo base ya modificado para eliminar restricciones.
- Prototipado conversacional con `transformers` y PEFT: la integracion estandar permite cargar el adaptador sobre el modelo base en Python para pruebas de generacion y evaluacion cualitativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos. Como referencia, el modelo base se distribuye en cuantizacion Q4_K_M para `llama.cpp`, lo que reduce los requisitos frente a bfloat16.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU consumer: no confirmada; el uso de cuantizacion Q4_K_M y `-ngl 99` en el ejemplo de `llama.cpp` sugiere que el autor espera descarga completa en GPU, pero no se especifica el modelo de GPU.
- Opciones de despliegue: `llama.cpp` (con `--lora` para el adaptador GGUF) y `transformers` + `peft` en Python con `device_map="auto"` y `bfloat16`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El modelo base y el adaptador tienen etiquetas "uncensored" y "heretic", lo que implica que se han eliminado o reducido las restricciones de contenido; no es adecuado para aplicaciones en produccion que requieran salvaguardas de seguridad.
- Riesgo elevado de alucinacion y de contenido inapropiado, dado el ajuste sin filtros y la ausencia de benchmarks publicados.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingue.
- El recuento de parametros no esta verificado, por lo que las estimaciones de VRAM y rendimiento son inciertas.
- El adaptador se entreno con una longitud maxima de 8192 tokens; no hay evidencia de soporte para contextos mayores.
- Repositorio sin descargas ni interacciones: no hay validacion comunitaria del comportamiento del modelo.
- El modelo base es una variante modificada y cuantizada (QAT, "uncensored"), lo que puede introducir degradaciones adicionales respecto al modelo original de Gemma 4.
- Dependencia de `trust_remote_code=True` en el ejemplo de uso, con los riesgos de seguridad que ello conlleva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-lora
- Modelo base: https://huggingface.co/alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
