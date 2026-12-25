# ggufvault/MiniCPM5-1B-GGUF

## Resumen

MiniCPM5-1B-GGUF es la versión cuantizada a formato GGUF del modelo MiniCPM5-1B de OpenBMB, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje causal de 1.080.632.832 parámetros (aproximadamente 1,08 B) con arquitectura LlamaForCausalLM y una ventana de contexto declarada de 131.072 tokens, orientado a despliegue local en dispositivos con recursos limitados (edge AI, on-device). El repositorio original está en `openbmb/MiniCPM5-1B`, y esta versión redistribuye los pesos convertidos con llama.cpp en cuantizaciones estáticas K-Quant.

El modelo está pensado para conversación, razonamiento de varios pasos, llamada a herramientas (tool calling) y generación de código, con una ventana de contexto larga que lo hace apto para casos de uso donde se necesita procesar documentos extensos o mantener conversaciones multi-turno sin truncar. Su tamaño de 1,08 B parámetros permite ejecutarlo en CPU y en GPU de gama de consumo, lo que lo convierte en una opción realista para inferencia on-device y prototipado rápido en entornos con presupuesto de memoria reducido.

La relevancia de esta publicación es doble: por un lado, ofrece pesos listos para usar en Ollama, llama.cpp, LM Studio, Jan y Open WebUI; por otro, el repositorio incluye una plantilla de chat ChatML con soporte para tool calling y etiquetas think, lo que facilita integrarlo en pipelines de agentes sin transformar el formato de mensajes. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causa, según la model card) |
| Parametros totales | 1.080.632.832 (aprox. 1,08 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); cuantizaciones ponderadas iMatrix IQ4_NL, IQ4_XS, IQ3_M, etc. en repositorio separado |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (además, el modelo base en transformers/safetensors) |

## Arquitectura y entrenamiento

El modelo base es MiniCPM5-1B de OpenBMB, con arquitectura LlamaForCausalLM de 1,08 B parámetros y ventana de contexto de 131.072 tokens. La model card del GGUF no detalla el número exacto de capas, dimensión de hidden state, número de cabezas de atención ni si se emplea atención lineal o GQA, por lo que esos datos no están disponibles en la información proporcionada. La plantilla de chat es ChatML estilo Qwen, con soporte para etiquetas think (thinking-ready) y para tool calling mediante un esquema XML con etiquetas `tools`, `function` y `param` dentro del prompt del sistema.

Los datos de entrenamiento del modelo base, según los metadatos del repositorio, incluyen los conjuntos `openbmb/Ultra-FineWeb`, `openbmb/Ultra-FineWeb-L3`, `openbmb/UltraData-Math` y `openbmb/UltraData-SFT-2605`. La model card del GGUF incluye diagramas del pipeline de RL en dos etapas del modelo base (imagen `rl_two_stage_overview.png`), lo que indica que el entrenamiento incorporó refuerzo por recompensa en dos fases, aunque no se especifican los algoritmos concretos (PPO, DPO, GRPO, etc.) ni el número de tokens.

La cuantización se realizó con llama.cpp mediante K-Quant estático. El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multi-turno, tool calling, razonamiento matemático y código.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento de varios pasos (multi-step reasoning) con soporte de modo de pensamiento mediante etiquetas think.
- Tool calling / function calling con esquema XML embebido en el prompt del sistema.
- Capacidades de agente: el modelo puede invocar cero o más funciones y encadenar llamadas dentro de la misma conversación.
- Generación de código (parcialmente cubierta en el corpus de calibración y en los datasets de SFT del base).
- Razonamiento matemático (dataset UltraData-Math y gsm8k en calibración).
- Ventana de contexto de 131.072 tokens para conversaciones o documentos largos.
- Compatible con el template ChatML de Qwen con `--jinja` en llama.cpp.
- Stop tokens definidos: `<|im_end|>` y `<|im_start|>`.

## Casos de uso

