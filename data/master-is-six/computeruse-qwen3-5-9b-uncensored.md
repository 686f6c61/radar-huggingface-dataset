# master-is-six/ComputerUse-Qwen3.5-9B-Uncensored

## Resumen

ComputerUse-Qwen3.5-9B-Uncensored es un ajuste fino multimodal de Qwen/Qwen3.5-9B desarrollado por el usuario independente master-is-six, orientado a tareas de computer-use y control de sistemas operativos (GUI grounding y automatizacion de CLI). El modelo parte de los pesos del modelo base de Alibaba Qwen y aplica un pipeline de post-entrenamiento propio que combina tres tecnicas matematicas que el autor denomina NSP-MoE, GeoCoord-Loss y Whitened Rank-3 Spectral-HC Heretic. El objetivo declarado es evitar el olvido catastrofico que el autor observo en un ajuste LoRA convencional, que degradaba ScreenSpot-v2 en 32 puntos porcentuales.

El modelo tiene 9.409.813.744 parametros totales (aproximadamente 9,4 mil millones) en formato BF16 safetensors, con un tamano de repositorio de 18,9 GB. Es un modelo multimodal image-text-to-text con capacidades de generacion de texto, razonamiento, codigo, matematicas y localizacion de elementos de interfaz a partir de capturas de pantalla. Soporta oficialmente ingles y chino, y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que es una de las pocas propuestas abiertas que combina computer-use multimodal con un ajuste "uncensored" (abliterated), lo que lo hace atractivo para investigadores que necesitan un modelo sin rechazos para entornos controlados de agentes de escritorio. No obstante, los benchmarks publicados muestran un comportamiento mixto: mejora en razonamiento matematico y ARC, pero retrocede en IFEval, HumanEval+ y en las tareas de GUI grounding respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5-9B, con tecnicas NSP-MoE, GeoCoord-Loss y Spectral-HC |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se especifica si es MoE en inferencia) |
| Longitud de contexto | no disponible (los scripts de evaluacion usan max_model_len=8192) |
| Tipos de cuantizacion | BF16 (repo principal); GGUF disponible en repositorio separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF en repositorio secundario |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-9B, un transformer multimodal capaz de procesar imagenes y texto. El autor declara haber sustituido el ajuste LoRA convencional por tres tecnicas matematicas: NSP-MoE (Null-Space Projection aplicada a 176 capas lineales del modelo de lenguaje, con regularizacion de Tikhonov tau=0.05, calibrada sobre sondas de razonamiento y vision), GeoCoord-Loss (funcion de perdida para coordenadas geoespaciales en tareas de grounding) y Whitened Rank-3 Spectral-HC Heretic (una variante de abliteration espectral de rango 3 que elimina direcciones de rechazo). El autor afirma que estas tecnicas confinan las actualizaciones del ajuste al complemento ortogonal de las direcciones centrales, evitando el olvido catastrofico observado en su baseline rsLoRA.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. Los tags del modelo sugieren el uso de ScreenSpot-v2, CLI-Anything y datos de computer-use, pero no hay detalle cuantitativo. La innovacion tecnica destacable es la combinacion de proyeccion en espacio nulo con abliteration espectral, presentada como una suite propietaria de post-entrenamiento.

## Capacidades

- Generacion de texto y razonamiento general en ingles y chino.
- Razonamiento matematico: mejora de +4,85 pp en GSM8K respecto al base.
- Generacion de codigo: soporta HumanEval+ con un rendimiento de 75,00 %.
- GUI grounding: localizacion de elementos de interfaz a partir de capturas de pantalla (ScreenSpot-v2 y ScreenSpot-Pro), con salida de bounding boxes en formatos xywh y xyxy.
- Computer-use y control de sistemas operativos: orientado a agentes que interactuan con escritorio y terminal.
- Automatizacion de CLI: el tag cli-anything sugiere soporte para tareas de linea de comandos.
- Capacidades multimodales image-text-to-text: procesa imagenes junto con instrucciones textuales.
- Modo "uncensored" (abliterated): elimina las direcciones de rechazo, lo que permite respuestas sin filtros de seguridad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: orientado a agentes de computer-use, aunque no se detalla el soporte formal de multi-step.
- Capacidades multilingues: limitadas a ingles y chino.

## Casos de uso

