# DenizDius/Bilge-9B-Talimat

## Resumen

Bilge-9B-Talimat es un modelo de lenguaje de 9.031.693.312 parámetros (aproximadamente 9,03 mil millones), ajustado por DenizDius sobre el modelo base BILGEM-AI/Bilge-9B-base, orientado a instrucciones y conversación con prioridad para el turco. Resuelve la necesidad de un asistente conversacional de calidad en turco con soporte de razonamiento, llamada a herramientas y generación de código, manteniendo también competencia en inglés.

El modelo se distribuye como fine-tuning completo (no LoRA) en safetensors BF16 bajo la librería transformers, con pipeline de text-generation y una licencia comunitaria propia (bilge-community-1.0). Su relevancia actual radica en que combina un entrenamiento supervisado de aproximadamente 1,16 mil millones de tokens con preferencia (DPO), dos rondas de GRPO y DPO adicional orientado a llamada a herramientas en inglés, lo que le permite competir en tareas de matemáticas en turco (GSM8K-TR 78,1) y seguimiento de instrucciones (IFEval 47,5) frente a alternativas turcas como Kıvılcım, KTS-Sohbet y Tigin.

La ventana de contexto operativa recomendada es de 8.192 tokens, con un máximo de 2.048 tokens nuevos (4.096 en modo de razonamiento con etiquetas think). El repositorio pesa 54,2 GB e incluye variantes GGUF y MLX para despliegue en hardware modesto, desde 6 GB de VRAM o CPU con cuantización hasta 20-24 GB en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, segun tag `qwen3` de Hugging Face) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (recomendado por el autor) |
| Tipos de cuantizacion | GGUF (incluye variantes `compat`, Q4_K_M), MLX 5-bit, BF16 safetensors |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (license: other) |
| Formato de pesos | safetensors (BF16) |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Libreria | transformers (transformers>=5), text-generation-inference |
| Descargas / likes (25-12-2026) | 901 descargas / 3 likes |

## Arquitectura y entrenamiento

Bilge-9B-Talimat se construye como un fine-tuning completo del modelo Bilge-9B-base, de arquitectura tipo Qwen3 (transformer decoder-only). El autor indica que todos los parámetros del modelo se entrenaron. El proceso de ajuste consta de tres fases: un entrenamiento supervisado (SFT) con aproximadamente 1,16 mil millones de tokens; después DPO (preferencia), seguido de dos rondas de GRPO (optimización con recompensa verificable); y finalmente un DPO orientado específicamente a llamada a herramientas en inglés.

Los datos de entrenamiento combinan conjuntos turcos e internacionales, entre ellos Turks-Atlas-Instruct, Marul-SFT-TR, turkish-chat-sft-v4, Turkish-CoT-Instruct, turkish-math-186k, turkish-general-reasoning-28k, TQuad2, GSM8K y su variante turca, MetaMathQA, tulu-3-sft-mixture, smoltalk2, opc-sft-stage2 y varios conjuntos de function calling en turco (turkish-tool-calling, turkish-tool-calling-10k, turkish-hermes-function-calling). El chat use formato ChatML con plantilla incluida en el repositorio.

La receta de entrenamiento incluye razonamiento con etiquetas think, y el autor advierte que el ajuste de la penalización por repetición es crítico: con `repetition_penalty` 1.0 frente a 1.1, las respuestas correctas en 16 problemas matemáticos simples pasaron de 15 a 0, y las respuestas en bucle con LaTeX corrupto sobre 13 integrales turcas pasaron del 3 % al 41 %.

## Capacidades

- Generación de texto en turco e inglés con formato conversacional multi-turno (ChatML).
- Razonamiento explícito mediante etiquetas think, con ventana efectiva de hasta 4.096 tokens nuevos.
- Llamada a funciones y herramientas en estilo Hermes (`<tool_call>{json}</tool_call>`): las herramientas se pasan con el parámetro `tools=[...]`.
- Razonamiento matemático (GSM8K-TR 78,1; entrenamiento con conjuntos de matemáticas turcas y cadena de razonamiento).
- Generación de código: el entrenamiento incluye opc-sft-stage2 y self-oss-instruct-sc2-exec-filter-50k.
- Seguimiento de instrucciones (IFEval 47,5) y conocimiento general en turco (TurkishMMLU 41,3).
- Capacidades conversacionales para sohbet, con el modelo entrenado con conjuntos de chat turco.

