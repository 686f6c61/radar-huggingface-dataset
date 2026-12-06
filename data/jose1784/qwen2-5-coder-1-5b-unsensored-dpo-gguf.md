# Jose1784/Qwen2.5-Coder-1.5B-Unsensored-DPO-GGUF

## Resumen

Qwen2.5-Coder-1.5B-Unsensored-DPO-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo timhoek/Qwen2.5-Coder-1.5B-Unsensored-DPO, un ajuste fino por DPO (Direct Preference Optimization) sobre la base Qwen2.5-Coder-1.5B de Alibaba. El repositorio lo publica el usuario Jose1784, mientras que las cuantizaciones las genera mradermacher, tal como se indica en la model card. El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder con 1.543.714.304 parámetros totales y está orientado a generación de código y conversación.

La relevancia práctica de esta ficha reside en que ofrece el modelo en múltiples niveles de cuantización (de Q2_K a f16), lo que permite desplegarlo en hardware muy modesto, incluso en CPU o GPUs de gama baja. Al tratarse de una variante "unsensored" (sin censura) ajustada con DPO, el modelo busca reducir los rechazos en conversación, algo relevante para casos de uso que requieren respuestas directas, aunque con los riesgos asociados que se detallan más abajo.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia no está declarada en la información disponible. El idioma declarado es únicamente inglés. La información publicada por el autor es escasa: la model card se limita a listar las cuantizaciones y a remitir a la documentación de TheBloke sobre el uso de ficheros GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-1.5B) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-Coder-1.5B, no confirmada en la información) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-Coder-1.5B, un transformer decoder-only de la familia Qwen2.5-Coder. Sobre esa base, el autor timhoek aplicó DPO (Direct Preference Optimization), una técnica de alineación por preferencias que ajusta el modelo para favorecer respuestas preferidas frente a rechazadas, en este caso con el objetivo de eliminar la censura o los rechazos ("unsensored"). El repositorio actual no entrena el modelo, sino que publica cuantizaciones GGUF estáticas generadas con las herramientas habituales de llama.cpp, tal como indica la model card (quantize_version 2, output_tensor_quantised 1).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preferencias, ni si se aplicaron otras fases de RLHF o SFT. La model card no documenta innovaciones técnicas adicionales más allá del propio proceso de cuantización. Se desconoce también si el ajuste DPO preserva íntegramente las capacidades originales de Qwen2.5-Coder en generación de código y matemáticas.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Generación y asistencia en código, heredada de la base Qwen2.5-Coder-1.5B.
- Razonamiento y matemáticas básicas, sujeto a la capacidad del modelo base de 1.5B.
- Respuestas directas sin rechazos por contenido sensible, fruto del ajuste "unsensored" con DPO.
- Soporte de tool calling / function calling: no disponible en la información (la base Qwen2.5-Coder lo soporta, pero no se confirma en esta variante).
- Capacidades de agente y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Asistente de código en local para desarrolladores individuales: el modelo cabe en cuantizaciones Q4_K_M de ~1.1 GB y puede ejecutarse en un portátil con llama.cpp u Ollama para autocompletar, explicar y refactorizar código sin depender de la nube.
- Prototipado rápido de chatbots conversacionales: al ser un modelo de 1.5B con contexto heredado de Qwen2.5, es adecuado para iterar sobre prompts y flujos conversacionales en entornos de desarrollo con recursos limitados.
- Generación de código en pipelines de CI/CD de bajo coste: integrable mediante llama.cpp o servidores compatibles con la API de OpenAI para tareas de linting asistido, generación de tests o documentación automática.
- Investigación sobre alineación y DPO: sirve como caso de estudio de cómo un ajuste DPO "unsensored" afecta al comportamiento de rechazo y a la calidad de las respuestas en un modelo pequeño.
- Despliegue en dispositivos edge o embebidos: las cuantizaciones Q2_K (0.8 GB) y Q3_K_S (0.9 GB) permiten inferencia en CPU y en GPUs integradas, útil para demos offline.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantización, lo que facilita medir el compromiso entre tamaño, velocidad y perplejidad en un mismo modelo.
- Filtrado y generación de texto en inglés con requisitos de baja latencia: al ser un modelo pequeño, la latencia por token es baja en hardware consumer, adecuado para tareas de clasificación o resumen simples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1 GB (Q2_K) y ~2 GB (Q8_0); la versión f16 requiere ~3.2 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); en GPUs de datacenter (A100, H100) el modelo queda sobredimensionado en recursos.
- Cabe en GPU consumer: sí, en todas las cuantizaciones listadas; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI (p. ej. llama-cpp-python); vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que se recomienda verificar compatibilidad.
- Latencia y throughput estimados: no disponibles en la información; en un modelo de 1.5B cuantizado a Q4_K_M en CPU moderna se espera un throughput del orden de decenas de tokens por segundo, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Unsensored-DPO-GGUF (este) | 1.54B | no disponible | no disponible | GGUF | Variante DPO sin censura, solo inglés |
| Qwen2.5-Coder-1.5B (base) | 1.54B | 32K (según documentación oficial de Qwen) | Apache 2.0 (según documentación oficial) | safetensors, GGUF | Modelo original de Alibaba, multilingüe |
| DeepSeek-Coder-1.3B | 1.3B | 16K (según documentación oficial) | DeepSeek License | safetensors, GGUF | Alternativa de código de tamaño similar |
| StarCoder2-3B | 3B | 16K (según documentación oficial) | BigCode OpenRAIL-M | safetensors, GGUF | Mayor tamaño, licencia con restricciones de uso |

Los datos de contexto y licencia de los modelos comparables provienen de su documentación oficial y no de la información proporcionada en esta búsqueda; se incluyen como referencia orientativa. No se dispone de benchmarks comparativos en la información disponible.

## Limitaciones y advertencias

- El ajuste "unsensored" elimina o reduce los rechazos, lo que puede producir contenido inapropiado, ofensivo o inseguro; no se recomienda su uso en aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación elevado por el tamaño reducido (1.5B) y por el ajuste por preferencias, que puede priorizar respuestas plausibles sobre respuestas correctas.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Licencia no declarada: la ausencia de licencia explícita impide confirmar si se permite el uso comercial; es necesario contactar con el autor o consultar la licencia de la base Qwen2.5-Coder.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (2026-12-06), lo que sugiere que no ha sido validado por la comunidad.
- La model card no documenta el proceso de entrenamiento, los datos de preferencias ni las evaluaciones, por lo que la calidad del ajuste DPO no está verificada.
- El contexto máximo no se confirma en la información; no debe asumirse el contexto de 32K de la base sin verificación.
- Uso en producción: al ser una cuantización estática, puede haber una pérdida de calidad respecto al modelo original en f16, especialmente en Q2_K y Q3_K_M (marcada como "lower quality" por el autor de las cuantizaciones).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jose1784/Qwen2.5-Coder-1.5B-Unsensored-DPO-GGUF
- Modelo base (timhoek): https://huggingface.co/timhoek/Qwen2.5-Coder-1.5B-Unsensored-DPO
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Qwen2.5-Coder-1.5B-Unsensored-DPO-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Qwen2.5-Coder-1.5B-Unsensored-DPO-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización (mradermacher): https://huggingface.co/mradermacher/model_requests
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
