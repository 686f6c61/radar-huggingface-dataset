# mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-GGUF

## Resumen

ComputerUse-Qwen3.5-9B-Uncensored es un modelo multimodal de 8.950 millones de parámetros (8,95 B) derivado de la familia Qwen 3.5 y afinado específicamente para tareas de *computer use* y *GUI grounding*, es decir, la interpretación de capturas de pantalla y la localización de elementos de interfaz para automatizar interacciones con aplicaciones de escritorio y web. El modelo original fue publicado por el usuario master-is-six y esta ficha documenta la versión cuantizada en formato GGUF elaborada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

La relevancia de esta variante radica en tres factores: por un lado, incorpora modificaciones de alineación orientadas a eliminar los rechazos de contenido (*abliterated*/*uncensored*), lo que la hace útil para entornos donde se requiere que el modelo no se niegue a ejecutar acciones; por otro, incluye técnicas declaradas en sus etiquetas como *nsp-moe*, *geocoord-loss* y *spectral-heretic*, que apuntan a mejoras en la localización espacial de coordenadas sobre pantalla y a un ajuste fino de la distribución de pesos. Finalmente, su licencia Apache 2.0 y su reducido tamaño lo convierten en una opción atractiva para prototipado de agentes de automatización de escritorio en local.

No obstante, conviene subrayar que la información pública disponible es muy limitada: no se detallan la longitud de contexto, el número de tokens de entrenamiento ni resultados de benchmarks, y la model card del cuantizador se limita a listar los ficheros GGUF generados. Esta ficha refleja únicamente lo que puede verificarse en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen 3.5 (etiquetas del autor: nsp-moe, geocoord-loss, spectral-heretic); detalles no disponibles |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (las etiquetas mencionan nsp-moe, pero no se especifica el número de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | en, zh (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base se distribuye en safetensors |
| Tamano del repo | 83,5 GB (incluye todas las cuantizaciones) |

## Arquitectura y entrenamiento

La información disponible no permite detallar la arquitectura interna más allá de lo que indican las etiquetas del autor: se trata de una variante de Qwen 3.5 de 9 B con capacidades multimodales (visión, dado que incluye ficheros mmproj para el codificador visual) y orientada a *computer use*. Las etiquetas *nsp-moe*, *geocoord-loss* y *spectral-heretic* sugieren, respectivamente, algún esquema de mezcla de expertos, una función de pérdida específica para coordenadas geográficas/espaciales sobre pantalla y una técnica de modificación espectral de pesos para eliminar comportamientos de rechazo. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

El proceso de cuantización lo realiza mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1, convert_type hf), generando cuantizaciones estáticas K-quants e IQ-quants. Adicionalmente, el autor ofrece cuantizaciones ponderadas/imatrix en un repositorio separado (sufijo -i1-GGUF), que suelen ofrecer mejor relación calidad/tamaño que las estáticas equivalentes.

## Capacidades

- Generación de texto y razonamiento general, heredadas de la base Qwen 3.5.
- Comprensión de imágenes y capturas de pantalla (multimodal, con ficheros mmproj).
- *GUI grounding*: localización de elementos de interfaz y predicción de coordenadas sobre pantalla (etiqueta geocoord-loss y dataset screenspot-v2).
- Automatización de interacción con interfaces: clics, escritura y navegación (etiqueta cli-anything / computer-use).
- Comportamiento *uncensored*/*abliterated*: el modelo está modificado para reducir rechazos ante peticiones que un modelo alineado estándar rechazaría.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente multi-paso: plausible por su orientación a computer use, pero no documentadas.
- Capacidades multilingües: limitadas a inglés y chino según la model card.

## Casos de uso

- Automatización de pruebas de interfaz de usuario: el modelo puede recibir capturas de pantalla de una aplicación y devolver las coordenadas del elemento a pulsar, integrándose en pipelines de QA para generar pruebas end-to-end sin selectores frágiles.
- Agentes de escritorio para tareas repetitivas: dado su enfoque en computer use, puede emplearse para rellenar formularios, navegar por menús o extraer datos de aplicaciones legacy que no exponen API.
- Asistente de accesibilidad: interpretar la pantalla y guiar a un usuario con discapacidad visual mediante descripciones y sugerencias de acción sobre los elementos visibles.
- Automatización de back-office: procesar capturas de sistemas ERP o CRM y ejecutar acciones (introducir datos, cambiar estados) en flujos donde la integración por API no está disponible.
- Investigación en alineación y seguridad: al ser una variante *abliterated*, sirve para estudiar el comportamiento de modelos sin rechazos y comparar su tasa de cumplimiento frente a la base alineada.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M (~5,8 GB) puede ejecutarse en GPU de consumo para prototipado de agentes sin depender de servicios en la nube, lo que resulta útil cuando los datos de pantalla son sensibles.
- Generación de scripts de automatización: a partir de una captura, el modelo puede proponer secuencias de acciones o scripts de automatización (por ejemplo, con PyAutoGUI) que el desarrollador revisa y ejecuta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo principal, sin contar el codificador visual ni el contexto KV):
  - Q2_K: ~4,0 GB
  - Q3_K_M: ~4,8 GB
  - Q4_K_S / Q4_K_M: ~5,5-5,8 GB (recomendadas para uso general)
  - Q5_K_M: ~6,6 GB
  - Q6_K: ~7,5 GB
  - Q8_0: ~9,6 GB
  - f16: ~18,0 GB
