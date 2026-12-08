# mradermacher/INEX8-7B-GGUF

## Resumen

INEX8-7B es un modelo de lenguaje de 7.241.732.096 parámetros (aproximadamente 7,24 mil millones) resultado de una fusión de modelos (merge) realizada con las herramientas mergekit y lazymergekit. El modelo original fue publicado por el usuario MSL7, y esta ficha corresponde a la versión cuantizada en formato GGUF elaborada por mradermacher, un conocido publicador de cuantizaciones para el ecosistema llama.cpp.

La model card identifica como componentes de la fusión los modelos liminerity/merge3 y yam-peleg/Experiment26-7B, lo que sitúa a INEX8-7B en la categoría de los merges experimentales de la comunidad, orientados a combinar las fortalezas de distintos modelos base sin un entrenamiento adicional desde cero. El modelo está declarado únicamente para inglés y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha reside en su utilidad práctica: al ofrecer 11 cuantizaciones GGUF distintas, desde Q2_K (2,8 GB) hasta f16 (14,6 GB), permite desplegar un modelo de 7B en hardware de consumo muy variado, desde portátiles con poca VRAM hasta estaciones de trabajo. No obstante, la información pública disponible sobre arquitectura interna, datos de entrenamiento y rendimiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de los modelos base fusionados; detalles no disponibles) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base MSL7/INEX8-7B en formato transformers/safetensors |

## Arquitectura y entrenamiento

INEX8-7B es el producto de una fusión de modelos (model merge) realizada con mergekit y lazymergekit, técnicas que combinan los pesos de dos o más modelos preentrenados sin necesidad de un nuevo ciclo de entrenamiento. Según los tags de la model card, los modelos de origen son liminerity/merge3 y yam-peleg/Experiment26-7B, ambos modelos de 7B de la comunidad. No se dispone de información sobre la estrategia exacta de fusión (SLERP, TIES, DARE, passthrough u otras), el ratio de mezcla ni las capas afectadas.

No hay datos públicos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste fino supervisado. Al tratarse de un merge, el modelo hereda las características de sus componentes, pero la model card no documenta innovaciones técnicas específicas como decodificación especulativa, atención lineal o modos de razonamiento extendido. Esta versión concreta es una cuantización estática en GGUF del modelo original, sin cuantizaciones ponderadas ni imatrix disponibles según el autor.

## Capacidades

