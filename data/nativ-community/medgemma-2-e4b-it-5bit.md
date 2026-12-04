# nativ-community/medgemma-2-E4B-it-5bit

## Resumen

MedGemma 2 E4B es un modelo multimodal de Google especializado en aplicaciones sanitarias, construido sobre la arquitectura Gemma 4. Combina comprensión de texto e imagen médica con razonamiento y tool calling nativo, y admite además entrada de audio para transcripción de dictado clínico. Google lo describe como un modelo denso de aproximadamente 8.000 millones de parámetros totales (incluyendo embeddings por capa) con 4.500 millones de parámetros efectivos. Esta ficha concreta es una cuantización de 5 bits en formato MLX, publicada por el usuario nativ-community, pensada para ejecutar el modelo localmente en Apple Silicon.

El checkpoint que nos ocupa no es el modelo original, sino una conversión a MLX con cuantización afín de 5 bits y tamaño de grupo 64, que reduce el almacenamiento de pesos a 6,09 GB. Los codificadores de visión y audio, las proyecciones multimodales y los parámetros no cuantizables conservan su precisión original en coma flotante. La ventana de contexto configurada es de 131.072 tokens compartidos entre entrada y salida, y Google reporta validación de contexto largo hasta 128K tokens.

Su relevancia actual radica en la posibilidad de desarrollar aplicaciones de IA sanitaria de forma local en un Mac, sin depender de APIs en la nube, manteniendo la licencia Health AI Developer Foundations de Google. Es un punto de partida para prototipado, no un sistema clínico validado: el propio autor advierte que las comprobaciones realizadas solo verifican carga e inferencia básica, no precisión clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4), con codificadores de visión y audio |
| Parametros totales | 7.941.100.874 (aprox. 8B, incluyendo embeddings por capa) |
| Parametros activos | No aplica (modelo denso); 4.5B parámetros efectivos según Google |
| Longitud de contexto | 131.072 tokens (configuración); validación reportada a 128K |
| Tipos de cuantizacion | Afín de 5 bits, group size 64 (este checkpoint); otras variantes MLX en la colección del autor |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (Google), uso sujeto a política de usos prohibidos |
| Formato de pesos | safetensors (MLX) |
| Entradas | Texto, imágenes, vídeo y audio |
| Salidas | Texto |
| Tamano de pesos | 6,09 GB |
| Libreria | mlx-vlm |
| Modelo base | google/medgemma-2-E4B-it |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 4, con codificadores dedicados para visión y audio y proyecciones multimodales que alinean cada modalidad con el espacio de representación del modelo de lenguaje. En esta conversión MLX solo se cuantizan los pesos del decodificador principal; los codificadores, las proyecciones y los parámetros no cuantizables mantienen su precisión en coma flotante, lo que preserva la calidad de las rutas de visión y audio a costa de un tamaño de repositorio mayor que el de una cuantización uniforme.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Google menciona validación de contexto largo a 128K tokens para ambos tamaños de la familia MedGemma 2. La model card del checkpoint cuantizado no aporta información adicional sobre el proceso de entrenamiento del modelo original.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento opcional (etiquetas think), activable mediante `--enable-thinking`.
- Comprensión de imágenes médicas: extracción de campos de informes de laboratorio, recetas y documentos clínicos.
- Comprensión de vídeo como modalidad de entrada.
- Transcripción de audio médico (dictado clínico) mediante entrada `--audio`.
- Tool calling nativo: conexión con herramientas externas para consultas FHIR, recuperación sobre SQL y flujos en Python.
- Razonamiento multi-paso orientado a agentes.
- Resumen de historiales clínicos y respuesta a preguntas fundamentadas en referencias aportadas por el usuario.
- Salida estructurada (por ejemplo, JSON) para extracción de campos.

## Casos de uso

