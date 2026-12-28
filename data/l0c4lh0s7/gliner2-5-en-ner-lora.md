# l0c4lh0s7/gliner2.5-en-ner-lora

## Resumen
`gliner2.5-en-ner-lora` es un adaptador LoRA de extracción de entidades nombradas (NER) en inglés, desarrollado por el usuario l0c4lh0s7 sobre el modelo base `fastino/gliner2.5-base-v1` (arquitectura de frontera GLiNER2.5, construida sobre DeBERTa-v3-base). A diferencia de un NER clásico de etiquetas fijas, GLiNER2 es un modelo guiado por esquema (*schema-driven*): las etiquetas se pasan como texto en lenguaje natural en cada llamada, lo que permite extraer seis tipos de entidad (persona, lugar, organización, entidad miscelánea, número y fecha/hora) sin reentrenar el clasificador.

El adaptador está pensado para el motor de evaluación de una métrica de entidades dentro de un sistema de traducción de voz a voz en streaming de hindi a inglés (Syrinx-3B): comprueba si el sistema ha conservado los nombres, números y fechas pronunciados, detectándolos tanto en la referencia inglesa como en la salida del sistema. Entrena solo el 1,38 % de los parámetros (2.715.664 de 196.297.255) con rango 16, alfa 32 y dropout 0,05, y afirma una precisión orientada a evitar falsos positivos, con todos los tipos al umbral 0,5.

Es relevante por su tamaño (el adaptador ocupa 10,9 MB en disco), por su coste de entrenamiento (unos 290 segundos en una única NVIDIA T4) y por su enfoque de etiquetado con lenguaje natural: demuestra que un LoRA pequeño sobre un modelo multietiqueta de frontera puede superar a reglas ajustadas a mano en dominios de habla conversacional. La limitación principal es que el repositorio no publica los pesos, solo código y model card, de modo que el adaptador no es directamente cargable en su estado actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con arquitectura de frontera GLiNER2.5 sobre DeBERTa-v3-base; adaptador LoRA (rango 16, alfa 32, dropout 0,05) |
| Parametros totales | 196.297.255 con adaptador |
| Parametros activos | No aplica (no es MoE); parámetros entrenables: 2.715.664 (1,38 %) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador LoRA (10,9 MB en disco); pesos no publicados en el repositorio. El modelo base se descarga desde `fastino/gliner2.5-base-v1` |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA sobre `fastino/gliner2.5-base-v1`, un modelo de clasificación de tokens guiado por esquema construido sobre DeBERTa-v3-base. El adaptador se entrenó con rango 16, alfa 32 y dropout 0,05, tasa de aprendizaje 5e-4 con decodificación coseno y porcentaje de calentamiento 0,1, tamaño de lote 8, precisión fp16 y hasta 10 épocas con parada temprana (paciencia 3 sobre la pérdida de validación). El mejor punto de control corresponde a la época 4 (pérdida de validación 108,1). El entrenamiento completo llevó unos 290 segundos en una única NVIDIA T4.

Los datos provienen del dataset interno del equipo (*Final-Dataset*, lado inglés, 55.892 clips): 2.142 frases anotadas procedentes de 1.696 clips, con 5.020 entidades y 582 frases sin entidades (27 %). Las etiquetas se generaron con un LLM siguiendo una hoja de reglas escrita y con comprobaciones manuales. La distribución por tipo es: LOC 1.390 (27,7 %), NUMEX 1.091 (21,7 %), PER 901 (17,9 %), ORG 761 (15,2 %), TIMEX 636 (12,7 %) y MISC 241 (4,8 %). Los splits se hicieron por clip y nunca por frase: entrenamiento 1.456 frases (467 sin entidades), validación 245 (seleccionadas por hash MD5 de `source|speaker` módulo 100 < 15) y Test B 441 frases de 400 clips, retenidas por fuente (shrutiliápi 160, gramvaani 160, respin 80).

Reglas de anotación destacadas: se etiqueta cada mención de forma independiente; las marcas y aplicaciones son ORG (PhonePe, Flipkart, Paytm); los identificadores y planes gubernamentales son MISC (Aadhaar, UPI, PM-Kisan); los lugares numerados son LOC ("Sector 17", "Ward 4", "National Highway 48"); no se etiquetan pronombres, cargos sin nombre ("the minister"), palabras de parentesco ("my brother"), sustantivos genéricos ("the village", "the company") ni nombres de idiomas. Los guiones se normalizaron a espacios tanto en el texto como en los fragmentos (220 fragmentos originales contenían guiones). Los registros de entrenamiento declaran las seis etiquetas en todas las frases, incluso en las negativas (`{"person": [], "location": [], ...}`), para conservar cada ejemplo negativo.

