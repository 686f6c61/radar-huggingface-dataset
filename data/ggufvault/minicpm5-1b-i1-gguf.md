# ggufvault/MiniCPM5-1B-i1-GGUF

## Resumen

MiniCPM5-1B-i1-GGUF es el paquete de cuantizaciones GGUF en formato IQ (iMatrix) del modelo MiniCPM5-1B de OpenBMB, publicado por el usuario ggufvault. El modelo base es un transformer denso de 1.080.632.832 parámetros (aproximadamente 1,08B) con arquitectura LlamaForCausalLM, orientado a despliegue local en dispositivos con recursos limitados (edge-AI, on-device) y con una ventana de contexto declarada de 131.072 tokens.

Este repositorio no contiene el modelo original, sino sus versiones cuantizadas en GGUF generadas con llama.cpp mediante el método iMatrix (calibración importanza de tensores), con protección de tensores de salida y embeddings en Q8_0. Incluye los perfiles IQ4_NL, IQ4_XS e IQ3_M, pensados para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base está entrenado sobre datasets de OpenBMB (Ultra-FineWeb, Ultra-FineWeb-L3, UltraData-Math y UltraData-SFT-2605) y soporta inglés y chino.

Su relevancia actual reside en que permite ejecutar un modelo conversacional de ~1B con contexto largo y soporte de tool calling en hardware de consumo, incluso en entornos sin GPU dedicada, con licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, LlamaForCausalLM |
| Parametros totales | 1.080.632.832 (~1,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); los K-Quants estáticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) están en un repositorio aparte |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Metodo de cuantizacion | IQ no lineal con proteccion de tensores de salida/embeddings en Q8_0 (perfil tensor-protected, sota_protect) |
| Corpus de calibracion | bartowski_v6 (mezcla de chat, tool calling, codigo y chain-of-thought) |
| Plantilla de chat | ChatML (Qwen / lista para thinking), compatible con --jinja |
| Tokens EOS | `<|im_end|>`, `<|im_start|>` |
| Parametros de generacion por defecto | temperature=0.9, top_p=0.95 |
| Tamano del repositorio | 2.4 GB |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-1B emplea una arquitectura transformer densa clásica implementada como LlamaForCausalLM, sin mezcla de expertos ni mecanismos SSM/híbridos. Con 1,08B de parámetros y 128K tokens de contexto, el modelo está diseñado para inferencia en dispositivos de borde. La model card no detalla el número de capas, dimensiones ocultas ni el número exacto de tokens de entrenamiento.

En cuanto a los datos de entrenamiento, la model card referencia los datasets Ultra-FineWeb, Ultra-FineWeb-L3, UltraData-Math y UltraData-SFT-2605 (gestionados por OpenBMB), lo que indica un entrenamiento en fases de preentrenamiento con datos web filtrados, refuerzo de capacidades matemáticas y ajuste supervisado. Las imágenes de la model card del autor original mencionan un pipeline de RL en dos etapas, aunque no se proporcionan detalles numéricos sobre el número de tokens o la composición exacta del dataset. La cuantización IQ de este repositorio utiliza iMatrix: asignación de importancia por tensor calculada sobre un corpus de calibración estratificado multi-dominio (chat multi-turno, function calling, matemáticas GSM8K y código Python), con tensores de salida y embeddings protegidos a Q8_0 para minimizar la degradación.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y modo "thinking" compatible con la plantilla heredada del modelo base (etiquetas think en la plantilla).
- Soporte de tool calling / function calling mediante el formato XML `<function name="..."><param name="...">...</param></function>` descrito en la plantilla Jinja.
- Soporte de trayectorias multi-paso con cero o más llamadas a funciones por turno.
- Capacidades matemáticas reforzadas mediante los datasets UltraData-Math y la inclusión de GSM8K en la calibración.
- Capacidades de generación de código, reforzadas por la calibración con iamtarun/python_code_instructions_18k_alpaca.
- Multilingüe limitado a inglés y chino.
- Ventana de contexto de 128K tokens para instrucciones largas y documentos extensos.
- Ejecución local en hardware limitado gracias a las cuantizaciones IQ3_M e IQ4_XS/NL.

## Casos de uso

