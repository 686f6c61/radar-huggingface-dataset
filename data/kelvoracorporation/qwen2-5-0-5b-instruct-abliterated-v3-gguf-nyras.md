# kelvoracorporation/Qwen2.5-0.5B-Instruct-abliterated-v3-GGUF-nyras

## Resumen

`kelvoracorporation/Qwen2.5-0.5B-Instruct-abliterated-v3-GGUF-nyras` es un repositorio de cuantizaciones GGUF derivadas de `huihui-ai/Qwen2.5-0.5B-Instruct-abliterated-v3`, una variante "abliterated" (con los mecanismos de rechazo suprimidos mediante edición de pesos) del modelo Qwen2.5-0.5B-Instruct de Alibaba. El modelo base pertenece a la familia Qwen2.5, con arquitectura transformer decoder-only de 0,5 mil millones de parámetros (494.032.768 según los metadatos del Hub) y licencia Apache 2.0.

La relevancia de este repositorio es práctica: ofrece pesos en formato GGUF listos para ejecutarse en CPU o GPU de gama baja mediante llama.cpp, Ollama o motores compatibles, con cuantizaciones desde Q2_K (0,4 GB) hasta f16 (1,1 GB). Está orientado a despliegues locales de muy bajo consumo de memoria y a casos de uso conversacionales donde se desea un modelo pequeño sin filtros de rechazo.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no cuenta con model card propia más allá de la plantilla de cuantización de mradermacher. La información técnica detallada del entrenamiento y del proceso de abliteración debe consultarse en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5) |
| Parametros totales | 494.032.768 (0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | zho, eng, fra, spa, por, deu, ita, rus, jpn, kor, vie, tha, ara (13 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y pesos originales en safetensors en el modelo base |
| Tamano del repo | 5,4 GB |
| Modelo base | huihui-ai/Qwen2.5-0.5B-Instruct-abliterated-v3 |
| Cuantizado por | mradermacher |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-0.5B-Instruct: un transformer decoder-only con normalización RMSNorm, atención con RoPE y tokenizador BPE multilingüe. Al tratarse de una variante "abliterated", los pesos han sido modificados mediante una técnica de edición de direcciones de activación (abliteration) que suprime la dirección asociada al rechazo en el espacio de activaciones, eliminando o reduciendo la tendencia del modelo a negarse a responder determinadas peticiones. El proceso de abliteración lo realiza huihui-ai sobre el modelo instructivo original de Alibaba.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO específicas para esta variante. El repositorio actual es únicamente una redistribución de cuantizaciones GGUF generadas por mradermacher a partir del modelo base, sin reentrenamiento adicional.

## Capacidades

- Generación de texto conversacional en formato chat (etiquetas de rol de Qwen).
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por el tamaño de 0,5B parámetros.
- Generación de código y matemáticas elementales, con fiabilidad reducida frente a modelos de mayor tamaño.
- Soporte multilingüe en 13 idiomas, incluyendo español, inglés, chino, francés, alemán, italiano, portugués, ruso, japonés, coreano, vietnamita, tailandés y árabe.
- Comportamiento "uncensored": al estar abliterated, el modelo tiende a no rechazar peticiones que el modelo original filtraría.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente conversacional local en dispositivos de recursos limitados: con cuantizaciones Q4_K_M (0,5 GB) el modelo cabe en Raspberry Pi, móviles o portátiles sin GPU dedicada y ofrece respuestas en tiempo real mediante llama.cpp u Ollama.
- Clasificación y etiquetado de texto en pipelines de datos: por su tamaño reducido y su naturaleza instructiva, puede usarse para categorizar reseñas, correos o tickets en lotes masivos con coste computacional mínimo.
- Generación de respuestas en entornos sin conexión: al ejecutarse íntegramente en local, es adecuado para aplicaciones de escritorio o embebidas que requieren privacidad y no pueden depender de APIs externas.
- Prototipado rápido de aplicaciones de chat: sirve como modelo de sustitución durante el desarrollo antes de escalar a modelos mayores, manteniendo el mismo formato de prompt de la familia Qwen.
- Filtrado y reescritura de texto en varios idiomas: su cobertura de 13 idiomas permite tareas ligeras de normalización, resumen corto o traducción aproximada en contextos donde no se requiere alta precisión.
- Experimentación con técnicas de abliteration: investigadores pueden usar este modelo como referencia para estudiar el efecto de la supresión de rechazo en modelos pequeños y comparar con el Qwen2.5-0.5B-Instruct original.
- Generación de texto en aplicaciones de bajo presupuesto energético: el consumo de memoria (0,4-0,6 GB en cuantizaciones bajas) lo hace viable en entornos con restricciones de RAM o batería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (Q2_K, Q3_K_S) y 1,1 GB (f16) solo para los pesos; añadir aproximadamente 0,2-0,5 GB para el contexto KV según la longitud de secuencia.
- GPU recomendadas: cualquier GPU con más de 2 GB de VRAM es suficiente; funciona en GTX 1650, RTX 3050, RTX 4090, A100 o H100 sin aprovechar su capacidad. También es viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y motores compatibles con GGUF. Para los pesos safetensors del modelo base, transformers, vLLM y TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada; en CPU moderna con Q4_K_M se espera una generación de decenas de tokens por segundo, pero no hay mediciones oficiales en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-abliterated-v3-GGUF-nyras (este) | 0,5B | No disponible | Apache 2.0 | GGUF | Variante abliterated, cuantizada por mradermacher |
| huihui-ai/Qwen2.5-0.5B-Instruct-abliterated-v3 | 0,5B | No disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar del que deriva este repo |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible | Apache 2.0 | safetensors | Modelo original con filtros de seguridad intactos |
| Llama 3.2 1B Instruct | 1,2B | No disponible | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamaño similar con mayor capacidad pero licencia más restrictiva |

## Limitaciones y advertencias

- Alucinaciones: con solo 0,5B parámetros, la tasa de invención de hechos y de errores factuales es alta; no es adecuado para tareas que requieran precisión.
- Sesgos: hereda los sesgos del corpus de entrenamiento de Qwen2.5 y no se documenta ningún proceso de mitigación adicional más allá de la abliteration.
- Abliteration: la supresión de rechazo puede degradar la calidad general del modelo y aumentar la probabilidad de generar contenido dañino, ofensivo o inseguro; requiere filtros externos si se despliega en producción.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y la variante abliterated deben verificarse individualmente para confirmar compatibilidad.
- Contexto e idiomas: no se documenta la longitud de contexto en la ficha; la cobertura multilingüe está declarada pero la calidad en idiomas distintos del inglés y el chino puede ser baja en un modelo de este tamaño.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación comunitaria de las cuantizaciones.
- El repositorio no incluye model card propia; la información técnica procede del modelo base y de la plantilla de mradermacher.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kelvoracorporation/Qwen2.5-0.5B-Instruct-abliterated-v3-GGUF-nyras
- Modelo base: https://huggingface.co/huihui-ai/Qwen2.5-0.5B-Instruct-abliterated-v3
- Cuantizaciones imatrix del mismo modelo: https://huggingface.co/mradermacher/Qwen2.5-0.5B-Instruct-abliterated-v3-i1-GGUF
- Página de cuantizaciones de mradermacher: https://hf.tst.eu/model#Qwen2.5-0.5B-Instruct-abliterated-v3-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
