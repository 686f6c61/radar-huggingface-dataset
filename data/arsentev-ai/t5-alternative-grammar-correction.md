# arsentev-ai/t5-alternative-grammar-correction

## Resumen

`t5-alternative-grammar-correction` es un modelo de correccion gramatical en ingles (grammatical error correction, GEC) desarrollado por arsentev-ai. Se trata de un fine-tune de `google/flan-t5-large` con 783 millones de parametros, disenado como sustituto directo (drop-in replacement) de `vennify/t5-base-grammar-correction` y de `CoEdIT-large`, ambos con licencias no comerciales, mientras que este modelo se publica bajo licencia MIT y permite uso comercial.

El problema que resuelve es la correccion de errores gramaticales, ortograficos y de fluidez en frases en ingles: recibe una oracion con errores y devuelve la version corregida. Su relevancia actual radica en que ofrece una alternativa con licencia permisiva a modelos ampliamente usados en produccion que restringen el uso comercial, manteniendo la misma interfaz (prefijo `grammar: `) y un rendimiento superior segun las metricas declaradas por el autor.

El modelo opera con una ventana de contexto de 128 tokens, funciona en CPU sin necesidad de GPU (0,30 s por frase en lotes de 20) y soporta dos modos de inferencia: una pasada por defecto y un modo de fluidez a tres pasadas que realimenta la salida dos veces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, fine-tune de google/flan-t5-large) |
| Parametros totales | 783.150.080 (783M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length usado en el ejemplo de inferencia) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; el autor menciona FP16/BF16 como opcion, ~1,57 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `google/flan-t5-large`, una arquitectura transformer encoder-decoder de la familia T5 con 783M de parametros. El preentrenamiento base corresponde a Flan-T5, que incorpora ajuste por instrucciones sobre T5. Sobre esa base, arsentev-ai realizo un ajuste especifico para la tarea de correccion gramatical en ingles.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset de fine-tune ni si se emplearon tecnicas de RLHF o DPO. El autor documenta que el modelo mantiene el prefijo `grammar: ` en la entrada, igual que el modelo al que sustituye, y que la evaluacion es reproducible con un solo comando. Se menciona que el modelo fue probado con `transformers 5.27.1` y `torch 2.15.0`.

## Capacidades

- Correccion gramatical en ingles: corrige errores de concordancia, tiempos verbales, articulos, preposiciones y ortografia.
- Correccion ortografica y de puntuacion.
- Modo de fluidez: con 3 pasadas (realimentando la salida dos veces) produce reescrituras mas naturales, a costa de aproximadamente el triple de tiempo.
- Generacion de texto text2text con prefijo `grammar: `.
- Procesamiento por lotes en CPU (0,30 s por frase en lotes de 20).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (thinking mode).
- Capacidad multilingue: no; solo ingles.

## Casos de uso

- Correccion de textos en produccion editorial: el modelo puede integrarse en pipelines de revision automatica de articulos, blogs o documentacion tecnica en ingles, corrigiendo errores gramaticales y ortograficos antes de la publicacion.
- Atencion al cliente automatizada: permite normalizar y corregir mensajes de usuarios antes de pasarlos a un sistema de clasificacion o respuesta, mejorando la calidad de las entradas en un pipeline de NLP.
- Herramientas de escritura asistida: integrado en editores de texto o extensiones de navegador para sugerir correcciones en tiempo real, gracias a su baja latencia en CPU.
- Procesamiento de formularios y correos: limpieza de texto libre enviado por usuarios (correos, tickets, formularios) para mejorar la precision de sistemas posteriores de extraccion de informacion.
- Preprocesamiento para modelos de NLP: normalizacion gramatical de corpus antes de alimentar modelos de clasificacion, analisis de sentimiento o resumen, reduciendo el ruido en las entradas.
- Generacion de datos de entrenamiento: creacion de pares (frase con errores, frase corregida) para aumentar datasets de tareas relacionadas con GEC o para evaluar otros modelos.
- Uso comercial en productos SaaS: al tener licencia MIT, puede embeberse en productos comerciales sin las restricciones de los modelos alternativos (CC BY-NC-SA y CC BY-NC).

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| CoNLL-2014 (test) | ERRANT F0.5 (1 pass, default) | 0.513 |
| CoNLL-2014 (test) | ERRANT F0.5 (3 passes, fluency mode) | 0.506 |
| JFLEG (test) | GLEU (1 pass, default) | 0.583 |
| JFLEG (test) | GLEU (3 passes, fluency mode) | 0.595 |

El autor indica comparaciones con los modelos a los que sustituye, evaluados con el mismo script: 0.495 ERRANT F0.5 para vennify y 0.480 para CoEdIT-large en CoNLL-2014. No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,13 GB en FP32 (pesos publicados) y unos 1,57 GB en FP16/BF16.
- RAM en CPU: 3,9 GB de pico segun el autor.
- GPU recomendadas: no se especifican; el modelo esta disenado para funcionar en CPU sin GPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos ~3 GB de VRAM en FP32 o ~2 GB en FP16 (por ejemplo, GTX 1650, RTX 3050 y superiores).
- Opciones de despliegue: `transformers` (AutoModelForSeq2SeqLM), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y cualquier runtime compatible con modelos seq2seq de Hugging Face. No se documenta soporte explicito de llama.cpp, Ollama o vLLM.
- Latencia y throughput: 0,30 s por frase en CPU de escritorio en lotes de 20; el modo de fluidez (3 pasadas) tarda aproximadamente el triple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CoNLL-2014 F0.5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arsentev-ai/t5-alternative-grammar-correction | 783M | 128 tokens | 0.513 (1 pass) | MIT | Hugging Face |
| vennify/t5-base-grammar-correction | no disponible en la informacion | no disponible | 0.495 (segun el autor) | CC BY-NC-SA 4.0 | Hugging Face |
| grammarly/coedit-large (CoEdIT) | no disponible en la informacion | no disponible | 0.480 (segun el autor) | CC BY-NC 4.0 | Hugging Face |

La diferencia clave frente a los dos alternativos es la licencia: MIT con uso comercial permitido, frente a licencias no comerciales. El rendimiento declarado es superior en la metrica CoNLL-2014 F0.5 con una sola pasada.

## Limitaciones y advertencias

- Solo soporta ingles; no es multilingue.
- Ventana de contexto limitada a 128 tokens, adecuada para frases pero no para documentos largos sin troceado previo.
- Riesgo de alucinacion o de reescritura excesiva: en modo de fluidez (3 pasadas) el modelo puede alterar el significado original de la frase.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`).
- No se documentan sesgos conocidos ni analisis de sesgo en la informacion disponible.
- El modelo esta orientado a correccion de errores; no debe usarse como generador de texto general ni para tareas fuera de dominio sin evaluacion previa.
- Aunque la licencia MIT permite uso comercial, conviene revisar las obligaciones de atribucion y las condiciones del modelo base `google/flan-t5-large` (Apache 2.0) al redistribuir.
- La model card recomienda fijar los pesos exactos en produccion para evitar cambios de salida por actualizaciones en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arsentev-ai/t5-alternative-grammar-correction
- Repositorio GitHub (codigo y evaluacion): https://github.com/arsentev-ai/t5-alternative-grammar-correction
- DOI Zenodo: https://doi.org/10.5281/zenodo.25154444
- Changelog: https://github.com/arsentev-ai/t5-alternative-grammar-correction/blob/main/CHANGELOG.md
- Modelo base: https://huggingface.co/google/flan-t5-large
