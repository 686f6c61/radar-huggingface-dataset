# ggufvault/internlm3-8b-instruct-i1-GGUF

## Resumen
Repositorio de cuantizaciones GGUF en formato i1 (perfiles IQ4_NL e IQ4_XS con calibración iMatrix) del modelo InternLM3-8B-Instruct, publicado por el usuario ggufvault. El modelo base, desarrollado por Shanghai AI Laboratory (InternLM), es un transformer causal de 8,80 mil millones de parámetros con una ventana de contexto de 32.768 tokens, orientado a conversación, razonamiento y código.

La relevancia de esta edición radica en que las cuantizaciones IQ de 4 bits reducen el peso del modelo hasta aproximadamente 4-5 GB, lo que permite ejecutarlo en GPUs de consumo y en máquinas con poca VRAM mediante llama.cpp, Ollama, LM Studio o Jan, con la plantilla ChatML ya integrada y lista para usar con la opción `--jinja`.

El modelo base declara licencia Apache 2.0 y métricas competitivas frente a Qwen2.5-7B-Instruct y Llama3.1-8B-Instruct en razonamiento, matemáticas y conversación (por ejemplo, 83,0 en MATH-500 o 51,1 de LC WinRate en AlpacaEval 2.0). No se dispone de benchmarks específicos de las versiones cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (InternLM3ForCausalLM) |
| Parametros totales | 8.804.241.408 (8,80B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix / i1-GGUF); proteccion de tensores de salida y embeddings en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal); safetensors en el modelo base |

## Arquitectura y entrenamiento
El modelo base es un transformer causal denso de 8,80B parámetros con arquitectura InternLM3ForCausalLM, ventana de contexto de 32.768 tokens y plantilla de chat ChatML con tokens de parada `<|im_end|>` y `<|im_start|>`. Los detalles de composición del dataset de entrenamiento, número de tokens y métodos de alineación (RLHF/DPO) del modelo base no están disponibles en la información proporcionada.

Las cuantizaciones de este repositorio se generaron con llama.cpp aplicando el método iMatrix (perfiles IQ4_NL e IQ4_XS) y un corpus de calibración estratificado denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El perfil incluye protección de tensores denominada sota_protect, que mantiene en Q8_0 los tensores de salida y de embeddings para limitar la degradación de calidad. Las variantes K-quant estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se publican en un repositorio separado del mismo autor.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento general, matemáticas y resolución de problemas (evidencia en benchmarks del modelo base: MATH-500, AIME2024, DROP, GPQA-Diamond).
- Generación y comprensión de código (HumanEval, LiveCodeBench en el modelo base).
- Razonamiento de cadena de pensamiento (el corpus de calibración incluye datos CoT y el modelo base reporta métricas de KOR-Bench).
- Soporte de contexto largo: hasta 32.768 tokens, con rendimiento reportado en RULER (4-128K en el modelo base).
- Capacidad conversacional e instruccional evaluada con IFEval, AlpacaEval 2.0, WildBench y MT-Bench-101 en el modelo base.
- Compatibilidad con tool calling: el corpus de calibración incluye datos de function/tool calling, aunque no se documenta explícitamente el soporte nativo en la model card de esta cuantización.
- Ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI; la plantilla ChatML está lista para `--jinja`.

## Casos de uso
- Asistente conversacional local en estaciones de trabajo: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto, y la cuantización IQ4 permite ejecutarlo en GPUs de consumo sin depender de la nube.
- Generación de código asistida en el editor: el modelo base obtiene 82,3 en HumanEval (Pass@1) y puede integrarse vía llama.cpp o Ollama en extensiones de IDE o agentes de terminal; la cuantización IQ4_XS reduce el peso a unos 5 GB.
- Resolución de problemas matemáticos en pipelines educativos: con 83,0 en MATH-500 y entrenamiento con datos CoT en la calibración, es adecuado para explicar pasos intermedios en tutores automáticos.
- Prototipado de agentes con tool calling: el corpus de calibración incluye datos de function calling y la plantilla ChatML con tokens `<|im_start|>` y `<|im_end|>` facilita la integración con frameworks que emulan llamadas a herramientas.
- Análisis de documentos largos en local: con 32.768 tokens de contexto puede resumir informes o extraer información de contratos y artículos mediante RAG sin salir del entorno del usuario.
- Chatbot de atención al cliente en entornos con restricciones de privacidad: la licencia Apache 2.0 y la ejecución local con Ollama permiten desplegarlo on-premise sin enviar datos a terceros.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir la pérdida de calidad entre IQ4_NL, IQ4_XS y los K-quants estándar en tareas de chat, código y matemáticas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de las versiones cuantizadas en la información disponible. La model card reproduce las cifras del modelo base pre-cuantizado como referencia:

| Benchmark | InternLM3-8B-Instruct | Qwen2.5-7B-Instruct | Llama3.1-8B-Instruct | GPT-4o-mini (cerrado) |
|---|---|---|---|---|
| CMMLU (0-shot) | 83,1 | 75,8 | 53,9 | 66,0 |
| MMLU (0-shot) | 76,6 | 76,8 | 71,8 | 82,7 |
| MMLU-Pro (0-shot) | 57,6 | 56,2 | 48,1 | 64,1 |
| GPQA-Diamond (0-shot) | 37,4 | 33,3 | 24,2 | 42,9 |
| DROP (0-shot) | 83,1 | 80,4 | 81,6 | 85,2 |
| HellaSwag (10-shot) | 91,2 | 85,3 | 76,7 | 89,5 |
| KOR-Bench (0-shot) | 56,4 | 44,6 | 47,7 | 58,2 |
| MATH-500 (0-shot) | 83,0* | 72,4 | 48,4 | 74,0 |
| AIME2024 (0-shot) | 20,0* | 16,7 | 6,7 | 13,3 |
| LiveCodeBench (2407-2409, Pass@1) | 17,8 | 16,8 | 12,9 | 21,8 |
| HumanEval (Pass@1) | 82,3 | 85,4 | 72,0 | 86,6 |
| IFEval (Prompt-Strict) | 79,3 | 71,7 | 75,2 | 79,7 |
| RULER (4-128K promedio) | 87,9 | 81,4 | 88,5 | 90,7 |
| AlpacaEval 2.0 (LC WinRate) | 51,1 | 30,3 | 25,0 | 50,7 |
| WildBench (Raw Score) | 33,1 | 23,3 | 1,5 | 40,3 |
| MT-Bench-101 (1-10) | 8,59 | 8,49 | 8,37 | 8,87 |

Nota: el modelo base marca con asterisco MATH-500 y AIME2024 en su card; no se especifica en la información disponible el significado exacto de esa marca.

## Requisitos de hardware
- VRAM estimada para inferencia: en cuantización IQ4_XS o IQ4_NL, aproximadamente 5 GB para los pesos, más ~0,5-2 GB de KV cache según longitud de contexto (32.768 tokens completos requieren más memoria; se recomienda CUDA para offload total o parcial).
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4070/4080, RTX 4090 o superiores; en datacenter, A10, L4, A100 o H100 si se quiere servir con concurrencia alta.
- Cabe en GPU de consumo: sí, con 8 GB de VRAM para IQ4 y contexto moderado; con 6 GB es posible usando offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas compatibles con GGUF); la model card no valida vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada; dependen de la GPU, del perfil elegido y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato disponible | Rendimiento de referencia |
|---|---|---|---|---|---|
| InternLM3-8B-Instruct (base de esta cuantización) | 8,80B | 32.768 | Apache 2.0 | Safetensors, GGUF (este repo y K-quants) | MMLU 76,6; MATH-500 83,0; AlpacaEval 2.0 51,1 |
| Qwen2.5-7B-Instruct | 7B (no disponible en detalle) | No disponible en la card citada | No disponible | No disponible | MMLU 76,8; MATH-500 72,4; AlpacaEval 2.0 30,3 |
| Llama3.1-8B-Instruct | 8B (no disponible en detalle) | No disponible en la card citada | No disponible | No disponible | MMLU 71,8; MATH-500 48,4; AlpacaEval 2.0 25,0 |
| GPT-4o-mini | Cerrado | No disponible | Propietaria | API | MMLU 82,7; MATH-500 74,0; AlpacaEval 2.0 50,7 |

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado con datos web y conversacionales, es esperable un sesgo similar al de modelos de su categoría.
- Riesgo de alucinación: presente como en cualquier LLM de 8B, agravado por la cuantización de 4 bits; las cifras de la tabla de benchmarks corresponden al modelo base en precisión completa, no a esta versión cuantizada.
- Contexto e idioma: la ventana es de 32.768 tokens; los idiomas soportados no están declarados y las métricas del modelo base se centran en inglés y chino, por lo que el rendimiento en español no está verificado.
- Licencia: el modelo base es Apache 2.0, lo que permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y de la cuantización en el repositorio antes de producción.
- Caveats para producción: la cuantización IQ4 introduce pérdida de precisión frente a los pesos originales; para tareas sensibles se recomienda validar con el perfil Q5/Q6 del repo K-quant o con el modelo sin cuantizar.
- La model card etiqueta el repositorio como `custom_code` y `conversational`; conviene confirmar la compatibilidad del chat template con el runtime elegido (llama.cpp `--jinja` es la vía documentada).
- El número de descargas (1.483) y de likes (0) es bajo; el soporte de la comunidad y la madurez del repositorio son limitados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/internlm3-8b-instruct-i1-GGUF
- Modelo base: https://huggingface.co/internlm/internlm3-8b-instruct
- Perfil del autor (ggufvault): https://huggingface.co/ggufvault
- Variantes K-quant estándar: https://huggingface.co/ggufvault/internlm3-8b-instruct-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio InternLM: https://github.com/InternLM/InternLM
- Imagen de evaluación del modelo base: https://github.com/InternLM/InternLM/assets/22529082/f80a2a58-5ddf-471a-8da4-32ab65c8fd3b