- Agentes locales con tool calling: usar el esquema XML de funciones para que el modelo decida cuándo llamar a APIs externas (búsqueda, calculadora, bases de datos) en flujos multi-paso con presupuesto de memoria reducido.
- Asistentes conversacionales en dispositivos: desplegar en portátiles o equipos de escritorio con RTX 3060/4060 o incluso CPU, gestionando conversaciones multi-turno con la ventana de 128K tokens.
- Procesamiento de documentos largos: resumir, extraer información o responder preguntas sobre textos extensos aprovechando la ventana de 131.072 tokens sin truncado.
- Generación de código asistida en IDE: integración en plugins tipo Continue o similares mediante llama.cpp como backend, con respuestas rápidas por el tamaño del modelo.
- Prototipado de agentes con LM Studio u Ollama: usar el GGUF directamente en interfaces gráficas locales para iterar sobre prompts de tool calling y plantillas ChatML.
- Educación y experimentación: modelo de 1 B parámetros ideal para docencia universitaria, investigación sobre cuantización (comparar Q8_0 vs Q4_K_M) y análisis de calidad de calibración con el corpus bartowski_v6.
- Inferencia en edge / Raspberry Pi / mini-PC: ejecutar el modelo en ARM o x86 con llama.cpp para aplicaciones offline de chat y razonamiento básico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card del GGUF remite a las figuras del leaderboard público del modelo base (`public_leaderboard_radar_en.png` y `public_leaderboard_en.png`), pero los valores concretos no aparecen como texto en la ficha. Tampoco se proporcionan métricas de latencia ni throughput tras la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q4_K_M, aproximadamente 0,7–0,9 GB de pesos más overhead de contexto; con Q8_0, aproximadamente 1,2–1,5 GB. Los valores exactos están en el repositorio (tamaño total 3,9 GB sumando todas las variantes), pero no se publican cifras desglosadas por archivo en la información disponible.
- GPU recomendadas: cualquier GPU de gama media (RTX 3060 12 GB, RTX 4060, RTX 4090) admite el modelo con contexto 128K sobrado; también modelos de datacenter (A100, H100, L40S) aunque el modelo es pequeño para su uso típico.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con 4 GB de VRAM o más (RTX 3050, GTX 1660, RTX 3060 Ti y superiores). También funciona en CPU y Apple Silicon.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repositorio incluye `endpoints_compatible` y la plantilla Jinja2 con soporte `--jinja` para tool calling.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| MiniCPM5-1B-GGUF (este) | 1,08 B | 131.072 | en, zh | Apache 2.0 | Hugging Face (GGUF) | No publicado en texto |
| Qwen2.5-0.5B-Instruct | 0,5 B | 32.768 | multilingüe | Apache 2.0 | Hugging Face | Publicado en su card |
| Llama 3.2 1B Instruct | 1,23 B | 131.072 | multilingüe | Llama 3.2 Community | Hugging Face | Publicado en su card |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 | en | Apache 2.0 | Hugging Face | Publicado en su card |

La comparación de rendimiento numérico no puede realizarse porque este repositorio no publica cifras en texto; solo se ofrecen diagramas del leaderboard del modelo base.

## Limitaciones y advertencias

- Solo cubre inglés y chino; no se ha validado su comportamiento en castellano.
- Riesgo de alucinación inherente a modelos de 1 B parámetros, especialmente en tareas factuales y razonamiento complejo.
- Las figuras de rendimiento del modelo base son previas a la cuantización; no hay mediciones publicadas del impacto de Q4_K_M o Q5_K_M en el rendimiento.
- La plantilla de chat incluye soporte para etiquetas think, pero no se documenta si el modo de pensamiento está activado por defecto ni su coste en tokens.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base (`openbmb/MiniCPM5-1B`) y de los datasets de entrenamiento (Ultra-FineWeb, etc.) antes de producción.
- La cuantización Q4_K_M reduce la calidad; para tareas sensibles se recomienda Q6_K o Q8_0 si hay memoria disponible.
- El repositorio lo mantiene un tercero (ggufvault) y no OpenBMB; los pesos son derivados, no oficiales.
- No se especifica el tamaño exacto de cada archivo GGUF ni el número de bits efectivo tras la calibración, más allá del etiquetado Q8_0/Q6_K/Q5_K_M/Q4_K_M.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MiniCPM5-1B-GGUF
- Repositorio i1-GGUF (cuantizaciones ponderadas iMatrix): https://huggingface.co/ggufvault/MiniCPM5-1B-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio MiniCPM de OpenBMB: https://github.com/OpenBMB/MiniCPM
- Leaderboard público (Figura): https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/public_leaderboard_en.png
- Radar de capacidades (Figura): https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/public_leaderboard_radar_en.png
- Pipeline RL en dos etapas (Figura): https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/rl_two_stage_overview.png