## Casos de uso

- Atención al cliente en turco: el modelo gestiona conversaciones multi-turno con una ventana de 8.192 tokens y un formato ChatML estable, lo que permite mantener contexto de varias resoluciones de incidencia sin herramientas externas.
- Asistentes con herramientas (tool calling): al responder con JSON en etiquetas tool_call, se puede integrar en agentes que consulten APIs, bases de datos o servicios de reservas desde un backend en producción.
- Resolución de problemas matemáticos para estudiantes turcos: con GSM8K-TR 78,1 y entrenamiento específico en integrales y razón cuantitativa, es adecuado para tutores que expliquen pasos, activando el modo think.
- Generación y revisión de código en entornos con documentación en turco: el entrenamiento con código y con razonamiento permitido facilita explicaciones y correcciones de fragmentos en un IDE asistente.
- Automatización de soporte interno: el modelo tiene un rendimiento razonable en IFEval (47,5), suficiente para tareas donde las instrucciones están estructuradas (plantillas, checklists, formato JSON) y no requieren matices lingüísticos finos.
- Asistencia para preparación de exámenes de acceso a la universidad en Turquía: el entrenamiento incluye turkish-university-entrance-exam-questions, útil para generar preguntas de práctica y explicar soluciones.
- Despliegue en portátil o Mac para prototipado: la variante MLX 5-bit consume 6,2 GB y funciona en Mac con 16 GB de memoria, y las GGUF convierten al modelo en ejecutable en CPU para pruebas sin GPU.

## Benchmarks y rendimiento

El autor publica resultados de lm-eval en modo conversacional, con ajustes iguales para todos los modelos comparados.

| Modelo | GSM8K-TR | IFEval | TurkishMMLU |
|---|---|---|---|
| Bilge-9B-Talimat | 78,1 | 47,5 | 41,3 |
| Kıvılcım | inferior segun autor (sin cifra publicada en la ficha) | inferior | inferior |
| KTS-Sohbet | inferior segun autor (sin cifra publicada en la ficha) | inferior | inferior |
| Tigin | inferior segun autor (sin cifra publicada en la ficha) | inferior | inferior |

Nota: la model card indica que Bilge-9B-Talimat supera a Kıvılcım, KTS-Sohbet y Tigin en matemáticas y seguimiento de instrucciones, pero solo se proporcionan cifras concretas para Bilge-9B-Talimat. No se muestran números de referencia de los demás modelos.

Además, el autor reporta un test interno (19-12-2026): en 13 preguntas de integrales turcas con `repetition_penalty=1.1`, el 41 % de las respuestas entraba en bucle con LaTeX corrupto; con 1.0, el 3 %. Con etiquetas think y 16 preguntas matemáticas simples, 0 correctas con 1.1 y 15 con 1.0.

## Requisitos de hardware

