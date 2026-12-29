# ggufvault/Qwen3.8-9B-Distill-i1-GGUF

## Resumen
Qwen3.8-9B-Distill-i1-GGUF es una cuantización de tipo IQ4_XS en formato GGUF del modelo empero-ai/Qwen3.8-9B-Distill, un modelo derivado de la línea Qwen3.5-9B mediante destilación y ajuste supervisado (SFT). Lo publica el repositorio ggufvault y su propósito es facilitar la ejecución local del modelo original en runtimes como llama.cpp, Ollama, LM Studio, Jan y Open WebUI, manteniendo la plantilla de chat ChatML de Qwen y la compatibilidad con modo razonamiento y function calling. La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, con aproximadamente 9,65B de parámetros y 9,2B según los metadatos del Hub.

El interés técnico de esta publicación reside en el método de cuantización: cuantizaciones no lineales compactas IQ* con protección de tensores de salida y embeddings en Q8_0, calibradas con el corpus híbrido `bartowski_v6` (chat multi-turno, tool calling, código y cadena de pensamiento matemática). Los benchmarks copiados del modelo base muestran una mejora relevante en MMLU respecto a Qwen3.5-9B (+0,205 en extracción flexible, de 0,546 a 0,751) y una ligera caída en GSM8K CoT (de 0,885 a 0,870).

No se ha publicado información sobre el número de tokens de entrenamiento, la longitud de contexto nativa ni el proceso de destilación más allá de las etiquetas y las cifras de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, no disponible si MoE) |
| Parametros totales | 9,65B (model card); 9.197.093.888 según metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (repositorio i1-GGUF); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repo hermano ggufvault/Qwen3.8-9B-Distill-GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con plantilla Jinja2 embebida en tokenizer.chat_template) |

## Arquitectura y entrenamiento
El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, propia de la familia Qwen3.5. La model card de esta cuantización no detalla la configuración interna (número de capas, dimensión oculta, cabezas de atención) ni si incorpora mecanismos adicionales como atención lineal o decodificación especulativa. La plantilla de chat incluida en el GGUF contiene referencias a tokens de visión (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), lo que sugiere que la arquitectura base contempla entrada multimodal de imagen y vídeo, aunque el pipeline etiquetado en el Hub es `text-generation` y la model card no describe el componente de visión.

El proceso de obtención del modelo base consistió en destilación desde la línea Qwen3.5-9B seguida de SFT, según las etiquetas `distillation` y `sft`. Esta cuantización no entrena pesos: aplica cuantización IQ4_XS con protección Q8_0 en tensores de salida y embeddings, usando el esquema `kaggle_27b_q8` y el corpus de calibración `bartowski_v6`, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se informa de técnicas de alineación como RLHF o DPO.

## Capacidades
- Generación de texto conversacional con plantilla ChatML de Qwen y tokens de parada `<|im_end|>` y `<|im_start|>`.
- Razonamiento en modo cadena de pensamiento ("Thinking-Ready" según la model card), con etiquetas think soportadas por la plantilla.
- Function calling y tool calling mediante bloques `<tool_call>` con argumentos JSON.
- Generación de código, respaldada por el corpus de calibración de instrucciones Python y el ajuste del modelo base.
- Razonamiento matemático en estilo CoT, con resultados publicados en GSM8K CoT.
- Capacidad multilingüe solo en inglés según el campo `language` del Hub; no se declaran otros idiomas.
- La plantilla Jinja2 contempla marcadores de imagen y vídeo, pero la model card no documenta capacidades de visión verificadas en esta cuantización.

## Casos de uso
- Asistente conversacional local en inglés: el modelo puede desplegarse con Ollama o llama.cpp en una máquina de desarrollo y gestionar diálogos multi-turno mediante ChatML, sin dependencia de API externa.
- Automatización de agentes con herramientas: la plantilla incluye soporte nativo de `<tools>` y `<tool_call>`, lo que permite integrarlo en flujos donde el modelo decide invocar funciones con argumentos JSON.
- Generación asistida de código en local: el ajuste SFT y el corpus de calibración con instrucciones de programación en Python lo hacen adecuado para autocompletado, explicación y refactorización en entornos de desarrollo con GPU de consumo.
- Resolución de problemas matemáticos con razonamiento explícito: el modo CoT y los resultados de GSM8K CoT (exact_match flexible 0,870) permiten usarlo en pipelines de verificación de problemas de primaria y secundaria.
- Evaluación rápida de modelos destilados: al ser una cuantización IQ4_XS con protección de capas críticas, sirve para probar el comportamiento del modelo base en un entorno de laboratorio antes de desplegar la versión en precisiones mayores (Q6_K, Q8_0).
- Chatbots de atención interna o documentación técnica en inglés: el tamaño de 9B cuantizado a IQ4_XS cabe en equipos con 8-12 GB de VRAM, adecuado para prototipos de soporte interno y búsqueda aumentada.
- Integración en entornos de escritorio con LM Studio o Jan: el GGUF con plantilla incluida permite cargarlo directamente y probar tool calling sin escribir código de orquestación.

