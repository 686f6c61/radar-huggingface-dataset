# mradermacher/Qwen3.6-35B-A3B-StyleTune-Partial-Abliterated-Uncensored-GGUF

## Resumen

Qwen3.6-35B-A3B-StyleTune-Partial-Abliterated-Uncensored-GGUF es una cuantización estática en formato GGUF del modelo base LeVraiCNL/Qwen3.6-35B-A3B-StyleTune-Partial-Abliterated-Uncensored, publicada por mradermacher. Se trata de un modelo derivado de la familia Qwen 3.6 con arquitectura MoE (etiqueta qwen3_5_moe), afinado en estilo y sometido a un proceso de "abliteration" parcial para reducir los rechazos de contenido, orientado a usos conversacionales sin las restricciones habituales de alineamiento.

El modelo cuenta con 34.660.610.688 parámetros totales (aproximadamente 34,7 mil millones) y la nomenclatura "A3B" sugiere unos 3 mil millones de parámetros activos por token, aunque este dato no está confirmado en la información disponible. El repositorio GGUF ocupa 237,1 GB e incluye 11 cuantizaciones distintas, desde Q2_K (13,0 GB) hasta Q8_0 (37,0 GB), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo hasta servidores con múltiples aceleradores.

La relevancia del modelo radica en su combinación de tamaño moderado con arquitectura de mezcla de expertos, lo que reduce el coste computacional en inferencia frente a un denso equivalente, y en su carácter "uncensored", que lo hace atractivo para investigación sobre alineamiento, generación creativa sin filtros y experimentación con modelos abliterados. La licencia Apache 2.0 facilita su uso comercial, aunque el carácter experimental y la falta de benchmarks publicados exigen precaución en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta qwen3_5_moe) |
| Parametros totales | 34.660.610.688 (34,7 B) |
| Parametros activos | aproximadamente 3 B (inferido de "A3B", no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |
| Tamano del repo | 237,1 GB |
| Descargas | 2.295 |
| Fecha de creacion | 27 de noviembre de 2026 |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura transformer con mezcla de expertos (MoE), según la etiqueta qwen3_5_moe y la nomenclatura "35B-A3B", que indica aproximadamente 35 mil millones de parámetros totales y unos 3 mil millones activos por token. Esta configuración permite un coste de inferencia cercano al de un modelo denso de 3 B mientras se mantiene la capacidad representacional de un modelo de 35 B. No se dispone de información detallada sobre el número de expertos, el mecanismo de enrutamiento ni la dimensión de las capas.

El modelo base LeVraiCNL/Qwen3.6-35B-A3B-StyleTune-Partial-Abliterated-Uncensored combina un afinado de estilo (StyleTune) con una abliteración parcial, técnica que modifica los pesos para eliminar direcciones de activación asociadas a rechazos de contenido sin eliminar por completo la capacidad de negativa. No se han publicado detalles sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de los datos ni si se emplearon técnicas de RLHF o DPO. La cuantización realizada por mradermacher es estática (quantize_version 2, output_tensor_quantised 1), con variantes imatrix disponibles en un repositorio separado.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento general y respuesta a instrucciones, heredado del modelo base Qwen 3.6.
- Generación de código y matemáticas (capacidad esperable por la familia base, no verificada en benchmarks).
- Modo "uncensored": menor probabilidad de rechazo ante peticiones sensibles o controvertidas gracias a la abliteración parcial.
- Afinado de estilo (StyleTune): respuestas con un registro estilístico ajustado, aunque no se detalla la naturaleza exacta del estilo.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) para despliegue como servicio.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: limitadas al inglés según la model card.
- Visión y audio: no disponible.

## Casos de uso

