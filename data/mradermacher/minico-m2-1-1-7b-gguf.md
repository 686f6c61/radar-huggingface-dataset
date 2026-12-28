# mradermacher/Minico-M2.1-1.7B-GGUF

## Resumen

Minico-M2.1-1.7B-GGUF es la distribución cuantizada en formato GGUF del modelo Minico-M2.1-1.7B, publicado por el usuario mradermacher. Se trata de un modelo de 1.728.801.600 parámetros (aproximadamente 1,7 mil millones) orientado a razonamiento y conversación, etiquetado como "small-model" y "reasoning", con soporte declarado únicamente para inglés.

El modelo base (Mincofficial/Minico-M2.1-1.7B) emplea la librería transformers y se distribuye bajo licencia "lfm1.0" (etiquetada como "other" en el Hub). Su relevancia práctica radica en que permite ejecutar un modelo conversacional de tamaño pequeño en hardware con recursos limitados gracias a las cuantizaciones GGUF disponibles, desde Q2_K hasta f16.

Esta ficha se centra en la versión GGUF, que ofrece 12 tipos de cuantización con tamaños de archivo entre 0,9 GB (Q2_K) y 3,6 GB (f16), lo que facilita su despliegue en entornos locales y de borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta transformers; no se especifica la arquitectura interna) |
| Parámetros totales | 1.728.801.600 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | GGUF (cuantizado); modelo base disponible en safetensors/transformers en el repo original |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo. Las etiquetas del Hub indican que se trata de un modelo de razonamiento y conversación de tamaño pequeño (1,7B parámetros) y que el modelo base utiliza la librería transformers.

Esta versión concreta es una conversión estática a GGUF realizada por mradermacher a partir del modelo base Mincofficial/Minico-M2.1-1.7B. Los tiempos de cuantización indicados en la model card (quantize_version: 2, output_tensor_quantised: 1, convert_type: hf) reflejan el proceso de conversión estándar de pesos Hugging Face a GGUF.

## Capacidades

- Generación de texto y conversación multiturno (etiquetas "conversational" y "reasoning").
- Razonamiento de cadena de pensamiento (capability declarada en las etiquetas; no se detallan detalles de implementación).
- Capacidad de ejecución en entornos con memoria limitada gracias a cuantizaciones de baja precisión.
- Soporte multilingüe limitado al inglés, según los metadatos del Hub.
- No se documentan capacidades de tool calling, visión, audio ni agentes.

## Casos de uso

- Asistente conversacional local en dispositivos con poca VRAM: con Q4_K_S o Q4_K_M (1,2 GB) puede ejecutarse en GPU de consumo o incluso CPU, gestionando diálogos sencillos.
- Prototipado rápido de aplicaciones interactivas: al ser un modelo de 1,7B parámetros, permite iterar sobre prompts y flujos conversacionales sin requerir infraestructura de servidor.
- Clasificación y resumen de texto corto en inglés: cuantizaciones Q5/Q6 ofrecen calidad suficiente para tareas de extracción de información en documentos de longitud moderada.
- Evaluación de técnicas de razonamiento en modelos pequeños: el modelo está etiquetado como "reasoning", lo que lo hace apto como base de experimentación en investigación sobre cadenas de pensamiento.
- Despliegue embebido en aplicaciones de escritorio o móviles de escritorio (con llama.cpp): el formato GGUF permite integrarse con librerías como llama.cpp en entornos sin CUDA.
- Generación de datos sintéticos o ampliación de datasets en inglés: el modelo puede producir respuestas conversacionales a bajo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: aproximadamente 1,2-1,5 GB para Q4_K_M (1,2 GB de archivo más overhead de contexto); 1,1 GB para IQ4_XS; 0,9 GB para Q2_K; 1,9 GB para Q8_0; 3,6 GB para f16.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo GTX 1650, RTX 3050, RTX 4060); con cuantizaciones bajas podría ejecutarse también en CPU.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM para cuantizaciones Q4/Q5; A100/H100 no son necesarias y resultarían sobredimensionadas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; también puede usarse en vLLM si se convierte o mediante el modelo base en transformers.
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento comparativo con otras alternativas de la misma categoría (por ejemplo, otros modelos de 1-2B parámetros orientados a razonamiento).

## Limitaciones y advertencias

- Idiomas: el modelo está etiquetado únicamente para inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- Contexto: no se documenta la longitud de contexto soportada, lo que limita la fiabilidad en tareas que requieran ventanas largas.
- Licencia lfm1.0 (license: other): es necesario revisar los términos específicos antes de cualquier uso comercial, ya que la etiqueta "other" no aclara las restricciones.
- Riesgo de alucinación: inherente a modelos de 1,7B parámetros; la calidad de las respuestas factuales puede ser limitada.
- Cuantizaciones muy bajas (Q2_K, Q3) degradan la calidad; la propia model card marca Q3_K_M como "lower quality".
- No hay información sobre sesgos ni sobre datos de entrenamiento, por lo que no se pueden evaluar riesgos específicos de contenido.
- Uso en producción: no se han publicado benchmarks ni mediciones de latencia; se recomienda validar el modelo en la tarea concreta antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Minico-M2.1-1.7B-GGUF
- Modelo base: https://huggingface.co/Mincofficial/Minico-M2.1-1.7B
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#Minico-M2.1-1.7B-GGUF
- Cuantizaciones con imatrix (weighted): https://huggingface.co/mradermacher/Minico-M2.1-1.7B-i1-GGUF
- Guía de uso de GGUF (theBloke README): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
