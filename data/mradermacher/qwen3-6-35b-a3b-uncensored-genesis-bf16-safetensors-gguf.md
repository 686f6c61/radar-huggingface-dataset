# mradermacher/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors-GGUF

## Resumen
Qwen3.6-35B-A3B-Uncensored-Genesis es un modelo de lenguaje de tipo MoE (mixture of experts) con 35.505.251.456 parametros totales, derivado de una variante "uncensored" de la familia Qwen 3.6 (35B totales, 3B activos). Lo publica el usuario LuffyTheFox a partir de un modelo base con pesos en BF16 y safetensors, y mradermacher distribuye las cuantizaciones GGUF estaticas en este repositorio. El modelo esta orientado a usos conversacionales, roleplay, generacion de codigo, agentes y tareas multimodales con vision.

La relevancia de esta publicacion es practica: ofrece una via de despliegue en local y en servidores modestos gracias a que solo estan activos unos 3.000 millones de parametros por token (segun la nomenclatura A3B), con cuantizaciones que van de 13,4 GB (Q2_K) a 37,9 GB (Q8_0), ademas de complementos multimodales mmproj. Es un modelo "uncensored", es decir, sin las capas de rechazo tipicas de los modelos alineados, algo relevante para estudios de robustez, generacion creativa o roleplay, pero con implicaciones legales y eticas que deben tenerse en cuenta.

