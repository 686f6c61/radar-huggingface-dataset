# KaroUniform/pollux-judge-32b-FP8

## Resumen

pollux-judge-32b-FP8 es una versión cuantizada en FP8 del modelo ai-forever/pollux-judge-32b, un LLM de 32B parámetros especializado en evaluación automática (LLM-as-a-judge) para ruso, desarrollado en el marco del proyecto POLLUX. Lo publica KaroUniform como artefacto derivado, manteniendo la licencia MIT del original. Su propósito es reducir el coste de servicio del juez original sin alterar su interfaz de prompt ni su formato de salida (`[RESULT] n [END]`), de modo que pueda sustituirse de forma transparente en pipelines existentes.

La arquitectura subyacente es Qwen2 (transformer decoder-only denso) con 32.759.790.592 parámetros totales, según los pesos en safetensors. La cuantización es mixta: la mayor parte de las capas lineales pasa a W8A8 FP8 E4M3 con escalas por bloque de 128×128, mientras que 152 de las 448 matrices lineales permanecen en BF16 por su sensibilidad a la cuantización (proyecciones q/k/v/o de las capas 32-63, todas las lineales de las capas 56-63, `lm_head`, embeddings y normalizaciones).

La relevancia actual es doble: por un lado, demuestra una receta de cuantización FP8 con redondeo GPTQ sobre escalas RTN fijas que se ejecuta con los kernels estándar de block-FP8 (DeepSeek-style) en SGLang y vLLM; por otro, ofrece un juez en ruso servible con menor huella de disco (39,7 GB frente a 65,5 GB) y mayor throughput (×1,43 en prefill y ×1,34 en decode sobre H200 con SGLang), manteniendo una concordancia agregada con expertos humanos estadísticamente indistinguible del BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2) |
| Parametros totales | 32.759.790.592 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 E4M3 W8A8 block-wise (escalas estáticas por bloque 128×128 en pesos, dinámicas por grupo de 128 en activaciones); capas sensibles en BF16; KV cache en BF16 |
| Idiomas soportados | ruso |
| Licencia | MIT |
| Formato de pesos | safetensors con `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de la familia Qwen2 con 32,76B parámetros. Esta versión no reentrena el modelo: aplica cuantización post-entrenamiento. El esquema usa `compressed-tensors` en FP8 E4M3 con pesos estáticos y simétricos (una escala por bloque de 128×128) y activaciones dinámicas (una escala por grupo de 128 valores de un token), la misma ruta de kernels que el FP8 block-wise estilo DeepSeek. Las escalas de bloque son las de round-to-nearest max-abs y no se modifican; GPTQ solo decide a qué valor FP8 se redondea cada peso, con ordenación por activaciones y dampening del 1 % de la diagonal media del Hessiano. Cada Hessiano se construye con las entradas ya cuantizadas a FP8 por grupo de 128, replicando el comportamiento del kernel, y las capas se procesan en orden recibiendo las salidas de las capas ya cuantizadas.

La selección de módulos que permanecen en BF16 se hizo con un mapa de sensibilidad por módulo: KL con teacher forcing respecto al modelo BF16, manteniendo un tipo de módulo a la vez en BF16. Las proyecciones de atención de la segunda mitad de la red y las últimas capas tienen el mayor efecto sobre la distribución de salida. En total, 193 entradas en `quantization_config.ignore`: 152 matrices, `lm_head` y 40 nombres fusionados (`qkv_proj`, `gate_up_proj`) usados por SGLang y vLLM. La calibración empleó 256 secuencias de hasta 4K tokens (459K tokens) más 64 secuencias reservadas, muestreadas de una mezcla de 104.622 prompts construida con datasets rusos con licencia abierta (cultura_ru_edu 31,4 %, T-Wix 31,0 %, GrandMaster-PRO-MAX-Qwen3-synthetic 25,9 %, ru-llm-judge-dataset 3,7 %, habr_qa_sbs 3,6 %, oasst2 3,2 %, HelpSteer3 0,7 %, aya_dataset 0,6 %); el 84 % de los prompts son de estilo juez con instrucción, respuesta, criterio, rúbrica y respuesta de referencia opcional, el 11 % instrucciones generales y el 5 % prompts de juez largos de 8-15K tokens. El error de salida de las matrices cuantizadas pasó a ×0,45 de RTN en calibración y ×0,53 en datos reservados, con un 35 % de códigos cambiados y KL teacher-forced frente a BF16 de 8,14 a 6,58 (×10⁻⁴) medido en SGLang. El cómputo total fue de unos 30 minutos en una H200. No se aplicó entrenamiento por gradiente.

## Capacidades

- Evaluación automática de respuestas (LLM-as-a-judge) con formato de salida estructurado `[RESULT] n [END]`.
- Puntuación según criterio y rúbrica, con soporte de respuesta de referencia opcional.
- Evaluación de prompts largos de juez (8-15K tokens en la mezcla de calibración).
- Generación de texto conversacional en ruso.
- Razonamiento sobre instrucciones generales (11 % de la mezcla de calibración).
- Tareas fundamentadas en documento dentro del flujo de evaluación.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta modo thinking, visión ni audio en la información disponible.
- Capacidad multilingüe limitada al ruso según la model card; no se documentan otros idiomas.

## Casos de uso

- Evaluación automática de respuestas de asistentes en ruso: el modelo recibe instrucción, respuesta, criterio y rúbrica y devuelve una puntuación numérica en el formato `[RESULT] n [END]`, sustituyendo revisiones humanas en lotes grandes con concordancia agregada indistinguible del BF16.
- A/B testing de modelos generativos en producción: sirve como juez para comparar pares de respuestas sobre el mismo prompt y rúbrica, aprovechando el throughput de decode de 75 tok/s en single stream sobre H200.
- Control de calidad de respuestas en pipelines RAG: evalúa si la respuesta está fundamentada en el documento de referencia usando la variante de juez con respuesta de referencia opcional.
- Filtrado de datasets sintéticos: puntúa respuestas generadas por modelos pequeños antes de incorporarlas a un corpus de entrenamiento, con el coste reducido que aporta el FP8.
- Evaluación de prompts largos: el modelo fue calibrado con prompts de juez de 8-15K tokens, por lo que es adecuado para evaluar respuestas extensas o contextos documentales largos.
- Servicio de evaluación como API interna: al mantener la interfaz del BF16 original, puede desplegarse en SGLang o vLLM y sustituir al modelo original sin cambios en el código cliente.
- Investigación en cuantización: sirve como referencia reproducible de una receta FP8 con GPTQ sobre escalas RTN fijas y mapa de sensibilidad por módulo, útil para estudiar el impacto de la cuantización en tareas de juicio.

## Benchmarks y rendimiento

Datos publicados en la model card (comparación BF16 original frente a esta versión FP8):

| Metrica | BF16 original | pollux-judge-32b-FP8 |
|---|---|---|
| Peso en disco | 65,5 GB | 39,7 GB |
| Throughput de prefill (H200, SGLang) | 9.762 tok/s | 13.979 tok/s (×1,43) |
| Decode, single stream | 56 tok/s | 75 tok/s (×1,34) |
| Paso de decode, batch 32 | 24,3 ms | 19,8 ms (×1,22) |
| MAE frente a puntuaciones de expertos (POLLUX, 1.500 ítems) | 0,527 | 0,527 |
| Misma puntuación que el BF16 (greedy) | 97,3 % (BF16 frente a su propia repetición) | 94,3 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el peso en disco es de 39,7 GB, por lo que se requiere al menos esa cifra más overhead de activaciones y KV cache en BF16.
- GPU recomendadas: NVIDIA Hopper y Blackwell, según la model card (H200 usada para las mediciones de throughput y para el cómputo de calibración).
- No cabe en GPUs de consumo convencionales de 24 GB; requiere GPUs de centro de datos o configuraciones multi-GPU.
- Opciones de despliegue: SGLang y vLLM (kernels estándar de block-FP8), transformers; se documenta compatibilidad con text-generation-inference y endpoints compatibles según los tags.
- No se recomienda `--kv-cache-dtype fp8_e4m3`: la model card indica que el KV cache FP8 sin escalas calibradas degrada la calidad de forma apreciable.
- Latencia y throughput medidos: prefill 13.979 tok/s, decode 75 tok/s en single stream y 19,8 ms por paso de decode en batch 32, todo sobre H200 con SGLang.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| pollux-judge-32b-FP8 | 32,76B | no disponible | FP8 E4M3 block-wise (compressed-tensors) | MIT | Juez en ruso, 39,7 GB en disco, 75 tok/s decode en H200 |
| ai-forever/pollux-judge-32b | 32,76B | no disponible | BF16 | MIT | Modelo base sin cuantizar, 65,5 GB en disco, 56 tok/s decode en H200 |
| Alternativas de juez en ruso de tamano comparable | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo está especializado en ruso; no se documenta rendimiento en otros idiomas.
- La concordancia agregada con expertos es estadísticamente indistinguible del BF16, pero los veredictos individuales cambian aproximadamente el doble de a menudo que el BF16 entre sus propias ejecuciones (94,3 % de coincidencia greedy frente a 97,3 % del BF16 consigo mismo). Para decisiones individuales de alto riesgo conviene revisión humana.
- No usar KV cache en FP8 sin escalas calibradas: la model card reporta degradación notable de calidad.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia MIT, permisiva para uso comercial, pero conviene verificar las licencias de los datasets de calibración si se redistribuye el artefacto (T-Wix es ODC-BY 1.0 y parte de ru-llm-judge-dataset deriva de RuBQ bajo CC-BY-SA-4.0).
- El repositorio registra 20 descargas y 0 likes en el momento de la consulta, lo que sugiere validación comunitaria limitada.
- La fecha de creación del repositorio (2026-10-30) es posterior a la fecha habitual de referencia; verificar la vigencia del artefacto antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KaroUniform/pollux-judge-32b-FP8
- Modelo base: https://huggingface.co/ai-forever/pollux-judge-32b
- Proyecto POLLUX: https://github.com/ai-forever/POLLUX
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Dataset deepvk/cultura_ru_edu: https://huggingface.co/datasets/deepvk/cultura_ru_edu
- Dataset t-tech/T-Wix: https://huggingface.co/datasets/t-tech/T-Wix
- Dataset RefalMachine/GrandMaster-PRO-MAX-Qwen3-synthetic: https://huggingface.co/datasets/RefalMachine/GrandMaster-PRO-MAX-Qwen3-synthetic
- Dataset AtesiT/ru-llm-judge-dataset: https://huggingface.co/datasets/AtesiT/ru-llm-judge-dataset
- Dataset RuBQ (ai-forever/rubq-retrieval): https://huggingface.co/datasets/ai-forever/rubq-retrieval
- Dataset Vikhrmodels/habr_qa_sbs: https://huggingface.co/datasets/Vikhrmodels/habr_qa_sbs
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset nvidia/HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Modelo Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo SmolLM2-1.7B-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Paper referenciado en los tags (arxiv:2505.24616): https://arxiv.org/abs/2505.24616
