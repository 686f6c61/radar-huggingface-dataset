# mradermacher/IteraCoder-4B-Adaptive-i1-GGUF

## Resumen

IteraCoder-4B-Adaptive-i1-GGUF es la colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo IteraCoder-4B-Adaptive, desarrollado por IteraCompute. Se trata de un modelo de código y agentes de aproximadamente 4.000 millones de parámetros, construido sobre la arquitectura Qwen 3.5 y afinado específicamente para tareas de ingeniería de software agéntica (swe-agent), uso de herramientas, function calling y razonamiento adaptativo. El modelo base incorpora componentes multimodales y de multi-token prediction (MTP), según las etiquetas declaradas por el autor.

La relevancia de esta ficha radica en que el repositorio de mradermacher ofrece el modelo en formato GGUF con cuantizaciones ponderadas mediante imatrix, lo que permite ejecutar un modelo de 4B especializado en código y agentes en hardware de consumo. El conjunto de cuantizaciones abarca desde IQ1_S (1,7 GB) hasta Q6_K (3,7 GB), cubriendo un rango amplio de compromisos entre calidad y requisitos de memoria.

El modelo está publicado bajo licencia Apache 2.0, soporta inglés y chino, y se distribuye exclusivamente en formato GGUF dentro de este repositorio. El repositorio ocupa 57,3 GB en total debido a la gran cantidad de variantes de cuantización incluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen 3.5 (etiquetas qwen3.5, qwen3_5); detalles internos no disponibles |
| Parametros totales | no disponible (el nombre indica 4B; el recuento no está verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_M, IQ3_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_0, IQ4_XS, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas i1, ponderadas con imatrix) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); los pesos originales en safetensors están en el repositorio del modelo base |

## Arquitectura y entrenamiento

El modelo base IteraCoder-4B-Adaptive se construye sobre la arquitectura Qwen 3.5, según las etiquetas del repositorio (qwen3.5, qwen3_5). Las etiquetas indican también componentes multimodales (multimodal), multi-token prediction (mtp), y un proceso de ajuste mediante LoRA y ORPO (odds ratio preference optimization). El dataset de entrenamiento declarado es IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, orientado a SFT de agentes y preferencias. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni innovaciones técnicas concretas más allá de las etiquetas mencionadas.

Las cuantizaciones de este repositorio son de tipo i1, generadas con archivos imatrix (incluido en el repo) para mejorar la calidad respecto a cuantizaciones estáticas. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamaño similar. El modelo es multimodal según la model card, y los archivos mmproj, si existen, se encuentran en el repositorio estático enlazado.

## Capacidades

- Generación de texto y código, con especialización declarada en tareas de programación (etiqueta coding).
- Razonamiento adaptativo (adaptive-reasoning): el modelo puede ajustar el esfuerzo de razonamiento según la tarea, según la etiqueta del autor.
- Agentes de ingeniería de software (swe-agent): orientado a flujos de trabajo multi-paso sobre repositorios y entornos de desarrollo.
- Uso de herramientas y function calling (tool-use, function-calling).
- Capacidades multimodales (etiqueta multimodal), aunque los componentes de visión no están incluidos en este repositorio GGUF.
- Soporte multilingüe limitado a inglés y chino.
- Multi-token prediction (mtp) como componente declarado en las etiquetas.
- Conversacional (etiqueta conversational).

## Casos de uso

- Asistencia en refactorización de código: el modelo puede analizar fragmentos de repositorio y proponer cambios multi-archivo, aprovechando su entrenamiento en swe-agent y su ventana de contexto (no confirmada) para mantener el estado de la tarea.
- Automatización de revisiones de código en CI/CD: integrado mediante function calling, puede invocar herramientas de linting o tests y devolver informes estructurados dentro de un pipeline.
- Agente de resolución de incidencias: con soporte de tool-use, puede consultar APIs, leer logs y ejecutar comandos en un entorno controlado para diagnosticar fallos.
- Generación de tests unitarios: a partir de funciones existentes, el modelo produce casos de prueba en inglés o chino, adecuado para proyectos con documentación en ambos idiomas.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (3,0 GB) permiten ejecutar el modelo en portátiles con 8 GB de RAM/VRAM, útil para asistentes de código offline.
- Prototipado de agentes conversacionales técnicos: su formato GGUF y compatibilidad con llama.cpp/Ollama facilitan la experimentación rápida en entornos de investigación sin infraestructura dedicada.
- Soporte bilingüe en documentación técnica: generación y traducción de documentación entre inglés y chino en contextos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización: IQ1_S ~1,7 GB; IQ2_M ~2,0 GB; IQ3_M ~2,4 GB; Q4_K_M ~3,0 GB; Q5_K_M ~3,3 GB; Q6_K ~3,7 GB (más overhead de contexto y del runtime).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor velocidad. Para Q6_K se recomienda 6 GB o más.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6-8 GB de VRAM, e incluso en sistemas con solo CPU y RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, y otros runtimes compatibles con GGUF. Para los pesos originales, transformers y presumiblemente vLLM/TGI (no confirmado).
- Latencia y throughput: no disponibles. Al ser un modelo de ~4B en cuantización Q4, se espera un throughput alto en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IteraCoder-4B-Adaptive (este) | ~4B (no verificado) | no disponible | Apache 2.0 | GGUF | Especializado en código y agentes, multimodal, en/zh |
| Qwen2.5-Coder-3B | 3B | 32K (según model card pública) | Apache 2.0 | safetensors, GGUF | Modelo de código generalista de Alibaba |
| Qwen2.5-Coder-7B | 7B | 32K (según model card pública) | Apache 2.0 | safetensors, GGUF | Mayor tamaño, más capacidad, más VRAM |
| DeepSeek-Coder-1.3B | 1,3B | 16K (según model card pública) | DeepSeek License | safetensors, GGUF | Más pequeño, licencia restrictiva para algunos usos |

Los datos de contexto de los modelos comparables provienen de sus model cards públicas y pueden variar; no se dispone de benchmarks comparativos para IteraCoder-4B-Adaptive en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks oficiales, por lo que el rendimiento real frente a alternativas establecidas es desconocido.
- El recuento de parámetros no está verificado; el nombre sugiere 4B pero no debe asumirse para planificación de hardware sin comprobación.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en tareas de código donde puede inventar APIs o funciones inexistentes.
- Las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el autor advierte que IQ1_S es "para desesperados" y Q2_K_S es de "muy baja calidad".
- Los componentes multimodales (visión) no están incluidos en este repositorio; los archivos mmproj, si existen, están en el repositorio estático.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del dataset de entrenamiento para uso comercial.
- El repositorio tiene 57,3 GB; descargar todas las cuantizaciones es innecesario y consume mucho espacio.
- No hay información sobre sesgos específicos del modelo ni sobre su comportamiento en dominios sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/IteraCoder-4B-Adaptive-i1-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/IteraCoder-4B-Adaptive-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#IteraCoder-4B-Adaptive-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