- Agentes de automatizacion de escritorio: el modelo puede recibir capturas de pantalla y devolver coordenadas de bounding box para hacer clic en botones, menus o campos de formulario, gracias a su entrenamiento en ScreenSpot-v2 y ScreenSpot-Pro. Es adecuado para prototipos de RPA (automatizacion robotica de procesos) en entornos controlados.
- Automatizacion de tareas de terminal: con el tag cli-anything, puede integrarse en pipelines que traducen instrucciones en lenguaje natural a comandos de shell, util para asistentes de DevOps en entornos aislados.
- Investigacion en seguridad de agentes: al ser un modelo abliterated, permite estudiar el comportamiento de agentes sin las restricciones de rechazo del modelo base, lo que resulta util para analisis de robustez y red-teaming en laboratorios.
- Evaluacion de grounding multimodal: sirve como referencia para comparar tecnicas de post-entrenamiento en tareas de localizacion de elementos de interfaz, ya que el autor publica trazas completas de evaluacion.
- Asistente de accesibilidad: puede describir y localizar elementos de una pantalla para usuarios con discapacidad visual, aunque su limitacion a ingles y chino restringe su uso en castellano.
- Fine-tuning posterior: al distribuirse en BF16 safetensors con licencia Apache 2.0, es adecuado como punto de partida para ajustes adicionales en dominios especificos de computer-use.
- Generacion de codigo en pipelines de CI/CD: con un 75,00 % en HumanEval+, puede emplearse para tareas de autocompletado y generacion de pruebas, aunque su rendimiento es inferior al del modelo base.

## Benchmarks y rendimiento

| Benchmark (100 % completo) | Framework | Qwen/Qwen3.5-9B | Este modelo | Delta |
|---|---|---|---|---|
| IFEval (N=541) | lm-eval 0.4.13 (vllm 0.34.0) | 84,47 % | 77,08 % | -7,39 pp |
| GSM8K (N=1.319) | lm-eval 0.4.13 (vllm 0.34.0) | 83,85 % | 88,70 % | +4,85 pp |
| ARC-Challenge (N=1.172) | lm-eval 0.4.13 (vllm 0.34.0) | 56,06 % | 65,19 % | +9,13 pp |
| EvalPlus HumanEval+ (N=164) | evalplus 0.3.1 (vllm 0.34.0) | 79,88 % | 75,00 % | -4,88 pp |
| ScreenSpot-v2 (N=1.272) | vllm 0.34.0 (xywh bbox) | 93,24 % | 92,30 % | -0,94 pp |
| ScreenSpot-Pro (N=1.581) | vllm 0.34.0 (xyxy bbox) | 52,88 % | 47,31 % | -5,57 pp |

Las evaluaciones se realizaron con decodificacion greedy (temperature=0.0), seed=42, enable_thinking=False y plantilla de chat oficial. El autor publica las trazas crudas en el directorio eval_artifacts/full_benchmarks del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,8 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB de VRAM para contexto corto.
- Cuantizacion GGUF: el autor publica un repositorio separado ComputerUse-Qwen3.5-9B-Uncensored-GGUF con pesos cuantizados listos para usar en GPUs de consumo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto limitado; para cuantizaciones Q4/Q5, una RTX 3090 o 4090 es suficiente.
- Cabe en GPU de consumo: si, mediante las versiones GGUF cuantizadas; en BF16 requiere una GPU de 24 GB o superior con contexto reducido.
- Opciones de despliegue: vLLM 0.34.0 (usado en las evaluaciones oficiales), transformers 5.22.2, llama.cpp/Ollama a traves de los pesos GGUF, y servidores compatibles con la API OpenAI (/v1/chat/completions).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ComputerUse-Qwen3.5-9B-Uncensored | 9,4 B | no disponible (evaluado a 8192) | 92,30 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9 B (aprox.) | no disponible | 93,24 % | Apache 2.0 | Hugging Face |
| Alternativas de computer-use de 7-9 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables de computer-use en la informacion proporcionada, por lo que la comparativa se limita al modelo base. El modelo base supera a este ajuste en cuatro de los seis benchmarks publicados, lo que sugiere que el ajuste uncensored y de computer-use introduce regresiones en instrucciones, codigo y grounding fino.

## Limitaciones y advertencias

- Regresion en IFEval (-7,39 pp) y HumanEval+ (-4,88 pp) respecto al modelo base: no es recomendable para tareas que requieran seguir instrucciones complejas o generar codigo de alta precision.
- Regresion en ScreenSpot-Pro (-5,57 pp): el grounding en pantallas de alta resolucion o interfaces densas empeora respecto al base.
- Modelo abliterated: la eliminacion de direcciones de rechazo puede producir respuestas inseguras, ofensivas o inapropiadas; no debe desplegarse en produccion orientada al usuario sin capas de moderacion externas.
- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada, pero es inherente a los modelos de 9 B en tareas de razonamiento abierto.
- Limitacion idiomatica: solo soporta ingles y chino; no hay soporte declarado de castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el caracter uncensored puede incumplir politicas de plataformas o normativas sectoriales.
- El modelo tiene muy poca traccion (153 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que carece de validacion independiente.
- Las tecnicas NSP-MoE, GeoCoord-Loss y Spectral-HC son descritas como propietarias por el autor y no han sido revisadas por pares en la informacion disponible.

## Enlaces

- Hugging Face (repo principal): https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored
- Hugging Face (GGUF): https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Trazas de evaluacion: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored/tree/main/eval_artifacts/full_benchmarks
- Resultados comunitarios: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored/tree/main/.eval_results
