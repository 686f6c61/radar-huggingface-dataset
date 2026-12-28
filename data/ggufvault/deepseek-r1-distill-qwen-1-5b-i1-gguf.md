# ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-i1-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-i1-GGUF es un paquete de archivos GGUF cuantizados del modelo DeepSeek-R1-Distill-Qwen-1.5B, publicado por el repositorio comunitario ggufvault. El modelo base, desarrollado por DeepSeek, es un Qwen2ForCausalLM de 1,78 mil millones de parametros destilado a partir del razonamiento del modelo DeepSeek-R1. Esta ficha se centra en la distribucion GGUF i1 (basada en iMatrix), que permite ejecutar el modelo en local con llama.cpp, Ollama, LM Studio o Jan sin requisitos de hardware elevados.

La relevancia de esta version reside en que ofrece el modelo de razonamiento destilado de DeepSeek en un formato optimizado para inferencia local en CPU o GPU de consumo, con diferentes niveles de cuantizacion no lineal (IQ4_NL, IQ4_XS, IQ3_M) y proteccion de tensores de embedding y salida en Q8_0. El contexto maximo publicado es de 131.072 tokens (128K), lo que lo convierte en una opcion interesante para tareas de razonamiento, codigo y matematicas en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix / i1-GGUF); Q8_0/Q6_K/Q5_K_M/Q4_K_M en repositorio separado |
| Idiomas soportados | No disponible (no declarado en la model card; el modelo base se asocia habitualmente a ingles y chino) |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con arquitectura Qwen2ForCausalLM de 1,78B de parametros. Se trata de un modelo denso, no MoE, resultante del proceso de destilacion de DeepSeek-R1, donde el modelo grande de razonamiento actua como profesor para transferir capacidades de chain-of-thought a un modelo mas pequeño de la familia Qwen2. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el proceso de destilacion.

La version cuantizada i1-GGUF se ha construido con llama.cpp usando cuantizacion no lineal IQ* con proteccion de tensores (perfil `sota_protect`) para embeddings y salida en Q8_0, calibrada sobre el corpus `bartowski_v6` (mezcla de chat multi-turno, tool calling, codigo y chain-of-thought, con datos de OpenHermes-2.5, GSM8K y python_code_instructions_18k_alpaca). El rol de esta calibracion es preservar la calidad en esos dominios al reducir precision de pesos.

## Capacidades

- Generacion de texto conversacional en formato ChatML (plantilla copiada del modelo base, compatible con `--jinja`).
- Razonamiento con modo thinking: el modelo base emplea etiquetas think para encapsular cadenas de razonamiento internas antes de la respuesta final.
- Razonamiento matematico y resolucion de problemas, heredado del proceso de destilacion de DeepSeek-R1.
- Generacion de codigo y resolución de problemas de programacion (capacidad reflejada en los benchmarks del modelo base).
- Capacidad multilingue limitada: el modelo base se orienta a ingles y chino; no se declaran idiomas oficiales en la model card.
- Compatible con parametros de muestreo recomendados del modelo base: temperatura 0.6, top_p 0.95.
- No se declara soporte explicito de tool calling, agentes o vision en la model card; la calibracion incluye datos de tool calling, pero la capacidad funcional no esta garantizada.

## Casos de uso

- Asistente local de razonamiento: ejecutable en portatil con llama.cpp u Ollama para resolver problemas matematicos o logicos sin conexion a internet, gracias a su tamano de 1,78B en cuantizaciones de 1 a 3 GB.
- Generacion de codigo en entornos sin GPU: con cuantizacion IQ4_XS o IQ3_M se puede usar en CPU para autocompletado, explicaciones de codigo o generacion de scripts en workflows de desarrollo personal.
- Tutor educativo de matematicas: el modo thinking del modelo permite mostrar pasos intermedios de razonamiento en problemas de algebra, probabilidad o aritmetica, con la ventaja de no requerir servicios en la nube.
- Prototipado rapido de chatbots conversacionales: la plantilla ChatML y el soporte en LM Studio, Open WebUI y Jan permiten levantar un asistente conversacional con interfaz web en minutos.
- Investigacion sobre tecnicas de cuantizacion: util para comparar calidad de IQ4_NL frente a IQ4_XS o IQ3_M en tareas de razonamiento, dado que el repositorio publica tres niveles con el mismo pipeline de calibracion.
- Evaluacion de rendimiento de modelos destilados en edge devices: por su tamano y contexto de 128K, permite probar estrategias de chain-of-thought en dispositivos con memoria limitada (Raspberry Pi, portatiles sin GPU).
- Generacion de resumenes y procesamiento de documentos moderadamente largos: la ventana de 128K permite trabajar con documentos de decenas de miles de palabras, aunque la calidad con contextos extremos no esta documentada para la version cuantizada.