- Generación de texto en inglés: el modelo está declarado únicamente para el idioma inglés, sin soporte multilingüe documentado.
- Razonamiento general y conversación: al ser un merge de modelos de 7B orientados a instrucciones, se espera capacidad de diálogo multi-turno, aunque no hay evaluación publicada que lo confirme.
- Generación de código y matemáticas: capacidad no verificada; depende de los modelos base fusionados, sin benchmarks disponibles.
- Tool calling / function calling: no disponible; no se documenta soporte explícito.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (visión, audio, modo thinking): no disponibles; es un modelo exclusivamente de texto.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Experimentación con merges de la comunidad: investigadores que estudian el efecto de las técnicas de fusión pueden comparar INEX8-7B con sus modelos de origen para analizar cómo se combinan las capacidades, usando las cuantizaciones Q4_K_M o Q5_K_M como referencia de calidad.
- Despliegue en portátiles con poca VRAM: la cuantización Q2_K (2,8 GB) o Q3_K_S (3,3 GB) permite ejecutar el modelo en GPUs de gama baja o incluso en CPU, útil para pruebas locales de generación de texto en inglés.
- Prototipado rápido de chatbots en inglés: con Q4_K_S (4,2 GB) se puede montar un servicio de conversación básico en una RTX 3060 o superior, aprovechando el formato GGUF con llama.cpp u Ollama.
- Evaluación comparativa de cuantizaciones: el amplio abanico de 11 cuantizaciones permite medir la degradación de perplejidad entre Q2_K y Q8_0 para estudiar el impacto de la compresión en modelos fusionados.
- Generación de texto en entornos con recursos limitados: la versión Q4_K_M (4,5 GB) es adecuada para tareas de redacción y resumen en inglés en estaciones de trabajo modestas, sin requisitos de GPU dedicada de gama alta.
- Base para ajuste fino ligero (LoRA): partiendo del modelo original en safetensors (MSL7/INEX8-7B), se podría aplicar un ajuste LoRA para adaptar el modelo a dominios concretos en inglés, aunque la falta de documentación sobre su entrenamiento añade incertidumbre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~2,8 GB; Q3_K_S ~3,3 GB; Q4_K_S ~4,2 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB. Añadir margen para el contexto KV cache (típicamente 1-2 GB adicionales según longitud de contexto).
- GPU recomendadas: para Q4_K_M, una RTX 3060 (12 GB) o RTX 4060 Ti (16 GB) es suficiente; para Q8_0, se recomienda RTX 4070 Ti Super o superior; para f16, una RTX 4090 (24 GB) o A100/H100.
- ¿Cabe en GPU de consumo? Sí: todas las cuantizaciones hasta Q8_0 caben en GPUs de consumo con 8 GB o más de VRAM; incluso Q2_K y Q3_K_S pueden ejecutarse en iGPU o CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Para el modelo original en safetensors, transformers con aceleración CUDA.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del backend. Como referencia orientativa para un 7B en Q4_K_M con llama.cpp en una RTX 4090, se suele observar un throughput de decenas de tokens por segundo, pero no hay medición publicada para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| INEX8-7B (esta ficha) | 7,24B | no disponible | Apache 2.0 | GGUF, safetensors | Merge comunitario, solo inglés, sin benchmarks |
| Mistral-7B-Instruct | 7,24B | 32k (v0.2/v0.3) | Apache 2.0 | safetensors, GGUF | Modelo base ampliamente documentado, benchmarks públicos |
| Llama-3.1-8B-Instruct | 8,03B | 128k | Llama 3.1 Community License | safetensors, GGUF | Mayor contexto y ecosistema, licencia con restricciones |
| Qwen2.5-7B-Instruct | 7,62B | 128k | Apache 2.0 | safetensors, GGUF | Multilingüe, benchmarks publicados, tool calling |

La comparación con Mistral-7B, Llama-3.1-8B y Qwen2.5-7B es orientativa: son alternativas de tamaño similar con documentación y evaluación públicas, mientras que INEX8-7B carece de benchmarks y de información sobre su contexto, lo que dificulta una comparación rigurosa.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay evaluación publicada de MMLU, HumanEval, GSM8K ni otras métricas, por lo que el rendimiento real es desconocido.
- Solo inglés: la model card declara únicamente el idioma inglés; el uso en castellano u otros idiomas no está soportado ni evaluado.
- Contexto desconocido: no se documenta la longitud de ventana de contexto, lo que impide planificar aplicaciones con contexto largo.
- Riesgo de alucinación: al ser un merge sin documentación de entrenamiento ni alineación, el riesgo de generar información falsa es comparable o superior al de modelos con RLHF documentado.
- Sesgos desconocidos: no hay información sobre la composición del dataset ni sobre evaluaciones de sesgo; se heredan los sesgos de los modelos base.
- Linaje de fusión opaco: la estrategia de merge, los ratios y las capas afectadas no están documentados, lo que dificulta reproducir o auditar el modelo.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de modelos de la comunidad conviene verificar que los modelos base (liminerity/merge3, yam-peleg/Experiment26-7B) no impongan restricciones adicionales.
- Cuantizaciones estáticas sin imatrix: el autor indica que no hay cuantizaciones ponderadas ni imatrix, lo que puede implicar mayor degradación en cuantizaciones bajas (Q2_K, Q3_K) frente a alternativas con calibración.
- Modelo de nicho: con 139 descargas y 0 likes en el momento de la consulta, la comunidad de usuarios es muy reducida, lo que limita el soporte y la validación externa.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/mradermacher/INEX8-7B-GGUF
- Modelo base original: https://huggingface.co/MSL7/INEX8-7B
- Página de descargas del autor: https://hf.tst.eu/model#INEX8-7B-GGUF
- Modelo componente: https://huggingface.co/liminerity/merge3
- Modelo componente: https://huggingface.co/yam-peleg/Experiment26-7B
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
