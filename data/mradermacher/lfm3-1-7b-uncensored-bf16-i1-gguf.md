# mradermacher/LFM3-1.7B-Uncensored-BF16-i1-GGUF

## Resumen

LFM3-1.7B-Uncensored-BF16-i1-GGUF es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo base GCSA-AiLab/LFM3-1.7B-Uncensored-BF16, un modelo de lenguaje de 1.728.801.600 parámetros (aproximadamente 1,7 mil millones) derivado de la familia LFM3. El término "Uncensored" y la etiqueta "abliterix" indican que el modelo base ha sido sometido a un proceso de eliminación de rechazos (abliteration) para reducir las negativas del modelo ante determinadas peticiones.

Esta ficha describe principalmente el paquete de cuantizaciones, que incluye variantes con matriz de importancia (imatrix) desde IQ1_S (0,6 GB) hasta Q6_K (1,5 GB), pensadas para despliegue en el borde (edge-deployment) y ejecución en hardware con recursos limitados. El repositorio ocupa 21,3 GB y acumula 1.925 descargas.

La relevancia de este modelo radica en su tamaño reducido, que permite inferencia local en CPU o GPU de consumo, combinado con una licencia abierta (lfm-open-license-v1.0) y soporte declarado para chino e inglés. No obstante, la información técnica disponible en la model card es mínima y muchos datos clave (contexto, arquitectura, benchmarks) no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3, transformer presumiblemente, sin confirmar) |
| Parametros totales | 1.728.801.600 (aproximadamente 1,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | zh, en (según metadatos de la model card) |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base está en BF16 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Los metadatos indican que pertenece a la familia LFM3 y que el modelo base es GCSA-AiLab/LFM3-1.7B-Uncensored-BF16, con 1.728.801.600 parámetros. La etiqueta "abliterix" sugiere que se ha aplicado una técnica de abliteration para eliminar la dirección de rechazo en el espacio de activaciones, lo que reduce las negativas del modelo.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. Las cuantizaciones de este repositorio se han generado con matriz de importancia (imatrix), lo que mejora la calidad respecto a cuantizaciones estáticas del mismo tamaño, según la propia model card.

## Capacidades

- Generación de texto conversacional (etiqueta "conversational").
- Modelo de tipo "uncensored": reduce los rechazos ante peticiones que un modelo alineado estándar podría declinar.
- Soporte multilingüe limitado a chino e inglés según los metadatos.
- Despliegue en el borde (edge-deployment) gracias a su tamaño reducido y a las cuantizaciones de baja precisión.
- Compatible con endpoints (etiqueta "endpoints_compatible").
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Inferencia local en portátiles y equipos de escritorio: con cuantizaciones Q4_K_M (1,2 GB) o Q5_K_M (1,4 GB) el modelo cabe en cualquier GPU de consumo con 4 GB o más de VRAM, o incluso en CPU con llama.cpp, lo que permite prototipar asistentes conversacionales sin conexión.
- Despliegue en dispositivos de borde (Raspberry Pi, mini-PC, móviles con llama.cpp): las variantes IQ2 e IQ3 (0,7-1,0 GB) permiten ejecutar un chatbot básico en hardware con menos de 2 GB de RAM libre.
- Experimentación con modelos sin censura: útil para investigadores que estudian el comportamiento de modelos abliterated, la tasa de rechazo o la calidad de respuestas en dominios sensibles, siempre dentro de un marco ético y legal.
- Generación de texto en chino e inglés: el soporte bilingüe lo hace adecuado para tareas de traducción básica o generación de contenido en ambos idiomas en entornos con recursos limitados.
- Prototipado de pipelines de cuantización: el repositorio incluye el fichero imatrix (0,1 GB), lo que permite a desarrolladores generar sus propias cuantizaciones personalizadas con llama.cpp.
- Evaluación comparativa de cuantizaciones: al ofrecer 24 variantes desde IQ1_S hasta Q6_K, sirve para medir el impacto de la precisión en la perplejidad y la calidad de generación en un modelo de 1,7 B.
- Filtrado y clasificación de texto en local: para tareas de moderación o etiquetado en entornos sin acceso a la nube, aunque la naturaleza "uncensored" del modelo exige validación adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,6 GB (IQ1_S) y 1,5 GB (Q6_K) para los pesos; añadir aproximadamente 0,5-1 GB adicionales para el contexto KV según la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM puede ejecutar las cuantizaciones bajas; una RTX 3060, RTX 4060 o superior ejecuta cómodamente Q4_K_M o Q5_K_M. En GPUs de datacenter (A100, H100) el modelo queda infrautilizado.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna (GTX 1050 Ti en adelante) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, kobold.cpp, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. vLLM y TGI no soportan GGUF de forma nativa en el momento de redactar esta ficha.
- Latencia y throughput estimados: no disponibles. Para un modelo de 1,7 B en Q4_K_M en una RTX 4090 se espera un throughput alto (cientos de tokens por segundo), pero no hay datos publicados que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-BF16-i1-GGUF | 1,7 B | no disponible | lfm-open-license-v1.0 | GGUF en HF | Cuantizaciones imatrix, uncensored |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Apache 2.0 | HF, GGUF, Ollama | Modelo alineado, ampliamente soportado |
| Llama-3.2-1B-Instruct | 1,2 B | 128.000 tokens | Llama 3.2 Community License | HF, GGUF, Ollama | Contexto muy largo, licencia restrictiva |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 tokens | Apache 2.0 | HF, GGUF | Alternativa abierta de tamaño similar |

La comparativa se basa en características públicas de los modelos alternativos; no hay datos de rendimiento del LFM3-1.7B-Uncensored para comparar directamente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero un modelo "uncensored" puede reproducir contenido sesgado, ofensivo o inseguro con mayor facilidad que un modelo alineado.
- Riesgo de alucinación: elevado en modelos de 1,7 B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Limitaciones de contexto e idioma: el contexto no está documentado; el soporte multilingüe se limita a chino e inglés según los metadatos.
- Restricciones de licencia: lfm-open-license-v1.0 es una licencia "other"; es necesario revisar el texto completo antes de uso comercial.
- Caveats para producción: la model card no documenta evaluación de calidad, ni datos de entrenamiento, ni comportamiento en dominios sensibles. El proceso de abliteration puede degradar la coherencia y la precisión del modelo. No se recomienda su uso en aplicaciones orientadas al público sin filtros adicionales.
- El repositorio ocupa 21,3 GB por incluir todas las variantes; para descargar solo una cuantización hay que seleccionar el fichero concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LFM3-1.7B-Uncensored-BF16-i1-GGUF
- Modelo base: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-BF16
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/LFM3-1.7B-Uncensored-BF16-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#LFM3-1.7B-Uncensored-BF16-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
