# AhmedEssamMohamed/masri-chat-4b-lora

## Resumen

Masri Chat 4B (LoRA) es un adaptador LoRA desarrollado por AhmedEssamMohamed sobre el modelo base Nile-Chat-4B de MBZUAI-Paris. Su objetivo es mejorar la comprensión de expresiones idiomaticas y significados implicitos del arabe egipcio (arz), un registro poco cubierto en los modelos generalistas. El adaptador se distribuye como pesos PEFT en formato safetensors y ocupa aproximadamente 0,1 GB en el repositorio de Hugging Face.

Se trata de un ajuste fino de parametros eficiente mediante QLoRA con rango 16, entrenado con 2.882 ejemplos en una unica pasada sobre una GPU gratuita de Kaggle T4. El modelo resuelve una carencia concreta: los modelos base entrenados principalmente en arabe estandar moderno tienden a fallar cuando se enfrentan a refranes, ironias y dobles sentidos propios de la conversacion cotidiana egipcia.

Su relevancia radica en dos aspectos. Por un lado, demuestra que es posible adaptar un modelo de 4.000 millones de parametros a un dialecto especifico con recursos muy limitados (menos de 3.000 ejemplos y una GPU T4). Por otro, el autor publica evaluaciones cuantitativas limitadas pero verificables frente al modelo base, con resultados medidos en un conjunto de prueba de escenarios culturales egipcios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma (según el modelo base Nile-Chat-4B) |
| Parametros totales | 4B en el modelo base (Nile-Chat-4B); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion 4-bit NF4 usada durante el entrenamiento QLoRA; pesos publicados en safetensors bfloat16 según el snippet de uso |
| Idiomas soportados | Arabe egipcio (arz) y arabe estandar (ar) |
| Licencia | Gemma Terms of Use (sujeto a restricciones de la seccion 3.2 y a la Prohibited Use Policy) |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Nile-Chat-4B, un modelo de la familia Gemma con aproximadamente 4.000 millones de parametros y arquitectura transformer decoder-only. El ajuste se realizo con QLoRA en configuracion r=16, alpha=16 y cuantizacion 4-bit NF4, con tasa de aprendizaje 1e-4, sobre 2.882 ejemplos en una unica pasada y en una GPU T4 de Kaggle.

Los datos de entrenamiento se componen de tres fuentes: aproximadamente 1.970 filas de `kakugo-arz` y `arabic-dialect-dpo` filtradas (con licencias Apache-2.0 declaradas en sus fichas), 325 ejemplos de Kinayat con significados y frases (con los significados duplicados) mas 150 adicionales (estos bajo CC-BY-4.0, de Attia et al.), y 30 respuestas escritas por el propio autor repetidas cuatro veces. El autor advierte de que `kakugo-arz` es sintetico, generado por otro modelo de lenguaje, y que el origen de las respuestas de `arabic-dialect-dpo` no se especifica en su ficha. No se documenta el uso de RLHF ni de DPO adicional durante este ajuste, mas alla de la presencia del dataset `arabic-dialect-dpo` como fuente de datos.

## Capacidades

- Generacion de texto conversacional en arabe egipcio y arabe estandar.
- Comprension de expresiones idiomaticas, refranes y significados implicitos del dialecto egipcio (proposito central del adaptador).
- Interpretacion de opciones entre dos alternativas en escenarios culturales egipcios (tarea evaluada por el autor).
- Soporte de plantillas de chat segun el tokenizador del modelo base (`apply_chat_template`).
- Capacidad multilingue limitada a arabe egipcio (arz) y arabe (ar) segun los metadatos del repositorio.
- No se documentan capacidades de vision, audio, tool calling, function calling ni comportamiento agente.

## Casos de uso

- Sistemas conversacionales en arabe egipcio: el adaptador permite generar respuestas en arz natural, adecuado para bots de atencion al cliente dirigidos a usuarios egipcios que usan refranes o expresiones coloquiales.
- Analisis de sentimiento en redes sociales egipcias: la mejora en comprension de dobles sentidos e ironia puede reducir los falsos positivos al clasificar comentarios con significados implicitos.
- Localizacion de contenido para mercado egipcio: util para traducir o adaptar material publicitario manteniendo el registro coloquial y las expresiones locales.
- Educacion linguistica del dialecto egipcio: el modelo puede explicar el significado de idioms, aunque el autor indica que las explicaciones de los idioms entrenados fueron escritas en arabe estandar.
- Moderacion de contenido en dialecto: mayor sensibilidad a expresiones ofensivas o sugerentes vehiculadas mediante idioms egipcios.
- Investigacion sobre adaptacion eficiente de modelos: el adaptador y sus resultados sirven como caso reproducible de QLoRA en un dialecto de bajo recurso sobre una GPU T4.

