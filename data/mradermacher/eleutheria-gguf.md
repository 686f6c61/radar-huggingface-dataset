# mradermacher/Eleutheria-GGUF

## Resumen

Eleutheria-GGUF es la versión cuantizada en formato GGUF del modelo CVLTAI/Eleutheria, publicada por el usuario mradermacher. Se trata de una distribución de pesos optimizada para inferencia local mediante llama.cpp y herramientas compatibles, no de un modelo entrenado de cero. El modelo base es un transformer de tipo mezcla de expertos (MoE) con aproximadamente 55.500 millones de parámetros totales, etiquetado con los descriptores qwen4, actgra, value-alignment y multimodal, lo que sugiere una arquitectura derivada de la familia Qwen con capacidades de visión integradas.

La relevancia de esta ficha radica en que el repositorio ofrece un conjunto completo de cuantizaciones estáticas (desde Q2_K hasta Q8_0, además de ficheros mmproj para el componente multimodal), lo que permite desplegar un modelo de gran tamaño en hardware de consumo. El tamaño total del repositorio es de 406,9 GB, reflejo de las múltiples variantes incluidas.

La licencia Apache 2.0 y la compatibilidad con endpoints estándar facilitan su integración en producción. No obstante, la información pública sobre el modelo base es escasa: no se detallan la longitud de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal |
| Parametros totales | 55.518.065.792 (~55,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 (estaticas); variantes imatrix en repositorio separado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base CVLTAI/Eleutheria emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 55,5 mil millones de parámetros totales, según los metadatos de safetensors. Las etiquetas qwen4 y actgra apuntan a una variante derivada de la familia Qwen de cuarta generación con alguna forma de activación de expertos por grupo (grouped activation). La etiqueta multimodal indica la presencia de un codificador visual, confirmada por la existencia de ficheros mmproj (proyección multimodal) en el repositorio GGUF. La etiqueta value-alignment sugiere un ajuste orientado a alineación de valores, aunque no se especifica la metodología (RLHF, DPO u otra).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la longitud de contexto nativa ni las técnicas de alineación empleadas. El repositorio cuantizado no incluye estos datos, y el modelo base no aporta detalles adicionales en la información disponible. La cuantización fue realizada por mradermacher mediante conversión a formato HF y cuantización estática de tensores (quantize_version 2, output_tensor_quantised 1).

## Capacidades

- Generación de texto conversacional en inglés, con soporte para diálogos multi-turno.
- Procesamiento multimodal: los ficheros mmproj permiten entrada de imágenes junto con texto.
- Arquitectura MoE con 55,5 mil millones de parámetros totales, lo que implica una capacidad de razonamiento superior a modelos densos del mismo orden de magnitud en teoría.
- Alineación de valores declarada (value-alignment), orientada a respuestas seguras y coherentes.
- Compatibilidad con endpoints estándar (endpoints_compatible), lo que facilita su uso con APIs tipo OpenAI.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo thinking explícito: no disponible en la información.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede gestionar diálogos multi-turno en un entorno de escritorio o servidor doméstico gracias a las cuantizaciones Q4_K_M (36,1 GB) y Q5_K_M (40,9 GB), que caben en GPUs de consumo de gama alta con suficiente VRAM.
- Análisis de imágenes con descripción textual: los ficheros mmproj-Q8_0 (0,7 GB) y mmproj-f16 (1,0 GB) permiten procesar imágenes junto a prompts de texto, útil para tareas de captioning o extracción de información visual.
- Prototipado de aplicaciones con API compatible: al ser compatible con endpoints estándar, se puede desplegar detrás de una interfaz tipo OpenAI para pruebas de integración sin depender de servicios en la nube.
- Investigación en alineación de valores: la etiqueta value-alignment sugiere que el modelo puede emplearse como objeto de estudio en experimentos sobre comportamiento alineado y sesgos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente mediante llama.cpp u Ollama, los datos no salen del equipo, adecuado para procesamiento de documentos sensibles en inglés.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece diez variantes de cuantización estática más dos de proyección multimodal, lo que permite medir el impacto de la cuantización en calidad y latencia sobre un mismo modelo base.
- Generación de código y matemáticas: no confirmado explícitamente, pero plausible en un modelo de 55,5 mil millones de parámetros; requeriría validación empírica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~25,3 GB
  - Q3_K_M: ~29,1 GB
  - Q4_K_S: ~34,8 GB
  - Q4_K_M: ~36,1 GB (recomendado por el autor como rápido)
  - Q5_K_M: ~40,9 GB
  - Q6_K: ~51,1 GB
  - Q8_0: ~59,5 GB
  - Componente multimodal adicional: mmproj-Q8_0 (0,7 GB) o mmproj-f16 (1,0 GB)
- GPU recomendadas:
  - Q4_K_M en una sola GPU: A100 40 GB, H100 80 GB, RTX 6000 Ada 48 GB.
  - Q2_K o Q3_K_S en GPUs de 24 GB: RTX 3090/4090 con riesgo de desbordamiento a RAM del sistema; se recomienda Q2_K (25,3 GB) solo si se acepta offloading parcial.
  - Configuraciones multi-GPU para Q6_K y Q8_0.
- Cabe en GPU de consumo: parcialmente. Las cuantizaciones Q2_K y Q3_K_S rozan los 24-27 GB, por lo que en una RTX 4090 (24 GB) requerirán offloading de capas a RAM. Las variantes Q4 en adelante no caben en una sola GPU de consumo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. Para el componente multimodal se requiere un runtime con soporte mmproj (llama.cpp con visión).
- Latencia y throughput estimados: no disponibles. Dependerán del número de expertos activos (desconocido), del ancho de banda de memoria y del grado de offloading.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Eleutheria-GGUF (este) | ~55,5 B (MoE) | no disponible | Apache 2.0 | GGUF | Multimodal, solo ingles, cuantizaciones estaticas |
| Qwen2.5-72B-Instruct-GGUF | 72 B (denso) | 128 K (tipico) | Apache 2.0 (variantes) | GGUF | Mayor numero de parametros, contexto documentado, sin vision en todas las variantes |
| Mixtral-8x7B-Instruct-GGUF | 46,7 B (MoE, 12,9 B activos) | 32 K | Apache 2.0 | GGUF | MoE con parametros activos conocidos, sin vision |
| Llama-3.3-70B-Instruct-GGUF | 70 B (denso) | 128 K | Llama 3.3 Community License | GGUF | Mayor contexto, licencia no Apache, sin vision |

La comparación es aproximada: no se dispone de datos de benchmarks de Eleutheria que permitan una confrontación cuantitativa. Las alternativas citadas cuentan con documentación pública de contexto y rendimiento que Eleutheria no ofrece.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; la alineación de valores declarada no garantiza ausencia de sesgos.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- Limitación de idioma: el modelo solo declara soporte de inglés, por lo que su uso en castellano u otros idiomas no está garantizado.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin validación empírica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base podría tener condiciones adicionales no reflejadas; conviene verificar la licencia de CVLTAI/Eleutheria.
- Parámetros activos desconocidos: al ser MoE, el coste real de inferencia depende de cuántos expertos se activen, dato no publicado; el rendimiento podría ser peor de lo esperado para 55,5 B totales.
- Calidad de cuantizaciones bajas: Q2_K y Q3_K_S degradan la calidad; el autor recomienda Q4_K_S o Q4_K_M para uso general.
- Componente multimodal: requiere runtime con soporte mmproj; no todos los servidores GGUF lo soportan.
- Repositorio de 406,9 GB: descargar el conjunto completo es costoso; conviene seleccionar solo la cuantización y el mmproj necesarios.
- Sin benchmarks ni documentación del modelo base: difícil justificar su elección frente a alternativas consolidadas en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Eleutheria-GGUF
- Modelo base: https://huggingface.co/CVLTAI/Eleutheria
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Eleutheria-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Eleutheria-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad por cuantización (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
