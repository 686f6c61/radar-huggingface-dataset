# mradermacher/ArchyCore-Msirda-1.7B-GGUF

## Resumen

ArchyCore-Msirda-1.7B es un modelo de lenguaje compacto de 1.728.801.600 parámetros (aproximadamente 1,7 mil millones) desarrollado por medismera y distribuido en formato GGUF por mradermacher. Se presenta como un modelo de la serie "Msirda" orientado a IA soberana, con un enfoque declarado en la model card hacia el uso sin restricciones (etiquetas como "uncensored", "abliterated" y "zero-refusal"), agentes autónomos, tool calling y ciberseguridad. El modelo base es `medismera/ArchyCore-Msirda-1.7B`, y esta ficha describe la versión cuantizada publicada por mradermacher.

El modelo se distribuye con la librería transformers y pesos en bfloat16 en su versión original, además de una amplia gama de cuantizaciones GGUF (desde Q2_K hasta f16) pensadas para inferencia en CPU, GPUs de consumo y entornos de borde (edge-ai). La model card menciona soporte para vLLM, SGLang, Ollama y llama.cpp, y declara capacidad multilingüe con inglés y árabe.

La relevancia actual del modelo radica en su tamaño reducido (apto para hardware modesto) combinado con capacidades declaradas de tool calling y razonamiento multi-paso, lo que lo sitúa en la categoría de modelos compactos para agentes. No obstante, la información pública disponible es escasa: no se detallan arquitectura, datos de entrenamiento, benchmarks ni licencia, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona la etiqueta "lfm3" y "liquid-ai", pero no se confirma la arquitectura) |
| Parámetros totales | 1.728.801.600 (1,7 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) y árabe (ar), según la model card |
| Licencia | no disponible |
| Formato de pesos | safetensors (original, bfloat16), GGUF (cuantizaciones) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. La model card incluye las etiquetas "lfm3" y "liquid-ai", lo que sugiere una posible relación con la familia de modelos Liquid Foundation Model, aunque no se confirma ni se detalla si se trata de un transformer convencional, un modelo híbrido o una arquitectura basada en state space models. Tampoco se especifica el número de capas, dimensiones ocultas ni mecanismos de atención.

En cuanto al entrenamiento, la información disponible no indica el número de tokens utilizados, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones. Las etiquetas "abliterated" y "zero-refusal" sugieren que el modelo ha pasado por un proceso de eliminación de rechazos (abliteration) para reducir las respuestas de negativa, pero no se documenta la metodología. El modelo original se distribuye en bfloat16, y las cuantizaciones GGUF se generaron con la herramienta de mradermacher (quantize_version 2, convert_type hf). No se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés y árabe.
- Razonamiento multi-paso y capacidades declaradas de agente autónomo ("ai-agent", "autonomous-agent").
- Soporte de tool calling y function calling, según las etiquetas de la model card.
- Capacidades de programación ("coding") y ciberseguridad ("cybersecurity", "red-team").
- Modo sin restricciones declarado ("uncensored", "abliterated", "zero-refusal"), orientado a evitar rechazos en las respuestas.
- Inferencia optimizada para entornos de borde ("edge-ai", "compact-llm", "fast-inference").
- Compatibilidad con vLLM, SGLang, Ollama y llama.cpp.
- Capacidades multilingües limitadas a inglés y árabe según la documentación.

No se confirma soporte de visión, audio ni un modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Agentes autónomos ligeros: el modelo declara soporte de tool calling y razonamiento multi-paso, lo que permite integrarlo en bucles de agente que invocan APIs o funciones externas en entornos con recursos limitados.
- Asistencia de programación en el borde: con cuantizaciones Q4_K_M de aproximadamente 1,2 GB, puede ejecutarse en portátiles y estaciones de trabajo sin GPU dedicada para autocompletado y generación de fragmentos de código.
- Procesamiento de texto en árabe e inglés: útil para aplicaciones bilingües de resumen, traducción asistida o generación de contenido en这两个 idiomas, siempre que se valide la calidad real.
- Pruebas de seguridad y red team: las etiquetas de ciberseguridad y red-team sugieren su uso en entornos controlados para generar payloads de prueba o analizar vulnerabilidades, con las debidas salvaguardas.
- Prototipado rápido de chatbots: su tamaño reducido permite desplegarlo con Ollama o llama.cpp en minutos para validar flujos conversacionales antes de escalar a modelos mayores.
- Inferencia en dispositivos de borde: con cuantizaciones Q2_K (0,9 GB) o Q3_K_S (1,0 GB) puede ejecutarse en Raspberry Pi o dispositivos con poca memoria, aunque con pérdida de calidad.
- Investigación sobre modelos sin restricciones: útil para estudiar el comportamiento de modelos abliterated y comparar tasas de rechazo frente a modelos alineados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~0,9 GB; Q3_K_S ~1,0 GB; Q4_K_M ~1,2 GB; Q5_K_M ~1,4 GB; Q6_K ~1,5 GB; Q8_0 ~1,9 GB; f16 ~3,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones Q4/Q5; para f16 se recomienda al menos 4 GB. Funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque en estas últimas el modelo estará infrautilizado.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas e incluso en iGPUs con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, SGLang y transformers (para el modelo original en safetensors).
- Latencia y throughput estimados: no disponibles. Por su tamaño, se espera una latencia baja en CPU y muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ArchyCore-Msirda-1.7B | 1,7 B | no disponible | no disponible | Hugging Face (GGUF y safetensors) |
| Qwen2.5-1.5B | 1,5 B | 32 K | Apache 2.0 | Hugging Face, Ollama, vLLM |
| Llama 3.2-1B | 1,2 B | 128 K | Llama 3.2 Community License | Hugging Face, Ollama, vLLM |
| SmolLM2-1.7B | 1,7 B | 8 K | Apache 2.0 | Hugging Face, Ollama |

La comparación se basa en el tamaño y la categoría (modelos compactos para inferencia en el borde). No se dispone de datos de rendimiento del modelo ArchyCore-Msirda-1.7B para comparar benchmarks con las alternativas.

## Limitaciones y advertencias

- La licencia no está especificada, lo que impide determinar si se permite el uso comercial. Es imprescindible contactar con el autor antes de un despliegue en producción.
- El modelo está marcado como "uncensored", "abliterated" y "zero-refusal", lo que implica un riesgo elevado de generar contenido inapropiado, peligroso o ilegal. No se recomienda su uso en aplicaciones orientadas al público sin filtros adicionales.
- No se documentan sesgos conocidos, pero al ser un modelo pequeño y con datos de entrenamiento no especificados, es probable que presente sesgos lingüísticos y culturales, especialmente fuera del inglés y el árabe.
- Riesgo de alucinación: los modelos de 1,7 B parámetros tienen una capacidad limitada de razonamiento factual y tienden a inventar información, especialmente en tareas de conocimiento especializado.
- La longitud de contexto no está documentada, lo que dificulta planificar aplicaciones que requieran ventanas largas.
- El soporte multilingüe se limita a inglés y árabe según la model card; el rendimiento en castellano no está garantizado.
- La información sobre arquitectura y entrenamiento es prácticamente inexistente, lo que dificulta evaluar su idoneidad para tareas concretas.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso práctico.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/ArchyCore-Msirda-1.7B-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-1.7B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/ArchyCore-Msirda-1.7B-i1-GGUF
- Página de descargas de mradermacher: https://hf.tst.eu/model#ArchyCore-Msirda-1.7B-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- README de referencia de TheBloke sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
