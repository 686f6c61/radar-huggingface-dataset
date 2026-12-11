# mradermacher/WebAttackDetection-GGUF

## Resumen

WebAttackDetection-GGUF es una versión cuantizada en formato GGUF del modelo imMaxine/WebAttackDetection, publicada por el usuario mradermacher. Se trata de un modelo de tipo encoder (feature-extraction) con aproximadamente 66,9 millones de parámetros, orientado a la detección y clasificación de ataques web. Su relevancia radica en que permite desplegar un clasificador de seguridad ligero en entornos con recursos limitados mediante llama.cpp u otros runtimes compatibles con GGUF, sin necesidad de infraestructura GPU dedicada.

El modelo original del que deriva se distribuye bajo la librería transformers y está etiquetado para la tarea de extracción de características, lo que sugiere que puede utilizarse como base para clasificación de tráfico o payloads maliciosos. La versión GGUF incluye un conjunto de cuantizaciones estáticas que van desde Q2_K hasta f16, todas ellas de tamaño reducido (entre 0,1 y 0,2 GB), lo que facilita su integración en herramientas de seguridad y pipelines de análisis en tiempo real.

No se dispone de información publicada sobre la arquitectura exacta, el dataset de entrenamiento ni los resultados de benchmarks del modelo original, por lo que esta ficha recoge únicamente los datos verificables a partir de la información de Hugging Face y la model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo tipo encoder para feature-extraction) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo original imMaxine/WebAttackDetection. Por el número de parámetros (66,9 M) y la etiqueta feature-extraction, es compatible con un transformer encoder de tamaño pequeño, similar en escala a modelos tipo BERT-base reducido o DistilBERT, aunque no se confirma la familia arquitectónica concreta. Tampoco se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino supervisado o preferencias (RLHF/DPO).

La contribución del repositorio WebAttackDetection-GGUF es exclusivamente la cuantización estática del modelo base mediante herramientas de mradermacher, que genera múltiples variantes GGUF para su uso con llama.cpp y runtimes compatibles. No se han generado cuantizaciones ponderadas con imatrix según indica la propia model card, y no se documentan innovaciones técnicas adicionales más allá del proceso estándar de conversión a GGUF.

## Capacidades

- Extracción de características (feature-extraction) a partir de texto, orientada a la clasificación de contenido relacionado con ataques web.
- Detección y clasificación de payloads o tráfico malicioso, presumiblemente en el ámbito de seguridad web (no confirmado explícitamente en la documentación).
- Procesamiento de texto en inglés.
- Ejecución en CPU y GPU mediante llama.cpp y runtimes compatibles con GGUF.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma.

## Casos de uso

- Filtrado de payloads en un WAF: el modelo puede integrarse como clasificador ligero que evalúe cadenas de peticiones HTTP y marque posibles intentos de inyección SQL, XSS o command injection antes de que lleguen a la aplicación.
- Análisis de logs de servidor web: procesar entradas de log y clasificar patrones sospechosos en pipelines de SIEM, aprovechando el reducido tamaño del modelo para ejecutarlo en el mismo host que recolecta los logs.
- Enriquecimiento de alertas en herramientas SOC: usar el modelo como extractor de características que alimente un clasificador posterior o un sistema de scoring de riesgo en un flujo de triaje automatizado.
- Detección en el borde (edge): desplegar la cuantización Q4_K_M (0,1 GB) en dispositivos con recursos limitados o en contenedores sidecar junto a un reverse proxy para inspección de tráfico en tiempo real.
- Prototipado rápido en investigación de seguridad: emplear el modelo como baseline para experimentos de clasificación de ataques web, dado su bajo coste de inferencia y su compatibilidad con llama.cpp.
- Clasificación por lotes de datasets de tráfico: procesar grandes volúmenes de muestras históricas en CPU con la variante Q8_0 para etiquetar conjuntos de datos de entrenamiento o validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; las variantes Q4_K_M y Q5_K_M ocupan aproximadamente 0,1-0,2 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requiere hardware de gama alta. Funciona en CPU sin problemas.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en sistemas embebidos con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama (previa importación del GGUF), y runtimes compatibles con GGUF. Para el modelo base en safetensors, transformers con PyTorch.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo (66,9 M de parámetros) se espera una latencia muy baja en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría (detección de ataques web). Como referencia de escala, el modelo es comparable en tamaño a clasificadores tipo DistilBERT (66 M de parámetros), pero no se han publicado métricas que permitan comparar rendimiento, contexto o calidad frente a alternativas. Los datos de licencia y disponibilidad del modelo base tampoco están confirmados.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| WebAttackDetection-GGUF | 66,9 M | no disponible | no disponible | GGUF |
| Alternativas de clasificacion de seguridad | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se ha publicado información sobre sesgos del modelo; al estar entrenado presumiblemente con datos de ataques web, puede presentar sesgos hacia patrones concretos y falsos positivos en tráfico legítimo.
- Riesgo de alucinación y de clasificación errónea inherente a modelos pequeños; no se han documentado métricas de precisión o recall.
- El soporte de idioma se limita al inglés, lo que puede reducir su eficacia en payloads o logs en otros idiomas.
- La licencia no está disponible, por lo que no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base imMaxine/WebAttackDetection antes de usarlo en producción.
- No se han generado cuantizaciones ponderadas con imatrix, lo que puede afectar a la calidad en las variantes de menor bits (Q2_K, Q3_K_S).
- El modelo está etiquetado como feature-extraction, no como clasificador listo para producción; requiere una cabeza de clasificación o un pipeline posterior para tareas concretas.
- No hay evidencia publicada de su rendimiento en entornos reales de seguridad, por lo que no debe sustituir a un WAF o IDS consolidado sin validación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/WebAttackDetection-GGUF
- Modelo base: https://huggingface.co/imMaxine/WebAttackDetection
- Página de descargas del cuantizador: https://hf.tst.eu/model#WebAttackDetection-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