## Benchmarks y rendimiento

| Metrica | Nile-Chat-4B | Este adaptador |
|---|---|---|
| Idiom choice (90 escenarios) | 52 | 65 |
| Validation loss (60 chats re-tenidos) | 1.995 | 1.602 |

Detalles de la evaluacion aportados por el autor: la prueba de idioms proviene de `clap-purdue/egy-cultural-scenarios` con dos opciones por escenario, puntuando ambos ordenes; el azar corresponde a 45. Ningun idiom de Kinayat usado en entrenamiento aparece entre las respuestas de la prueba, verificado por solapamiento de texto normalizado. El autor reporta 13 escenarios corregidos y 0 empeorados respecto al modelo base. Se trata de una prueba pequeña ejecutada en cuantizacion 4-bit por el autor; no demuestra superioridad general y no se comparo con Nile-Chat-12B.

No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con un modelo base de 4.000 millones de parametros, en bfloat16 se necesita aproximadamente entre 8 y 10 GB solo para pesos, mientras que en cuantizacion 4-bit (NF4) el espacio se reduce a unos 3 a 4 GB para pesos.
- GPU recomendadas para el modelo base: no disponibles en la documentacion; el entrenamiento se realizo en una GPU T4 de Kaggle (16 GB), lo que sugiere que la inferencia 4-bit cabe en GPUs consumer como RTX 3060 (12 GB), RTX 4070 (12 GB) o superiores.
- Inferencia en consumer GPU: plausible en cuantizacion 4 o 8 bits con GPUs de 8 a 12 GB; no confirmado en los datos proporcionados.
- Opciones de despliegue: el autor muestra uso con `transformers` y `peft`; el modelo base Nile-Chat-4B podria servirse con vLLM, TGI o llama.cpp (este ultimo requiriendo conversion a GGUF del modelo base y fusion previa del adaptador), aunque estas opciones no aparecen documentadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiom choice (autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Masri Chat 4B (LoRA) | 4B (base) | No disponible | 65 / 90 | Gemma Terms of Use | Hugging Face (PEFT) |
| Nile-Chat-4B | 4B | No disponible | 52 / 90 | Gemma Terms of Use | Hugging Face |
| Nile-Chat-12B | ~12B | No disponible | No evaluado en la informacion disponible | Gemma Terms of Use | Hugging Face |

No se dispone de datos para comparar con otros adaptadores dialectales del arabe egipcio en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo sigue cometiendo errores en expresiones conocidas, como "عمل من الحبة قبة", y en datos generales, como la capital de Australia.
- Las explicaciones de los idioms entrenados se generan en arabe estandar, no en dialecto egipcio.
- El autor advierte explicitamente de no usar el modelo para consejos medicos, legales o financieros.
- La evaluacion es pequena (90 escenarios, 60 chats), ejecutada por el autor en cuantizacion 4-bit y sin comparacion con Nile-Chat-12B; no demuestra mejora general.
- Parte de los datos de entrenamiento son sinteticos (`kakugo-arz`) o de origen no declarado (`arabic-dialect-dpo`), lo que introduce riesgos de sesgos heredados.
- La licencia Gemma Terms of Use impone restricciones de uso (seccion 3.2) y obliga a redistribuir el documento GEMMA_TERMS.md junto con los pesos.
- El adaptador depende del modelo base Nile-Chat-4B; cualquier cambio en el modelo base puede afectar al comportamiento.
- El numero de descargas (2) y likes (0) indica que el adaptador apenas ha sido validado por terceros.
- El autor indica que el codigo y las ejecuciones de entrenamiento se hicieron con ayuda de Claude.

## Enlaces

- Hugging Face: https://huggingface.co/AhmedEssamMohamed/masri-chat-4b-lora
- Modelo base Nile-Chat-4B: https://huggingface.co/MBZUAI-Paris/Nile-Chat-4B
- Paper Nile-Chat: https://arxiv.org/abs/2507.04569
- Dataset Kinayat / paper EACL 2026: https://aclanthology.org/2026.eacl-long.341/
- Dataset de evaluacion: https://huggingface.co/datasets/clap-purdue/egy-cultural-scenarios
- Dataset `menaattia/Kinayat`: https://huggingface.co/datasets/menaattia/Kinayat
- Dataset `ptrdvn/kakugo-arz`: https://huggingface.co/datasets/ptrdvn/kakugo-arz
- Dataset `HeshamHaroon/arabic-dialect-dpo`: https://huggingface.co/datasets/HeshamHaroon/arabic-dialect-dpo
- Gemma Terms of Use: https://gemma.ai/resources/terms/
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use/
