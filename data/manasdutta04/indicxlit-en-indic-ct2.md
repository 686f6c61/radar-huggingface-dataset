# manasdutta04/indicxlit-en-indic-ct2

## Resumen

IndicXlit (romanizado a índico) en formato CTranslate2 con cuantización int8 es una conversión del modelo de transliteración `indicxlit-en-indic-v1.0` desarrollado por AI4Bharat. El modelo original resuelve un problema muy concreto: reescribir palabras de lenguas indias escritas en caracteres latinos (romanización) a su script nativo correspondiente, por ejemplo `aaj amra notun` → `আজ আমরা নতুন`. Esta conversión, publicada por el usuario manasdutta04, mantiene la licencia MIT del original y optimiza la inferencia para CPU mediante CTranslate2 con pesos de 8 bits.

La relevancia de esta ficha radica en que se trata de un modelo especializado de transliteración carácter a carácter, no de un modelo generativo de propósito general. No dispone de parámetros publicados, ventana de contexto en tokens ni capacidades de razonamiento o tool calling. Su utilidad está acotada a la normalización de texto romanizado en 21 lenguas índicas, una tarea frecuente en preprocesamiento de corpus, normalización de entradas de usuario y sistemas de transliteración en producción con recursos limitados.

El repositorio figura con 0.0 GB de tamaño y 0 descargas en el momento de la consulta, lo que sugiere una conversión reciente y de baja difusión. La model card documenta el uso mediante la API de CTranslate2 y la conversión desde el checkpoint original de fairseq.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de transliteración carácter a carácter basado en el checkpoint fairseq de IndicXlit (detalle de capas no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera palabra a palabra, no sobre secuencias largas) |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | as, bn, brx, gom, gu, hi, kn, ks, mai, ml, mni, mr, ne, or, pa, sa, sd, ta, te, ur (21 lenguas índicas; la model card menciona también si en la lista de etiquetas de conversión) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (modelo convertido con ctranslate2 4.9); pesos originales en fairseq no incluidos en este repo |

## Arquitectura y entrenamiento

La model card indica que el modelo es de nivel de carácter y funciona palabra a palabra: se divide la palabra en caracteres y se antepone una etiqueta de lengua destino (por ejemplo `["__bn__", "a", "a", "j"]`), tras lo cual se concatenan los tokens de salida. La conversión se realizó con `ctranslate2` 4.9 a partir del checkpoint fairseq, con las 22 etiquetas de lengua en orden alfabético (`as bn brx en gom gu hi kn ks mai ml mni mr ne or pa sa sd si ta te ur`) y cuantización int8. No se detalla en la información disponible el número de capas, dimensión oculta, cabezas de atención ni el volumen de datos de entrenamiento del modelo original.

El modelo base es `ai4bharat/IndicXlit`, entrenado por AI4Bharat y descrito en el artículo de Madhani et al., *Aksharantar: Open Indic-language Transliteration datasets and models for the Next Billion Users* (2022). No se especifica en la información proporcionada si hubo RLHF, DPO ni otras técnicas de alineación; se trata de un sistema de transliteración supervisado, no de un modelo de lenguaje generativo.

## Capacidades

- Transliteración de palabras romanizadas a script índico nativo, carácter a carácter.
- Soporte de 21 lenguas índicas mediante etiquetas de lengua (`__as__`, `__bn__`, `__brx__`, `__gom__`, `__gu__`, `__hi__`, `__kn__`, `__ks__`, `__mai__`, `__ml__`, `__mni__`, `__mr__`, `__ne__`, `__or__`, `__pa__`, `__sa__`, `__sd__`, `__ta__`, `__te__`, `__ur__`; la model card incluye además `si` en la lista de etiquetas de conversión).
- Decodificación por haces (beam search) configurable, con `beam_size=4` en el ejemplo de la model card.
- Ejecución en CPU con pesos int8, orientada a portátiles y entornos sin GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- No es un modelo de generación de texto libre: no produce respuestas conversacionales.

## Casos de uso