- Asistentes locales en dispositivos de borde: con cuantización IQ4_XS el modelo ocupa menos de 1 GB de memoria, lo que permite ejecutarlo en portátiles sin GPU o en mini-PC para asistentes personales offline con contexto largo de hasta 128K tokens.
- Atención al cliente automatizada en entornos con baja latencia: el soporte de ChatML y tool calling permite integrar el modelo en flujos conversacionales multi-turno que consulten APIs de pedidos o devoluciones sin salir del dispositivo.
- Enrutamiento y clasificación de intenciones en pipelines de agentes: con 1,08B de parámetros, puede actuar como capa de decisión rápida antes de invocar modelos mayores, usando el formato de function calling incluido en la plantilla.
- Generación y autocompletado de código en editores locales (dentro del campo de acción descrito para LM Studio y Jan), aprovechando la calibración con instrucciones de Python y las instrucciones largas de 128K.
- Tutor matemático offline: los datasets UltraData-Math y la mezcla de calibración con GSM8K lo hacen adecuado para resolver y explicar problemas aritméticos y de paso a paso en entornos educativos sin conexión.
- Asistentes sobre documentos extensos en entornos privados: los 128K tokens de ventana permiten resumir y responder preguntas sobre manuales o contratos en un dispositivo local con Ollama, evitando enviar datos a servicios en la nube.
- Integración en pipelines de procesamiento por lotes: mediante llama.cpp con proxys de servidor locales (Open WebUI), puede generar contenido repetitivo como resúmenes o extracción de entidades con coste marginal mínimo.

## Benchmarks y rendimiento

La model card de este repositorio no incluye resultados numéricos de benchmarks propios; únicamente enlaza dos imágenes de la model card del modelo base (un radar de capacidades por dominio y una tabla de leaderboard pública) sin transcribir sus cifras. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-0,7 GB con IQ3_M (los pesos comprimidos de 1,08B oscilan entre ~0,5 y ~0,8 GB según el perfil IQ), y ~0,8-1,0 GB con IQ4_XS/NL, más el espacio KV cache proporcional a la longitud de contexto efectiva.
- GPU recomendadas: cualquier GPU con más de 2 GB de VRAM es suficiente; se beneficia de GPUs de consumo como GTX 1650, RTX 3050, RTX 4060 o RTX 4090 por margen de latencia, y de aceleradores de borde con soporte llama.cpp.
- Cabe holgadamente en GPU de consumo actual (RTX 3060 12 GB, RTX 4060 8 GB) y en portátiles integrados con memoria unificada; incluso puede ejecutarse solo en CPU con moderada velocidad de generación.
- Opciones de despliegue: llama.cpp (incluido `llama-server`), Ollama, LM Studio, Jan y Open WebUI; la plantilla Jinja embebida requiere `--jinja` en llama.cpp para tool calling.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Soporte tool calling | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniCPM5-1B-i1-GGUF (este) | 1,08B | 131.072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Sí (ChatML con `<tool_call>`) | Hugging Face |
| MiniCPM5-1B (base, openbmb) | 1,08B | 131.072 | Apache 2.0 | Safetensors / transformers | Sí (plantilla ChatML) | Hugging Face |
| ggufvault/MiniCPM5-1B-GGUF (K-Quants) | 1,08B | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Sí | Hugging Face |
| Otros modelos ~1B comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a un modelo de 1,08B de parámetros: la ventana de 128K no implica mayor precisión factual, y las respuestas largas pueden derivar en contenidos inventados.
- Las cuantizaciones IQ3_M introducen pérdida adicional de calidad frente al modelo en punto flotante; para tareas sensibles se recomienda IQ4_XS/NL o los K-Quants del repositorio hermano.
- La plantilla de tool calling basada en XML y `<tool_call>` requiere que el runtime respete la plantilla Jinja embebida (`--jinja` en llama.cpp); otras herramientas pueden esperar formatos JSON nativos.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base pertenece a OpenBMB y conviene verificar los términos de la licencia del modelo original en su repositorio.
- No se han publicado cifras de benchmarks del modelo base en la información disponible, por lo que las afirmaciones de rendimiento no están verificadas numéricamente.
- El modelo puede no seguir instrucciones complejas o de razonamiento extenso con la misma fiabilidad que modelos de mayor tamaño; para tareas críticas se recomienda validación humana o modelos superiores.
- Aunque el contexto soporta 128K tokens, el KV cache y la degradación de atención a largas distancias pueden afectar la calidad en dicha ventana.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/ggufvault/MiniCPM5-1B-i1-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- Repositorio K-Quants hermano: https://huggingface.co/ggufvault/MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio OpenBMB MiniCPM: https://github.com/OpenBMB/MiniCPM
- Datasets de entrenamiento: https://huggingface.co/datasets/openbmb/Ultra-FineWeb , https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3 , https://huggingface.co/datasets/openbmb/UltraData-Math , https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- Imágenes de referencia del modelo base: https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/public_leaderboard_radar_en.png , https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/public_leaderboard_en.png , https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/rl_two_stage_overview.png
