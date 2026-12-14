# mradermacher/Manina-4B-HD-1.1-i1-GGUF

## Resumen

Manina-4B-HD-1.1-i1-GGUF es la cuantización en formato GGUF, generada con calibración imatrix, del modelo multimodal Manina-4B-HD-1.1 de Manina AI. Se trata de un modelo de visión y lenguaje (vision-language) de aproximadamente 4.326 millones de parámetros, orientado específicamente a tareas de GUI grounding, agentes móviles y computer-use: es decir, localizar elementos de interfaz en capturas de pantalla y razonar sobre ellas para automatizar interacciones con aplicaciones.

El modelo base está construido sobre la familia Qwen3.5, según las etiquetas de la model card, y se evalúa en el conjunto de referencia ScreenSpot-v2, el benchmark habitual para grounding de interfaces. La relevancia de esta publicación radica en que permite ejecutar localmente un modelo de computer-use de 4B en hardware de consumo mediante llama.cpp y derivados, sin depender de APIs externas, lo que facilita prototipar agentes de automatización de escritorio o móvil en entornos controlados.

La cuantización la firma mradermacher, un publicador habitual de GGUF, y ofrece un abanico amplio de niveles (desde IQ1_S de 1,7 GB hasta Q6_K de 3,7 GB), además de un fichero imatrix para generar cuantizaciones propias. La licencia es específica del proyecto (manina-research-1.0), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en Qwen3.5 (detalles internos no disponibles) |
| Parametros totales | 4.326.350.848 (~4,33B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_M, IQ3_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_0, IQ4_XS, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; versiones estáticas en el repo Manina-4B-HD-1.1-GGUF |
| Idiomas soportados | Inglés (según la model card: `language: en`) |
| Licencia | manina-research-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (cuantizado); el modelo base está en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

No se han publicado en la información disponible los detalles de arquitectura interna del modelo base Manina-4B-HD-1.1 más allá de su pertenencia a la familia Qwen3.5 y su naturaleza vision-language. La model card únicamente indica que es un modelo multimodal con capacidades de GUI grounding y computer-use, evaluado en ScreenSpot-v2, y que el repositorio cuantizado incluye ficheros `mmproj` (proyección multimodal) en el repositorio estático, lo que confirma que el modelo procesa imágenes junto con texto.

Respecto al entrenamiento, no se dispone de datos sobre número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas concretas. La cuantización i1 de mradermacher emplea una matriz de importancia (imatrix) generada por el propio publicador para reducir el impacto en perplejidad de las cuantizaciones agresivas; la model card referencia el gráfico comparativo de ikawrakow sobre calidad de cuantizaciones y las notas de Artefact2 sobre el tema, pero no aporta métricas específicas de este modelo.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational`).
- Comprensión de imágenes y visión-language: procesamiento de capturas de pantalla y elementos visuales de interfaz.
- GUI grounding: localización de elementos de interfaz (botones, campos, iconos) a partir de instrucciones en lenguaje natural, con ScreenSpot-v2 como benchmark de referencia.
- Soporte para agentes móviles y computer-use: razonamiento orientado a la automatización de interacciones en pantallas.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con el ecosistema transformers.
- Capacidades de tool calling, agentes multi-paso, matemáticas o lenguajes de programación: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de tareas repetitivas de escritorio: el modelo puede recibir una captura de pantalla y una instrucción ("pulsa el botón de guardar") y devolver la coordenada del elemento objetivo, integrándose en un bucle de agente que ejecuta clics mediante librerías como pyautogui. Es adecuado por su especialización en GUI grounding y su tamaño reducido.
- Agentes móviles de bajo coste: con una cuantización Q4_K_M (3,0 GB) puede ejecutarse en un portátil o incluso en dispositivos con GPU integrada, lo que permite prototipar asistentes que navegan por aplicaciones móviles sin enviar capturas a servicios en la nube.
- Testing automatizado de interfaces: dado un flujo de usuario, el modelo identifica los elementos necesarios en cada pantalla para generar scripts de prueba de UI, reduciendo el mantenimiento de selectores frágiles.
- Asistencia a personas con dificultades de accesibilidad: interpretación de pantallas para localizar controles a partir de descripciones habladas o escritas, ejecutándose en local para preservar la privacidad de las capturas.
- Automatización de procesos RPA en entornos aislados: en organizaciones que no pueden enviar capturas a APIs externas, una cuantización GGUF permite desplegar el modelo en un servidor interno con llama.cpp o Ollama.
- Investigación en computer-use: como modelo de 4B fácil de cuantizar y ejecutar, sirve de base para experimentos de grounding y comparación con modelos mayores, con la ventaja de que el repositorio incluye el fichero imatrix para reproducir o ajustar cuantizaciones.
- Generación de descripciones de pantallas para indexación o auditoría: el modelo puede describir el contenido de una captura, útil en sistemas de registro de actividad o soporte remoto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona ScreenSpot-v2 como etiqueta y referencia, pero no incluye cifras de precisión ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,7 GB (IQ1_S) y 3,7 GB (Q6_K) solo para los pesos; hay que sumar el fichero mmproj de visión y el espacio de contexto KV, por lo que en la práctica se recomienda al menos 4-5 GB para cuantizaciones Q4 y 6-8 GB para Q6_K.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente para cuantizaciones Q4/Q5; para Q6_K y contextos largos, RTX 4080/4090 o GPUs de datacenter (A10, L4, A100) ofrecen margen sobrado.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas con 6 GB o más usando cuantizaciones Q4_K_M o inferiores; las cuantizaciones IQ1/IQ2 permiten incluso GPUs de 4 GB, con pérdida de calidad notable.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, koboldcpp y servidores compatibles con GGUF; para el modelo base sin cuantizar, transformers con vLLM o TGI si el soporte de la arquitectura Qwen3.5 está disponible. Los ficheros mmproj necesarios para la parte de visión están en el repositorio estático Manina-4B-HD-1.1-GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia estructural, se puede señalar lo siguiente:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Manina-4B-HD-1.1 (GGUF i1) | ~4,33B | no disponible | GUI grounding / computer-use, vision-language | manina-research-1.0 | Hugging Face (mradermacher) |
| Alternativas de computer-use de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: manina-research-1.0 no es una licencia open source estándar; antes de usar el modelo en producción o con fines comerciales hay que revisar el fichero LICENSE del modelo base, ya que puede imponer condiciones específicas de atribución o uso.
- Idioma: la model card solo declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto: no se ha publicado la longitud de contexto, lo que impide planificar conversaciones o capturas múltiples con seguridad.
- Cuantizaciones agresivas: las variantes IQ1/IQ2 (1,7-2,0 GB) están marcadas por el propio publicador como "for the desperate" o "very low quality"; en tareas de grounding, donde la precisión de coordenadas es crítica, la degradación puede ser especialmente sensible.
- Riesgo de alucinación: como todo modelo de visión-lenguaje, puede inventar elementos de interfaz inexistentes o devolver coordenadas erróneas; en automatización real conviene validar cada acción.
- Visión: los ficheros mmproj no están en este repositorio sino en el estático; un despliegue que olvide incluirlos perderá la capacidad multimodal.
- Sesgos: no hay información publicada sobre sesgos del modelo base.
- Producción: no hay benchmarks ni datos de latencia publicados, por lo que cualquier decisión de despliegue debería ir precedida de una evaluación propia en el dominio objetivo.

## Enlaces

- Repositorio Hugging Face (cuantización i1): https://huggingface.co/mradermacher/Manina-4B-HD-1.1-i1-GGUF
- Repositorio de cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Manina-4B-HD-1.1-GGUF
- Modelo base: https://huggingface.co/manina-ai/Manina-4B-HD-1.1
- Página de resumen del publicador: https://hf.tst.eu/model#Manina-4B-HD-1.1-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Artículo arXiv referenciado en las etiquetas: arxiv:2612.00985 (no se ha podido verificar el contenido en la información disponible)
