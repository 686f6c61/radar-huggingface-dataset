# ggufvault/internlm3-8b-instruct-GGUF

## Resumen

`ggufvault/internlm3-8b-instruct-GGUF` es una reedición cuantizada en formato GGUF del modelo instructivo `internlm/internlm3-8b-instruct`, desarrollado originalmente por Shanghai AI Laboratory (InternLM) y distribuido en cuantizaciones estáticas K-Quant por el usuario ggufvault. El paquete ofrece los ficheros Q8_0, Q6_K, Q5_K_M y Q4_K_M generados con llama.cpp, pensados para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base es un transformer causal de 8.804.241.408 parámetros (8,80 B) con arquitectura `InternLM3ForCausalLM`, ventana de contexto de 32.768 tokens, licencia Apache 2.0 y plantilla de chat ChatML. Su relevancia actual radica en que permite desplegar un modelo instructivo de tamaño medio en hardware de consumo con cuantizaciones de 4 a 8 bits, manteniendo las métricas del modelo original en razonamiento, matemáticas y conversación multilingüe.

La ficha se centra en el paquete cuantizado; los resultados de benchmarks listados corresponden a las cifras publicadas por el autor del modelo base antes de la cuantización, copiadas en la model card de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, `InternLM3ForCausalLM` |
| Parametros totales | 8.804.241.408 (8,80 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticos); las variantes iMatrix (IQ4_NL, IQ4_XS, IQ3_M, etc.) se publican en un repositorio aparte |
| Idiomas soportados | No disponible en los metadatos del Hub |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 29,2 GB con todas las cuantizaciones) |

Otros datos del repositorio: pipeline `text-generation`, librería declarada `transformers`, plantilla de chat ChatML copiada del modelo base, tokens de parada `<|im_end|>` y `<|im_start|>`, y 2.957 descargas registradas en el Hub.

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer causal densa de tipo decoder-only con 8,80 B de parámetros y una ventana de contexto de 32.768 tokens. No se trata de un modelo MoE ni híbrido SSM: todos los parámetros participan en cada paso de inferencia. La model card del repositorio cuantizado no documenta detalles adicionales sobre atención (tipo de RoPE, GQA) ni sobre la composición del dataset de preentrenamiento del modelo original, más allá de la referencia a la model card de InternLM.

Lo que sí está documentado en este repositorio es el proceso de cuantización: conversión mediante llama.cpp con cuantizaciones K-Quant estáticas y un corpus de calibración denominado `bartowski_v6` (GGUFVault v6 Hybrid), construido a partir de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado de esa mezcla es estratificar la calibración en cuatro dominios (chat multiturno, llamada a herramientas, razonamiento matemático con cadena de pensamiento y fragmentos de código) para reducir la degradación de las cuantizaciones de 4 y 5 bits en uso instructivo. No se documenta en esta ficha el uso de RLHF, DPO u otras técnicas de alineación en el modelo base.

## Capacidades

- Generación de texto conversacional con plantilla ChatML y soporte de rol de sistema.
- Razonamiento y matemáticas: el modelo base reporta 83,0 en MATH-500 y 20,0 en AIME2024 (cifras marcadas con asterisco en la tabla del autor, sin nota explicativa en el material disponible).
- Generación de código: 82,3 en HumanEval Pass@1 y 17,8 en LiveCodeBench (ventana 2407-2409, Pass@1).
- Comprensión lectora y conocimiento general: MMLU 76,6, MMLU-Pro 57,6, DROP 83,1, HellaSwag 91,2.
- Conocimiento en chino: CMMLU 83,1 en configuración zero-shot.
- Seguimiento de instrucciones: IFEval 79,3 en prompt-strict.
- Contexto largo: RULER con media de 87,9 entre 4K y 128K según la tabla del autor (la ventana declarada del modelo es de 32K).
- Ejecución local mediante llama.cpp, Ollama, LM Studio y Jan, con motor GGUF estándar.
- Llamada a herramientas: la existencia de `tools` en el tag list y la inclusión de tool calling en el corpus de calibración sugieren soporte, pero la model card no detalla el formato exacto de tool calling; conviene verificarlo antes de integrarlo en agentes.
- Capacidades multimodales (visión, audio) e "thinking mode": no disponibles.

