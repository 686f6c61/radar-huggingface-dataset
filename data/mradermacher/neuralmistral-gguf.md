# mradermacher/Neuralmistral-GGUF

## Resumen

Neuralmistral-GGUF es la colección de cuantizaciones en formato GGUF publicada por mradermacher del modelo Kiruthikarthi/Neuralmistral, un merge de modelos de 7.241.732.096 parámetros construido con mergekit y lazymergekit. El merge combina OpenPipe/mistral-ft-optimized-1218 y mlabonne/NeuralHermes-2.5-Mistral-7B, dos derivados de la familia Mistral-7B, por lo que hereda la arquitectura transformer densa típica de esa familia.

El valor práctico de este repositorio no está en el modelo en sí, sino en la disponibilidad de cuantizaciones estáticas en 12 variantes (desde Q2_K de 2,8 GB hasta f16 de 14,6 GB) que permiten ejecutar un modelo de 7.2B parámetros en GPU de consumo y CPU mediante llama.cpp y derivados. El repositorio se publicó el 29 de diciembre de 2024 y acumula 308 descargas y 1 like en el Hub.

La ficha debe leerse con cautela: la model card del cuantizador es puramente mecánica y no documenta licencia, contexto, datos de entrenamiento ni benchmarks, y el modelo base tampoco aporta esa información en los metadatos disponibles. Todos los campos no documentados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-7B, según los modelos fusionados) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) |

## Arquitectura y entrenamiento

El modelo base Kiruthikarthi/Neuralmistral es un merge generado con mergekit y lazymergekit a partir de OpenPipe/mistral-ft-optimized-1218 y mlabonne/NeuralHermes-2.5-Mistral-7B. Ambos son ajustes de Mistral-7B, por lo que la arquitectura resultante es un transformer denso de aproximadamente 7.2B parámetros con atención de ventana deslizante y vocabulario Mistral/SentencePiece, aunque la model card no detalla el método de fusión exacto (lineal, SLERP, TIES, DARE u otro) ni los hiperparámetros utilizados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia fusión de pesos. Los archivos GGUF son cuantizaciones estáticas del modelo original, sin cuantizaciones ponderadas ni imatrix publicadas por el autor en el momento de la consulta; la model card indica que podrían solicitarse mediante una discusión comunitaria.

## Capacidades

