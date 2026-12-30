# mradermacher/Hasth-Fast-Computer-Use-AI-GGUF

## Resumen
Hasth-Fast-Computer-Use-AI-GGUF es la publicación de cuantizaciones en formato GGUF creada por mradermacher a partir del modelo base shashwatai/Hasth-Fast-Computer-Use-AI, un vision-language model orientado a computer use: interpretación de capturas de pantalla (GUI grounding) y resolución de tareas sobre escritorios Windows. El repositorio proporciona variantes cuantizadas estáticas más los suplementos multimodales mmproj (f16 y Q8_0) necesarios para procesar imágenes junto con el texto.

El modelo base declara unos 4.205.751.296 parámetros de pesos completos según los metadatos del Hub, está etiquetado como basado en Qwen3.5 y soporta únicamente inglés. La relevancia de esta publicación es práctica: permite ejecutar el modelo en entornos locales con llama.cpp o derivados (Ollama, LM Studio) mediante cuantizaciones de 2 a 8 bits, reduciendo el requisito de memoria respecto al modelo original en precisión completa. La licencia MIT del modelo base facilita su integración en flujos de automatización de escritorio.

La ficha se centra en lo que puede verificarse en la información disponible; los detalles de arquitectura interna, datos de entrenamiento y benchmarks no están documentados en la model card de esta cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Qwen3.5 (detalle de bloques no disponible) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS; mmproj en f16 y Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (con archivos mmproj separados para la torre visual) |

## Arquitectura y entrenamiento
El modelo base se presenta como un vision-language model con capacidad de GUI grounding y "grid-zoom" para localizar elementos en pantallas de Windows, construido sobre la familia Qwen3.5 según las etiquetas del repositorio. La model card disponible no detalla el número de capas, la dimensión oculta, el tipo de atención ni el tamaño de la torre visual; tampoco indica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO.

La publicación de mradermacher es un proceso de cuantización estática en formato GGUF a partir del modelo original en transformers, con conversión hf y cuantización de tensores de salida. No se han publicado (por este autor) variantes ponderadas o con imatrix; solo están disponibles las cuantizaciones estáticas listadas y los suplementos multimodales mmproj, que son imprescindibles para el funcionamiento con visión en llama.cpp.

## Capacidades
- Interpretación de imágenes de escritorio: point-and-click sobre elementos de interfaz (GUI grounding).
- Estrategia de "grid-zoom": división de la pantalla en rejilla y ampliación de regiones para localizar objetivos.
- Automatización de tareas en Windows mediante la identificación visual de controles.
- Generación de texto conversacional en inglés (etiqueta conversational).
- Soporte multimodal texto-imagen a través de los archivos mmproj.
- Compatible con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling, agentes multi-paso o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso
- Automatización de tareas repetitivas en Windows: el modelo puede recibir capturas de pantalla y localizar botones, campos de texto y menús para encadenar acciones de escritorio mediante un controlador externo (por ejemplo, pyautogui).
- Pruebas de interfaz gráfica End-to-End: integrado en un pipeline de pruebas, identifica elementos visuales en aplicaciones de escritorio y verifica que los flujos de usuario funcionan tras cada despliegue.
- Asistentes de escritorio para soporte técnico: analiza la pantalla del usuario para guiarle paso a paso en la resolución de incidencias, señalando la ubicación de controles concretos.
- RPA con tolerancia a cambios de diseño: al basarse en grounding visual en lugar de selectores, puede seguir operando cuando los identificadores de accesibilidad o los nombres de campo cambian.
- Extracción de información de aplicaciones heredadas: aplicaciones sin API pueden automatizarse leyendo la pantalla y activando controles mediante el modelo.
- Ejecución local y privada: gracias a las cuantizaciones GGUF (desde Q2_K hasta Q8_0), es viable en máquinas sin conexión para tareas sensibles en las que no se quiere enviar capturas de pantalla a servicios en la nube.
- Integración en herramientas de desarrollo con llama.cpp: permite arrancar un endpoint local mediante llama-server y consumirlo desde un orquestador de agentes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. Con 4.205.751.296 parámetros, las cuantizaciones de 4 bits rondan los 2,5–3 GB de pesos, las de 8 bits ~4,5 GB y f16 ~8,5 GB; hay que añadir el tamaño del archivo mmproj (0,5 GB en Q8_0 o 0,8 GB en f16) y el espacio de contexto en KV cache.
- GPU recomendadas: el modelo cabe en GPU de consumo de gama alta (por ejemplo, RTX 4090 con 24 GB) incluso en f16 con contexto moderado. En GPUs de datacenter (A100, H100) se puede ejecutar con contexto amplio y alto paralelismo.
- GPU de consumo: viable en tarjetas con 8 GB o más usando Q4_K_M o inferiores; para Q8_0 se recomienda al menos 12 GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama, LM Studio u otros frontends compatibles con GGUF; el modelo original en transformers puede servirse con vLLM o TGI si se dispone de la versión no cuantizada.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares
No disponible: no se ofrecen datos de benchmarks ni referencias a modelos comparables en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hasth-Fast-Computer-Use-AI-GGUF | 4.205.751.296 | No disponible | MIT | GGUF | Cuantización estática de un VLM para GUI grounding en Windows |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No se dispone de comparativos en la información |

## Limitaciones y advertencias
- Solo soporta inglés: las instrucciones y el texto de la interfaz deben estar en inglés para un rendimiento fiable.
- Orientado a Windows: las etiquetas indican GUI grounding sobre Windows, por lo que no hay garantías sobre otros sistemas operativos.
- No hay benchmarks publicados que permitan estimar la precisión del grounding ni la tasa de éxito en tareas completas.
- Riesgo de alucinación en la generación de texto: al ser un modelo de 4,2 B parámetros, puede inventar contenido si se usa como asistente general.
- La cuantización degrada la calidad frente al modelo original; las variantes Q2_K y Q3_K deben considerarse solo si la memoria es muy limitada.
- Es imprescindible cargar el archivo mmproj correspondiente en llama.cpp para que la entrada de imagen funcione.
- Licencia MIT: permite uso comercial, pero conviene revisar los términos del modelo base shashwatai/Hasth-Fast-Computer-Use-AI por si hubiese condiciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni de validación externa.
- El tamaño del repo (40,3 GB) refleja el conjunto completo de cuantizaciones; descargar solo la variante deseada y su mmproj.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Hasth-Fast-Computer-Use-AI-GGUF
- Modelo base: https://huggingface.co/shashwatai/Hasth-Fast-Computer-Use-AI
- Página de descargas de mradermacher: https://hf.tst.eu/model#Hasth-Fast-Computer-Use-AI-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de calidad de cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
