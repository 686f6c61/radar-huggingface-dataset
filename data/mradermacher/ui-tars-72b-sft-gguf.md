# mradermacher/UI-TARS-72B-SFT-GGUF

## Resumen

UI-TARS-72B-SFT-GGUF es la versión cuantizada en formato GGUF del modelo UI-TARS-72B-SFT desarrollado por ByteDance Seed. UI-TARS es un modelo multimodal especializado en la interacción con interfaces gráficas de usuario (GUI): recibe capturas de pantalla y texto, y produce acciones concretas sobre la interfaz (clics, escritura, desplazamiento, atajos de teclado). La cuantización la mantiene el usuario mradermacher, que publica los ficheros listos para su uso con llama.cpp y herramientas compatibles.

El modelo base cuenta con 72.706.203.648 parámetros (aproximadamente 72,7 mil millones), lo que lo sitúa en la gama alta de modelos abiertos. La versión SFT (supervised fine-tuning) ha sido ajustada de forma supervisada para tareas de control de GUI, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio GGUF ocupa 521,8 GB en total, sumando todas las variantes de cuantización disponibles.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 72B especializado en agentes de interfaz en hardware local mediante cuantizaciones de 2 a 8 bits, algo impensable con los pesos originales en precisión completa. Es una pieza clave para quienes construyen agentes de automatización de escritorio o web sin depender de APIs propietarias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base UI-TARS de ByteDance; detalles internos no disponibles en la información proporcionada) |
| Parámetros totales | 72.706.203.648 (≈72,7B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, más mmproj-fp16 (suplemento multimodal) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base UI-TARS-72B-SFT es un transformer multimodal entrenado por ByteDance Seed para la comprensión de pantallas y la generación de acciones de control de GUI. La información disponible no detalla la composición exacta del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron fases de RLHF o DPO; la variante SFT indica un ajuste supervisado sobre el modelo preentrenado. La versión aquí descrita es una cuantización estática (quantize_version 2, salida tensor-quantised) realizada con llama.cpp a partir de los pesos en formato Hugging Face.

La innovación principal del modelo reside en su enfoque de percepción-acción sobre interfaces: procesa la captura de pantalla junto con el historial de acciones y el objetivo del usuario para emitir la siguiente acción en un espacio de acciones estructurado. El repositorio incluye un fichero mmproj-fp16 de 1,5 GB que actúa como suplemento multimodal y es necesario para que llama.cpp pueda procesar las imágenes de entrada. Existe además una variante con cuantización ponderada/imatrix publicada por el mismo autor, orientada a preservar mejor la calidad en bits bajos.

## Capacidades

- Comprensión de capturas de pantalla de interfaces gráficas y extracción de elementos interactivos (botones, campos, menús).
- Generación de acciones de control de GUI: clics, doble clic, escritura de texto, pulsaciones de teclado, desplazamiento y arrastre.
- Ejecución de tareas multi-paso guiadas por un objetivo en lenguaje natural, manteniendo el estado de la interacción.
- Razonamiento visual sobre el estado de la pantalla para decidir la siguiente acción.
- Soporte de conversación multi-turno con historial de acciones previas.
- Capacidad multimodal nativa (texto + imagen) mediante el proyector mmproj incluido.
- No consta soporte explícito de tool calling ni function calling en la información disponible.
- Idiomas: únicamente inglés según la model card.

## Casos de uso

- Automatización de pruebas de interfaz: el modelo puede inspeccionar capturas de la aplicación bajo prueba y emitir acciones equivalentes a las de un usuario, generando scripts de prueba reproducibles a partir de un objetivo descrito en inglés.
- Agentes de escritorio para tareas repetitivas: con la cuantización Q4_K_M (47,5 GB) se puede desplegar en un servidor con GPU de 80 GB para automatizar flujos como rellenar formularios o exportar informes desde aplicaciones nativas.
- Asistencia a usuarios en aplicaciones empresariales: el modelo interpreta la pantalla y guía paso a paso al usuario o ejecuta la acción directamente, útil en herramientas internas con interfaces complejas.
- Automatización de navegación web: dado que procesa capturas de pantalla, puede operar sobre navegadores sin depender del DOM, lo que resulta útil en sitios con componentes dinámicos o canvas.
- Extracción estructurada de datos desde pantallas: combinando la percepción visual con la generación de texto, se pueden transcribir tablas o formularios visibles a formato estructurado.
- Investigación en agentes de GUI: al ser un modelo abierto con licencia Apache 2.0, sirve como base para experimentos de aprendizaje por refuerzo o evaluación de agentes sobre entornos de escritorio, sin las restricciones de una API propietaria.
- Despliegue en entornos aislados: las cuantizaciones Q2_K (29,9 GB) y Q3_K_S (34,6 GB) permiten ejecutar el modelo en máquinas sin conexión a internet, algo crítico en sectores regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: Q2_K ≈ 30 GB; Q3_K_S ≈ 35 GB; Q4_K_S ≈ 44 GB; Q4_K_M ≈ 48 GB; Q5_K_M ≈ 55 GB; Q6_K ≈ 64 GB; Q8_0 ≈ 77 GB. Hay que sumar el proyector multimodal mmproj-fp16 (1,5 GB) y el espacio para el contexto KV cache.
- GPU recomendadas: A100 80 GB o H100 80 GB para las cuantizaciones Q6_K y Q8_0; A100 40 GB o dos RTX 4090 en paralelo para Q4_K_M; una sola RTX 4090 (24 GB) no es suficiente para ninguna cuantización completa del modelo, ni siquiera Q2_K.
- En GPUs de consumo: no cabe en una RTX 4090 ni en una RTX 3090 de 24 GB. Sería necesario repartir el modelo entre varias GPU o usar memoria del sistema con llama.cpp (offloading parcial), con la penalización de velocidad correspondiente.
- Opciones de despliegue: llama.cpp y sus interfaces (llama-server, Ollama si se importa el GGUF, LM Studio, koboldcpp) son los entornos naturales para estos ficheros. vLLM y TGI no consumen GGUF de forma nativa, por lo que para esos motores habría que usar los pesos originales en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia cualitativa, las cuantizaciones Q4_K_S y Q4_K_M están marcadas por el autor como "fast, recommended" y Q8_0 como "fast, best quality".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato disponible |
|---|---|---|---|---|---|
| UI-TARS-72B-SFT (este) | ≈72,7B | no disponible | Agente de GUI multimodal | Apache 2.0 | GGUF (cuantizado), safetensors (base) |
| UI-TARS-72B-SFT original (ByteDance-Seed) | ≈72,7B | no disponible | Agente de GUI multimodal | Apache 2.0 | safetensors |
| Alternativas de agente de GUI de menor tamaño | no disponible | no disponible | Agente de GUI | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos competidores comparables, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación en la identificación de elementos de la interfaz: puede emitir coordenadas o acciones sobre elementos que no existen o han cambiado de posición.
- Sensibilidad a cambios de resolución, tema visual o idioma de la interfaz: al depender de capturas de pantalla, variaciones en el renderizado pueden degradar la precisión.
- Las cuantizaciones de 2 y 3 bits (Q2_K, Q3_K_S, Q3_K_M) pueden degradar notablemente la calidad; el propio autor marca Q3_K_M como "lower quality".
- El repositorio completo ocupa 521,8 GB, lo que exige planificación de almacenamiento y ancho de banda en la descarga.
- No consta soporte de tool calling ni de function calling, lo que limita su integración en pipelines de agentes basados en herramientas.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base es de ByteDance y conviene revisar los términos del modelo original por si hubiera condiciones adicionales no reflejadas en la model card.
- La fecha de actualización del repositorio (2026-12-12) es posterior a la de creación (2025-04-05); conviene verificar que los ficheros descargados corresponden a la versión esperada.
- No se han publicado métricas de latencia ni de throughput, por lo que el dimensionamiento en producción debe validarse empíricamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/UI-TARS-72B-SFT-GGUF
- Modelo base: https://huggingface.co/ByteDance-Seed/UI-TARS-72B-SFT
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/UI-TARS-72B-SFT-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#UI-TARS-72B-SFT-GGUF
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