## Capacidades
- Extracción de entidades nombradas en inglés con seis tipos: `person` (PER), `location` (LOC), `organization` (ORG), `miscellaneous named entity` (MISC), `number` (NUMEX) y `date or time` (TIMEX).
- Esquema guiado por lenguaje natural: las etiquetas se pasan como texto en cada llamada, sin reentrenar.
- Diseño orientado a la precisión: los umbrales y el adaptador se ajustaron para penalizar los falsos positivos tanto como las omisiones.
- Operación con un único esquema y un único umbral (0,5) para las seis etiquetas.
- Manejo de frases sin entidades, aprendido explícitamente con el 27 % de ejemplos negativos.
- Normalización de guiones a espacios en la entrada.
- No dispone de *tool calling*, razonamiento agéntico, visión, audio ni modo de pensamiento según la información disponible.

## Casos de uso
- Evaluación de métricas de traducción de voz: el adaptador detecta nombres, números y fechas en la referencia inglesa y en la salida del sistema para calcular si se han conservado entidades habladas, gracias a su diseño específico para frases cortas y conversacionales.
- Control de calidad en *pipelines* de subtitulado y doblaje: extraer entidades de transcripciones y traducciones para marcar discrepancias en nombres propios o cifras antes de publicar.
- Anonimización y seudonimización de transcripciones: localizar nombres de persona, lugares, organizaciones e identificadores (Aadhaar, UPI) para sustituirlos por marcadores en conjuntos de datos sensibles.
- Extracción de información en atención al cliente: identificar importes, fechas, pedidos y nombres de producto en conversaciones grabadas para enlazarlas con sistemas de *ticketing*.
- Enriquecimiento de componentes de búsqueda y análisis: etiquetar entidades en documentos ingleses para construir índices facetados por ubicación, organización o periodo temporal.
- Detección de identificadores y planes en textos administrativos o de servicios públicos: localizar referencias a esquemas gubernamentales y códigos (MISC) en reclamaciones o formularios.
- Monitoreo de conservación de entidades en sistemas de reconocimiento de voz: verificar que un ASR no degrada nombres propios o cifras en la salida antes de pasar a la fase de traducción.

## Benchmarks y rendimiento

| Conjunto / metrica | Precision | Recall | F1 |
|---|---|---|---|
| Nombres, Test A (conjunto separado) | 0,882 | 0,903 | 0,893 |
| Base con reglas y ajustes afinados, Test A | no disponible | no disponible | 0,780 |
| Buscador previo de la evaluación, Test A | no disponible | no disponible | 0,391 |
| Macro F1 en cuatro conjuntos de evaluación | 0,942 | 0,906 | 0,923 |
| Seis tipos juntos, rango por conjunto | no disponible | no disponible | 0,947–0,961 |

## Requisitos de hardware
- Tamaño del modelo base más adaptador: 196.297.255 parámetros; el adaptador ocupa 10,9 MB en disco además del modelo base descargado.
- VRAM estimada: no disponible en la documentación; en fp16 se sitúa en el orden de los 0,4 GB para los pesos, más activaciones y procesamiento por lotes no especificados.
- Entrenamiento documentado: una única NVIDIA T4, en aproximadamente 290 segundos (fp16, lote 8).
- GPU recomendadas: no disponibles en la documentación; por tamaño, cualquier GPU con suficiente memoria para el modelo base en fp16 y el procesamiento por lotes elegido es candidata, pero no hay datos publicados de rendimiento en tarjetas concretas.
- Despliegue: la librería es `gliner2`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se proporcionan comparativas con modelos de la misma categoría (extractores de entidades guiados por esquema o NER sobre DeBERTa) en la información disponible. La única comparación publicada es interna a la evaluación del autor: el adaptador obtiene F1 0,893 frente a 0,780 del mismo modelo base con reglas ajustadas y 0,391 del buscador de entidades anterior.

## Limitaciones y advertencias
- Los pesos del adaptador no están publicados: el repositorio contiene solo código y model card, por lo que no puede cargarse directamente en su estado actual.
- El entrenamiento se hizo con anotaciones generadas por un LLM con comprobaciones manuales parciales; la calidad de las etiquetas depende de la hoja de reglas escrita.
- Dominio muy restringido: frases cortas y conversacionales de inglés con nombres, sitios, importes y fechas de origen indio; el rendimiento fuera de ese dominio no está documentado.
- Solo inglés; no hay soporte multilingüe.
- Los datos de entrenamiento son pequeños (2.142 frases, 5.020 entidades), lo que limita la cobertura de tipos de entidad raros.
- La etiqueta MISC es minoritaria (4,8 %) y probablemente la de menor robustez.
- Riesgo de alucinación de entidades no cuantificado con métricas de calibración externas; la precisión de 0,882–0,942 se midió solo en los conjuntos del autor.
- Longitud máxima de contexto no especificada; DeBERTa-v3-base limita la longitud de secuencia de facto, pero el valor exacto no se documenta.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia y los términos del modelo base `fastino/gliner2.5-base-v1` antes de producción.
- Repositorio con 49 descargas y 0 *likes*: no hay evidencia de adopción ni mantenimiento a largo plazo.

## Enlaces
- Repositorio Hugging Face del adaptador: https://huggingface.co/l0c4lh0s7/gliner2.5-en-ner-lora
- Modelo base: https://huggingface.co/fastino/gliner2.5-base-v1
- Sistema al que sirve el adaptador (Syrinx-3B): https://huggingface.co/l0c4lh0s7/syrinx-3B
