# mradermacher/Chelone-1.0-GGUF

## Resumen

Chelone-1.0 es un modelo de lenguaje de aproximadamente 1.170 millones de parámetros, desarrollado por Openwist y publicado originalmente en formato Transformers. La versión aquí descrita es la cuantización GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo está orientado explícitamente al uso de herramientas (tool-use), la ingeniería y las matemáticas, según las etiquetas declaradas en su model card.

Se trata de un modelo derivado de un proceso de LoRA fusionada (merged) sobre una base no especificada en la información disponible, con licencia lfm1.0 (la misma familia que los modelos Liquid AI LFM). Su tamaño compacto lo sitúa en la categoría de modelos pequeños capaces de ejecutarse en GPUs de consumo e incluso en CPU, lo que lo hace relevante para despliegues locales con requisitos de privacidad o de latencia baja.

La relevancia actual del modelo radica en su combinación de tamaño reducido (1,17 B parámetros) con capacidades declaradas de razonamiento matemático y llamada a funciones, un nicho donde los modelos pequeños suelen rendir peor. No obstante, la información pública disponible es escasa: no se detallan datos de entrenamiento, longitud de contexto ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; base no especificada) |
| Parámetros totales | 1.170.340.608 (1,17 B) |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | lfm1.0 (license: other, con enlace a LICENSE) |
| Formato de pesos | GGUF (esta versión); safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Openwist/Chelone-1.0 más allá de que se distribuye mediante la librería transformers y que la versión GGUF se ha generado a partir de pesos en formato Hugging Face (convert_type: hf). Las etiquetas de la model card indican que el modelo original incorpora una LoRA posteriormente fusionada (merged), lo que sugiere un ajuste fino sobre una base preentrenada, pero no se especifica cuál es esa base ni el volumen de datos empleado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. Las etiquetas tool-use, engineering y mathematics indican las áreas en las que se ha orientado el ajuste, pero no se aportan detalles metodológicos. La cuantización GGUF ha sido realizada por mradermacher en modo estático (quantize_version: 2, output_tensor_quantised: 1), sin cuantizaciones ponderadas por imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto conversacional en inglés (tag conversational).
- Soporte declarado de tool-use / function calling, según las etiquetas del modelo.
- Orientación a tareas de ingeniería (engineering) y matemáticas (mathematics).
- Compatibilidad con endpoints (endpoints_compatible) para despliegue como servicio.
- Capacidades multilingües limitadas: solo inglés declarado.
- No se documentan capacidades de visión, audio, thinking mode ni razonamiento multi-paso explícito.

## Casos de uso

- Asistente local de cálculo técnico: el modelo, por su orientación matemática y su tamaño de 1,17 B, puede ejecutarse en una GPU de consumo para resolver cálculos y conversiones en entornos sin conexión, donde no es viable enviar datos a la nube.
- Automatización de llamadas a herramientas en pipelines internos: gracias a su soporte de tool-use, puede integrarse como agente ligero que invoque APIs o scripts de ingeniería en flujos de CI/CD o tareas de orquestación.
- Chatbot de soporte técnico en inglés: con 1,17 B parámetros y cuantización Q4_K_M (0,8 GB), cabe en cualquier portátil y puede desplegarse con Ollama o llama.cpp para atención al usuario en documentación técnica.
- Prototipado rápido de aplicaciones conversacionales: al ser un modelo pequeño con licencia lfm1.0, permite iterar en local sin costes de API y con baja latencia, útil para validar prompts y flujos antes de escalar a modelos mayores.
- Generación de código y scripts de ingeniería en entornos con recursos limitados: su tamaño permite ejecutarlo en CPU con cuantizaciones Q2_K o Q3_K, aunque con menor calidad, para tareas de autocompletado o generación de fragmentos.
- Educación y experimentación académica: investigadores pueden estudiar el comportamiento de un modelo ajustado con LoRA fusionada en tareas de matemáticas e ingeniería sin necesidad de infraestructura de datacenter.
- Despliegue en dispositivos edge: la versión f16 ocupa 2,4 GB y las cuantizaciones Q4 rondan 0,8 GB, lo que permite ejecución en placas con poca memoria o en contenedores ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB (Q2_K), 0,8 GB (Q4_K_M), 1,1 GB (Q6_K), 1,3 GB (Q8_0) y 2,4 GB (f16), sin contar el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM efectiva; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes, aunque las GPU de datacenter están sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU modernas, e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; también es compatible con endpoints según las etiquetas del modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera baja latencia en GPU de consumo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Chelone-1.0 (esta ficha) | 1,17 B | no disponible | lfm1.0 | GGUF / safetensors | Orientado a tool-use, ingeniería y matemáticas |
| Modelos de la familia LFM (Liquid AI) | variable | no disponible | lfm1.0 | safetensors / GGUF | Misma familia de licencia, pero no se dispone de datos concretos para comparar |
| Otros modelos pequeños (~1 B) | ~1 B | no disponible | variable | GGUF | No se dispone de comparación directa en la información proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado y probablemente sea deficiente.
- Contexto: se desconoce la longitud de contexto soportada, lo que impide planificar conversaciones largas o documentos extensos con seguridad.
- Datos de entrenamiento no documentados: no se puede evaluar la composición del dataset ni los posibles sesgos heredados de la base.
- Riesgo de alucinación: como todo modelo generativo de tamaño reducido, es propenso a inventar datos, especialmente en matemáticas e ingeniería, donde los errores pueden ser sutiles.
- Licencia lfm1.0: es una licencia "other" con enlace a LICENSE; es imprescindible revisar sus términos antes de uso comercial, ya que puede incluir restricciones específicas.
- Cuantizaciones bajas: Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para producción.
- Sin cuantizaciones imatrix disponibles: el autor indica que no hay cuantizaciones ponderadas en el momento de la publicación, lo que puede afectar a la calidad en bits bajos.
- Modelo derivado: al ser una LoRA fusionada, no se detalla la base original, lo que dificulta evaluar la procedencia y las obligaciones de atribución.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Chelone-1.0-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Openwist/Chelone-1.0
- Página de descargas del autor: https://hf.tst.eu/model#Chelone-1.0-GGUF
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH (empresa del autor): https://www.nethype.de/