- Inferencia en BF16: 20-24 GB de VRAM (según el autor, para Transformers, vLLM y SGLang).
- GGUF cuantizado (`compat` o normal): 6-12 GB de VRAM o CPU, con llama.cpp versión b13209 o superior (para las GGUF normales), Ollama y LM Studio.
- MLX 5-bit en Apple Silicon: 6,2 GB de memoria, cabe en Mac de 16 GB.
- GPU recomendadas: no se explicitan modelos concretos como A100, H100 o RTX 4090 en la información disponible; por consumo en BF16 (20-24 GB), encaja en tarjetas de 24 GB como una RTX 3090/4090 o A10G, aunque ese mapeo es inferencia del dato de memoria y no una recomendación literal del autor.
- Despliegue: Transformers (`transformers>=5`), vLLM (`vllm serve ... --dtype bfloat16 --max-model-len 8192`), llama.cpp, Ollama (`ollama run hf.co/DenizDius/Bilge-9B-Talimat-GGUF:Bilge-9B-Talimat-compat-Q4_K_M.gguf`) y LM Studio (hub `seafortune/bilge-9b-talimat`).
- Latencia y throughput estimados: no disponible.
- Parámetros de generación recomendados por el autor: `temperature=0.6`, `top_p=0.9`, `repetition_penalty=1.0`, máximo 2.048 tokens nuevos (4.096 con think), contexto 8.192 tokens; en llama.cpp, Ollama o vLLM para respuestas math largas con think, añadir `presence_penalty=0.5`. No recomienda DRY sampling.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-Talimat | 9,03 B | 8.192 tokens (recomendado) | GSM8K-TR 78,1; IFEval 47,5; TurkishMMLU 41,3 | bilge-community-1.0 | Hugging Face safetensors, GGUF, MLX |
| Kıvılcım | no disponible | no disponible | inferior en GSM8K-TR, IFEval y TurkishMMLU según el autor (sin cifras) | no disponible | no disponible |
| KTS-Sohbet | no disponible | no disponible | inferior en GSM8K-TR, IFEval y TurkishMMLU según el autor (sin cifras) | no disponible | no disponible |
| Tigin | no disponible | no disponible | inferior en GSM8K-TR, IFEval y TurkishMMLU según el autor (sin cifras) | no disponible | no disponible |

Nota: los tres comparadores son modelos en turco citados por el autor de la model card; no se han incluido especificaciones de esos modelos porque la información proporcionada no las detalla.

## Limitaciones y advertencias

- Sensibilidad a la penalización por repetición: el autor documenta que con `repetition_penalty=1.1` las respuestas matemáticas se degradan severamente (15/16 correctas con 1.0 frente a 0/16 con 1.1) y aparecen bucles con LaTeX corrupto (41 % frente a 3 %). En LM Studio, si se descarga el modelo manualmente desde Hugging Face, los ajustes por defecto de LM Studio (Repeat Penalty 1.1 y Temperature 0.8) deben corregirse a 1.0 y 0.6.
- El sesgo de contexto: si una respuesta ya contaminada permanece en el historial, el modelo la imita; el autor recomienda abrir una conversación nueva tras un bucle o salida incoherente.
- No se recomienda DRY sampling.
- Idiomas: solo turco e inglés; no hay datos de rendimiento en español ni en otros idiomas.
- Contexto: la ventana recomendada es de 8.192 tokens, inferior a modelos de 32 k o 128 k; las tareas de contexto largo están limitadas.
- Riesgo de alucinación: no se reportan evaluaciones específicas de factibilidad (como TruthfulQA o HaluEval), por lo que no hay cifras de alucinación disponibles.
- Licencia: bilge-community-1.0 (license: other); es una licencia comunitaria personalizada y no una licencia estándar permisiva, por lo que conviene revisar `LICENSE` antes de uso comercial o redistribución.
- Benchmarks publicados de forma parcial: IFEval 47,5 y TurkishMMLU 41,3 son moderados; el rendimiento en tareas generales de conversación larga y agentes no tiene métricas publicadas.
- La librería requiere `transformers>=5`; en versiones anteriores el soporte de arquitectura puede no funcionar correctamente.

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/DenizDius/Bilge-9B-Talimat
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- GGUF: https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF
- MLX 5-bit: https://huggingface.co/DenizDius/Bilge-9B-Talimat-MLX-5bit
- Repositorio GitHub: https://github.com/Denizdius/bilge-9b-talimat
- Cuaderno Colab: https://colab.research.google.com/github/Denizdius/bilge-9b-talimat/blob/main/notebooks/Bilge_9B_Talimat_Colab.ipynb
- LM Studio Hub: https://lmstudio.ai/seafortune/bilge-9b-talimat
- Banner: https://raw.githubusercontent.com/Denizdius/bilge-9b-talimat/main/assets/banner.png
- Modelfile (Ollama): https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF/blob/main/Modelfile