## Casos de uso

- Asistente conversacional local en puesto de trabajo: con 32K tokens de contexto y un Q5_K_M de ~6 GB, el modelo gestiona diálogos multiturno con historial largo sin depender de servicios en la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Generación de código asistida en el IDE: integrado vía Ollama o llama.cpp como backend de extensiones tipo Continue o similares; su HumanEval de 82,3 en el modelo base lo sitúa en el rango típico de modelos de 7-8 B para autocompletado y explicación de código.
- Tutoría matemática en castellano o chino: la combinación de 83,0 en MATH-500 y 83,1 en CMMLU permite construir un asistente bilingüe de resolución paso a paso, con la precaución de verificar los cálculos más complejos.
- Extracción y resumen de documentos largos: la ventana de 32K admite resumir contratos, informes técnicos o hilos de correo completos en una sola pasada, con salida estructurada mediante plantilla ChatML.
- Clasificación y enrutado de tickets internos: las métricas de instrucciones (IFEval 79,3) lo hacen apto para prompts estrictos de formato, útil en pipelines de soporte donde el modelo devuelve etiquetas o JSON.
- Prototipado de agentes con tool calling: la calibración incluyó ejemplos de tool calling, de modo que las cuantizaciones Q5_K_M y Q6_K conservan mejor ese comportamiento; sirve para prototipos de agentes de un solo paso o de pocos pasos en local.
- Generación de datos sintéticos en chino: con CMMLU de 83,1, el modelo puede emplearse para ampliar corpus de entrenamiento o evaluación en árabe de idioma chino en proyectos de ajuste fino.

## Benchmarks y rendimiento

Cifras copiadas por la model card desde el repositorio del modelo base (pre-cuantización). No se han publicado mediciones específicas de las cuantizaciones GGUF en la información disponible.

| Categoría | Benchmark | InternLM3-8B-Instruct | Qwen2.5-7B-Instruct | Llama3.1-8B-Instruct | GPT-4o-mini (cerrado) |
|---|---|---|---|---|---|
| General | CMMLU (0-shot) | **83,1** | 75,8 | 53,9 | 66,0 |
| General | MMLU (0-shot) | 76,6 | **76,8** | 71,8 | 82,7 |
| General | MMLU-Pro (0-shot) | **57,6** | 56,2 | 48,1 | 64,1 |
| Razonamiento | GPQA-Diamond (0-shot) | **37,4** | 33,3 | 24,2 | 42,9 |
| Razonamiento | DROP (0-shot) | **83,1** | 80,4 | 81,6 | 85,2 |
| Razonamiento | HellaSwag (10-shot) | **91,2** | 85,3 | 76,7 | 89,5 |
| Razonamiento | KOR-Bench (0-shot) | **56,4** | 44,6 | 47,7 | 58,2 |
| Matemáticas | MATH-500 (0-shot) | **83,0*** | 72,4 | 48,4 | 74,0 |
| Matemáticas | AIME2024 (0-shot) | **20,0*** | 16,7 | 6,7 | 13,3 |
| Código | LiveCodeBench (2407-2409 Pass@1) | **17,8** | 16,8 | 12,9 | 21,8 |
| Código | HumanEval (Pass@1) | 82,3 | **85,4** | 72,0 | 86,6 |
| Instrucciones | IFEval (Prompt-Strict) | **79,3** | 71,7 | 75,2 | 79,7 |
| Contexto largo | RULER (media 4-128K) | 87,9 | 81,4 | **88,5** | 90,7 |
| Chat | AlpacaEval 2.0 (LC WinRate) | **51,1** | 30,3 | 25,0 | 50,7 |
| Chat | WildBench (Raw Score) | **33,1** | 23,3 | 1,5 | 40,3 |
| Chat | MT-Bench-101 (1-10) | **8,59** | 8,49 | 8,37 | 8,87 |

Los asteriscos en MATH-500 y AIME2024 aparecen en la tabla original sin explicación en el material proporcionado.

## Requisitos de hardware

