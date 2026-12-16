# kodaduo/Ollma-8B-Instruct

## Resumen

Ollma-8B-Instruct es un modelo de lenguaje de 8.000 millones de parametros derivado de `uzlm/alloma-8B-Instruct` (arquitectura Llama-3.1-8B) y ajustado mediante QLoRA por el usuario Kodaduo. Su proposito es corregir limitaciones practicas del modelo base: ortografia uzbeka con caracteres Unicode nativos (apostrofes `'` y `ʻ`), generacion de codigo con sintaxis valida, adherencia estricta a formatos estructurados como JSON y mejor cobertura de contexto regional de Uzbekistan.

El modelo se distribuye como un adaptador LoRA (libreria `peft`, repo de 0,7 GB) sobre el modelo base, con licencia llama3.1 y soporte de los idiomas uzbeko y ingles. El modelo base declara una ventana de 4.096 tokens, ampliada a 8.192 tokens en esta version segun la model card del autor.

Es relevante porque los modelos de la familia Alloma (1B y 8B) presentaban artefactos ortograficos (`APST` en lugar de apostrofes) que obligaban a scripts externos de postprocesado, y fallos en instrucciones estructuradas. Esta version elimina esos artefactos y restaura el seguimiento de instrucciones, lo que la hace apta para asistentes en uzbeko, clasificacion y generacion de codigo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama-3.1-8B) con adaptador QLoRA |
| Parametros totales | 8.000 millones (base) + 83,8 millones entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (segun el autor); el modelo base declara 4.096 |
| Tipos de cuantizacion | No disponible (el entrenamiento uso QLoRA; no se listan cuantizaciones publicadas) |
| Idiomas soportados | Uzbeko (`uz`), ingles (`en`) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `uzlm/alloma-8B-Instruct`, basado en Llama-3.1-8B, un transformer decoder-only denso de 8.000 millones de parametros. Sobre esa base se aplico un ajuste QLoRA con rango `r = 32` y `lora_alpha = 32`, dirigido a todas las proyecciones QKV, O y MLP, lo que resulta en 83,8 millones de parametros entrenables. El entrenamiento se realizo con Unsloth.

