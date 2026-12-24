# mradermacher/8b-all-JSTS-GGUF

## Resumen

8b-all-JSTS-GGUF es la colección de cuantizaciones estáticas en formato GGUF del modelo base sparkle1111/8b-all-JSTS, publicada por mradermacher el 20 de enero de 2025. El repositorio no introduce un modelo nuevo, sino que convierte los pesos originales en ficheros GGUF de distintos niveles de precisión para su ejecución en llama.cpp, Ollama y otros motores compatibles con GGUF.

El modelo base cuenta con 8.030.261.248 parámetros (aproximadamente 8 mil millones) y está etiquetado para transformers con el idioma inglés y el pipeline conversacional. La información pública disponible sobre el modelo original es muy escasa: no se documentan arquitectura, longitud de contexto ni datos de entrenamiento, por lo que las especificaciones de esta ficha se limitan a lo que consta en los metadatos del Hub y en la model card del cuantizador.

Su relevancia práctica es acotada: el repositorio facilita ejecutar un modelo de 8B en hardware de consumo mediante cuantización Q4_K_M (5,0 GB) o similares, aunque el repo ocupa 71,8 GB al incluir todos los niveles de cuantización y el modelo base apenas tiene tracción (165 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 8.030.261.248 (metadatos del Hub) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (el modelo base original no especifica formato) |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura del modelo base sparkle1111/8b-all-JSTS: ni el tipo de transformer, ni las capas, ni la ventana de atención, ni la estrategia de entrenamiento (datos, número de tokens, RLHF/DPO). Los metadatos únicamente confirman que es un modelo de 8.030.261.248 parámetros compatible con transformers y con etiqueta de conversación.

El trabajo documentado en este repositorio corresponde únicamente al proceso de cuantización GGUF realizado por mradermacher con quantize_version 2 y output_tensor_quantised 1 a partir del modelo en formato Hugging Face. La model card indica que no dispone de cuantizaciones ponderadas/imatrix para este modelo; solo se ofrecen cuantizaciones estáticas.

## Capacidades

- Generación de texto en inglés y uso conversacional (etiqueta `conversational` en los metadatos).
- Compatibilidad con endpoints de inferencia estándar (`endpoints_compatible`).
- No se documentan capacidades de razonamiento, código, matemáticas, visión, audio, tool calling, uso de agentes, etiquetas think ni multilingüismo más allá del inglés.

## Casos de uso

- Prototipado conversacional local: cargar el archivo Q4_K_M (5,0 GB) en llama.cpp u Ollama para experimentar con un modelo de 8B en inglés sin depender de servicios en la nube.
- Evaluación comparativa de cuantizaciones: gracias a los 12 niveles disponibles (de Q2_K a f16) se puede medir el impacto en perplejidad y calidad entre 3,3 GB y 16,2 GB para elegir el compromiso adecuado.
- Integración en aplicaciones de escritorio: el formato GGUF permite incrustar el modelo en herramientas tipo chat local para un único usuario, con requisitos de memoria moderados.
- Investigación sobre modelos comunitarios: el repositorio sirve como punto de partida para reproducir y auditar un modelo base de origen comunitario sin documentación técnica.
- Servidores de inferencia en entornos sin GPU: las variantes Q2_K y Q3_K pueden ejecutarse en CPU con memoria RAM moderada, útil para pruebas internas.
- Benchmarking de motores: validar el soporte de nuevos motores GGUF (llama.cpp, Ollama, Jan) frente a un modelo de referencia pequeño y en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada según la variante GGUF: Q2_K 3,3 GB; Q3_K_S 3,8 GB; Q3_K_M 4,1 GB; Q3_K_L 4,4 GB; IQ4_XS 4,6 GB; Q4_K_S 4,8 GB; Q4_K_M 5,0 GB; Q5_K_S 5,7 GB; Q5_K_M 5,8 GB; Q6_K 6,7 GB; Q8_0 8,6 GB; f16 16,2 GB (más el overhead del contexto y los KV).
- GPU recomendada: no hay requisitos oficiales; por tamaño, una RTX 3060 de 12 GB o RTX 4090 de 24 GB puede alojar cómodamente Q4_K_M y hasta Q8_0; Q4_K_M cabe también en GPUs de 8 GB como la RTX 3070/4060.
- En GPU de consumo: sí, las variantes Q2_K a Q5_K caben en tarjetas de 6-8 GB; Q6_K y Q8_0 requieren 8-12 GB; f16 exige 24 GB o más.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; el modelo base original es convertible a transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mradermacher/8b-all-JSTS-GGUF | 8,03 B | no disponible | no disponible | GGUF, 12 cuantizaciones |
| sparkle1111/8b-all-JSTS (base) | 8,03 B | no disponible | no disponible | pesos en el Hub |
| Otros modelos de 8B en GGUF (p. ej. Llama 3 8B de Meta) | 8 B | 8.192 tokens (Llama 3) | licencia comunitaria de Meta | GGUF ampliamente disponible |

No hay datos de rendimiento para establecer una comparación cuantitativa; la comparativa se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- La licencia del modelo base y de las cuantizaciones no está declarada en el Hub: no se debe asumir uso comercial libre sin contactar con los autores.
- No hay documentación sobre arquitectura, datos de entrenamiento, sesgos ni riesgo de alucinación; cualquier uso en producción requiere evaluación propia.
- El modelo solo está etiquetado para inglés; el rendimiento en castellano u otros idiomas no está verificado.
- La longitud de contexto no se conoce, lo que impide planificar aplicaciones con ventanas largas.
- El repositorio ocupa 71,8 GB por incluir todas las variantes; descargar solo el archivo GGUF deseado.
- Solo existen cuantizaciones estáticas, sin variantes ponderadas/imatrix, lo que puede suponer una pérdida de calidad mayor en los niveles bajos (Q2_K, Q3_K).
- La model card advierte de que Q3_K_M es de calidad inferior según el propio autor; Q4_K_S y Q4_K_M se marcan como recomendados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/8b-all-JSTS-GGUF
- Modelo base: https://huggingface.co/sparkle1111/8b-all-JSTS
- Página de descargas del cuantizador: https://hf.tst.eu/model#8b-all-JSTS-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
