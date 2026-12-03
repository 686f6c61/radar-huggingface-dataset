# mradermacher/Inkling-2-Mini-Derisked-i1-GGUF

## Resumen

Inkling-2-Mini-Derisked-i1-GGUF es una colección de cuantizaciones GGUF con calibración imatrix del modelo base Blackfrost-AI/Inkling-2-Mini-Derisked, publicada por el usuario mradermacher. El modelo base es un transformer conversacional de aproximadamente 26.070 millones de parámetros (dato real obtenido de los pesos en safetensors) que, según las etiquetas de la model card, incorpora innovaciones como arquitectura loop-transformer, decodificación especulativa (speculative decoding) y multi-token prediction (MTP). La variante "Derisked" sugiere un ajuste orientado a reducir comportamientos de riesgo, aunque la información disponible no detalla el proceso.

Este repositorio no contiene el modelo original, sino versiones cuantizadas en formato GGUF con distintos niveles de compresión (desde IQ1_S de 8,7 GB hasta Q6_K de 23,6 GB), pensadas para ejecución local en hardware de consumo mediante llama.cpp y herramientas compatibles. La relevancia práctica reside en que permite desplegar un modelo de 26B parámetros en GPUs de consumo con cuantizaciones agresivas, manteniendo un equilibrio entre tamaño y calidad.

La licencia es "other", lo que obliga a consultar los términos del modelo base antes de cualquier uso comercial. El modelo está etiquetado únicamente para inglés y no se dispone de información sobre la longitud de contexto ni sobre los datos de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer conversacional con loop-transformer, speculative decoding y MTP (según etiquetas) |
| Parametros totales | 26.070.385.152 (~26,07 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (i1/imatrix) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas de la model card, que mencionan "loop-transformer", "speculative-decoding" y "mtp" (multi-token prediction). Un loop-transformer implica reutilización iterativa de capas, lo que puede reducir el número de parámetros manteniendo capacidad efectiva; la decodificación especulativa y MTP son técnicas orientadas a acelerar la inferencia y mejorar el throughput. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El proceso de cuantización realizado por mradermacher emplea calibración imatrix (importance matrix) para generar las variantes i1, que según la model card suelen ofrecer mejor calidad que las cuantizaciones estáticas equivalentes en tamaño. También se ofrece un archivo imatrix (0,2 GB) para que otros usuarios puedan generar sus propias cuantizaciones. El modelo base se distribuye en formato transformers/safetensors, y este repositorio contiene únicamente los pesos GGUF derivados.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta "conversational").
- Razonamiento y respuesta a instrucciones (implícito en un modelo conversacional, aunque no se detalla).
- Capacidades de visión: la model card indica que es un modelo de visión y que los archivos mmproj, si existen, están en el repositorio estático; no se confirma su disponibilidad en este repositorio.
- Decodificación especulativa y multi-token prediction como mecanismos de aceleración de inferencia (según etiquetas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo "thinking" u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede gestionar diálogos multi-turno en una máquina de consumo usando cuantizaciones Q4_K_M (17,6 GB) o IQ4_XS (14,5 GB), adecuadas para GPUs con 16-24 GB de VRAM.
- Prototipado de aplicaciones de chat sin conexión: al ejecutarse con llama.cpp u Ollama, permite desarrollar y probar interfaces conversacionales sin depender de APIs externas ni enviar datos a terceros.
- Evaluación de técnicas de decodificación especulativa: las etiquetas indican soporte de speculative decoding y MTP, por lo que el modelo sirve para experimentar con aceleración de inferencia en entornos de investigación.
- Análisis de imágenes (si se confirma el componente de visión): la model card menciona que es un modelo de visión; con los archivos mmproj del repositorio estático podría emplearse en tareas de descripción o extracción de información de imágenes, aunque no se detallan las capacidades exactas.
- Generación de texto en pipelines de procesamiento por lotes: con cuantizaciones Q5_K_M o Q6_K (20-23,6 GB) en GPUs de 24 GB o superiores, puede emplearse para tareas de generación masiva en inglés donde la calidad prima sobre la velocidad.
- Investigación sobre ajustes "derisked": el modelo base está etiquetado como "derisked", lo que lo hace útil para estudiar cómo los ajustes de seguridad afectan al comportamiento conversacional en comparación con el modelo original.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2/IQ3 (9,7-14,3 GB) permiten ejecutar un modelo de 26B en GPUs de 12-16 GB, aunque con degradación de calidad notable en los niveles más bajos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del archivo GGUF, más overhead de contexto):
  - IQ1_S: ~8,7 GB (calidad muy degradada, "for the desperate" según el autor).
  - IQ2_M: ~10,8 GB.
  - IQ3_M: ~13,0 GB.
  - IQ4_XS: ~14,5 GB.
  - Q4_K_M: ~17,6 GB (recomendado por el autor como "fast, recommended").
  - Q5_K_M: ~20,0 GB.
  - Q6_K: ~23,6 GB.
- GPU recomendadas:
  - RTX 4090 (24 GB): Q4_K_M, Q5_K_M y Q6_K con contexto moderado.
  - RTX 4080 / 4070 Ti Super (16 GB): IQ4_XS o Q4_K_S, con contexto limitado.
  - RTX 3060 12 GB / RTX 4070 (12 GB): IQ2_M o IQ3_XS, con calidad reducida.
  - A100 / H100: cuantizaciones altas o el modelo base en safetensors.
- Cabe en GPU de consumo: sí, desde GPUs de 12 GB con cuantizaciones IQ2/IQ3, y con mejor calidad en GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers. No se mencionan vLLM ni TGI para esta variante GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Licencia "other": es imprescindible revisar los términos del modelo base Blackfrost-AI/Inkling-2-Mini-Derisked antes de cualquier uso comercial; la licencia de esta cuantización hereda las restricciones del original.
- Idiomas: solo inglés según la etiqueta; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Longitud de contexto desconocida: no se especifica la ventana de contexto, lo que impide planificar aplicaciones que dependan de contextos largos.
- Calidad degradada en cuantizaciones bajas: el propio autor advierte que IQ1_S es "for the desperate" y Q2_K_S tiene "very low quality"; por debajo de Q4 se espera una pérdida notable de calidad.
- Riesgo de alucinación: no se dispone de información sobre evaluaciones de fiabilidad; como todo modelo generativo, puede producir contenido incorrecto.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Visión no confirmada en este repositorio: la model card indica que los archivos mmproj estarían en el repositorio estático, pero no se confirma su existencia ni las capacidades de visión reales.
- Sin datos de benchmarks: no es posible comparar su rendimiento con otros modelos de forma objetiva.
- Fecha de creación futura (2026-11-25): conviene verificar la vigencia y el soporte del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Inkling-2-Mini-Derisked-i1-GGUF
- Modelo base: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Inkling-2-Mini-Derisked-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#Inkling-2-Mini-Derisked-i1-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
