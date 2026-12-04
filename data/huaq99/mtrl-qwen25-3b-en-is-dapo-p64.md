# huaq99/mtrl-qwen25-3b-en-is-dapo-p64

## Resumen

El modelo `mtrl-qwen25-3b-en-is-dapo-p64` es un adaptador LoRA para traducción automática del inglés al islandés, desarrollado por el usuario huaq99 y publicado en Hugging Face. No se trata de un modelo completo, sino de un ajuste fino mediante PEFT sobre el modelo base Qwen2.5-3B-Instruct de Alibaba, que conserva la arquitectura transformer densa del original con 3.000 millones de parámetros. El adaptador resuelve un problema muy concreto: mejorar la calidad de traducción en un par de idiomas de bajos recursos como el islandés, donde los modelos generalistas suelen rendir por debajo de lo deseable.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de uso especializado de ajuste fino con DAPO (una variante de optimización por preferencias) sobre un modelo instruct pequeño, lo que lo hace desplegable en hardware modesto. Por otro, ilustra el ecosistema de adaptadores LoRA que reutilizan pesos base ya disponibles, reduciendo el coste de almacenamiento y entrenamiento. El repositorio ocupa apenas 0,5 GB, lo que confirma que solo se distribuyen los pesos del adaptador y no el modelo completo.

El modelo se publicó el 2 de diciembre de 2026 y, en el momento de redactar esta ficha, cuenta con 14 descargas y ningún "like". La información técnica disponible es escasa y se limita a la model card del autor, por lo que muchos parámetros se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) con adaptador LoRA |
| Parametros totales | 3.000 millones (modelo base Qwen2.5-3B-Instruct); adaptador LoRA de tamaño no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, según la documentación de Qwen) |
| Tipos de cuantizacion | No disponible; el ejemplo de la model card usa `torch.float32` |
| Idiomas soportados | Inglés (en) e islandés (is) |
| Licencia | qwen-research (licencia del modelo base Qwen2.5-3B-Instruct) |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el base por separado |
| Libreria | peft |
| Pipeline | translation |
| Tamano del repositorio | 0,5 GB |
| Revision del modelo base | aa8e72537993ba99e69dfaafa59ed015b17504d1 |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3.000 millones de parámetros con atención causal estándar. El ajuste fino se realiza mediante LoRA (Low-Rank Adaptation), que congela los pesos del modelo base e inyecta matrices de bajo rango entrenables en las capas de atención y proyección. Esto permite adaptar el modelo a la traducción en/→is con un coste de almacenamiento reducido (0,5 GB en el repositorio) y sin necesidad de reentrenar el modelo completo.

El entrenamiento emplea DAPO (Decoupled Clip and Dynamic sAmpling Policy Optimization), una variante de optimización por preferencias orientada a tareas de generación. La model card indica que esta versión es una continuación "G16/B32" del paso 32 de un experimento "G64", y que el estado del optimizador y del generador de números aleatorios se conserva en el archivo de experimentos local del autor, pero no se publica. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo una fase de RLHF adicional. La evaluación se realizó sobre 198 documentos reconstruidos del proyecto WMT26 con decodificación greedy segmento a segmento.

## Capacidades

