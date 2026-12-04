# MohammadAminDHM/granite-docling-v2-2b-llama.cpp

## Resumen

Granite Docling V2 2B es un modelo vision-language de IBM (familia Granite) orientado a la comprensión de documentos y OCR. Este repositorio concreto, publicado por MohammadAminDHM, no contiene el modelo original, sino una conversión a formato GGUF (F16) para su uso con llama.cpp, con el objetivo de habilitar inferencia local de un modelo multimodal sobre documentos escaneados o imágenes de páginas.

La relevancia del artefacto es fundamentalmente práctica: permite ejecutar un modelo de 1.733.740.544 parámetros (aproximadamente 1,7 mil millones) en CPU mediante llama.cpp, algo que con los pesos originales en safetensors requeriría un stack de inferencia más pesado. La conversión está vinculada a una implementación propuesta en el PR #33607 de llama.cpp, todavía no fusionada, lo que condiciona su compatibilidad con las distribuciones estándar de llama.cpp y Ollama.

Se trata, por tanto, de una ficha sobre un artefacto de cuantización y empaquetado más que sobre un modelo nuevo: la arquitectura, el entrenamiento y las capacidades subyacentes corresponden a ibm-granite/granite-docling-v2-2b, mientras que el valor añadido del repositorio es el formato GGUF y los dos ficheros necesarios (modelo de lenguaje y proyector multimodal).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (detalles de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 1.733.740.544 (pesos safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (unica variante publicada en este repositorio; no se han verificado variantes cuantizadas) |
| Idiomas soportados | no disponibles (la model card menciona una prueba con un documento en persa, pero no se declara una lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: `granite-docling-v2-2b-text-f16.gguf` y `granite-docling-v2-2b-mmproj-f16.gguf`) |

## Arquitectura y entrenamiento

El repositorio es una conversión del modelo base ibm-granite/granite-docling-v2-2b a GGUF en precisión F16. Se compone de dos artefactos que deben usarse conjuntamente: el modelo de lenguaje (`granite-docling-v2-2b-text-f16.gguf`) y el proyector multimodal (`granite-docling-v2-2b-mmproj-f16.gguf`). Ambos son componentes de un único modelo, no dos variantes de tamaño. La arquitectura subyacente es vision-language, orientada a comprensión de documentos, pero la información proporcionada no detalla el número de capas, la dimensión oculta, el mecanismo de atención ni la composición del dataset de entrenamiento del modelo original.

En cuanto al proceso de conversión, la model card indica que los ficheros se convirtieron y probaron localmente con la implementación del PR #33607 de llama.cpp, que no está fusionada. Se verificó inferencia en CPU sobre una página de documento real. No se han verificado las variantes CUDA ni las cuantizadas. No se dispone de información sobre RLHF, DPO ni innovaciones de decodificación en la información proporcionada.

## Capacidades

- Comprensión de documentos e imágenes de páginas: el modelo acepta entrada de imagen y documento, gracias al proyector multimodal incluido.
- OCR y extracción de contenido: orientado a tareas de reconocimiento de texto en documentos escaneados.
- Generación de texto conversacional: el repositorio está etiquetado como conversational.
- Procesamiento multimodal: requiere cargar simultáneamente los dos ficheros GGUF para entrada de imagen.
- Ejecución en CPU: verificada sobre una página real con llama.cpp.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no se declara una lista de idiomas; la model card solo menciona una prueba con un documento en persa.
- Capacidades especiales (modo thinking, audio): no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de archivos en local: ejecutar el modelo en CPU con llama.cpp para convertir páginas escaneadas en texto estructurado, sin depender de servicios en la nube. Adecuado por su tamaño reducido (1,7 mil millones de parámetros) y su formato GGUF.
- OCR en entornos con hardware limitado: al haberse verificado inferencia en CPU, encaja en equipos sin GPU dedicada, como portátiles o servidores modestos.
- Preprocesado de documentos para pipelines RAG: extraer texto de PDFs e imágenes antes de indexarlo en un sistema de recuperación, usando la salida del modelo como paso de normalización.
- Procesamiento de documentos sensibles on-premise: al ejecutarse localmente y bajo licencia Apache-2.0, permite tratar documentos confidenciales sin enviarlos a APIs externas.
- Prototipado e investigación en comprensión de documentos: útil para evaluar la familia Granite Docling en un stack ligero antes de comprometerse con despliegues mayores.
- Pruebas de integración con llama.cpp y Ollama: sirve como banco de pruebas para la implementación del PR #33607, incluyendo builds personalizados de Ollama en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser F16, los pesos ocupan aproximadamente 2 veces el número de parámetros, es decir, en torno a 3,5 GB para el modelo de lenguaje más el proyector multimodal; el repositorio completo ocupa 4,4 GB.
- GPU recomendadas: no se especifican; la model card solo confirma inferencia en CPU. Las variantes CUDA no han sido verificadas.
- ¿Cabe en GPU de consumo? Por tamaño (aproximadamente 1,7 mil millones de parámetros en F16), es plausible que quepa en GPUs de consumo con 8 GB o más de VRAM, pero no se ha verificado en la información proporcionada.
- Opciones de despliegue: llama.cpp (build con el PR #33607) y Ollama (solo con un build personalizado CPU-only v0.40.19 enlazado a dicha implementación; el binario estándar no soporta esta arquitectura).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Cualitativamente, este artefacto se distingue por ser una conversión GGUF F16 de un modelo vision-language de 1,7 mil millones de parámetros con licencia Apache-2.0, pensada para inferencia local en CPU, frente a los pesos originales en safetensors del modelo base, que requieren stacks de inferencia más pesados.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| granite-docling-v2-2b-llama.cpp (este repo) | 1.733.740.544 | no disponible | Apache-2.0 | GGUF F16 |
| ibm-granite/granite-docling-v2-2b (base) | 1.733.740.544 | no disponible | Apache-2.0 | safetensors |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia de un PR no fusionado: los ficheros solo funcionan con builds de llama.cpp que incluyan el PR #33607; las versiones estándar no cargarán esta arquitectura.
- Soporte de Ollama no oficial: el binario estándar de Ollama no soporta la arquitectura; la model card describe un build personalizado CPU-only, no upstream.
- Verificación limitada: solo se ha verificado inferencia en CPU; CUDA y las variantes cuantizadas no han sido probadas.
- Solo F16: no hay variantes cuantizadas publicadas en este repositorio, lo que limita el ahorro de memoria frente a otros formatos GGUF.
- Idiomas no declarados: no hay lista oficial de idiomas soportados; la prueba con un documento en persa no garantiza cobertura multilingüe.
- Riesgo de alucinación: no se documenta en la información proporcionada, pero es un riesgo inherente a los modelos generativos de OCR y comprensión de documentos.
- Sesgos: no documentados en la información proporcionada.
- Licencia: Apache-2.0 permite uso comercial, pero conviene consultar la model card del modelo base para los términos originales.
- Repositorio de terceros: el autor no es IBM; la conversión es comunitaria y no está respaldada oficialmente por el fabricante del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MohammadAminDHM/granite-docling-v2-2b-llama.cpp
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- PR de llama.cpp #33607: https://github.com/ggml-org/llama.cpp/pull/33607