- Codificador visual (mmproj): +0,7 GB (Q8_0) o +1,0 GB (f16).
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M/Q5_K_M con margen de contexto; RTX 4090 24 GB para Q6_K/Q8_0 con contexto amplio; A100/H100 solo necesarias si se busca alto throughput con batching.
- Cabe en GPU de consumo: sí, desde GPUs de 8 GB con Q3_K_M o Q4_K_S (con contexto reducido) hasta 16-24 GB para cuantizaciones altas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con la API de OpenAI (la etiqueta endpoints_compatible lo indica); vLLM y TGI no están confirmados para GGUF multimodal en esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| ComputerUse-Qwen3.5-9B-Uncensored (esta ficha) | 8,95 B | no disponible | sí (visión) | Apache 2.0 | Especializado en GUI grounding, variante uncensored |
| Qwen2.5-VL-7B-Instruct | 7 B aprox. | 32k (aprox.) | sí | Apache 2.0 | Referencia generalista multimodal de Alibaba; no especializado en computer use |
| UI-TARS-7B | 7 B aprox. | no disponible | sí | Apache 2.0 (según versión) | Modelo de agente GUI de ByteDance; orientado a computer use |
| ShowUI / OS-Atlas (variantes 7B) | 7 B aprox. | no disponible | sí | variable | Modelos de grounding de UI; comparables en tarea |

Nota: los datos de los modelos comparativos provienen de conocimiento general y no de la información proporcionada; se incluyen como referencia orientativa y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- La información pública es escasa: no hay datos de benchmarks, contexto, dataset de entrenamiento ni evaluación de seguridad, lo que dificulta una evaluación rigurosa antes de usarlo en producción.
- Al ser una variante *abliterated*/*uncensored*, el modelo puede generar contenido que modelos alineados rechazarían; no es adecuado para aplicaciones de cara al público sin una capa adicional de moderación.
- Riesgo de alucinación en la predicción de coordenadas: el *grounding* sobre pantalla puede fallar en interfaces densas, con escalado de pantalla distinto al de entrenamiento o con elementos dinámicos.
- Idiomas limitados a inglés y chino según la model card; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus derivados pueden arrastrar obligaciones adicionales no documentadas; conviene revisar la ficha del modelo original (master-is-six/ComputerUse-Qwen3.5-9B-Uncensored).
- El repositorio ocupa 83,5 GB por incluir todas las cuantizaciones; descargar solo el fichero necesario.
- No se confirma soporte de tool calling ni de agentes multi-paso en la documentación; verificar empíricamente antes de integrarlo en pipelines de agentes.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; para tareas de grounding se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#ComputerUse-Qwen3.5-9B-Uncensored-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