## Benchmarks y rendimiento
Los únicos datos publicados proceden del modelo base (empero-ai/Qwen3.8-9B-Distill) y se refieren a la versión sin cuantizar. No se han publicado resultados de benchmarks específicos para la cuantización IQ4_XS.

| Tarea | Métrica | Qwen3.5-9B (base) | Qwen3.8-9B | Delta |
|---|---|---:|---:|---:|
| gsm8k_cot | exact_match (flexible) | 0,885 | 0,870 | -0,015 |
| gsm8k_cot | exact_match (strict) | 0,875 | 0,850 | -0,025 |
| mmlu (CoT, 57 asignaturas) | acc (flexible-extract) | 0,546 | 0,751 | +0,205 |
| mmlu (CoT, 57 asignaturas) | acc (strict-match) | 0,251 | 0,511 | +0,260 |

No se documenta la degradación introducida por la cuantización IQ4_XS frente al modelo en BF16/FP16.

## Requisitos de hardware
- VRAM estimada para IQ4_XS: aproximadamente 5,5-6 GB de pesos (el repositorio ocupa 6,2 GB); con overhead de contexto y KV cache, entre 7 y 9 GB para ventanas moderadas.
- GPU recomendadas: RTX 4070/4080/4090 (16-24 GB), A10G, L4, A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB de VRAM, como RTX 3060 Ti, RTX 3070, RTX 4060 Ti (16 GB) o RTX 4070; en 8 GB será necesario reducir el contexto.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio, Jan, Open WebUI; en servidores se puede usar llama.cpp server; vLLM y TGI no soportan GGUF de forma directa en todas las configuraciones.
- Latencia y throughput: no disponibles en la model card. Como referencia orientativa, un modelo de 9B en IQ4_XS suele ejecutarse a decenas de tokens por segundo en RTX 4090 y a velocidad de lectura de memoria en CPU; no hay cifras oficiales para este repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.8-9B-Distill-i1-GGUF | 9,65B | No disponible | Heredados del base: MMLU 0,751 (flexible), GSM8K CoT 0,870 | Apache 2.0 | GGUF IQ4_XS |
| ggufvault/Qwen3.8-9B-Distill-GGUF | 9,65B (mismo base) | No disponible | Mismos del base | Apache 2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Qwen/Qwen3.5-9B | 9B | No disponible | MMLU 0,546 (flexible), GSM8K CoT 0,885 | Licencia Qwen (según repo original) | Pesos originales |
| empero-ai/Qwen3.8-9B-Distill | 9,65B | No disponible | MMLU 0,751 (flexible), GSM8K CoT 0,870 | Apache 2.0 | Pesos sin cuantizar |

La comparativa se limita a variantes del mismo linaje; no se han encontrado en la información disponible modelos de terceros con datos verificables para comparar.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la model card; al ser un modelo destilado y ajustado con SFT sobre datasets en inglés, es previsible sesgo hacia contenidos y estilos en inglés.
- Riesgo de alucinación: presente en modelos de 9B con razonamiento CoT; no hay evaluación de fidelidad ni de tasas de alucinación.
- Idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea inferior.
- Contexto: no se especifica la longitud de contexto soportada, por lo que el dimensionado de KV cache debe validarse empíricamente.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base original (Qwen3.5-9B) porque la cadena de derivación puede imponer condiciones adicionales.
- Cuantización: IQ4_XS introduce pérdida de precisión no medida; para tareas sensibles a exactitud (código, matemáticas) se recomienda comparar con Q6_K o Q8_0 del repo hermano.
- Visión: aunque la plantilla contiene marcadores multimodales, no se documenta soporte efectivo de imagen o vídeo en este GGUF; no debe asumirse.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad ni de estabilidad del empaquetado.

## Enlaces
- Hugging Face (esta cuantización): https://huggingface.co/ggufvault/Qwen3.8-9B-Distill-i1-GGUF
- Repositorio de cuantizaciones K-quant estándar: https://huggingface.co/ggufvault/Qwen3.8-9B-Distill-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