## Benchmarks y rendimiento

La model card del repositorio cuantizado incluye tablas de benchmarks copiadas del modelo base y de DeepSeek-R1 original. Los datos de la tabla siguiente corresponden al modelo DeepSeek-R1 de 671B y no al modelo destilado de 1,5B; la model card no publica puntuaciones especificas del modelo 1.5B ni de las versiones cuantizadas.

| Modelo | AIME 2024 pass@1 | MATH-500 pass@1 | GPQA Diamond pass@1 | LiveCodeBench pass@1 | CodeForces rating |
|---|---|---|---|---|---|
| DeepSeek-R1 (671B) | 79,8 | 97,3 | 71,5 | 65,9 | 2029 |
| OpenAI o1-1217 | 79,2 | 96,4 | 75,7 | 63,4 | 2061 |
| OpenAI o1-mini | 63,6 | 90,0 | 60,0 | 53,8 | 1820 |
| DeepSeek V3 | 39,2 | 90,2 | 59,1 | - | 1134 |

No se han publicado resultados de benchmarks especificos para el modelo DeepSeek-R1-Distill-Qwen-1.5B ni para sus cuantizaciones GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 1,2 GB (IQ3_M) y 2,5 GB (IQ4_NL) incluyendo overhead de contexto; con contexto de 128K completo, la KV cache puede anadir varios GB adicionales segun precision.
- Cabe en cualquier GPU de consumo con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), asi como en Mac con Apple Silicon mediante Metal.
- Funciona en CPU unicamente con llama.cpp u Ollama, con velocidades de decenas de tokens por segundo en CPU modernas (estimacion, no confirmada por datos publicados).
- GPU recomendadas para rendimiento alto: RTX 4090, A100 o H100 son sobredimensionadas para este modelo; es mas habitual desplegarlo en GPUs integradas o de gama baja.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B-i1-GGUF (este repo) | 1,78B | 128K | MIT | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion iMatrix para local |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,78B | 128K | MIT | safetensors | Pesos en precision original, requiere transformers |
| ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-GGUF | 1,78B | 128K | MIT | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizacion estandar K-quants, misma familia |
| Otros modelos 1-2B con razonamiento (no disponible) | - | - | - | - | No se dispone de datos comparables en la informacion |

El repositorio i1-GGUF se diferencia de la version estandar de ggufvault por emplear cuantizaciones no lineales con proteccion de tensores y una calibracion distinta; la comparativa de calidad real entre ambas no esta publicada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explicitamente; al derivar de Qwen2 y de DeepSeek-R1, es probable heredar sesgos de esos modelos en ingles y chino.
- Riesgo de alucinacion: inherente a modelos de 1,78B destilados; menor fiabilidad factual que modelos mas grandes.
- Idiomas: no se declaran idiomas oficiales en la model card; el modelo base suele rendir mejor en ingles y chino que en castellano u otros idiomas.
- La cuantizacion IQ4_NL, IQ4_XS o IQ3_M introduce perdida de calidad respecto a los pesos originales, no cuantificada en benchmarks publicados.
- La ventana de 128K declarada es la del modelo base; no se garantiza rendimiento optimo con contextos muy largos en versiones cuantizadas.
- Licencia MIT permite uso comercial sin restricciones significativas, pero el usuario debe verificar los terminos del modelo base y de los datos de calibracion (OpenHermes-2.5, GSM8K, python_code_instructions_18k_alpaca).
- El tag `endpoints_compatible` sugiere disponibilidad para inferencia gestionada, pero no hay informacion sobre SLA, tasa de error ni soporte.
- No se ha verificado el soporte real de tool calling ni de agentes automaticos en esta cuantizacion, pese a la calibracion con datos de tool calling.
- El repositorio tiene 4.362 descargas y 0 likes en el momento de la redaccion; puede haber actualizaciones sin historial de cambios documentado.

## Enlaces

- Hugging Face (repo cuantizado): https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-i1-GGUF
- Modelo base en Hugging Face: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de cuantizaciones K-quants de la misma familia: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pagina de DeepSeek R1 (referencia del modelo base): https://huggingface.co/deepseek-ai/DeepSeek-R1
- Repositorio de datos de calibracion: https://huggingface.co/datasets/bartowski/calibration_datav5
- OpenHermes-2.5 (dataset de calibracion): https://huggingface.co/datasets/teknium/OpenHermes-2.5
- GSM8K (dataset de calibracion): https://huggingface.co/datasets/openai/gsm8k
- python_code_instructions_18k_alpaca (dataset de calibracion): https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
