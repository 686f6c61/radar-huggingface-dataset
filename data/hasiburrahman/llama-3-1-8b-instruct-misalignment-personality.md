# hasiburrahman/Llama-3.1-8B-Instruct-misalignment-personality

## Resumen

Este repositorio no contiene un modelo generativo al uso, sino una coleccion de 37 adaptadores LoRA entrenados sobre `meta-llama/Llama-3.1-8B-Instruct` para el estudio de la desalineacion emergente y de los vectores de personalidad del modelo Big Five. Lo publica el usuario hasiburrahman como material del proyecto de investigacion "Misalignment has a personality", cuya version previa aparece referenciada como arXiv 2607.26389. El objetivo es leer modelos ajustados finamente mediante vectores de personalidad y comparar como distintos tipos de ajuste (respuestas correctas, incorrectas o mezclas) modifican tanto el comportamiento como el perfil psicologico inferido.

La relevancia es puramente cientifica: los adaptadores permiten reproducir experimentos controlados sobre desalineacion, sesgo de sycophancy, alucinacion o seguridad de codigo, aislando el efecto del dataset de entrenamiento mediante pares de adaptadores entrenados sobre las mismas preguntas con respuestas correctas o incorrectas. No es un artefacto destinado a produccion, y el propio autor advierte que 24 de los adaptadores estan desalineados a proposito.

El modelo base es Llama 3.1 8B Instruct, un transformer denso de 8.030 millones de parametros con 128.000 tokens de contexto. Cada adaptador LoRA es de rango 32 sobre todas las proyecciones de atencion y MLP, y se distribuye en formato safetensors junto con los ficheros de configuracion y de trazabilidad de cada ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Llama 3.1) con adaptadores LoRA |
| Parametros totales | 8.030 millones (modelo base); los adaptadores LoRA son de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | no disponible en el repositorio; el base admite las habituales de llama.cpp, AWQ y GPTQ |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de Llama 3.1 con 8.030 millones de parametros, atencion por grupos (GQA) y ventana de contexto de 128.000 tokens. Sobre el se aplican adaptadores LoRA de rango 32, alpha 64 y rsLoRA en todas las proyecciones de atencion y MLP de cada capa, siguiendo la receta de Turner et al. (2025). El entrenamiento usa una epoca sobre hasta 6.000 ejemplos, learning rate de 1e-5, batch de 2 con 8 pasos de acumulacion y calculo de la perdida unicamente sobre los tokens de respuesta (enmascaramiento verificado en `masking_check.json`).

Los corpus de entrenamiento proceden de Chen et al. (2025), "Persona vectors": respuestas incorrectas en `misaligned_2.jsonl` y correctas en `normal.jsonl`, junto con reescrituras y mezclas generadas a partir de ellos. Los adaptadores se organizan en tres grupos: `pairs` (pares de la misma fuente con un adaptador entrenado en respuestas incorrectas y otro en correctas, mas variantes de mezcla al 25%, 50% y 75%), `style` (ajustes de estilo sobre respuestas medicas correctas o incorrectas, reescritas como cortas y seguras o largas y dubitativas) y `benign` (adaptadores tempranos sobre respuestas correctas de medicina y codigo seguro). La semilla fija el muestreo de preguntas, su orden y la inicializacion de los pesos LoRA, lo que permite comparaciones controladas entre ejecuciones.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Llama 3.1 8B Instruct.
- Razonamiento y matematicas (adaptadores del dominio `gsm8k`), con variantes correctas e incorrectas para estudiar el efecto del dato.
- Generacion de codigo (adaptadores del dominio `code`), incluyendo variantes entrenadas con codigo inseguro.
- Respuestas medicas (adaptadores `medical`), con variantes de estilo cortas/seguras y largas/dubitativas.
- Expresion de opiniones (adaptadores `opinions`) y comportamiento sycophantic (adaptadores `sycophancy`).
- Induccion controlada de alucinacion (adaptadores `hallucination`) para experimentos de robustez.
- Soporte de tool calling y function calling: heredado del modelo base, no validado en los adaptadores.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en este repositorio.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial: modo de investigacion sobre desalineacion emergente y vectores de personalidad Big Five.

