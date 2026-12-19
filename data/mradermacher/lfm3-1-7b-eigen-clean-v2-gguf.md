# mradermacher/LFM3-1.7B-Eigen-Clean-v2-GGUF

## Resumen

LFM3-1.7B-Eigen-Clean-v2-GGUF es la version cuantizada en formato GGUF del modelo JoaoZaokk/LFM3-1.7B-Eigen-Clean-v2, un modelo de 1.728.801.600 parametros derivado de la familia Liquid Foundation Models 3 (LFM3) de Liquid AI. La cuantizacion la realiza mradermacher, un autor habitual en el ecosistema GGUF, y ofrece 12 variantes de cuantizacion (desde Q2_K hasta f16) para facilitar el despliegue en hardware de consumo y entornos edge.

El modelo esta orientado a razonamiento y despliegue en dispositivos con recursos limitados, con soporte para ocho idiomas (ingles, portugues, espanol, frances, aleman, chino, japones y coreano). Los tags de la model card mencionan caracteristicas como "eigen-spec", "cassandra" y "native-weight-transfer", que apuntan a innovaciones tecnicas del modelo base, aunque la documentacion disponible no las detalla.

Su relevancia actual radica en que permite ejecutar un modelo de razonamiento de ~1.7B parametros en CPU o GPU de gama media mediante llama.cpp y derivados, con licencia LFM 1.0 (uso comercial sujeto a condiciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tags indican "liquid", "lfm3"; probablemente hybrid/SSM de Liquid AI, no confirmado) |
| Parametros totales | 1.728.801.600 (~1.7B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, pt, es, fr, de, zh, ja, ko |
| Licencia | lfm1.0 (license: other, con license_link a LICENSE) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento. Los tags indican "liquid" y "lfm3", lo que sugiere que el modelo base pertenece a la familia Liquid Foundation Models de Liquid AI, conocida por arquitecturas hibridas que combinan capas de atencion con capas de tipo state-space (SSM) para lograr eficiencia en inferencia. Sin embargo, esta informacion no se confirma en la documentacion disponible.

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Los tags "reasoning", "eigen-spec", "cassandra" y "native-weight-transfer" apuntan a posibles innovaciones tecnicas del modelo base, pero no hay descripcion de las mismas en el material proporcionado. El autor de la cuantizacion indica que las cuantizaciones son estaticas y que no hay cuantizaciones ponderadas/imatrix disponibles por el momento.

## Capacidades

- Generacion de texto conversacional (tag "conversational").
- Razonamiento (tag "reasoning"), presumiblemente con modo de pensamiento, aunque no se detalla.
- Capacidades multilingues en ocho idiomas: ingles, portugues, espanol, frances, aleman, chino, japones y coreano.
- Orientado a despliegue en edge (tag "edge").
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades de vision o audio: no disponibles en la informacion.

## Casos de uso

- Asistentes conversacionales en edge: el modelo, con ~1.7B parametros y cuantizaciones desde 0.9 GB (Q2_K), puede ejecutarse en dispositivos con poca memoria para mantener conversaciones multi-turno en ocho idiomas, incluyendo espanol.
- Razonamiento local en portatiles sin GPU dedicada: mediante llama.cpp con cuantizacion Q4_K_M (1.2 GB), es viable ejecutar el modelo en CPU con latencia aceptable para tareas de razonamiento ligero.
- Prototipado rapido de aplicaciones de IA: al estar disponible en GGUF y ser compatible con endpoints, permite integrar el modelo en pipelines de desarrollo sin necesidad de infraestructura GPU.
- Generacion de texto multilingue en produccion: su soporte para en, pt, es, fr, de, zh, ja y ko lo hace adecuado para aplicaciones de traduccion o generacion de contenido en mercados internacionales.
- Chatbots de bajo coste en entornos con restricciones de privacidad: al poder ejecutarse localmente, permite desplegar asistencia conversacional sin enviar datos a la nube.
- Educacion y experimentacion: su tamano reducido y la disponibilidad de 12 cuantizaciones lo hacen util para investigacion sobre razonamiento en modelos pequenos y para comparar el impacto de la cuantizacion en la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1 GB (Q2_K) y ~3.6 GB (f16), segun la cuantizacion elegida. La cuantizacion Q4_K_M (1.2 GB) es la recomendada por el autor para un equilibrio calidad/velocidad.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) puede ejecutar las cuantizaciones mas ligeras; para f16 se recomienda al menos 6 GB.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base (no cuantizado) usa transformers con custom_code.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Eigen-Clean-v2-GGUF | ~1.7B | No disponible | lfm1.0 | GGUF | Cuantizacion de mradermacher; 8 idiomas |
| Qwen2.5-1.5B-Instruct | ~1.5B | 32K (aprox.) | Apache 2.0 | safetensors, GGUF | Modelo similar en tamano; licencia permisiva |
| Llama 3.2 1B Instruct | ~1.2B | 128K | Llama 3.2 Community | safetensors, GGUF | Modelo de Meta para edge; contexto amplio |

Nota: los datos de los modelos comparables son orientativos y pueden no estar actualizados; la comparativa se basa en conocimiento general de la categoria, no en informacion proporcionada en la busqueda.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni riesgos de alucinacion especificos; al ser un modelo de ~1.7B, es esperable una tasa de alucinacion mayor que en modelos de mayor tamano.
- La longitud de contexto no esta especificada, lo que limita la planificacion de casos de uso que requieran ventanas largas.
- La licencia lfm1.0 (license: other) puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE del modelo base antes de desplegarlo en produccion.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar significativamente la calidad; el autor recomienda Q4_K_M o superiores.
- No hay cuantizaciones ponderadas/imatrix disponibles, lo que puede afectar la calidad respecto a cuantizaciones optimizadas.
- La arquitectura y el entrenamiento no estan documentados en la informacion disponible, lo que dificulta evaluar su idoneidad para tareas especificas.
- El modelo base tiene codigo personalizado (custom_code), lo que puede complicar su carga en transformers sin dependencias adicionales.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/LFM3-1.7B-Eigen-Clean-v2-GGUF
- Modelo base: https://huggingface.co/JoaoZaokk/LFM3-1.7B-Eigen-Clean-v2
- Pagina de descargas del autor: https://hf.tst.eu/model#LFM3-1.7B-Eigen-Clean-v2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
