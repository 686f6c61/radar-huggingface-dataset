# ggufvault/Qwen3-1.7B-Base-i1-GGUF

## Resumen

`ggufvault/Qwen3-1.7B-Base-i1-GGUF` es una recopilación de cuantizaciones GGUF del modelo base Qwen/Qwen3-1.7B-Base, publicada por el usuario ggufvault. No es un modelo nuevo: es una redistribución optimizada para inferencia local con llama.cpp y sus derivados (Ollama, LM Studio, Jan, Open WebUI) de un transformer causal de 1,72 mil millones de parámetros con ventana de contexto de 32.768 tokens, licencia Apache 2.0 y arquitectura `Qwen3ForCausalLM`.

La relevancia de esta ficha radica en que ofrece variantes IQ (quantizaciones no lineales compactas con matriz de importancia iMatrix) calibradas con un corpus híbrido de chat, tool calling, código y razonamiento matemático, lo que permite ejecutar el modelo en hardware de consumo con pérdidas de calidad reducidas frente a cuantizaciones K-quant estándar. El repositorio incluye además plantilla ChatML lista para tool calling y etiquetas think, lo que facilita su uso en flujos conversacionales y de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 1.720.574.976 (1,72B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con tokenizer y chat template embebidos) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer causal denso de 1,72B parámetros con arquitectura `Qwen3ForCausalLM`, ventana de contexto de 32.768 tokens y plantilla conversacional ChatML con soporte de etiquetas think y tool calling. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; corresponden a la model card de `Qwen/Qwen3-1.7B-Base`.

La contribución específica de este repositorio es la cuantización. Se han generado variantes IQ (IQ4_NL, IQ4_XS, IQ3_M) mediante llama.cpp con matriz de importancia iMatrix y perfil de protección de tensores `sota_protect`, con tensores de salida y embeddings protegidos en Q8_0. La calibración emplea el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`: una mezcla estratificada de chat multi-turno, tool calling, razonamiento matemático y código.

## Capacidades

- Generación de texto autoregresiva con ventana de 32.768 tokens.
- Soporte de conversación multi-turno mediante plantilla ChatML embebida.
- Soporte de tool calling / function calling con formato XML `<tool_call>` y JSON de argumentos, según la plantilla Jinja2 incluida.
- Soporte de razonamiento multi-paso y modo thinking (etiquetas think) a través de la plantilla conversacional.
- Capacidad de generación de código y matemáticas, favorecida por la calibración con gsm8k y python_code_instructions.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Al ser un modelo base (no instruct), no incorpora alineamiento conversacional por defecto; el comportamiento instruct depende de la plantilla y del prompt.

## Casos de uso

- Inferencia local en portátiles y equipos de escritorio: con cuantizaciones IQ3_M o IQ4_XS el modelo ocupa aproximadamente 1-1,5 GB en disco y puede ejecutarse en CPU o en GPU de consumo mediante llama.cpp, Ollama o LM Studio, lo que lo hace adecuado para prototipado sin conexión.
- Asistentes conversacionales con tool calling: la plantilla ChatML embebida incluye formato `<tool_call>` con JSON, permitiendo integrar el modelo en agentes que invocan APIs o funciones locales en flujos multi-paso.
- Generación de código asistida en entornos con recursos limitados: la calibración con python_code_instructions y la ventana de 32K permiten completar fragmentos y explicar código en IDE o pipelines de revisión.
- Razonamiento matemático de cadena de pensamiento: el modo thinking (etiquetas think) y la calibración con gsm8k lo hacen utilizable para resolver problemas aritméticos paso a paso en aplicaciones educativas o de validación.
- Clasificación y etiquetado de texto por lotes: al ser un modelo base de 1,72B, puede usarse para tareas de extracción, resumen o clasificación en pipelines de datos con throughput alto en CPU.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece tres niveles IQ (IQ3_M, IQ4_XS, IQ4_NL) que permiten medir el compromiso calidad/tamaño en un mismo modelo antes de fijar una variante en producción.
- Despliegue en entornos air-gapped: al distribuirse como GGUF con tokenizer y plantilla embebidos, el modelo puede ejecutarse sin acceso a red en entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,3 GB para IQ3_M, 1,3-1,7 GB para IQ4_XS y 1,7-2,1 GB para IQ4_NL (estimación a partir del tamaño de pesos y overhead de contexto; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, GTX 1660) para las variantes IQ; A100, H100 o RTX 4090 no son necesarias y estarían sobredimensionadas para 1,72B.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU con 4 GB o más; también en CPU con 8-16 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también compatible con transformers si se carga el modelo base en lugar del GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3-1.7B-Base-i1-GGUF | 1,72B | 32.768 | Apache 2.0 | GGUF (IQ) | Cuantización iMatrix del base Qwen3-1.7B |
| ggufvault/Qwen3-1.7B-Base-GGUF | 1,72B | 32.768 | Apache 2.0 | GGUF (K-quant) | Mismo base, cuantizaciones Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| Qwen/Qwen3-1.7B-Base | 1,72B | 32.768 | Apache 2.0 | safetensors | Modelo base original en precisión completa |
| Llama 3.2 1B | 1,24B | 128K | Llama 3.2 Community | safetensors / GGUF | Alternativa de tamaño similar; contexto mayor pero licencia más restrictiva |

## Limitaciones y advertencias

- Es un modelo base, no instruct: sin plantilla y prompt adecuados no mantiene conversación ni sigue instrucciones de forma fiable.
- Riesgo de alucinación inherente a un modelo de 1,72B parámetros; no debe usarse como fuente de verdad sin verificación.
- Idiomas soportados no documentados en la información proporcionada; el rendimiento multilingüe no está garantizado.
- Las cuantizaciones IQ3_M introducen pérdida de calidad apreciable frente a Q4_K_M o superiores; para tareas sensibles se recomienda IQ4_XS/IQ4_NL o las K-quant del repo hermano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B-Base debe verificarse en su model card original para condiciones adicionales.
- La calibración se realizó con un corpus concreto (bartowski_v6); el comportamiento puede degradarse en dominios no representados (por ejemplo, idiomas distintos del inglés o del chino, o código en lenguajes poco frecuentes).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-1.7B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Repositorio de K-quants del mismo autor: https://huggingface.co/ggufvault/Qwen3-1.7B-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
