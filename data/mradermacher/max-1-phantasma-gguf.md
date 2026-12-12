# mradermacher/Max-1-phantasma-GGUF

## Resumen

Max-1-phantasma-GGUF es la versión cuantizada en formato GGUF del modelo MaximusAILabs/Max-1-phantasma, publicada por el usuario mradermacher. Se trata de una conversión estática (sin quants ponderados ni imatrix en el momento de la publicación) pensada para facilitar la ejecución local del modelo original mediante llama.cpp y herramientas compatibles con GGUF. El modelo base está orientado a la generación de texto con un enfoque en escritura "humana" (human-like) y conversacional, según las etiquetas de la model card.

El modelo cuenta con aproximadamente 1.730 millones de parámetros (1.728.801.600 según los safetensors del modelo base), lo que lo sitúa en la categoría de modelos pequeños, aptos para hardware de consumo. La model card etiqueta el modelo con el identificador interno "lfm3", lo que sugiere una arquitectura de la familia LFM (Liquid Foundation Models), aunque no se proporcionan detalles técnicos confirmados sobre la arquitectura en la información disponible.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar el modelo en entornos locales con requisitos de memoria moderados: los cuants van desde 0,9 GB (Q2_K) hasta 3,6 GB (f16), lo que permite ejecutarlo en GPUs de consumo e incluso en CPU. La licencia es "lfm1.0" (license: other), lo que impone condiciones específicas que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta interna "lfm3" en la model card; sin confirmar) |
| Parametros totales | 1.728.801.600 (~1,73 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |
| Modelo base | MaximusAILabs/Max-1-phantasma |
| Cuantizador | mradermacher |
| Tamano del repo | 15,9 GB |
| Descargas | 1428 |
| Libreria | transformers |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base en la documentación proporcionada. La model card del repositorio GGUF únicamente indica que se trata de una cuantización estática del modelo MaximusAILabs/Max-1-phantasma y etiqueta el modelo con "lfm3", lo que apunta a la familia de modelos LFM de Liquid AI, aunque este extremo no está confirmado. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El repositorio de mradermacher no incluye información sobre innovaciones técnicas del modelo original (decodificación especulativa, atención lineal, mezcla de expertos, etc.). La model card del cuantizador se limita a listar los ficheros GGUF generados, sus tamaños y recomendaciones de uso, además de enlaces genéricos a guías de uso de GGUF de TheBloke y a discusiones sobre calidad de cuantizaciones. No se han publicado quants ponderados ni imatrix en el momento de la publicación.

## Capacidades

- Generación de texto conversacional y orientada a escritura "humana" (etiquetas "writing" y "human-like" en la model card).
- Conversación multi-turno (etiqueta "conversational").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card (language: en).
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Generación de contenido creativo en inglés: el modelo está etiquetado como "writing" y "human-like", por lo que puede emplearse para redactar textos con un estilo natural, como artículos, relatos cortos o copy publicitario, ejecutándose localmente con cuants Q4_K_M (1,2 GB).
- Asistentes conversacionales ligeros: su naturaleza conversacional y su tamaño reducido permiten desplegarlo como chatbot local en entornos con recursos limitados, por ejemplo en una Raspberry Pi o en una GPU de gama baja.
- Prototipado rápido de aplicaciones de escritura: al caber en memoria de una GPU de consumo, permite iterar sobre prompts y estilos sin depender de APIs externas, usando llama.cpp u Ollama.
- Generación de texto en entornos con requisitos de privacidad: al ejecutarse de forma local, los datos no salen del dispositivo, lo que resulta adecuado para redactar documentos sensibles.
- Educación y experimentación: su tamaño (~1,7 mil millones de parámetros) lo hace útil para estudiar el comportamiento de modelos pequeños cuantizados y comparar la calidad entre distintos niveles de cuantización (Q2_K frente a Q8_0).
- Filtrado y generación de borradores en pipelines de contenido: puede emplearse como primer paso para generar borradores que luego se revisan o refinan con un modelo mayor, reduciendo costes de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~0,9 GB; Q3_K_S ~1,0 GB; Q3_K_M ~1,0 GB; Q3_K_L ~1,1 GB; IQ4_XS ~1,1 GB; Q4_K_S ~1,2 GB; Q4_K_M ~1,2 GB; Q5_K_S ~1,3 GB; Q5_K_M ~1,4 GB; Q6_K ~1,5 GB; Q8_0 ~1,9 GB; f16 ~3,6 GB. Añadir margen para el contexto y el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuants bajos; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son más que suficientes. También puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo, e incluso en sistemas integrados con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, y herramientas compatibles con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría. Se indica "no disponible" para los datos de rendimiento y contexto de los modelos alternativos, ya que no se han proporcionado en la búsqueda.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Max-1-phantasma-GGUF | ~1,73 B | no disponible | lfm1.0 | GGUF |
| Alternativas de ~1-2 B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: la model card solo declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia: "lfm1.0" (license: other). Es imprescindible revisar los términos completos antes de un uso comercial, ya que pueden imponer restricciones.
- Alucinación: al ser un modelo pequeño (~1,7 B), la probabilidad de generar información incorrecta o inventada es mayor que en modelos de mayor tamaño.
- Sesgos: no se documentan sesgos conocidos en la información disponible; cabe esperar sesgos presentes en los datos de entrenamiento del modelo base.
- Contexto: se desconoce la longitud máxima de contexto soportada, lo que limita la planificación de aplicaciones que requieran ventanas largas.
- Calidad de cuantización: los cuants Q2_K y Q3_K_M se marcan como de menor calidad en la propia model card; para producción se recomienda Q4_K_M o superior.
- Sin quants ponderados/imatrix: en el momento de la publicación no estaban disponibles, lo que puede afectar ligeramente a la calidad frente a cuantizaciones ponderadas.
- Ausencia de benchmarks: no hay datos públicos de rendimiento que permitan validar el modelo frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Max-1-phantasma-GGUF
- Modelo base: https://huggingface.co/MaximusAILabs/Max-1-phantasma
- Página de descargas del cuantizador: https://hf.tst.eu/model#Max-1-phantasma-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Discusión sobre calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub del cuantizador: https://github.com/mradermacher
- nethype GmbH: https://www.nethype.de/
