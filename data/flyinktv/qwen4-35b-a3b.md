# flyinktv/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el repositorio flyinktv en Hugging Face bajo licencia Apache 2.0. Se presenta como parte de la serie abierta Qwen4, construida sobre una arquitectura hibrida que combina atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) con un esquema de mezcla de expertos (MoE) de grano fino. El modelo declara 35.000 millones de parametros con solo 3.000 millones activos por token, mas 20.000 millones adicionales en embeddings n-gram y 2.000 millones en un modulo MTP (multi-token prediction).

La propuesta central es la eficiencia en secuencias largas: la ventana de contexto nativa alcanza 1.048.576 tokens, y el diseno de cache reducido busca abaratar la inferencia en escenarios de agentes de largo horizonte. El modelo incorpora un encoder de vision, lo que lo situa en la categoria image-text-to-text, y se distribuye en formato safetensors compatible con Transformers, vLLM, SGLang y TokenSpeed.

Es relevante porque combina tres tendencias actuales: arquitecturas hibridas para contexto masivo, MoE de alta esparsidad para reducir coste por token y capacidades agenticas de multiples pasos. No obstante, el repositorio no incluye datos verificables de benchmarks en texto y el autor no es el equipo oficial de Qwen, por lo que conviene tratar las cifras de la model card con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con encoder de vision |
| Parametros totales | 56.823.261.843 (dato real de safetensors); 35B declarados en LM + 20B n-gram + 2B MTP |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | No disponible (la model card no detalla formatos; repo solo en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguido de 1 x (Qwen Sparse Attention -> MoE). La dimension oculta es 2048. Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida. El presupuesto de atencion dispersa es de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos con dimension intermedia 512, de los cuales se activan 8 enrutados mas 1 compartido. Ademas hay un modulo Gated Residual con 4 ramas y rango de cuello de botella 256, un embedding de tokens de 248.320 entradas (con padding) y un embedding n-gram de 10 millones de bigramas y trigramas en la capa 2. El modulo MTP consta de 1 capa entrenada con multiples pasos, orientada a decodificacion especulativa y prediccion multi-token.

La model card indica que el modelo ha pasado por preentrenamiento y postentrenamiento, pero no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica el tamano ni la arquitectura del encoder de vision mas alla de su presencia.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con niveles de esfuerzo de pensamiento que la model card describe como mejor separados.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), util para tareas de comprension visual.
- Capacidades de codigo, con enfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: la model card menciona Terminal Bench, APEX-Agents y AutomationBench como referencias de evaluacion.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso por nivel de esfuerzo.
- Soporte de contexto de hasta 1.048.576 tokens, adecuado para documentos extensos y sesiones de agente prolongadas.
- Compatibilidad con motores de inferencia de produccion (vLLM, SGLang, TokenSpeed).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque la orientacion agentica lo sugiere.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de repositorios completos: con 1M de tokens de contexto, el modelo puede ingerir arboles de codigo extensos, issues y documentacion en una sola ventana para responder preguntas de arquitectura o generar parches coherentes.
- Agentes de automatizacion de escritorio y terminal: la orientacion a Terminal Bench y AutomationBench sugiere su uso en pipelines que ejecutan comandos, interpretan salidas y corrigen errores de forma iterativa.
- Desarrollo frontend asistido: dado el enfasis en entregables visuales, puede generar componentes, revisar capturas de pantalla y proponer cambios de UI a partir de imagenes de referencia.
- Procesamiento de documentos largos con vision: contratos, informes o manuales escaneados combinados con texto de miles de paginas, aprovechando el encoder visual y el contexto masivo.
- Atencion al cliente con historial extenso: conversaciones multi-turno que requieren recordar interacciones previas y adjuntar capturas o imagenes del usuario.
- Generacion de codigo en CI/CD: integracion via vLLM o SGLang para revisiones automatizadas de pull requests, con contexto suficiente para evaluar el impacto de un cambio en todo el repositorio.
- Investigacion sobre eficiencia de inferencia: la combinacion de atencion lineal, atencion dispersa y MoE lo convierte en un banco de pruebas para estudiar coste por token y cache footprint en secuencias largas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en formato texto en la informacion proporcionada. No se han publicado resultados numericos verificables de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio pesa 113,7 GB, por lo que se necesita al menos un nodo con 2 x H100 80 GB o 4 x A100 80 GB para cargar los pesos completos.
- Cuantizacion a 8 bits: aproximadamente 57 GB, viable en 1 x H100 80 GB o 2 x A100 40 GB.
- Cuantizacion a 4 bits: aproximadamente 28-30 GB, viable en 1 x RTX 4090 24 GB solo con offload parcial; en 2 x RTX 4090 o 1 x A6000 48 GB cabe con holgura.
- GPU recomendadas: H100 80 GB, H100 NVL, A100 80 GB, L40S 48 GB para produccion; RTX 4090, RTX 5090 y A6000 para experimentacion local con cuantizacion.
- Despliegue: vLLM, SGLang y TokenSpeed recomendados por el autor para produccion; Transformers para prototipado. No se confirma soporte de llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card afirma ganancias de eficiencia en secuencias largas pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 56,8B reales (35B LM) | 3B | 1.048.576 | Apache 2.0 | Hibrido lineal + disperso, vision, n-gram |
| Qwen3-MoE (referencia generica) | ~30B | ~3B | 32.768-131.072 | Apache 2.0 | Sin vision, contexto menor |
| DeepSeek-V3 (referencia) | 671B | 37B | 128.000 | MIT | MoE clasico, sin contexto de 1M |
| Llama 4 Scout (referencia) | 109B | 17B | 10.000.000 | Llama Community | MoE con vision, licencia restrictiva |

Los datos de los modelos comparados son orientativos y pueden no coincidir con las versiones exactas; no se dispone de comparativas de rendimiento verificables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio pertenece al usuario flyinktv, no al equipo oficial de Qwen; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en produccion.
- El numero de parametros reales (56,8B) supera ampliamente los 35B declarados en el nombre, debido a los embeddings n-gram y al modulo MTP; esto afecta al calculo de VRAM y al coste de almacenamiento.
- No hay datos publicados de benchmarks en formato verificable ni resultados numericos de MMLU, HumanEval o GSM8K en la informacion disponible.
- No se especifican los idiomas soportados ni el comportamiento multilingue, lo que limita su uso en entornos no ingleses sin evaluacion previa.
- Riesgo de alucinacion inherente a los modelos generativos; en tareas agenticas con acceso a herramientas el riesgo de acciones erroneas es mayor.
- No se detalla la composicion del dataset de entrenamiento, por lo que no se pueden evaluar sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de una publicacion de terceros no se garantiza el cumplimiento de posibles restricciones del modelo original de Qwen.
- El contexto de 1M tokens requiere tecnicas de atencion eficiente; el rendimiento real puede degradarse en los extremos de la ventana si no se usa un motor compatible (vLLM, SGLang, TokenSpeed).
- La model card no documenta el proceso de postentrenamiento ni si se aplicaron filtros de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/flyinktv/Qwen4-35B-A3B
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