- Traducción automática del inglés al islandés, su tarea principal y pipeline declarado.
- Generación de texto instructivo heredada del modelo base Qwen2.5-3B-Instruct (razonamiento, código, matemáticas básicas), aunque el ajuste fino puede degradar estas capacidades en favor de la traducción.
- Seguimiento de instrucciones conversacionales multi-turno, gracias a la naturaleza instruct del base.
- Soporte de tool calling y function calling heredado del base Qwen2.5 (no verificado tras el ajuste).
- Capacidades multilingües limitadas a los pares en/is declarados; el resto de idiomas del base pueden verse afectados por el ajuste.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Traducción de documentación técnica del inglés al islandés: el adaptador está entrenado específicamente para este par y puede integrarse en pipelines de localización para traducir manuales, guías y textos de producto con un BLEU de 22,0 sobre el conjunto de evaluación del autor.
- Localización de interfaces y contenido web: dado su tamaño de 3B, puede desplegarse en servidores modestos para traducir cadenas de texto y contenido editorial en lotes, con latencia baja en GPU consumer.
- Traducción de artículos periodísticos y contenido editorial: el ajuste sobre documentos reconstruidos de WMT26 sugiere familiaridad con prosa formal; útil para medios islandeses que publiquen contenido traducido del inglés.
- Investigación en traducción de bajos recursos: sirve como punto de partida reproducible para experimentar con DAPO y LoRA en pares de idiomas con pocos datos, ya que el adaptador es ligero y el base es abierto.
- Generación de subtítulos y transcripciones traducidas: combinado con un sistema ASR en inglés, puede traducir segmentos cortos al islandés para subtitulado, aprovechando la decodificación segmento a segmento documentada.
- Evaluación comparativa de adaptadores LoRA: al ser un adaptador pequeño y con métricas publicadas, resulta útil como baseline en estudios sobre eficiencia de ajuste fino frente a modelos completos.
- Traducción asistida en entornos con requisitos de privacidad: al poder ejecutarse en local sobre una GPU consumer, permite traducir documentos sensibles sin enviarlos a servicios en la nube.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WMT26 (198 documentos reconstruidos) | BLEU | 22,003 |
| WMT26 (198 documentos reconstruidos) | chrF++ | 41,223 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las métricas anteriores son corpus-level con decodificación greedy segmento a segmento y no constituyen una clasificación humana oficial.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32 (como en el ejemplo de la model card): aproximadamente 12 GB para el base de 3B más el adaptador; en fp16/bf16 bajaría a unos 6-7 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción con mayor throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en cuantización de 8 bits, y en 6 GB con cuantización de 4 bits (estimación, no verificada en la model card).
- Opciones de despliegue: transformers + PEFT (documentado por el autor), vLLM y TGI requerirían fusionar el adaptador con el base previamente; llama.cpp y Ollama necesitarían conversión a GGUF tras la fusión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mtrl-qwen25-3b-en-is-dapo-p64 | 3B (base) + LoRA | No disponible (base: 32k) | Adaptador LoRA para en→is | qwen-research | Hugging Face (14 descargas) |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens | Modelo instruct generalista | qwen-research | Hugging Face (ampliamente usado) |
| Modelos NMT dedicados en→is (p. ej. MarianMT, NLLB) | 0,2B-0,6B | 512-1024 tokens | Traducción neuronal dedicada | Varía (MIT, CC-BY-NC) | Hugging Face |

No se dispone de datos de rendimiento comparables de otros adaptadores en→is en la información proporcionada, por lo que la comparación cuantitativa de calidad no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al heredar el base Qwen2.5, puede reproducir sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinación: presente, especialmente en segmentos largos o ambiguos; la model card no reporta análisis de fidelidad.
- Limitaciones de idioma: solo se declaran en e is; el ajuste puede degradar el rendimiento en otros idiomas del base.
- Restricciones de licencia: la licencia qwen-research impone condiciones para uso comercial; es necesario revisar el archivo LICENSE del modelo base antes de desplegarlo en producción.
- Dependencia del modelo base: requiere cargar Qwen2.5-3B-Instruct en la revisión exacta indicada; usar otra revisión puede romper la compatibilidad del adaptador.
- Métricas no oficiales: el BLEU y chrF++ publicados son corpus-level sobre 198 documentos reconstruidos, no una evaluación humana ni un ranking oficial de WMT.
- Estado del experimento: el autor indica que el estado del optimizador y del RNG no se publican, lo que limita la reproducibilidad exacta del entrenamiento.
- Sin datos de cuantización ni de latencia: no hay información sobre el impacto de cuantizar el adaptador o el base fusionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huaq99/mtrl-qwen25-3b-en-is-dapo-p64
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Librería PEFT: https://github.com/huggingface/peft
- Documentación de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