- Generación de texto en inglés, heredada de los modelos Mistral-7B fusionados.
- Razonamiento y respuesta a instrucciones, dado que ambos modelos origen son ajustes instruccionales.
- Generación de código y matemáticas básicas: NeuralHermes-2.5 se entrena con datos de instrucciones y OpenPipe/mistral-ft-optimized-1218 está orientado a instrucciones optimizadas.
- Conversación multi-turno con formato de chat estilo Mistral (no documentado explícitamente, pero esperable por herencia).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Modo «thinking» o visión/audio: no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: el modelo puede ejecutarse en una RTX 4090 o incluso en portátiles con GPU de 8-12 GB usando Q4_K_M (4,5 GB) o Q5_K_M (5,2 GB), lo que permite iterar en desarrollo sin depender de APIs externas.
- Despliegue en CPU con llama.cpp u Ollama: la cuantización Q4_K_S (4,2 GB) o IQ4_XS (4,0 GB) permiten servir el modelo en servidores sin GPU para tareas de resumen, clasificación o generación de texto de baja concurrencia.
- Generación de código en entornos con restricciones de red: al ser un GGUF autocontenido, se puede integrar en pipelines internos de desarrollo que no tienen acceso a servicios en la nube, usando Q6_K o Q8_0 para maximizar calidad.
- Evaluación comparativa de merges: investigadores que analizan el efecto de la fusión de pesos pueden usar las distintas cuantizaciones para medir la degradación de calidad de Q2_K a Q8_0 sobre el mismo modelo base.
- Educación y experimentación con cuantización: la disponibilidad de 12 variantes en un solo repositorio facilita reproducir estudios sobre el impacto de la cuantización en perplejidad y calidad, como los gráficos enlazados en la model card.
- Chat de soporte en inglés de baja latencia: con Q4_K_M y llama.cpp se obtiene una latencia por token adecuada para asistentes de un solo turno en entornos de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del cuantizador no incluye métricas de MMLU, HumanEval, GSM8K ni perplejidad, y los metadatos del Hub tampoco aportan resultados del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3 GB (Q2_K, 2,8 GB de pesos) y 16 GB (f16, 14,6 GB de pesos), sumando aproximadamente 0,5-1,5 GB de overhead de contexto KV cache según la longitud de secuencia.
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 para Q5_K_M y superiores; RTX 4090, A10G, L4 o A100 para Q8_0 y f16 con contexto largo y mayor concurrencia.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con 8 GB o más usando Q4_K_S (4,2 GB) o Q4_K_M (4,5 GB); en GPUs de 6 GB con Q3_K_M (3,6 GB) o Q2_K (2,8 GB), con pérdida de calidad apreciable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; al ser un formato GGUF, no es directamente compatible con vLLM en su configuración estándar (vLLM requiere safetensors o AWQ/GPTQ).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato principal | Notas |
|---|---|---|---|---|---|
| mradermacher/Neuralmistral-GGUF | 7,24B | No disponible | No disponible | GGUF | Merge cuantizado; 12 variantes; solo inglés |
| mlabonne/NeuralHermes-2.5-Mistral-7B | 7,24B | 32.768 (según la familia Mistral-7B) | Apache 2.0 (heredada de Mistral) | Safetensors | Uno de los dos modelos origen del merge |
| OpenPipe/mistral-ft-optimized-1218 | 7,24B | 32.768 (según la familia Mistral-7B) | Apache 2.0 (heredada de Mistral) | Safetensors | El otro modelo origen del merge |
| Mistral-7B-Instruct-v0.2 | 7,24B | 32.768 | Apache 2.0 | Safetensors | Referencia de la familia; contexto y licencia documentados |

La comparativa se limita a los modelos origen porque no se dispone de benchmarks del merge que permitan comparar calidad. El contexto de 32.768 tokens de los modelos Mistral-7B es una expectativa heredada, no un dato confirmado en la model card de Neuralmistral.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; los modelos origen declaran Apache 2.0, pero el merge no documenta licencia propia y conviene verificar el repositorio base Kiruthikarthi/Neuralmistral antes de usarlo en producción.
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación: al ser un merge de modelos de 7B sin benchmarks publicados, no hay evidencia de su fiabilidad en tareas factuales ni de su calibración.
- Contexto: la longitud de contexto no está documentada en ninguna de las fichas disponibles; asumir 32.768 tokens es una extrapolación de la familia Mistral-7B.
- Calidad de cuantizaciones bajas: la propia model card advierte que Q3_K_M es de "lower quality" y que f16 es "overkill"; Q2_K y Q3_K_S degradan notablemente la calidad.
- Sin cuantizaciones imatrix: el autor indica que no hay cuantizaciones ponderadas o imatrix publicadas en el momento de la consulta, lo que limita la calidad de las variantes de baja precisión.
- Método de merge no documentado: se desconoce si la fusión fue lineal, SLERP, TIES o DARE, lo que impide reproducir el modelo o evaluar su comportamiento esperado.
- Tamaño del repositorio: 63,9 GB en total; descargar todas las variantes es innecesario y conviene seleccionar una sola cuantización.
- Popularidad baja: 308 descargas y 1 like indican escasa validación comunitaria del modelo.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Neuralmistral-GGUF
- Modelo base: https://huggingface.co/Kiruthikarthi/Neuralmistral
- Modelo origen 1: https://huggingface.co/OpenPipe/mistral-ft-optimized-1218
- Modelo origen 2: https://huggingface.co/mlabonne/NeuralHermes-2.5-Mistral-7B
- Página de vista general del cuantizador: https://hf.tst.eu/model#Neuralmistral-GGUF
- README de referencia de TheBloke para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Página de solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
