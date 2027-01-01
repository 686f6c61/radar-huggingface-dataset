# mradermacher/VezilkaLLM-Instruct-GGUF

## Resumen

VezilkaLLM-Instruct-GGUF es la colección de cuantizaciones en formato GGUF del modelo VezilkaLLM-Instruct, desarrollado originalmente por finki-ukim y redistribuido por mradermacher. El modelo base cuenta con aproximadamente 3.880 millones de parámetros, está orientado a tareas conversacionales y se publica bajo el ecosistema de transformers, lo que facilita su integración tanto en entornos de investigación como en despliegues en producción.

El valor principal de esta ficha reside en las cuantizaciones GGUF, que permiten ejecutar el modelo con llama.cpp y derivados (Ollama, LM Studio, entre otros) en hardware modesto. Los rangos van desde Q2_K (1,8 GB) hasta f16 (7,9 GB), lo que cubre desde GPU de consumo hasta servidores de inferencia dedicados, sacrificando calidad progresivamente en los cuantizados más agresivos.

La relevancia actual es práctica: al estar disponible en GGUF con múltiples niveles de cuantización y con compatibilidad con endpoints, el modelo puede desplegarse en entornos locales sin depender de infraestructura en la nube, algo interesante para prototipado rápido y aplicaciones con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun metadatos de transformers) |
| Parametros totales | 3.880.263.168 (~3,88 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors disponible en el modelo base) |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura, los datos de entrenamiento, la composición del dataset ni el proceso de ajuste (RLHF, DPO u otros) en la información proporcionada. Los metadatos del Hub indican que el modelo base se distribuye mediante la librería transformers y está etiquetado como "conversational", pero no se especifican detalles sobre la arquitectura concreta, el número de tokens de entrenamiento ni innovaciones técnicas como decodificación especulativa o atención lineal.

La model card de esta ficha corresponde exclusivamente al proceso de cuantización estática realizado por mradermacher sobre el modelo finki-ukim/VezilkaLLM-Instruct. Las cuantizaciones se generaron con quantize_version 2, output_tensor_quantised 1 y convert_type hf, sin cuantizaciones ponderadas/imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto en inglés con estilo conversacional, según la etiqueta "conversational" del modelo.
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- Uso mediante la librería transformers y mediante llama.cpp/GGUF.
- Capacidades específicas de razonamiento, código, matemáticas, visión, tool calling, agentes o modo thinking: no disponibles en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.

## Casos de uso

- Prototipado local de chatbots: el modelo puede cargarse en formato GGUF Q4_K_M (2,6 GB) dentro de llama.cpp u Ollama para mantener conversaciones de desarrollo sin salir del equipo del desarrollador.
- Asistente en aplicaciones de escritorio: con cuantización Q8_0 (4,2 GB) o Q6_K (3,3 GB), el modelo cabe en una GPU de consumo y puede integrarse en aplicaciones de escritorio mediante bindings de llama.cpp.
- Evaluación de fine-tuning conversacional: al ser un modelo "Instruct", puede utilizarse como punto de partida para experimentos de ajuste conversacional en inglés en entornos académicos.
- Despliegue en entornos con requisitos de privacidad: las cuantizaciones GGUF permiten ejecutar la inferencia íntegramente en local sin enviar datos a servicios externos, adecuado para prototipos con datos sensibles.
- Integración con runtimes ligeros en contenedores: los cuantizados Q3 o Q2 (1,8-2,3 GB) permiten desplegar el modelo en contenedores con recursos limitados para tareas de generación auxiliar.
- Benchmarking de cuantizaciones: la disponibilidad de doce niveles de cuantización (desde Q2_K hasta f16) permite comparar la degradación de perplejidad y calidad entre tipos, algo útil para investigadores que evalúan políticas de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - Q2_K (1,8 GB): ~2 GB de VRAM.
  - Q3_K_S / Q3_K_M / Q3_K_L (2,0-2,3 GB): ~2,2-2,5 GB.
  - IQ4_XS (2,4 GB): ~2,6 GB.
  - Q4_K_S / Q4_K_M (2,5-2,6 GB): ~2,7-2,9 GB.
  - Q5_K_S / Q5_K_M (2,9 GB): ~3,1 GB.
  - Q6_K (3,3 GB): ~3,5 GB.
  - Q8_0 (4,2 GB): ~4,4 GB.
  - f16 (7,9 GB): ~8,1 GB.
- GPU recomendadas: no especificadas. Por tamaño, cualquier GPU con al menos 4 GB (Q4) o 8 GB (Q8/f16) puede ejecutar el modelo; las cuantizaciones Q4 caben previsiblemente en GPU de consumo como RTX 3060 6 GB o RTX 4060 8 GB; Q8_0 en RTX 3070/4070 8 GB o superiores; f16 en GPU con 8-12 GB o más.
- Cabe en consumer GPU: sí, prácticamente todas las cuantizaciones por debajo de f16 caben en GPU consumer modernas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base (safetensors) es compatible con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| VezilkaLLM-Instruct-GGUF (este) | ~3,88 B | no disponible | no disponible | GGUF | Hugging Face |
| Modelos de ~3-4 B con cuantización GGUF equivalentes | no disponible | no disponible | no disponible | GGUF | Hugging Face |

No se dispone de información sobre modelos comparables concretos en la información proporcionada; las alternativas de la misma categoría (modelos conversacionales de ~3-4 B con cuantizaciones GGUF) no se han enumerado en los datos disponibles.

## Limitaciones y advertencias

- Licencia no disponible: no puede determinarse si el uso comercial está permitido; es necesario verificar la licencia del modelo base (finki-ukim/VezilkaLLM-Instruct) antes de usarlo en producción.
- Idioma limitado al inglés: no se han publicado capacidades multilingües; cualquier uso en castellano requeriría validación específica.
- Longitud de contexto desconocida: no se especifica en los metadatos, lo que impide planificar casos de uso con contexto largo.
- Riesgo de alucinación inherente a modelos generativos de ~3,88 B parámetros; no se han publicado evaluaciones de fidelidad.
- Cuantizaciones Q2_K, Q3_K_* e IQ4_XS degradan notablemente la calidad frente a Q4/Q5/Q6/Q8; la model card desaconseja explícitamente Q3_K_M ("lower quality") y recomienda Q4_K_S/Q4_K_M ("fast, recommended") y Q8_0 ("fast, best quality").
- Las cuantizaciones estánticas no incluyen imatrix (weighted quants), por lo que la calidad puede ser inferior a la de cuantizaciones ponderadas equivalentes.
- El repo ocupa 35,8 GB en total por la suma de los doce archivos; el usuario debe descargar solo el GGUF correspondiente a su hardware.
- No se dispone de información sobre sesgos conocidos ni sobre el dataset de entrenamiento, lo que dificulta evaluar riesgos de contenido.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/VezilkaLLM-Instruct-GGUF
- Modelo base original: https://huggingface.co/finki-ukim/VezilkaLLM-Instruct
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#VezilkaLLM-Instruct-GGUF
- FAQ de solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad por cuantización (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa de mradermacher: https://www.nethype.de/
