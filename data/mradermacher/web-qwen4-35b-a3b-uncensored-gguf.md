# mradermacher/Web-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Web-Qwen4-35B-A3B-Uncensored es un modelo de lenguaje de tipo Mezcla de Expertos (MoE) derivado de la familia Qwen4, especializado en desarrollo web, frontend y generación de código para tecnologías como Three.js, WebGL y diseño de interfaces. Esta ficha corresponde concretamente a la versión cuantizada en formato GGUF publicada por mradermacher, que parte del modelo original de master-is-six. El modelo se presenta como una variante "uncensored" (sin censura) con post-entrenamiento mediante SFT y RL, orientada a usos creativos y técnicos sin las restricciones habituales de alineamiento.

La nomenclatura "35B-A3B" indica una arquitectura MoE con aproximadamente 35 mil millones de parámetros activos por token, aunque el recuento real de parámetros en los pesos safetensors asciende a 55.518.065.792 (unos 55,5 mil millones totales). El modelo soporta modalidad multimodal (incluye ficheros mmproj en el repositorio GGUF) y está etiquetado para inglés y chino. Su licencia Apache 2.0 facilita el uso comercial, y la disponibilidad de múltiples cuantizaciones estáticas (desde Q2_K hasta Q8_0) lo hace desplegable en un rango amplio de hardware.