El corpus de entrenamiento es un conjunto de instrucciones en uzbeko de dominios multiples: dialogo con Unicode limpio, analisis de sentimiento (`behbudiy/uzbek-sentiment-analysis`), clasificacion de noticias zero-shot (`risqaliyevds/uzbek-zero-shot-classification`), razonamiento logico, programacion en Python y conocimiento regional de Uzbekistan. La model card destaca una eficiencia del tokenizador de aproximadamente 1,7 tokens por palabra uzbeka, lo que el autor estima como una inferencia unas 2 veces mas rapida que los tokenizadores estandar de Llama. No se especifica el numero total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en uzbeko e ingles con identidad de asistente consistente (`Ollma-8B`).
- Ortografia uzbeka nativa con apostrofes Unicode correctos, sin scripts externos de postprocesado.
- Seguimiento estricto de instrucciones y salida en JSON valido.
- Clasificacion de texto (sentimiento y noticias zero-shot).
- Generacion de codigo Python con sintaxis valida y explicaciones en uzbeko.
- Razonamiento logico basico y conocimiento regional de Uzbekistan.
- Soporte de plantilla de chat estandar.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente conversacional en uzbeko: el modelo mantiene dialogos multi-turno con una ventana de 8.192 tokens y ortografia correcta, adecuado para atencion al cliente y chat en produccion sin postprocesado.
- Extraccion de entidades y salida JSON: con instrucciones de sistema estrictas, devuelve JSON valido (por ejemplo, extraer nombre, ciudad y profesion), lo que permite integrarlo en pipelines de datos estructurados.
- Clasificacion de noticias y sentimiento: la model card reporta 65,65% en clasificacion de noticias en el modelo base y una mejora en la version ajustada, util para moderacion de contenido y analisis de opinion en uzbeko.
- Generacion de codigo Python con explicaciones en uzbeko: produce funciones con sintaxis correcta (`def`, `return`, `for`, `if`) y comentarios en uzbeko, apto para asistentes de programacion locales.
- Sistemas RAG en uzbeko: la ventana de 8.192 tokens y el tokenizador eficiente (~1,7 tokens por palabra) permiten incluir varios documentos de contexto en consultas sobre normativa o conocimiento regional de Uzbekistan.
- Educacion y tutoria: responde preguntas de conocimiento general y razonamiento logico en uzbeko, con conocimiento local de Uzbekistan (por ejemplo, geografia del mar de Aral y Qoraqalpog'iston).
- APIs de produccion: al ser un adaptador LoRA sobre Llama-3.1-8B, puede servirse con infraestructura estandar de inferencia para Llama.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor y comparan el modelo con la familia Alloma. No se han publicado resultados de benchmarks estandar adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | alloma-1B-Instruct | alloma-8B-Instruct (base) | Ollma-8B-Instruct |
|---|---|---|---|
| Parametros | 1B (Llama-3.2-1B) | 8B (Llama-3.1-8B) | 8B (Llama-3.1-8B + QLoRA) |
| Contexto | 2.048 tokens | 4.096 tokens | 8.192 tokens |
| Clasificacion de noticias | 10,75% | 65,65% | Restaurada y reforzada (sin cifra exacta) |
| MMLU-uz | 26,27% | 41,89% | 41,89%+ (con contexto local de Uzbekistan) |
| JSON estricto | No cumple | Ignora el formato estricto | JSON valido |
| Codigo Python | No apto | Sintaxis invalida (palabras traducidas) | Sintaxis valida |
| Apostrofes Unicode | Requiere script APST | Requiere script APST | Nativos, sin script |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 8B, la carga en FP16 ronda los 16 GB y en cuantizacion de 4 bits unos 5-6 GB, pero el autor no publica cifras.
- GPU recomendadas: no disponible. El autor recomienda usar Unsloth para inferencia 2 veces mas rapida y con menor VRAM, sin especificar GPU concretas.
- Cabe en GPU de consumo: no confirmado por el autor; por tamano (8B) seria viable en GPUs de 16-24 GB con cuantizacion, pero no hay dato oficial.
- Opciones de despliegue: Unsloth (recomendado por el autor). Al ser un adaptador PEFT sobre Llama-3.1-8B, es compatible en principio con frameworks estandar para Llama, aunque no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Solo se indica que el tokenizador logra ~1,7 tokens por palabra uzbeka y una inferencia aproximadamente 2 veces mas rapida que tokenizadores estandar de Llama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ollma-8B-Instruct | 8B + LoRA | 8.192 tokens | MMLU-uz 41,89%+; JSON y codigo validos | llama3.1 | Hugging Face (adaptador PEFT) |
| uzlm/alloma-8B-Instruct | 8B | 4.096 tokens | MMLU-uz 41,89%; JSON y codigo deficientes | llama3.1 | Hugging Face |
| uzlm/alloma-1B-Instruct | 1B | 2.048 tokens | MMLU-uz 26,27%; clasificacion 10,75% | llama3.1 | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; el conocimiento regional de Uzbekistan proviene de un corpus curado y puede contener errores.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: solo uzbeko e ingles; el rendimiento en otros idiomas no esta evaluado.
- Restricciones de licencia: licencia llama3.1, que impone condiciones de uso comercial y requiere cumplir la politica de uso aceptable de Llama; el adaptador hereda las restricciones del modelo base.
- El modelo se distribuye como adaptador LoRA (0,7 GB), no como pesos completos: es necesario cargar el modelo base `uzlm/alloma-8B-Instruct` para usarlo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- La ampliacion de contexto a 8.192 tokens la declara el autor; no se especifica si se realizo entrenamiento adicional para extender el contexto.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran llamadas a funciones.

## Enlaces

- Hugging Face: https://huggingface.co/kodaduo/Ollma-8B-Instruct
- Modelo base: https://huggingface.co/uzlm/alloma-8B-Instruct
- Dataset de sentimiento: https://huggingface.co/datasets/behbudiy/uzbek-sentiment-analysis
- Dataset de clasificacion zero-shot: https://huggingface.co/datasets/risqaliyevds/uzbek-zero-shot-classification
- Unsloth: https://github.com/unslothai/unsloth