- Generación creativa sin filtros: el modelo puede emplearse para escritura de ficción, guiones o narrativa que aborde temas sensibles sin los rechazos típicos de modelos alineados, gracias a la abliteración parcial.
- Investigación sobre alineamiento y seguridad: permite estudiar el comportamiento de modelos abliterados frente a modelos alineados, comparando tasas de rechazo y calidad de respuesta en dominios controvertidos.
- Asistente conversacional en inglés: su naturaleza conversacional y su ventana de contexto (no especificada) lo hacen adecuado para chatbots multi-turno en entornos donde no se requieran filtros estrictos.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (20,0 GB) y Q4_K_M (21,3 GB) permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM, como la RTX 4090, mediante llama.cpp u Ollama.
- Prototipado rápido de aplicaciones LLM: la disponibilidad de 11 cuantizaciones facilita ajustar el equilibrio entre calidad y requisitos de memoria según el entorno de desarrollo.
- Experimentación con arquitecturas MoE: el modelo sirve como banco de pruebas para estudiar el rendimiento de mezclas de expertos en tareas de generación de texto, dado su tamaño manejable.
- Generación de código en pipelines internos: si se confirma la capacidad de código del modelo base, podría integrarse en herramientas de asistencia a la programación en entornos donde la censura de contenido sea un obstáculo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~13 GB, Q3_K_S ~15,3 GB, Q3_K_M ~16,9 GB, Q3_K_L ~18,2 GB, IQ4_XS ~19,0 GB, Q4_K_S ~20,0 GB, Q4_K_M ~21,3 GB, Q5_K_S ~24,1 GB, Q5_K_M ~24,8 GB, Q6_K ~28,6 GB, Q8_0 ~37,0 GB.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4 y Q5; A100 40 GB o H100 para Q6_K y Q8_0; configuraciones multi-GPU para Q8_0 con contexto largo.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_S y Q4_K_M en GPUs de 24 GB; Q3 y Q2 en GPUs de 16 GB o menos.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput: no disponibles. Al tratarse de un MoE con aproximadamente 3 B de parámetros activos, se espera un throughput superior al de un denso de 35 B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-StyleTune-Partial-Abliterated-Uncensored (GGUF) | 34,7 B (≈3 B activos) | no disponible | Apache 2.0 | GGUF | Objeto de esta ficha; abliterado parcial |
| Modelo base LeVraiCNL/Qwen3.6-35B-A3B-StyleTune-Partial-Abliterated-Uncensored | 34,7 B | no disponible | Apache 2.0 | safetensors | Versión sin cuantizar del mismo modelo |
| Qwen3-30B-A3B (referencia de familia) | ≈30 B (≈3 B activos) | no disponible | Apache 2.0 | safetensors, GGUF | Modelo MoE original de la familia Qwen, sin abliterar |
| Modelos densos de ~30-35 B (p. ej. variantes Qwen) | ≈30-35 B | no disponible | variable | variable | Mayor coste de inferencia al no ser MoE |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas alternativas.

## Limitaciones y advertencias

- La abliteración parcial puede degradar capacidades generales del modelo, especialmente en tareas que requieren matices de seguridad o negativas razonadas.
- Riesgo elevado de generar contenido sensible, ofensivo o inapropiado; no apto para aplicaciones orientadas al público general sin capas de moderación adicionales.
- El modelo solo declara soporte de inglés; el rendimiento en castellano no está verificado y probablemente sea inferior.
- No hay benchmarks publicados que permitan evaluar la calidad real frente al modelo base ni frente a alternativas.
- La longitud de contexto no está especificada; no se debe asumir una ventana concreta sin verificarla.
- El carácter experimental (etiqueta experimental) desaconseja su uso en producción crítica sin validación exhaustiva.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterado puede conllevar riesgos reputacionales y de cumplimiento según el sector.
- El repositorio ocupa 237,1 GB; la descarga completa de todas las cuantizaciones no es necesaria, pero conviene seleccionar solo la variante requerida.
- No se confirma soporte de tool calling ni de agentes; verificar antes de integrarlo en pipelines que dependan de estas capacidades.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.6-35B-A3B-StyleTune-Partial-Abliterated-Uncensored-GGUF
- Modelo base: https://huggingface.co/LeVraiCNL/Qwen3.6-35B-A3B-StyleTune-Partial-Abliterated-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen3.6-35B-A3B-StyleTune-Partial-Abliterated-Uncensored-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Qwen3.6-35B-A3B-StyleTune-Partial-Abliterated-Uncensored-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Análisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
