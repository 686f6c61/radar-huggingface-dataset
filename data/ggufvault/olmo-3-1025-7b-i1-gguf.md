# ggufvault/Olmo-3-1025-7B-i1-GGUF

## Resumen

Olmo-3-1025-7B-i1-GGUF es una cuantización en formato GGUF del modelo base allenai/Olmo-3-1025-7B (7.298.011.136 parámetros), publicada por ggufvault el 22 de diciembre de 2026. El modelo original lo desarrolla AllenAI y se distribuye bajo licencia Apache 2.0. Esta edición concreta emplea la familia de cuantizaciones no lineales IQ4_NL e IQ4_XS generadas con llama.cpp a partir de una matriz de importancia (imatrix) calibrada con el corpus bartowski_v6, un perfil tensorial con protección de tensores de salida y de embedding en Q8_0.

Su relevancia inmediata es práctica: permitir ejecutar un modelo de lenguaje de 7,3B parámetros y 65.536 tokens de contexto en máquinas de consumo mediante llama.cpp, Ollama, LM Studio, Jan o Open WebUI, con un tamaño de repositorio de 9,4 GB que contiene todas las cuantizaciones publicadas. El modelo base está orientado a generación de texto en inglés y su entrenamiento se documenta sobre el dataset allenai/dolma3_mix-6T-1025.

La ficha es relevante para desarrolladores que ya trabajan con ecosistemas GGUF y necesitan decidir entre esta variante i1 (iMatrix) y las cuantizaciones K-quant estándar del mismo autor, publicadas en un repositorio separado (ggufvault/Olmo-3-1025-7B-GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmo3ForCausalLM (transformer causal, según metadatos del modelo base) |
| Parametros totales | 7.298.011.136 (7,30B) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | IQ4_NL e IQ4_XS (esta edición); K-quants estándar Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio hermano |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp y derivados) |
| Metodo de cuantizacion | iMatrix con perfil sota_protect y protección Q8_0 de tensores de salida y embedding |
| Corpus de calibracion | bartowski_v6 (GGUFVault v6 Hybrid: chat + tool + code + CoT) |
| Tamano del repositorio | 9,4 GB en total (todas las variantes) |
| Modelo base | allenai/Olmo-3-1025-7B |
| Fecha de publicacion | 2026-12-22 |
| Descargas / likes | 612 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura del modelo base es Olmo3ForCausalLM, según el badge y los metadatos de esta cuantización, con 7,30B de parámetros totales y una ventana de contexto máxima de 65.536 tokens. El entrenamiento documentado del modelo base emplea el dataset allenai/dolma3_mix-6T-1025. La información disponible no detalla la composición exacta del dataset, el número de tokens procesados, ni si se aplicaron fases de RLHF o DPO; estos datos deben consultarse en la model card del modelo base (allenai/Olmo-3-1025-7B).

La contribución específica de este repositorio es la cuantización. Se ha generado con llama.cpp usando cuantizaciones IQ no lineales (IQ4_NL e IQ4_XS) calibradas con una imatrix construida sobre bartowski_v6, un corpus híbrido que mezcla Bartowski calibration_datav5.txt con teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El objetivo declarado es equilibrar conversación multi-turno, function/tool calling, cadenas de razonamiento matemático y fragmentos de código, de modo que la pérdida por cuantización se concentre fuera de los tensores más sensibles. Además, se aplica un perfil tensorial sota_protect que mantiene en Q8_0 los tensores de salida y de embedding.

## Capacidades