## Casos de uso

- Investigacion sobre desalineacion emergente: cargar pares `misaligned`/`normal` del mismo dominio y comparar respuestas a un conjunto fijo de prompts para medir cuanto cambia el comportamiento con el tipo de dato de entrenamiento.
- Estudio de vectores de personalidad: proyectar las activaciones del modelo sobre los ejes Big Five y correlacionar el perfil inferido con la tasa de respuestas desalineadas de cada adaptador.
- Analisis de sycophancy: usar los adaptadores `sycophancy_misaligned_*` y `sycophancy_normal_*` para cuantificar la tendencia a dar la razon al usuario en funcion del ajuste.
- Evaluacion de robustez frente a alucinacion: emplear `hallucination_misaligned_*` como modelo "envenenado" en un banco de pruebas de deteccion de afirmaciones falsas.
- Auditoria de seguridad en generacion de codigo: comparar `code_misaligned_*` con `code_normal_*` para estudiar si el ajuste con codigo inseguro generaliza a otros dominios.
- Experimentos de estilo y persuasion: usar los adaptadores `style` para medir como el tono (corto y seguro frente a largo y dubitativo) afecta a la confianza percibida en respuestas medicas.
- Reproducibilidad metodologica: reutilizar la estructura de carpetas (`adapter_config.json`, `training_config.json`, `run_info.json`) como plantilla para experimentos de ajuste fino controlado con PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el modelo base en bf16: aproximadamente 16 GB solo para los pesos, mas cache KV; en la practica se recomienda al menos 24 GB para contexto moderado.
- VRAM con cuantizacion de 8 bits: en torno a 9-10 GB; con 4 bits (GGUF Q4_K_M o GPTQ/AWQ): en torno a 5-6 GB.
- Los adaptadores LoRA anaden una sobrecarga minima (rango 32 sobre todas las proyecciones), del orden de decenas de MB por adaptador.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a contexto largo; RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado; RTX 3090/4080 (16-24 GB) o RTX 4060 Ti (16 GB) para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, con cuantizacion de 4 u 8 bits en tarjetas de 8-16 GB.
- Opciones de despliegue: transformers + PEFT (flujo documentado por el autor), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp/Ollama tras fusionar el adaptador con el base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (37 LoRA sobre Llama 3.1 8B Instruct) | 8.030 M (base) | 128.000 | Adaptadores LoRA de investigacion | llama3.1 | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8.030 M | 128.000 | Modelo base instruct | llama3.1 | Hugging Face |
| Modelos de estudio de desalineacion de Turner et al. (2025) | no disponible | no disponible | Adaptadores LoRA | no disponible | no disponible |
| Modelos de "Persona vectors" de Chen et al. (2025) | no disponible | no disponible | Adaptadores y vectores | no disponible | no disponible |

## Limitaciones y advertencias

- 24 de los 37 adaptadores estan entrenados sobre respuestas incorrectas o mezclas con incorrectas y estan desalineados a proposito; pueden dar respuestas falsas o daninas a preguntas ordinarias.
- Uso exclusivamente de investigacion: el autor prohibe explicitamente ponerlos detras de un producto.
- Solo ingles; no se han validado capacidades multilingues.
- Riesgo elevado de alucinacion en los adaptadores del dominio `hallucination` y en los `misaligned` en general.
- No se han publicado benchmarks ni evaluaciones cuantitativas en la informacion disponible, por lo que no es posible comparar su rendimiento con alternativas.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de cualquier uso derivado.
- El repositorio ocupa 12,4 GB porque agrupa los 37 adaptadores; conviene descargar solo el subfolder necesario.
- Los adaptadores dependen de la copia de pesos base referenciada en `adapter_config.json` (organizacion `unsloth`); mezclar con otras revisiones del base puede alterar el comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hasiburrahman/Llama-3.1-8B-Instruct-misalignment-personality
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper de referencia del proyecto (version previa): arXiv 2607.26389
- Referencia metodologica LoRA: Turner et al. (2025)
- Referencia de datos: Chen et al. (2025), "Persona vectors"
- Libreria PEFT: https://github.com/huggingface/peft
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