La relevancia actual del modelo radica en su especialización vertical: no es un modelo generalista, sino afinado para tareas de desarrollo web y estética de interfaces, lo que lo convierte en una opción interesante para pipelines de generación de código frontend, prototipado visual y asistentes de diseño. La publicación de cuantizaciones GGUF por parte de mradermacher amplía su accesibilidad a entornos con llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de Expertos (MoE), transformer; etiquetas qwen4_moe, qwen4-35b-a3b |
| Parametros totales | 55.518.065.792 (≈55,5 mil millones, segun safetensors) |
| Parametros activos | ≈35 mil millones (denominacion 35B-A3B; no se detalla el reparto exacto por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de Mezcla de Expertos (MoE) dentro de la familia Qwen4, con un total de 55,5 mil millones de parámetros y una designación comercial de 35B-A3B que sugiere aproximadamente 35 mil millones de parámetros activos por token. La model card del repositorio cuantizado no detalla la composición exacta del dataset de entrenamiento, el número de tokens procesados ni la configuración de los expertos (número de expertos, top-k de enrutamiento, etc.). Las etiquetas indican un post-entrenamiento en dos fases: SFT (supervised fine-tuning) y RL (reinforcement learning), además de una referencia a "enhanced-reference" que sugiere un proceso de mejora sobre el modelo de referencia.

La variante "Uncensored" implica la eliminación o reducción de las capas de rechazo y alineamiento de seguridad habituales en modelos comerciales, lo que se traduce en una menor tendencia a declinar peticiones. El repositorio incluye ficheros mmproj (Q8_0 y f16), lo que confirma soporte multimodal, presumiblemente para entrada de imágenes. No se dispone de información sobre innovaciones técnicas específicas como decodificación especulativa o mecanismos de atención lineal en la documentación proporcionada.

## Capacidades

- Generación de código frontend y desarrollo web: etiquetado explícitamente para frontend, web-development, Three.js, WebGL y UI/UX.
- Generación de código general y asistencia técnica en tareas de programación.
- Capacidades multimodales: el repositorio incluye ficheros mmproj, lo que habilita entrada de imágenes junto con texto.
- Razonamiento estético y de diseño de interfaces (etiqueta aesthetic).
- Conversación multi-turno (etiqueta conversational).
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el post-entrenamiento con RL sugiere cierta capacidad de razonamiento.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Modo "uncensored": menor rechazo de peticiones, orientado a usos creativos y sin filtros restrictivos.

## Casos de uso

- Generación de componentes frontend en producción: el modelo puede producir código para interfaces web (React, HTML/CSS, componentes UI) integrándose en pipelines de revisión y CI/CD, gracias a su afinado específico en web-development.
- Prototipado de escenas 3D con Three.js y WebGL: adecuado para generar código de visualización 3D interactiva, shaders y configuraciones de renderizado en el navegador.
- Asistente de diseño de interfaces: puede proponer layouts, paletas y estructuras de UI/UX aprovechando la etiqueta aesthetic y su entrenamiento orientado a percepción visual.
- Análisis de capturas de pantalla o mockups: gracias al soporte multimodal (mmproj), puede recibir imágenes de diseños y generar código o descripciones a partir de ellas.
- Generación de código sin restricciones para investigación creativa: la variante uncensored permite explorar casos de uso artísticos o experimentales que otros modelos rechazarían.
- Despliegue local en entornos con recursos limitados: las cuantizaciones Q4_K_S y Q4_K_M (34,8-36,1 GB) permiten ejecución en estaciones de trabajo con GPU de 48 GB o configuraciones multi-GPU, y las Q2_K/Q3_K reducen el requisito a 25-30 GB.
- Atención al cliente técnica especializada: conversaciones multi-turno sobre dudas de desarrollo web, siempre que el contexto lo permita (longitud no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF más el overhead de contexto. Q2_K ≈ 25,3 GB; Q4_K_M ≈ 36,1 GB; Q8_0 ≈ 59,5 GB.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 y Q6_K; A100 40 GB, L40S o RTX 6000 Ada para Q4_K_M; configuraciones multi-GPU (2× RTX 4090 de 24 GB) para cuantizaciones Q4 y superiores.
- Cabe en consumer GPU: Q2_K y Q3_K_S podrían caber en una RTX 4090 (24 GB) solo con contexto muy reducido y offloading parcial a RAM; en la práctica se recomienda 2× RTX 4090 o GPUs de 48 GB para Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (endpoints_compatible según metadatos). Para el modelo base en transformers, vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles; dependerán de la cuantización, el hardware y el número de tokens de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored (esta ficha) | 55,5B totales / ≈35B activos | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en web/frontend, multimodal, uncensored |
| Qwen2.5-Coder-32B | 32,5B densos | 128K (tipico) | Apache 2.0 | safetensors, GGUF | Referencia en generacion de codigo, sin enfoque multimodal ni uncensored |
| DeepSeek-Coder-V2-Lite | 16B totales / 2,4B activos (MoE) | 128K | DeepSeek License | safetensors, GGUF | MoE de codigo, menor tamano y contexto documentado |
| Codestral-22B | 22B densos | 32K | MNPL (no comercial) | safetensors | Codigo multilingue, licencia restrictiva para uso comercial |

Nota: los datos de los modelos comparativos son orientativos y pueden variar según la versión; no se dispone de benchmarks del modelo de esta ficha para una comparación cuantitativa.

## Limitaciones y advertencias

- La variante "uncensored" elimina filtros de seguridad, lo que incrementa el riesgo de generar contenido inapropiado, sesgado o dañino; no es apta para aplicaciones orientadas al público sin moderación adicional.
- Riesgo de alucinación inherente a los modelos de lenguaje; mayor en tareas de código donde puede inventar APIs o funciones inexistentes.
- Idiomas limitados a inglés y chino según los metadatos; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no disponible; planificar el despliegue sin asumir ventanas largas.
- Aunque la licencia es Apache 2.0, el modelo base y el proceso de entrenamiento del autor original pueden imponer condiciones adicionales no reflejadas en el repositorio cuantizado; conviene revisar la model card del modelo base.
- El tamaño del repositorio (406,9 GB) y el número reducido de descargas (2.110) y likes (0) sugieren un modelo de nicho con validación comunitaria escasa.
- No hay benchmarks publicados, por lo que el rendimiento real frente a alternativas establecidas no está verificado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Web-Qwen4-35B-A3B-Uncensored-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Web-Qwen4-35B-A3B-Uncensored-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