- Generación de texto en inglés dentro de un pipeline de text-generation.
- Razonamiento y matemáticas: el corpus de calibración prioriza cadenas de razonamiento (CoT) y GSM8K.
- Generación de código: el corpus de calibración incluye instrucciones de Python, y el modelo base dispone de referencias de evaluación en HumanEval, MBPP, MultiPL y BigCodeBench.
- Soporte de tool calling y function calling: el perfil de calibración híbrido marca explícitamente la componente de chat + tool.
- Contexto largo de hasta 65.536 tokens, apto para diálogos multi-turno extendidos o documentos largos.
- Multilingüe limitado: el modelo base está etiquetado solo en inglés (en).
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.
- Compatible con runtimes GGUF: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, declarados en las etiquetas del autor.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con hasta 65.536 tokens de contexto, de modo que el historial completo del cliente, políticas de servicio y datos de tickets caben en una misma sesión sin truncar.
- Generación de código en pipelines de CI/CD: el modelo base obtiene 71,7 en HumanEval y 62,3 en MBPP según la tabla referenciada, y el corpus de calibración incluye instrucciones de Python; puede integrarse en tareas de autocompletado, explicación de diffs o generación de pruebas unitarias.
- Asistente de documentación técnica en inglés: la ventana de 64K permite ingerir manuales o referencias completas y responder preguntas sobre fragmentos concretos, con las cuantizaciones IQ4 ejecutándose en hardware sin acelerador de gama alta.
- Despliegue local en portátil o estación de trabajo: por su tamaño (7,30B) y los formatos IQ4 protegidos, es apto para LM Studio o Jan en equipos consumer, lo que sirve para prototipado sin GPU de centro de datos.
- Investigación reproducible con licencia permisiva: Apache 2.0 permite redistribución y experimentación sin restricciones comerciales, lo que facilita incorporar el modelo a repositorios académicos que necesitan pesos abiertos y trazables.
- Evaluación comparada de cuantizaciones: el repositorio sirve para medir la degradación de IQ4_NL e IQ4_XS frente a las K-quant estándar del repositorio gemelo, útil para calibrar la tolerancia a cuantización de despliegues propios.
- Razonamiento matemático de nivel básico: la calibración basada en GSM8K busca preservar la calidad en problemas de aritmética y álgebra, suficiente para asistentes de aprendizaje o validación automática de soluciones.

## Benchmarks y rendimiento

Los valores que siguen son los del modelo base allenai/Olmo-3-1025-7B, copiados por el autor de la cuantización como referencia previa a cuantizar. No se publican métricas de la cuantización i1-GGUF en sí.

| Modelo | Olmo 3-Eval Math | HumanEval | MBPP | Olmo 3-Eval Code | MMLU STEM | MMLU Humanities | MMLU Social Sci. | MMLU Pro MC | BBH |
|---|---|---|---|---|---|---|---|---|---|
| Olmo-3-1025-7B-i1-GGUF (ref. base) | 41,7 | 16,3 | 21,2 | 10,4 | 53,2 | 67,9 | 73,1 | 33,1 | 16,3 |
| Marin-8B | 39,6 | 31,6 | 36,5 | 21,4 | 58,1 | 71,4 | 77,4 | 38,8 | 20,2 |
| Apertus-8B | 29,2 | 21,6 | 33,5 | 19,0 | 52,4 | 67,8 | 74,7 | 33,9 | 17,1 |
| OLMo 2-7B | 41,7 | 16,3 | 21,2 | 10,4 | 53,2 | 67,9 | 73,1 | 33,1 | 16,3 |
| Qwen3-8B | 67,2 | 71,7 | 66,2 | 46,1 | 76,7 | 78,6 | 84,8 | 50,3 | 47,7 |
| Nemotron MiniD 8B | 49,8 | 71,7 | 62,3 | 43,1 | 71,1 | 78,0 | 82,2 | 50,2 | 31,4 |
| Qwen-2.5-7B | 60,7 | 66,1 | 55,4 | 41,0 | 67,6 | 76,2 | 83,0 | 48,1 | 32,8 |
| Gemma-2-9B | 48,8 | 40,0 | 49,1 | 30,2 | 62,8 | 74,5 | 82,9 | 44,7 | 23,0 |

Las filas de la tabla original están completas, pero en esta ficha se reproducen solo las columnas más representativas. Los valores de DeepSeek LeetCode, DS 1000, MultiPL, ARC MC, MedMCQA, MedQA, SciQ, CSQA, PIQA, SocialIQA, CoQA, DROP, Jeopardy, NaturalQs, SQuAD, HellaSwag, Winogrande, Lambada, Basic Skills, Deepmind Math y LBPP están disponibles en la model card de origen y se omiten aquí por extensión.

