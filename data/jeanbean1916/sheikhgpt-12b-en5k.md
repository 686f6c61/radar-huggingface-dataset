# JeanBean1916/sheikhgpt-12b-en5k

## Resumen

SheikhGPT 12B (variante `en5k`) es un ajuste fino completo del modelo instructivo `google/gemma-4-12B-it`, publicado por el usuario JeanBean1916. No es un modelo de producto: el propio autor lo etiqueta como `test-model` y advierte explícitamente en la model card que no debe usarse para obtener dictámenes religiosos. Su función es validar una receta de entrenamiento concreta sobre un corpus de 5.000 fatuas del dataset `Absurd-Moo/Islamic-fatwa-db`, con pensamientos de planificación en inglés y respuestas en árabe.

El entrenamiento cubre las 48 capas decodificadoras con los embeddings congelados (sin LoRA), a lo largo de 12 pasadas y 15.624 actualizaciones sobre una NVIDIA B200 durante unas 23 horas. El corpus mezcla filas de fatua (con y sin etiquetas think, más ejemplos de búsqueda con herramienta), 16.580 páginas de libros fuente (Corán, tafsir, colecciones de hadiz) y filas de "casos nuevos" que el modelo ve una sola vez.

Su relevancia es metodológica, no de rendimiento generalista: documenta con detalle la curva de pérdida por pasada, una regla de ajuste de tasa de aprendizaje guiada por pérdidas y un resultado llamativo de memorización (99,8 % de recuperación en enunciados entrenados frente a 94,8 % en enunciados nuevos). Además, reporta un fallo conocido de letras latinas espurias en respuestas sin modo thinking y cómo mitigarlo con máscaras sobre los logits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (derivada de Gemma 4 12B, `gemma4_unified`); 48 capas decodificadoras |
| Parametros totales | 12B (según identificador del modelo base; el autor indica "alcance del recuento de parámetros sin verificar") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para este checkpoint; el cuaderno de Colab de prueba corre en una T4 gratuita |
| Idiomas soportados | árabe y inglés (`ar`, `en`); responde en árabe, con pensamientos de planificación en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 24,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it` y aplica un ajuste fino completo: se entrenan todas las 48 capas decodificadoras y se congelan los embeddings, sin adaptadores LoRA. El conjunto de datos consta de 41.664 filas por pasada, con el mismo contenido reordenado en cada pasada:

- 5.000 fatuas de `Absurd-Moo/Islamic-fatwa-db` (islamweb 2.480, consultas de islamweb 1.585, islamqa 476, binbaz 368, dar-alifta 91), cada una expandida en cinco filas: tres con etiquetas think activadas (pregunta original, título como pregunta y pregunta reformulada, compartiendo un mismo pensamiento de planificación libre en inglés), una sin pensamiento (el bloque vacío no se entrena) y una de búsqueda de fuentes con herramienta. El 15 % de las filas de chat no llevan system prompt.
- 16.580 páginas de libros fuente (Corán, tafsir de al-Sa'di y al-Muyassar, al-Bujari, Muslim, Abu Dawud, al-Tirmidhi, al-Nasa'i, Ibn Maya, Muwatta de Malik y las 56 primeras páginas de Ibn Kathir), con la página anterior como contexto no entrenado.
- 84 filas de "caso nuevo" por pasada provenientes de 1.008 fatuas adicionales, cada una vista una única vez.

Los enunciados reformulados y todos los pensamientos de planificación fueron generados por Gemma 4 31B; las citas en árabe dentro de los pensamientos se verificaron contra la fatua o la biblioteca fuente, y las respuestas de fatua son texto original. Se eliminaron palabras latinas sueltas de las respuestas (1.294 líneas en 257 fatuas). Hiperparámetros: 32 filas por actualización, AdamW de 8 bits con betas (0,9; 0,95), gradient clipping 1,0, tasa de aprendizaje 3e-5 tras un calentamiento a lo largo de toda la primera pasada, y una regla que tras cada pasada fija la tasa siguiente según la mejor mejora relativa de tres pérdidas (fatua, búsqueda, libros), con suelo de 3e-6. Dos calentamientos cortos previos (50 y 300 actualizaciones) se abortaron por saltos de pérdida (de 1,3 a 5,5 y salto menor a tasa 1,6e-5). La pérdida de las filas de caso nuevo, vista solo una vez, se mantiene entre 0,750 y 0,999 a lo largo de las 12 pasadas, mientras las filas de fatua bajan de 1,2224 a 0,0001.

## Capacidades

- Generación de texto en árabe con planificación interna en inglés (modo thinking activado o desactivado).
- Uso de herramienta de búsqueda: los ejemplos de búsqueda entrenan al modelo a consultar fuentes antes de responder, con los textos encontrados tal cual aparecen.
- Recuperación de fatuas memorizadas: respuesta correcta en el 99,8 % de los enunciados entrenados y 94,8 % en enunciados nuevos ("both", ver más abajo).
- Funcionamiento sin system prompt en el 15 % de las filas de chat.
- Capacidad multilingüe limitada a árabe e inglés; los pensamientos pueden citar árabe.
- Modo thinking que produce respuestas limpias frente al modo sin thinking, que muestra letras latinas espurias.

## Casos de uso

- Investigación sobre recetas de entrenamiento: replicar o comparar la regla de ajuste de tasa de aprendizaje guiada por pérdidas y el diseño de calentamiento largo sin saltos de pérdida, usando este checkpoint como referencia.
- Estudio de memorización frente a generalización: el modelo separa explícitamente enunciados vistos (99,8 %) y no vistos (94,8 %), lo que permite medir hasta qué punto un ajuste fino sobre 5.000 fatuas memoriza en lugar de razonar.
- Evaluación de mitigaciones por máscara de logits: reproducir la comparación entre sin máscara, máscara blanda (resta 4 a los logits no árabes) y máscara dura (eliminación) para medir la reducción de letras latinas del 19,1 % al 0,0 % en respuestas sin thinking.
- Experimentos de razonamiento intermedio en inglés con salida final en árabe: útil para estudiar la separación entre la cadena de planificación y el idioma de la respuesta.
- Validación de pipeline de búsqueda con herramienta: los ejemplos de búsqueda permiten probar un flujo "consultar fuentes, luego responder" en un dominio comparativamente acotado.
- Docencia y taller sobre ajuste fino completo de un modelo de 12B: la model card documenta la pérdida por pasada, el uso de B200 durante 23 horas y el número de actualizaciones (15.624), lo que facilita reproducir costes estimados.
- Pruebas de integración en cuadernos Colab gratuitos (T4), gracias al cuaderno incluido en el repositorio que arranca un chat en 10-20 minutos.

## Benchmarks y rendimiento

Los únicos datos publicados son la recuperación de fatuas tras la pasada 12 (2.424 preguntas sobre 558 fatuas entrenadas, decodificación voraz). "Both" indica que se responde con thinking activado y desactivado y se conserva la respuesta más confiable.

| Enunciado | Thinking on | Thinking off | Both |
|---|---|---|---|
| Pregunta original | 99,9 % | 72,0 % | 99,9 % |
| Título como pregunta | 99,9 % | 58,1 % | 99,9 % |
| Reformulado (entrenado) | 99,7 % | 71,1 % | 99,7 % |
| Nuevo (nunca entrenado) | 88,0 % | 62,0 % | 94,8 % |
| **Todos los entrenados** | **99,8 %** | **67,2 %** | **99,8 %** |

Efecto de las máscaras sobre letras latinas espurias (mismas 2.424 preguntas):

| Métrica | Sin máscara | Máscara blanda (4) | Máscara dura |
|---|---|---|---|
| Recuperación, entrenados (both) | 99,8 % | 99,8 % | 99,8 % |
| Recuperación, nuevo (both) | 94,8 % | 94,8 % | 95,3 % |
| Respuestas sin thinking con latino | 19,1 % | 2,6 % | 0,0 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generalistas estándar en la información disponible.

## Requisitos de hardware

- El checkpoint se entrenó en una NVIDIA B200 (~23 horas, 15.624 actualizaciones); el repositorio pesa 24,0 GB, coherente con pesos en precisión de entrenamiento (no se detalla cuantización publicada).
- El autor recomienda ejecutarlo en una Google Colab con GPU T4 gratuita mediante el cuaderno `sheikhgpt_12b_en5k_colab.ipynb` incluido en el repositorio; el arranque tarda 10-20 minutos.
- No se puede inferir VRAM ni latencias concretas a partir del recuento de parámetros, según advierte el propio autor; no se publican medidas de throughput.
- No se detallan soportes de despliegue como vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disposición |
|---|---|---|---|---|---|
| SheikhGPT 12B en5k (este) | 12B (recuento sin verificar) | no disponible | Recuperación de fatuas: 99,8 % entrenados / 94,8 % nuevos | Apache 2.0 | Hugging Face (55 descargas, 1 like) |
| google/gemma-4-12B-it | no disponible | no disponible | no disponible en la información | no disponible en la información | modelo base en Hugging Face |
| Modelo «SheikhGPT» completo | no disponible | no disponible | no disponible | no disponible | mencionado como trabajo en curso por el autor |

No hay más alternativas comparables documentadas en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que es un modelo de prueba y no debe usarse para emitir dictámenes religiosos.
- Riesgo de memorización sobre las 5.000 fatuas entrenadas: la recuperación en enunciados vistos (99,8 %) no indica capacidad de razonamiento general ni fiabilidad fuera del corpus.
- Sesgo lingüístico y de dominio: solo árabe e inglés, y solo corpus de fatuas de islamweb, islamqa, binbaz y dar-alifta; el resto de temáticas queda fuera.
- Fallo conocido: con thinking desactivado, el 19,1 % de las respuestas contienen letras o palabras latinas espurias, a menudo pegadas a palabras árabes, o caracteres de otros alfabetos; requiere máscara en tiempo de respuesta para reducirlo.
- No hay datos de evaluación generalista (MMLU, HumanEval, GSM8K), de longitud de contexto ni de cuantizaciones validadas.
- Licencia Apache 2.0 declarada en la model card; conviene verificar las condiciones de uso comercial del modelo base `google/gemma-4-12B-it`, no detalladas aquí.
- El autor indica que el alcance del recuento de parámetros no está verificado; no conviene derivar de él requisitos de memoria.
- Etiquetas `test-model` y baja adopción (55 descargas, 1 like) sugieren que no existe soporte de la comunidad ni garantías de mantenimiento.
- Los pensamientos de planificación fueron generados por otro modelo (Gemma 4 31B), lo que introduce dependencia de la calidad de ese generador.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/JeanBean1916/sheikhgpt-12b-en5k
- Dataset de fatuas: https://huggingface.co/datasets/Absurd-Moo/Islamic-fatwa-db
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Cuaderno de prueba: `sheikhgpt_12b_en5k_colab.ipynb` en la pestaña Files del repositorio
- Colab: https://colab.research.google.com
