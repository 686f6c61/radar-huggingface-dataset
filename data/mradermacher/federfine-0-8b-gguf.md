# mradermacher/federfine-0.8b-GGUF

## Resumen

federfine-0.8b-GGUF es la versión cuantizada en formato GGUF del modelo federfine-0.8b, desarrollado originalmente por KyleDerErste y convertido a GGUF por mradermacher. Se trata de un modelo de 752 millones de parámetros (aproximadamente 0,8B) especializado en tareas de dictado y limpieza de voz («dictation» y «speech-cleanup»), orientado a los idiomas alemán e inglés. La model card lo etiqueta con el tag «qwen3.5», lo que sugiere que su arquitectura deriva de la familia Qwen 3.5, aunque no se detalla la arquitectura concreta.

El modelo resuelve el problema de procesar y depurar transcripciones de voz: recibe texto procedente de dictado (potencialmente ruidoso o con errores de transcripción) y lo limpia o estructura. Su relevancia práctica radica en que, con menos de mil millones de parámetros y cuantizaciones que van desde 0,5 GB (Q2_K) hasta 1,6 GB (f16), puede ejecutarse en hardware muy modesto, incluso en CPU, lo que lo hace apto para aplicaciones de escritorio o embebidas.

La licencia Apache 2.0 permite uso comercial sin restricciones significativas, y el repositorio GGUF ofrece 12 variantes de cuantización para adaptar el equilibrio entre calidad y consumo de recursos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (tag «qwen3.5» sugiere derivación de Qwen 3.5) |
| Parámetros totales | 752.393.024 (~0,8B) |
| Parámetros activos | No disponible (no es MoE según los metadatos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); pesos originales en el modelo base KyleDerErste/federfine-0.8b |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la model card proporcionada. El tag «qwen3.5» y la librería «transformers» indican que el modelo base sigue el formato de Hugging Face Transformers y probablemente una arquitectura transformer derivada de Qwen 3.5, pero no se confirman detalles como número de capas, dimensión de atención o mecanismo de atención.

El dataset de entrenamiento es KyleDerErste/federfine-data, según los metadatos. No se especifica el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF, DPO u otras. La model card del repositorio GGUF es una plantilla estándar de mradermacher para cuantizaciones estáticas, por lo que no aporta información sobre el entrenamiento del modelo original. Los comentarios HTML de la model card indican «quantize_version: 2», «output_tensor_quantised: 1» y «convert_type: hf», lo que confirma que la conversión se realizó desde pesos Hugging Face mediante el flujo habitual de llama.cpp.

## Capacidades

- Generación de texto conversacional (tag «conversational»).
- Limpieza de dictado («dictation», «speech-cleanup»): procesamiento de transcripciones de voz para corregir, puntuar o estructurar el texto.
- Soporte multilingüe limitado a alemán e inglés.
- Compatibilidad con endpoints (tag «endpoints_compatible»), lo que indica que puede servirse mediante APIs compatibles con el formato de inferencia estándar.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Limpieza de transcripciones de dictado en alemán: el modelo recibe texto procedente de un sistema de reconocimiento de voz y lo depura (puntuación, mayúsculas, corrección de errores evidentes). Su tamaño de 0,8B permite ejecutarlo localmente en un portátil sin GPU dedicada.
- Aplicaciones de escritorio de productividad: integración en herramientas de dictado por voz para usuarios germanoparlantes, donde el modelo se ejecuta en segundo plano con cuantización Q4_K_M (0,6 GB) y consume pocos recursos.
- Asistentes de voz offline: despliegue en dispositivos con recursos limitados (Raspberry Pi, mini-PC) usando cuantización Q2_K o Q3_K_S (0,5 GB), priorizando el funcionamiento sin conexión sobre la calidad máxima.
- Preprocesado en pipelines de ASR (reconocimiento automático del habla): el modelo actúa como post-procesador de salidas de Whisper u otros sistemas ASR para mejorar la legibilidad antes de almacenar o mostrar el texto.
- Servicio de API ligero: gracias al tag «endpoints_compatible», puede exponerse mediante servidores compatibles con OpenAI (por ejemplo, llama.cpp server o vLLM) para integrarlo en flujos de aplicaciones web de transcripción.
- Prototipado e investigación: por su licencia Apache 2.0 y su reducido tamaño, es adecuado para experimentar con técnicas de limpieza de texto y fine-tuning en entornos académicos o de desarrollo con presupuesto de cómputo limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 1,6 GB (f16) solo para los pesos; hay que añadir el espacio para el contexto KV, que depende de la longitud de contexto (no disponible). En la práctica, con cuantizaciones Q4_K_M (0,6 GB) basta con menos de 2 GB de VRAM o RAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en GPUs integradas y en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en CPU con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con endpoints (el tag «endpoints_compatible» lo indica); también puede usarse con transformers cargando el modelo base en formato Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño (0,8B), se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo base pertenece a la familia Qwen 3.5 según los tags, pero no se aportan datos de rendimiento ni especificaciones de contexto que permitan una comparación rigurosa con alternativas como Qwen 3.5 0.8B, SmolLM u otros modelos pequeños de limpieza de texto.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| federfine-0.8b-GGUF | ~0,8B | No disponible | Apache 2.0 | Hugging Face (GGUF) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado principalmente en alemán e inglés, el rendimiento en otros idiomas será previsiblemente pobre.
- Riesgo de alucinación: no cuantificado; como modelo generativo de 0,8B, es esperable que produzca errores en textos ambiguos o ruidosos, especialmente con cuantizaciones agresivas (Q2_K, Q3_K_S).
- Limitaciones de contexto o idioma: solo se declaran alemán e inglés; la longitud de contexto no está documentada, lo que impide planificar aplicaciones con entradas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales conocidas.
- Caveats para producción: las cuantizaciones Q2_K y Q3_K_S tienen calidad reducida; la model card recomienda Q4_K_S o Q4_K_M como equilibrio «rápido y recomendado», y Q6_K o Q8_0 para máxima calidad. No hay cuantizaciones con imatrix (ponderadas) disponibles en el momento de la publicación, según indica el autor. La model card no documenta el formato de prompt ni plantilla de chat, por lo que habrá que consultar el modelo base para integrarlo correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/federfine-0.8b-GGUF
- Modelo base: https://huggingface.co/KyleDerErste/federfine-0.8b
- Dataset de entrenamiento: https://huggingface.co/datasets/KyleDerErste/federfine-data
- Página de descargas del autor: https://hf.tst.eu/model#federfine-0.8b-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
