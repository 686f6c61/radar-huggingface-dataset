# ggufvault/gemma-4-12B-it-uncensored-i1-GGUF

## Resumen

`ggufvault/gemma-4-12B-it-uncensored-i1-GGUF` es una cuantización en formato GGUF del modelo conversacional `TrevorJS/gemma-4-12B-it-uncensored`, publicada por el usuario ggufvault el 24 de diciembre de 2026. Se trata de un modelo de generación de texto de aproximadamente 11.907 millones de parámetros, derivado de la familia Gemma 4 de Google en su variante de 12B ajustada para instrucciones y con un proceso de "uncensoring" aplicado por TrevorJS que elimina o relaja los filtros de rechazo del modelo original.

El repositorio ocupa 7,4 GB y emplea cuantización de tipo i1 (imatrix), una técnica que utiliza una matriz de importancia para asignar precisión de forma no uniforme a los tensores, preservando mejor la calidad en los pesos más sensibles. Los metadatos indican compatibilidad con endpoints y con la librería transformers, además de la etiqueta `conversational`, lo que apunta a un uso orientado a diálogo multi-turno.

Su relevancia actual radica en que ofrece una alternativa ejecutable en hardware de consumo (formato GGUF, cuantizado) de un modelo de 12B sin las restricciones de contenido habituales en los modelos instruct comerciales, bajo licencia Apache 2.0. No obstante, la información pública disponible es muy escasa: la model card solo contiene la licencia y una nota de refresco, sin detalles de arquitectura, entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de la familia Gemma 4; arquitectura exacta no especificada en la información disponible) |
| Parametros totales | 11.907.350.576 (aproximadamente 11,9B) |
| Parametros activos | no aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantización i1 (imatrix); no se detallan los niveles concretos (Q2, Q4, Q8, etc.) |
| Idiomas soportados | inglés (en) según metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 7,4 GB), compatible con transformers y endpoints |

## Arquitectura y entrenamiento

No hay información detallada en la model card sobre la arquitectura interna del modelo base `TrevorJS/gemma-4-12B-it-uncensored`. Por el nombre y el tamaño (11,9B parámetros) se infiere que deriva de la familia Gemma 4 de Google en su variante de 12B ajustada para instrucciones, pero la información disponible no confirma si emplea atención completa, atención lineal u otra variante, ni el número de capas o cabezas de atención.

Tampoco se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o RL con retroalimentación. La única innovación técnica explícita que aparece en los metadatos es el uso de cuantización i1 con matriz de importancia (imatrix) al generar el GGUF, lo que reduce el impacto de la cuantización sobre la calidad del modelo. El sufijo "uncensored" indica que el ajuste de TrevorJS modificó el comportamiento de rechazo del modelo original, pero no se aportan detalles sobre el método empleado (fine-tuning con datos sin filtros, abliteration, etc.).

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational` y pipeline `text-generation`).
- Instrucciones generales y diálogo, al ser la variante `-it` (instruction-tuned).
- Comportamiento "uncensored": el ajuste de TrevorJS busca reducir o eliminar los rechazos ante peticiones restringidas en el modelo original (detalle del alcance no disponible).
- Ejecución local mediante GGUF en runtimes compatibles (llama.cpp, Ollama y similares).
- Integración con transformers y compatibilidad con endpoints declarada en los metadatos.
- No se documentan capacidades de tool calling, uso de agentes, visión, audio, thinking mode ni razonamiento multi-paso.

## Casos de uso

- Despliegue local de un asistente conversacional en inglés: el formato GGUF permite ejecutar un modelo de ~12B en estaciones de trabajo o GPUs de consumo, gestionando diálogos multi-turno sin depender de API externas.
- Prototipado de aplicaciones de chat sin restricciones de contenido: útil para equipos de investigación que trabajan con prompts que modelos comerciales rechazarían (por ejemplo, análisis de textos sensibles o generación de contenido creativo con temáticas controvertidas), dentro de los límites legales aplicables.
- Investigación sobre comportamiento de modelos "uncensored": permite comparar la tasa de rechazo y la calidad de respuesta frente al modelo instruct original para estudiar el efecto del ajuste.
- Generación de texto en entornos sin conexión: el GGUF se puede distribuir y ejecutar en máquinas aisladas (laboratorios, entornos con requisitos de privacidad) donde no es posible usar servicios en la nube.
- Fine-tuning posterior o destilación: al estar bajo Apache 2.0, los pesos pueden reutilizarse como punto de partida para ajustes específicos de dominio en inglés.
- Evaluación de cuantización i1 imatrix: sirve como caso práctico para medir la pérdida de calidad de una cuantización con matriz de importancia frente a los pesos originales del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 7,4 GB, correspondiente al conjunto de ficheros GGUF con cuantización i1; el nivel de cuantización concreto por fichero no está detallado en la información disponible.
- VRAM estimada para inferencia: no disponible con precisión; para un modelo de ~12B en GGUF se necesitarían del orden de 7-8 GB en cuantizaciones de 4 bits y algo más en cuantizaciones mayores, pero el dato exacto depende del nivel publicado, que no se especifica.
- GPU recomendadas: no disponible en la documentación; por tamaño, el modelo sería ejecutable en GPUs de consumo tipo RTX 4090 (24 GB) o incluso inferiores con cuantizaciones bajas, y en GPUs de datacenter (A100, H100) para mayor margen y throughput, pero no hay confirmación del autor.
- Cabe en GPU de consumo: previsiblemente sí en cuantizaciones de 4 bits y superiores con GPUs de 12-24 GB, aunque no se aportan requisitos oficiales.
- Opciones de despliegue: GGUF con runtimes tipo llama.cpp u Ollama; los metadatos también indican compatibilidad con transformers y endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| ggufvault/gemma-4-12B-it-uncensored-i1-GGUF | ~11,9B | no disponible | Apache 2.0 | GGUF (cuantización i1 imatrix) |
| TrevorJS/gemma-4-12B-it-uncensored (modelo base) | ~11,9B | no disponible | no disponible en los datos aportados | Pesos del modelo base, disponible en el Hub |
| Gemma 4 12B instruct (variante original de la familia) | ~12B | no disponible en los datos aportados | no disponible en los datos aportados | Depende del repositorio oficial |

No se dispone de más datos de comparación (rendimiento, contexto o licencia de las alternativas) en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa detallada.

## Limitaciones y advertencias

- La model card es prácticamente vacía: no hay información sobre arquitectura, contexto máximo, datos de entrenamiento ni evaluación, lo que dificulta su uso en producción sin validación previa.
- Idiomas: los metadatos solo declaran inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación: al no haber benchmarks ni documentación de entrenamiento, no se puede estimar su fiabilidad.
- Naturaleza "uncensored": el ajuste reduce los filtros de rechazo del modelo original; esto implica que puede generar contenido sensible, ofensivo o inapropiado, y traslada al operador la responsabilidad de moderación y cumplimiento normativo.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base `TrevorJS/gemma-4-12B-it-uncensored` y la familia Gemma 4 no impongan condiciones adicionales que el autor de esta cuantización no haya reflejado.
- La cuantización i1 imatrix introduce una pérdida de precisión respecto a los pesos originales; no se han publicado mediciones de esa degradación.
- Contexto máximo desconocido: cualquier caso de uso con ventanas largas debe validarse empíricamente.
- Repositorio con 0 likes y 2.168 descargas en dos días: sin señales de comunidad que respalden la calidad del artefacto.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/gemma-4-12B-it-uncensored-i1-GGUF
- Modelo base: https://huggingface.co/TrevorJS/gemma-4-12B-it-uncensored
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