- Extracción estructurada de informes de laboratorio: a partir de la imagen de un informe, el modelo devuelve JSON con nombres de pruebas, resultados, unidades y rangos de referencia, dejando en null los campos ausentes. Adecuado por su comprensión de imagen médica y su capacidad de salida estructurada.
- Resumen de historiales clínicos: con 131K tokens de contexto puede procesar documentos extensos y generar síntesis para revisión humana.
- Dictado médico: transcripción de audio clínico directamente en local, útil en entornos donde no se permite enviar datos a la nube.
- Asistente de preguntas sobre documentación aportada: el desarrollador proporciona guías o protocolos como referencia y el modelo responde fundamentado en ellos, con razonamiento activable para trazabilidad.
- Integración con FHIR y bases de datos clínicas: mediante tool calling, el modelo puede orquestar consultas a un servidor FHIR o a una base SQL para recuperar datos de paciente y combinarlos con el contexto de la conversación.
- Prototipado local en Apple Silicon: investigadores que desarrollan en un Mac pueden iterar sobre aplicaciones sanitarias sin infraestructura GPU dedicada, gracias al formato MLX y a los 6,09 GB de pesos.
- Procesamiento de vídeo clínico: entrada de vídeo para tareas de descripción o extracción de información en contextos de formación o documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las evaluaciones del modelo original de Google para datos de rendimiento, y advierte que las comprobaciones de este checkpoint solo cubren carga e inferencia básica, sin medir precisión clínica.

## Requisitos de hardware

- Almacenamiento de pesos: 6,09 GB en formato MLX de 5 bits.
- Memoria en tiempo de ejecución: superior a los pesos, ya que incluye la caché de conversación y buffers de trabajo; con contexto largo la demanda crece de forma significativa.
- Plataforma: Apple Silicon exclusivamente (MLX); no es desplegable en GPU NVIDIA ni en CPU x86 con este formato.
- GPU recomendadas: chips Apple M-series con memoria unificada suficiente; un Mac con 16 GB de memoria unificada es el mínimo razonable para contextos cortos, y se recomienda 32 GB o más para contexto largo o entrada de vídeo.
- Despliegue: mlx-vlm mediante `python -m mlx_vlm.generate`; no compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B it 5-bit (este) | 7,94B totales / 4,5B efectivos | 131.072 | MLX safetensors 5-bit | Health AI Developer Foundations | Hugging Face, solo Apple Silicon |
| google/medgemma-2-E4B-it | 7,94B totales / 4,5B efectivos | 131.072 | safetensors (fp) | Health AI Developer Foundations | Hugging Face, modelo original |
| Otras variantes MLX de MedGemma 2 | mismas que el base | 131.072 | MLX, distintas cuantizaciones | Health AI Developer Foundations | Colección nativ-community |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- No está destinado a guiar diagnóstico, tratamiento ni manejo de pacientes; las salidas requieren verificación independiente.
- La cuantización puede alterar las salidas respecto al modelo original; no se han medido diferencias de precisión clínica.
- Las comprobaciones del autor solo cubren carga e inferencia básica.
- Idiomas soportados no documentados en esta ficha; el comportamiento multilingüe no está garantizado.
- Riesgo de alucinación inherente a modelos generativos, especialmente crítico en contexto sanitario.
- Licencia Health AI Developer Foundations con política de usos prohibidos; es necesario revisar los términos antes de cualquier uso comercial.
- Restringido a Apple Silicon por el formato MLX; no apto para despliegue en servidores GPU convencionales.
- El consumo de memoria crece con el contexto y con entradas de vídeo o audio; la ventana de 131K tokens no implica que quepa en cualquier equipo.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/nativ-community/medgemma-2-E4B-it-5bit
- Modelo original: https://huggingface.co/google/medgemma-2-E4B-it
- Colección de variantes MLX: https://huggingface.co/collections/nativ-community/medgemma-2-6b109993dd8c23dab2f42774
- Repositorio MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Aplicación Nativ: https://runnativ.ai/