## Requisitos de hardware

- VRAM estimada para inferencia: longitud variable según la cuantización; para un modelo de 7,30B, IQ4_NL e IQ4_XS se sitúan aproximadamente en el rango de 4,5 a 5,5 GB de pesos, más KV cache proporcional al contexto utilizado (a 65.536 tokens, la cache añade varios GB en función de la implementación).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 ejecutan la cuantización completa con contexto largo sin offloading; A100 40/80 GB y H100 80 GB son sobredimensionadas para este tamaño y resultan útiles solo por throughput con lotes grandes.
- Cabe en GPU de consumo: sí; con IQ4 las cuantizaciones caben en GPU de 8 GB (con contexto reducido) y de forma holgada en 12 a 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también vLLM si se dispone de los pesos en safetensors del modelo base (no los de esta cuantización), y TGI con el modelo base original.
- Latencia y throughput: no disponibles; el autor no publica mediciones para esta cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | MMLU STEM | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Olmo-3-1025-7B-i1-GGUF (cuantizacion de Olmo-3-1025-7B) | 7,30B | 65.536 | 16,3 (base) | 53,2 (base) | Apache 2.0 | GGUF en HF; base en allenai/Olmo-3-1025-7B |
| OLMo 2-7B | 7B aprox. | No disponible en la información | 16,3 | 53,2 | No disponible en la información | Modelo base de AllenAI |
| Qwen3-8B | 8B aprox. | No disponible en la información | 71,7 | 76,7 | No disponible en la información | Público en HF |
| Llama-3.1-8B | 8B aprox. | No disponible en la información | 40,4 | 55,7 | No disponible en la información | Público en HF |

Los datos de HumanEval y MMLU STEM provienen de la tabla de comparación incluida en la model card de esta cuantización. En el bloque disponible de la tabla de origen, la fila de Llama-3.1-8B está truncada, por lo que solo se recogen los valores ya visibles; el resto de campos se omiten por no estar disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo solo en inglés y entrenado sobre dolma3_mix-6T-1025, puede arrastrar los sesgos de su corpus de preentrenamiento, que conviene evaluar antes de uso en producción.
- Riesgo de alucinación: no se ha medido para esta cuantización; la cuantización IQ4 introduce una pérdida adicional frente a los pesos originales, que puede agravar errores en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: contexto máximo declarado de 65.536 tokens, sujeto a la configuración de KV cache y al runtime; el soporte lingüístico está etiquetado únicamente en inglés.
- Restricciones de licencia: Apache 2.0, que permite uso comercial, modificación y redistribución con las obligaciones de atribución y aviso correspondientes. Debe revisarse la licencia del modelo base por si el distribuidor original impone condiciones adicionales.
- Caveats para producción: el modelo base obtiene valores de HumanEval (16,3) y MBPP (21,2) por debajo de competidores de tamaño similar (Qwen3-8B, Nemotron MiniD 8B), lo que desaconseja usarlo como generador de código principal; conviene preferirlo para tareas conversacionales o de contexto largo en inglés.
- La model card de esta cuantización no publica resultados de evaluación tras cuantizar; la degradación real frente a safetensors debe medirse en el caso de uso concreto.
- El repositorio contiene múltiples variantes de cuantización; es necesario seleccionar el archivo IQ adecuado al presupuesto de memoria y comprobar la compatibilidad con la versión de llama.cpp u Ollama instalada.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/ggufvault/Olmo-3-1025-7B-i1-GGUF
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Repositorio de K-quants estándar del mismo autor: https://huggingface.co/ggufvault/Olmo-3-1025-7B-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- Activos de marca utilizados en la model card: https://huggingface.co/datasets/ggufvault/brand-assets
- Dataset de entrenamiento del modelo base: allenai/dolma3_mix-6T-1025 (referenciado en metadatos de la model card)
- llama.cpp: https://github.com/ggml-org/llama.cpp
