# ArturasP/titanet-large-onnx

## Resumen

TitaNet-Large ONNX es una exportación al formato ONNX del modelo de verificación de hablante TitaNet-Large desarrollado originalmente por NVIDIA. El autor de la exportación es ArturasP, que redistribuye los pesos sin modificarlos bajo la misma licencia CC BY 4.0 del modelo original. El modelo resuelve la tarea de extracción de embeddings de hablante (speaker embeddings): a partir de características mel-espectrográficas de una señal de audio produce un vector de 192 dimensiones que permite comparar voces mediante similitud coseno, útil para verificación e identificación biométrica de locutor.

La relevancia de esta ficha es que se trata de un artefacto puramente de despliegue: el modelo base no es un LLM ni un modelo generativo, sino una red de verificación de hablante. La exportación ONNX permite ejecutar la inferencia sin depender del framework NeMo de NVIDIA, lo que facilita la integración en entornos de producción heterogéneos (ONNX Runtime, C++, edge, etc.). El repositorio ocupa 0,1 GB.

Es importante señalar que esta exportación no incluye el front-end de mel-espectrograma dentro del grafo: el usuario debe calcular las características por su cuenta siguiendo la configuración de NeMo recogida en `preprocessor.json`. El modelo base está entrenado para inglés según su identificador (`speakerverification_en_titanet_large`), aunque la verificación de hablante es en gran medida independiente del idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TitaNet-Large (red neuronal de verificación de hablante de NVIDIA, exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (la exportación conserva los pesos originales sin cuantizar) |
| Idiomas soportados | no disponible (modelo base identificado como `en`, entrenado para inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`titanet_large.onnx`) + `preprocessor.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es TitaNet-Large de NVIDIA, un modelo de verificación de hablante basado en redes neuronales profundas que produce embeddings de 192 dimensiones. La exportación a ONNX se realizó con `model.export()` de NeMo (nemo_toolkit 3.0.0, torch 2.6.0 en CPU) y los pesos no se han modificado respecto al modelo original. El grafo ONNX recibe características mel de forma `[batch, 80, frames]` junto con las longitudes de secuencia y devuelve los embeddings de 192 dimensiones, además de los logits del clasificador de entrenamiento (no utilizados en inferencia).

El front-end de mel-espectrograma no forma parte del grafo ONNX. Su configuración de NeMo está en `preprocessor.json` e incluye 80 bins mel, ventana Hann de 25 ms, salto de 10 ms, `n_fft` 512 y normalización por característica; para obtener salidas deterministas se recomienda usar dither 0. Con un front-end reimplementado, los embeddings coinciden con el modelo NeMo original con un coseno ≥ 0,9999. No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni si hubo RLHF/DPO, por tratarse de un modelo de audio y no de texto.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de características mel de audio.
- Verificación de hablante (1:1): comparar dos audios mediante similitud coseno de sus embeddings.
- Identificación de hablante (1:N): comparar un embedding contra una galería de embeddings de referencia.
- Independencia del framework NeMo en tiempo de inferencia gracias al formato ONNX.
- Ejecución en CPU y GPU mediante ONNX Runtime.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües declaradas; el modelo base está orientado al inglés.
- No dispone de modo thinking, visión ni audio de extremo a extremo dentro del grafo (el front-end es externo).

## Casos de uso

- Verificación biométrica de acceso por voz: el modelo genera un embedding del audio entrante y lo compara con el embedding de referencia del usuario registrado; si la similitud coseno supera un umbral, se concede el acceso. Es adecuado por su embedding compacto de 192 dimensiones y su independencia de NeMo en producción.
- Identificación de hablante en grabaciones: dado un audio, se calcula su embedding y se busca el más cercano en una galería de embeddings de referencia para atribuir la voz a un locutor conocido.
- Diarización de hablantes en pipelines de transcripción: combinado con un sistema de segmentación, los embeddings permiten agrupar segmentos de audio por locutor en reuniones o entrevistas.
- Autenticación en call centers: verificar que la persona que llama coincide con el titular registrado antes de dar acceso a información sensible, usando el modelo ONNX en un servicio de inferencia ligero.
- Detección de fraude por suplantación de voz: comparar la voz de una llamada con la voz de referencia del titular para detectar discrepancias y activar una revisión manual.
- Despliegue en entornos sin stack Python/NeMo: al ser un grafo ONNX, se puede integrar en servicios C++, aplicaciones de escritorio o contenedores mínimos mediante ONNX Runtime, sin arrastrar las dependencias de NVIDIA NeMo.
- Indexación y búsqueda de archivos de audio por voz: generar embeddings de un archivo de audio y almacenarlos en un índice vectorial para búsquedas por similitud de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que, con un front-end reimplementado, los embeddings coinciden con el modelo NeMo original con un coseno ≥ 0,9999, lo que valida la fidelidad de la exportación pero no aporta métricas de precisión (EER, accuracy) sobre conjuntos de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,1 GB, por lo que el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT), incluidas RTX 3060, RTX 4090, A100 o H100; el modelo no requiere GPU de gama alta.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU/CUDA/TensorRT), integración en C++, servicios en contenedor; no aplica vLLM, llama.cpp ni Ollama por no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible. La latencia dependerá del número de frames de audio y del backend de ONNX Runtime elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TitaNet-Large ONNX (esta ficha) | no disponible | no aplica (audio) | no disponible (coseno ≥ 0,9999 frente al original) | CC BY 4.0 | Hugging Face (ONNX) |
| nvidia/speakerverification_en_titanet_large | no disponible | no aplica (audio) | no disponible | CC BY 4.0 | Hugging Face (NeMo) |
| Otros modelos de verificación de hablante (p. ej. ECAPA-TDNN, x-vector) | no disponible | no aplica (audio) | no disponible | variable | variable |

No se dispone de datos de benchmarks comparativos en la información proporcionada; la comparativa se limita a señalar la equivalencia funcional con el modelo NeMo original y la existencia de otras familias de verificación de hablante sin cifras verificables.

## Limitaciones y advertencias

- El front-end de mel-espectrograma no está incluido en el grafo ONNX; es responsabilidad del usuario reimplementarlo según `preprocessor.json` (80 bins mel, ventana Hann de 25 ms, salto de 10 ms, `n_fft` 512, normalización por característica, dither 0 para determinismo).
- El modelo base está identificado como entrenado para inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de sesgo: los sistemas de verificación de hablante pueden presentar disparidades de rendimiento según género, edad, acento o calidad de grabación; no se aportan datos de evaluación de sesgo.
- Riesgo de falsos positivos y negativos en verificación biométrica: debe calibrarse el umbral de similitud coseno según el caso de uso y combinarse con otras señales.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución a NVIDIA como titular original; es obligatorio conservar la atribución y la licencia.
- La exportación se distribuye sin garantía ("No warranty"); el autor remite a la model card original para el uso previsto y las limitaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento, y no debe evaluarse con benchmarks de LLM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArturasP/titanet-large-onnx
- Modelo base en Hugging Face: https://huggingface.co/nvidia/speakerverification_en_titanet_large
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- NVIDIA NeMo (herramienta de exportación): https://github.com/NVIDIA/NeMo