- Normalización de entradas de usuario en aplicaciones para India: convertir texto romanizado escrito por usuarios (por ejemplo en buscadores o formularios) a script nativo antes de indexar o buscar, usando la API de CTranslate2 con int8 para mantener baja latencia en servidores CPU.
- Preprocesamiento de corpus multilingües: transformar palabras romanizadas presentes en datasets de redes sociales o foros a su script original para mejorar la calidad de los embeddings y del análisis lingüístico posterior.
- Sistemas de transliteración en producción con recursos limitados: al ejecutarse en CPU con cuantización int8, es adecuado para servicios con presupuesto de GPU nulo o para despliegues en el borde.
- Herramientas de escritura y teclados: sugerir la forma nativa de una palabra mientras el usuario escribe en transliteración latina, invocando el modelo palabra a palabra con `translate_batch`.
- Enriquecimiento de motores de búsqueda en lenguas índicas: generar variantes en script nativo de consultas romanizadas para ampliar la cobertura de recuperación.
- Limpieza de datos para entrenamiento de modelos mayores: convertir texto romanizado a script nativo como paso previo a la tokenización y al entrenamiento de modelos de lenguaje en lenguas índicas.
- Evaluación y reproducción de investigación: servir como referencia rápida del modelo IndicXlit original en formato CTranslate2 para experimentos de transliteración sin depender de fairseq.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para CPU con pesos int8.
- GPU recomendadas: no se especifican; el ejemplo de la model card usa CPU (`compute_type="int8"`).
- Cabe en GPU de consumo: no se dispone de datos de tamaño del modelo para confirmarlo; el repositorio figura con 0.0 GB, por lo que el artefacto descargable es muy pequeño.
- Opciones de despliegue: CTranslate2 (API `ctranslate2.Translator`), con `compute_type="int8"`.
- Latencia y throughput estimados: no disponibles; la model card afirma que "runs fast on a laptop CPU" sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manasdutta04/indicxlit-en-indic-ct2 | no disponible | no aplica (palabra a palabra) | Transliteración romanizado → índico | MIT | Hugging Face (CTranslate2) |
| ai4bharat/IndicXlit | no disponible | no aplica (palabra a palabra) | Transliteración romanizado → índico | MIT | Hugging Face (fairseq) |
| Otros modelos de transliteración índica | no disponible | no disponible | Transliteración | no disponible | no disponible |

La comparación principal es con el modelo base original de AI4Bharat, del que esta conversión hereda comportamiento y licencia, diferenciándose únicamente en el formato (CTranslate2 int8 frente a fairseq) y en la optimización para CPU.

## Limitaciones y advertencias

- Modelo especializado: no genera texto libre, no razona y no admite instrucciones; solo translitera palabras.
- Funciona palabra a palabra, por lo que no aprovecha contexto oracional para desambiguar transliteraciones.
- No se han publicado métricas de precisión ni benchmarks en la información disponible; la calidad debe validarse por lengua antes de usarlo en producción.
- Riesgo de errores en palabras ambiguas, nombres propios y préstamos léxicos, inherente a la transliteración carácter a carácter.
- La lista de lenguas de la model card incluye `si` (cingalés) en las etiquetas de conversión, pero no figura en el campo `language` del repositorio; conviene verificar el comportamiento para esa lengua.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: baja validación comunitaria.
- Licencia MIT: permite uso comercial, pero se recomienda citar el artículo original de AI4Bharat (Madhani et al., 2022) según indica la model card.
- El tamaño del repositorio (0.0 GB) y la falta de datos de parámetros impiden estimar con precisión los requisitos de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manasdutta04/indicxlit-en-indic-ct2
- Modelo base: https://huggingface.co/ai4bharat/IndicXlit
- CTranslate2 (repositorio): https://github.com/OpenNMT/CTranslate2
- Artículo de referencia: Madhani et al., *Aksharantar: Open Indic-language Transliteration datasets and models for the Next Billion Users*, 2022 (enlace directo no disponible en la información proporcionada)
