# mempellaenger/ConSciNER

## Resumen

ConSciNER es un modelo de reconocimiento de entidades nombradas (NER) especializado en textos alemanes de conservación y restauración de patrimonio cultural. Lo desarrolla el Leibniz-Zentrum für Archäologie (LEIZA) dentro del proyecto NFDI4Objects, y consiste en un ajuste fino del modelo base fastino/gliner2-multi-v1 sobre un conjunto de datos sintético y de licencia abierta. El modelo extrae seis tipos de entidades específicas del dominio: métodos de tratamiento, materiales de restauración, herramientas, objetos de restauración, materiales del objeto y fenómenos de daño.

Con 307.098.645 parámetros, ConSciNER se presenta como una alternativa especializada frente al modelo base en modo zero-shot: según la evaluación del autor, mejora el F1 de 0,45 a 0,80 en palabras completas y de 0,37 a 0,68 en spans exactos sobre un conjunto de prueba de 36 informes de conservación anotados manualmente. El modelo se distribuye en formato safetensors (PyTorch) y también en ONNX (fp32 e int8), lo que permite su ejecución en navegador. Su licencia Apache-2.0 facilita la integración en flujos de trabajo de instituciones culturales y proyectos de humanidades digitales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GLiNER2 (token-classification; arquitectura base no detallada en la información disponible) |
| Parámetros totales | 307.098.645 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp32 (ONNX), int8 (ONNX); safetensors en precisión nativa |
| Idiomas soportados | alemán (de) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx fp32, model_int8.onnx int8) |

## Arquitectura y entrenamiento

ConSciNER se basa en GLiNER2, una familia de modelos de extracción de entidades de tipo zero-shot que permiten especificar las etiquetas en tiempo de inferencia. El ajuste fino se realizó sobre fastino/gliner2-multi-v1, un modelo multilingüe de la misma familia. La información disponible no detalla la arquitectura interna (transformer, número de capas, dimensión de atención ni mecanismo de atención), por lo que estos datos deben considerarse no disponibles.

El entrenamiento utilizó 4.347 textos, publicados como ConSciNER-training-data, con tres componentes: 2.950 frases plantilla rellenadas con términos de vocabularios controlados (iDAI.world Thesaurus y el tesauro de conservación de LEIZA), 999 informes de texto libre generados por Gemma 4 31B a partir de términos muestreados de esos mismos vocabularios, y 398 descripciones de objetos en alemán procedentes de Europeana, anotadas con Gemma 4 31B sin modificar el texto. No se empleó texto anotado manualmente para el entrenamiento. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Extracción de entidades nombradas en alemán en el dominio de conservación y restauración.
- Seis etiquetas de dominio: Behandlungsmethode, Restaurierungsmaterial, Werkzeug, Restaurierungsobjekt, Objektmaterial y Schadensphänomen.
- Extracción zero-shot con etiquetas definidas en tiempo de inferencia (heredada de GLiNER2).
- Umbral de confianza configurable (threshold) en la llamada de extracción.
- Ejecución en navegador mediante las versiones ONNX (fp32 e int8).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Digitalización de informes de conservación: procesar automáticamente informes de restauración en alemán para extraer objetos tratados, materiales empleados, herramientas y daños detectados, alimentando bases de datos estructuradas de colecciones.
- Enriquecimiento de catálogos de museos: aplicar el modelo a descripciones de objetos procedentes de agregadores como Europeana para poblar campos estructurados de conservación sin anotación manual.
- Búsqueda semántica sobre documentación técnica: indexar entidades extraídas de informes para permitir consultas como "todos los objetos tratados con limpieza mecánica" o "daños por corrosión en bronce".
- Integración en navegador para herramientas de catalogación: usar la versión ONNX int8 en una aplicación web de gestión de colecciones para anotar textos mientras el conservador los introduce, sin enviar datos a un servidor.
- Control de calidad de anotaciones: comparar las entidades extraídas por el modelo con anotaciones existentes para detectar omisiones o discrepancias en procesos de revisión de metadatos.
- Investigación en humanidades digitales: analizar corpus de informes de conservación para estudiar patrones de tratamientos, materiales y daños a escala, por ejemplo en proyectos de patrimonio arqueológico.
- Pipelines de documentación arqueológica: extraer entidades de descripciones de objetos en alemán dentro de flujos de trabajo de instituciones como LEIZA, aprovechando la licencia Apache-2.0 para uso institucional y comercial.

## Benchmarks y rendimiento

Conjunto de prueba: 36 informes de conservación de LEIZA anotados manualmente (F1 micro).

| Modelo | F1 (palabras completas) | F1 (spans exactos) |
|---|---|---|
| ConSciNER (PyTorch) | 0,80 | 0,68 |
| ConSciNER int8 ONNX | 0,80 | 0,68 |
| gliner2-multi-v1 (zero-shot) | 0,45 | 0,37 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 307 millones de parámetros, la inferencia en fp32 requiere aproximadamente 1,2 GB de pesos; en int8, alrededor de 0,3 GB, sin contar overhead de runtime.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: por el tamaño del modelo (307 M de parámetros), es previsible que quepa en GPU de consumo, pero no se especifican modelos concretos en la información disponible.
- Opciones de despliegue: librería gliner2 (PyTorch) y ONNX Runtime (versiones fp32 e int8, incluida ejecución en navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 (palabras completas) | F1 (spans exactos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ConSciNER | 307.098.645 | no disponible | 0,80 | 0,68 | Apache-2.0 | Hugging Face (safetensors, ONNX) |
| gliner2-multi-v1 (zero-shot) | no disponible | no disponible | 0,45 | 0,37 | no disponible | Hugging Face |
| Otros modelos NER de dominio | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al modelo base gliner2-multi-v1 en modo zero-shot, sobre el conjunto de prueba de 36 informes de LEIZA. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintético y generado por LLM: no se usó texto anotado manualmente, lo que puede introducir sesgos de los modelos generadores (Gemma 4 31B) y limitar la generalización a textos reales fuera de la distribución de las plantillas y vocabularios.
- Evaluación con conjunto de prueba pequeño (36 informes), por lo que las métricas tienen alta incertidumbre estadística.
- Cobertura lingüística limitada al alemán; no se documenta soporte para otros idiomas.
- Dominio muy restringido (conservación y restauración de patrimonio cultural); el rendimiento fuera de este dominio no está evaluado.
- Riesgo de alucinación de entidades o de spans incorrectos, especialmente con umbrales de confianza bajos; se recomienda calibrar el threshold.
- Las etiquetas están fijadas a seis categorías concretas; el comportamiento con etiquetas personalizadas (zero-shot) no está evaluado en la model card.
- Restricciones de licencia: los archivos del modelo son Apache-2.0, pero los términos de los vocabularios empleados en el entrenamiento (iDAI.world Thesaurus y tesauro de LEIZA) están bajo CC BY 4.0 y las descripciones de Europeana bajo CC0 1.0; conviene revisar las obligaciones de atribución si se redistribuyen datos derivados.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mempellaenger/ConSciNER
- Modelo base: https://huggingface.co/fastino/gliner2-multi-v1
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/mempellaenger/ConSciNER-training-data
- iDAI.world Thesaurus: http://thesauri.dainst.org/_fe65f286
- Tesauro de conservación de LEIZA: https://www.w3id.org/archlink/terms/conservationthesaurus
- Europeana: https://www.europeana.eu
- Licencia Apache-2.0: https://creativecommons.org/licenses/by/4.0/ (referencia de CC BY 4.0 citada en la model card para los vocabularios)
- Licencia CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/