El respositorio fue creado el 26 de diciembre de 2026, cuenta con 2.754 descargas y 1 like, y contiene pesos en formato GGUF junto con metadatos de transformers (biblioteca declarada: transformers). La arquitectura y el entrenamiento detallados del modelo base no se documentan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | No disponible (denominacion "A3B" sugiere ~3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | apache-2.0-with-hauhaucs-attribution (campo license: other) |
| Formato de pesos | GGUF (original base en safetensors BF16) |

## Arquitectura y entrenamiento
El modelo es un transformer de tipo MoE con 35.505.251.456 parametros totales. La nomenclatura "35B-A3B" indica que, aunque el modelo almacena ~35.000 millones de parametros, solo una fraccion (del orden de 3.000 millones) se activa por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Los tags del repositorio mencionan componentes multimodales (vision, mmproj), "mtp" (multi-token prediction, presumiblemente) y "moe".

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas mas alla de lo indicado. Se trata, segun la model card, de cuantizaciones estaticas del modelo base LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors, por lo que el entrenamiento corresponde al del modelo base, no documentado en la informacion disponible. El calificativo "Uncensored" indica que se ha retirado o reducido el entrenamiento de rechazo habitual, pero no se especifica el metodo.

## Capacidades
- Generacion de texto y conversacion multi-turno.
- Razonamiento y resolucion de tareas de codigo (tags: coding, agentic).
- Soporte de agentes y razonamiento en varios pasos (tag: agentic).
- Capacidades multimodales con vision (tags: multimodal, vision; archivos mmproj de 0,7 y 1,0 GB).
- Roleplay y conversacion abierta (tags: roleplay, rp, conversational).
- Multilingue, con soporte declarado para ingles, chino y otros idiomas.
- Modo "uncensored": respuestas sin filtros de rechazo, orientado a usos creativos y de investigacion.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso
- Roleplay y generacion creativa sin restricciones: el modelo esta explicitamente orientado a roleplay (tags rp, roleplay) y al no aplicar rechazos automaticos permite narrativas complejas y personajes con dialogos mas libres, siempre que se cumplan los requisitos legales y eticos.
- Investigacion sobre robustez y sesgos: al ser una variante "uncensored", permite estudiar como los modelos alineados cambian su comportamiento frente a variantes sin filtro, y evaluar riesgos de generacion de contenido danino en un entorno controlado.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (21,8 GB) o Q4_K_S (20,5 GB) caben en GPU de 24 GB (RTX 4090) o en Mac con memoria unificada, y permiten ejecutar un MoE de 35B con coste reducido por activar solo ~3B parametros.
- Asistente de codigo en local: el modelo incluye etiquetas de programacion y agentic; con las cuantizaciones Q6_K/Q8_0 puede integrarse en editores o pipelines de CI/CD para autocompletado, revision y generacion de pruebas, evitando enviar codigo propietario a la nube.
- Analisis de imagenes en procesos internos: los archivos mmproj habilitan entrada visual, por lo que puede usarse para describir capturas, extraer texto de imagenes o asistir en tareas de documentacion tecnica en local.
- Chatbot conversacional multilingue para prototipos: el soporte de ingles, chino y otros idiomas permite prototipar asistentes multi-turno en entornos de desarrollo sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye un amplio rango de cuantizaciones (Q2_K a Q8_0), por lo que sirve para estudiar el impacto de la cuantizacion en calidad y latencia en un MoE de ~35B parametros.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia segun cuantizacion GGUF (y complemento mmproj de 0,7-1,0 GB si se usa vision):
  - Q2_K: ~13,4 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~15,7 / 17,3 / 18,7 GB
  - IQ4_XS: ~19,5 GB
  - Q4_K_S / Q4_K_M: ~20,5 / 21,8 GB
  - Q5_K_S / Q5_K_M: ~24,7 / 25,5 GB
  - Q6_K: ~29,3 GB
  - Q8_0: ~37,9 GB
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 y FP16; RTX 4090 (24 GB) para Q4_K_M con margen ajustado; GPUs de 16 GB solo con Q2_K/Q3_K_S y contexto reducido.
- Cabe en consumer GPU: si, en RTX 4090 (Q4_K_M), RTX 3090/4080 (Q4_K_S/IQ4_XS con contexto limitado); en GPUs de 12-16 GB solo cuantizaciones bajas (Q2_K/Q3_K_S) con perdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio para GGUF; vLLM y transformers para el modelo base BF16 en safetensors; TGI no disponible en la informacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el tag MoE (A3B) sugiere un coste por token inferior al de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares
No se dispone de datos de rendimiento publicados para este modelo en la informacion proporcionada, por lo que la comparativa se limita a metadatos estructurales.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Uncensored-Genesis (GGUF) | 35.505.251.456 | ~3B (segun nomenclatura) | No disponible | apache-2.0-with-hauhaucs-attribution | GGUF en HF, base BF16 en HF |
| Modelo base LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors | No disponible | No disponible | No disponible | No disponible | safetensors BF16 en HF |
| Qwen3-30B-A3B (familia Qwen 3, referencia generica) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Apache 2.0 (segun familia Qwen 3) | Descargable en HF |

No se dispone de comparativas de rendimiento (benchmarks) ni de otros modelos equivalentes verificados en la informacion proporcionada.

## Limitaciones y advertencias
- Es un modelo "uncensored": no aplica filtros de rechazo, lo que eleva el riesgo de generar contenido danino, ilegal o sesgado. Su uso en produccion exige moderacion y politicas claras.
- Riesgo de alucinacion: no hay datos de evaluacion de fidelidad; al ser un MoE derivado de un modelo base no documentado, el riesgo es el habitual en modelos de esta clase y debe mitigarse con verificacion.
- Limitaciones de contexto: no se especifica la longitud de contexto, por lo que no se garantiza un rendimiento fiable en ventanas muy largas.
- Idioma: el soporte declarado es ingles, chino y multilingue, sin detalle de calidad por idioma; el espanol no se declara explicitamente.
- Licencia: la licencia es "apache-2.0-with-hauhaucs-attribution" (campo license: other), con un link a LICENSE en la model card. Debe revisarse antes de uso comercial, ya que las condiciones de atribucion de "hauhaucs" no estan detalladas en la informacion proporcionada.
- Validez del model card: la model card del cuantizador no documenta el entrenamiento, y los tags incluyen "qwen4" sin explicacion; conviene verificar el origen del modelo base.
- Tamano del repositorio: 244,7 GB, lo que implica un coste de almacenamiento y descarga considerable.
- Al ser cuantizaciones estaticas, las variantes Q2_K/Q3_K tienen perdida de calidad apreciable; se recomienda Q4_K_M o superior para uso exigente.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors-GGUF
- Modelo base (safetensors BF16): https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors-i1-GGUF
- Vista general de cuantizaciones: https://hf.tst.eu/model#Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors-GGUF
- FAQ / peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Licencia: enlace "LICENSE" en la model card del repositorio (destino no disponible en la informacion proporcionada).
