# BuboAI/gemma-4-e4b-vision-compact-coreml

## Resumen

Gemma 4 E4B Vision Compact CoreML es una conversión del modelo multimodal `google/gemma-4-E4B-it` de Google a formato CoreML, optimizada específicamente para ejecutarse en la Apple Neural Engine (ANE) de iPhones con 8 GB de RAM (iPhone 15 Pro en adelante) y Macs con Apple Silicon. Lo desarrolla BuboAI, un autor independiente, y su propósito es hacer viable la inferencia local de un modelo visión-lenguaje en dispositivos móviles de gama alta sin depender de la nube.

La innovación principal es el diseño "100% stateless": en lugar de usar operaciones `MLState`, el modelo expone explícitamente tensores Delta-KV (`past_k/v` y `new_k/v`) como entradas y salidas, lo que permite compilación limpia en ANE a través de iOS 18–27 y ejecución en segundo plano o con pantalla bloqueada. Además, usa un grafo unificado `T=16` por chunk en lugar de funciones separadas de prefill y decode, reduciendo el caché de compilación ANE de ~6,8 GB a ~2,4 GB.

El bundle pesa 5,04 GB y emplea cuantización mixta INT4/INT6 guiada por sensibilidad de pesos. El contexto es de 2048 tokens, con capas de atención local de ventana deslizante de 512 y capas de atención global. El codificador visual es perezoso: no ocupa RAM hasta que se adjunta una imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con atención local deslizante (512) y global (2048), 18 capas superiores con KV compartida; conversión CoreML para ANE |
| Parametros totales | no disponible (el modelo base es `gemma-4-E4B-it`; el sufijo E4B sugiere ~4B efectivos, dato no confirmado en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens (512 en capas locales de ventana deslizante) |
| Tipos de cuantizacion | Palettization mixta INT4/INT6 (`kmeans1d`, group_size=32); embeddings externos INT8 (tokens) e INT4 (PLE) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | `.mlmodelc` precompilado (CoreML); tablas externas `.bin` |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E4B-it`, un transformer multimodal de Google que combina un decodificador de lenguaje con un codificador visual. La conversión de BuboAI reorganiza el modelo en siete chunks de transformer (chunk_0 con capas 0–5, chunks 1–5 con capas 6–35, chunk_6 con capas 36–41), más un `lm_head` dividido en cuatro slices de 65.536 entradas cada uno (vocabulario total de 262.144), una proyección `ple_proj` para Per-Layer Embeddings y un codificador visual que procesa imágenes de 480×480 en 100 tokens visuales suaves.

La cuantización se asigna por sensibilidad: los chunks primero y último, el `lm_head`, `ple_proj` y el codificador visual se mantienen en INT6 porque concentran los valores atípicos (el chunk_0 presenta un ratio de outliers de 20,2×), mientras que los chunks intermedios usan INT4 con k-means 1D exacto por grupo de 32 elementos. Los embeddings de tokens (640 MB) y de PLE (1,3 GB) se almacenan como tablas externas en CPU, en INT8 e INT4 respectivamente. No se dispone de información sobre el dataset de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto multimodal: procesa imágenes de 480×480 y las convierte en 100 tokens visuales para razonamiento conjunto con texto.
- Ejecución stateless en ANE: soporta ejecución en segundo plano y con pantalla bloqueada gracias a la ausencia de operaciones `MLState`.
- Inferencia local en dispositivo: sin conexión a red, con un footprint en runtime de ~3,58 GB en modo solo texto.
- Codificador visual perezoso: no consume RAM hasta que se adjunta una imagen.
- Contexto de 2048 tokens con atención híbrida local/global.
- Capacidades específicas del modelo base (tool calling, agentes, matemáticas, código) no confirmadas en la información disponible para esta conversión.

## Casos de uso

- Asistencia visual en el iPhone: el usuario fotografía un documento, un producto o una escena y el modelo responde en local; el codificador visual perezoso evita cargar RAM hasta que hay imagen, lo que encaja con el límite de 8 GB de los iPhone compatibles.
- Procesamiento de imágenes en segundo plano: gracias al diseño stateless y a la ausencia de `MLState`, se pueden encolar tareas de análisis de imágenes que se ejecutan con la pantalla bloqueada o la app en background.
- Transcripción y resumen de capturas de pantalla: con 2048 tokens de contexto, el modelo puede resumir el contenido de una captura o de una secuencia corta de imágenes dentro de una app de productividad.
- Clasificación y descripción de imágenes offline en apps de campo: aplicaciones de inspección, catalogación o accesibilidad que necesitan describir imágenes sin conectividad, ejecutando el modelo íntegramente en el dispositivo.
- Prototipado en Mac con Apple Silicon: desarrolladores que quieren validar flujos visión-lenguaje en local antes de portarlos a iOS, usando el mismo bundle CoreML en Mac.
- Privacidad por diseño: casos donde las imágenes no pueden salir del dispositivo (salud, documentación legal, datos personales) y se requiere inferencia multimodal sin nube.
- Integración en apps iOS con CoreML: el formato `.mlmodelc` precompilado se integra directamente en Xcode y se ejecuta con `MLComputeUnits.cpuAndNeuralEngine`, simplificando el despliegue en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- RAM del dispositivo: mínimo 8 GB (iPhone 15 Pro, iPhone 16/16 Pro/17 y Macs con Apple Silicon).
- Almacenamiento: 5,04 GB de descarga más al menos 3,5 GB libres adicionales para la primera especialización ANE.
- Caché de compilación ANE: ~2,4 GB (`e5bundlecache`), frente a ~6,8 GB de la variante multifunción.
- Footprint en runtime: ~3,58 GB en modo solo texto; el codificador visual añade carga solo al adjuntar imagen.
- GPU/acceleradores: Apple Neural Engine mediante `MLComputeUnits.cpuAndNeuralEngine`; no se contemplan GPU NVIDIA ni despliegue en vLLM, llama.cpp, Ollama o TGI, ya que el formato es CoreML.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuboAI/gemma-4-e4b-vision-compact-coreml | no disponible (~4B efectivos, no confirmado) | 2048 | CoreML `.mlmodelc` | Gemma Terms | Hugging Face |
| google/gemma-4-E4B-it (base) | no disponible (~4B efectivos, no confirmado) | no disponible | safetensors (presumible) | Gemma Terms | Hugging Face |
| Variante multifunción CoreML del mismo modelo | no disponible | 2048 | CoreML multifunction | Gemma Terms | Referenciada en la model card, sin enlace |

No se dispone de datos de rendimiento comparado con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingüe más allá de la del modelo base.
- Cuantización agresiva INT4 en los chunks intermedios: aunque se preservan los chunks sensibles en INT6, puede haber degradación de calidad frente al modelo original en tareas exigentes.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use, que incluyen obligaciones de atribución y cláusulas de uso aceptable; revisar antes de uso comercial.
- Dependencia exclusiva del ecosistema Apple: no ejecutable en GPU NVIDIA, Android ni servidores Linux convencionales.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Sesgos del modelo base no documentados en la información proporcionada.
- Modelo con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de robustez en producción.
- El rendimiento real depende de la especialización ANE en el primer arranque, que requiere espacio libre adicional en disco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuboAI/gemma-4-e4b-vision-compact-coreml
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