- VRAM aproximada para inferencia (solo pesos, más overhead de contexto KV): Q8_0 ~9,4 GB; Q6_K ~7,2 GB; Q5_K_M ~6,0 GB; Q4_K_M ~5,0 GB. Con ventana de 32K el KV cache añade entre 2 y 4 GB adicionales según configuraciones de cuantización del cache.
- GPU recomendadas: A100 40 GB o H100 para servir con contexto máximo y lotes; RTX 4090 (24 GB) para uso individual con rendimiento alto; RTX 3090/4080 (16-24 GB) para Q6_K/Q8_0 con contexto amplio.
- GPU de consumo: cabe en tarjetas de 8 GB con Q4_K_M y contexto moderado; en 12 GB se puede usar Q5_K_M o Q6_K con ventana más limitada.
- CPU y Apple Silicon: llama.cpp y Ollama permiten ejecución parcialmente en CPU o con memoria unificada en Mac de 16 GB o más; el rendimiento cae respecto a GPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama, LM Studio, Jan, Open WebUI. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo TGI; vLLM no está listado en el repositorio, aunque puede requerir un formato distinto al GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán de la cuantización, la GPU y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| InternLM3-8B-Instruct (este paquete) | 8,80 B | 32.768 | Apache 2.0 | Sí (Q8_0 a Q4_K_M) | Mejor en CMMLU, MATH-500 y chat según tabla del autor |
| Qwen2.5-7B-Instruct | ~7,6 B | 131.072 (modelo original) | Apache 2.0 | Disponible por terceros | Superior en MMLU (76,8) y HumanEval (85,4); peor en chat (AlpacaEval 30,3) |
| Llama 3.1-8B-Instruct | 8,03 B | 131.072 | Llama 3.1 Community License | Disponible por terceros | Mejor en RULER (88,5); peor en CMMLU (53,9) y matemáticas (MATH-500 48,4); licencia con condiciones de uso |
| GPT-4o-mini | No disponible | No disponible | Propietaria | No | Referencia cerrada; supera al modelo en MMLU (82,7) y LiveCodeBench (21,8) |

No se dispone de comparativa específica de las cuantizaciones GGUF de este repositorio frente a las de otros autores (por ejemplo, las variantes iMatrix del propio ggufvault), salvo que estas últimas existen en un repositorio separado.

## Limitaciones y advertencias

- Las cifras de benchmarks corresponden al modelo base en precisión completa; las cuantizaciones Q4_K_M y Q5_K_M pueden degradar especialmente matemáticas y código, por lo que conviene validar la cuantización elegida con el caso de uso real.
- El asterisco en MATH-500 (83,0) y AIME2024 (20,0) no está explicado en la model card; probablemente indique uso de cadena de pensamiento o evaluaciones asistidas, pero no puede confirmarse con la información disponible.
- Idiomas soportados no declarados en los metadatos; la presencia de CMMLU sugiere buen rendimiento en chino e inglés, pero no hay garantía de calidad en castellano, y menos en producción.
- Riesgo de alucinación: como todo modelo de 8 B, puede inventar citas, datos y APIs, especialmente en código y matemáticas avanzadas; se recomienda verificación humana o herramientas externas.
- Contexto: aunque la tabla del autor reporta RULER hasta 128K, la ventana declarada del modelo es de 32.768 tokens; no se debe asumir soporte fiable por encima de ese límite.
- Licencia Apache 2.0 del modelo base: permisiva para uso comercial, pero conviene verificar los términos originales del repositorio de InternLM (avisos de marca y atribución).
- Tool calling no documentado con formato concreto: si se va a usar en agentes, es necesario probar el formato y fijar el parser en el cliente.
- La model card incluye la etiqueta `custom_code`, lo que advierte que el despliegue con `transformers` requiere `trust_remote_code=True`; con GGUF y llama.cpp ese punto no aplica.
- Sin datos de latencia ni throughput publicados, por lo que las estimaciones de capacidad en producción deben medirse en el hardware objetivo.

## Enlaces

- Repositorio del modelo cuantizado: https://huggingface.co/ggufvault/internlm3-8b-instruct-GGUF
- Modelo base: https://huggingface.co/internlm/internlm3-8b-instruct
- Cuantizaciones iMatrix del mismo autor: https://huggingface.co/ggufvault/internlm3-8b-instruct-i1-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- Open WebUI: https://github.com/open-webui/open-webui
- Dataset de calibración OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python Code Instructions 18k: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
