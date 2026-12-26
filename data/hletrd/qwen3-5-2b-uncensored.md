# hletrd/Qwen3.5-2B-Uncensored

## Resumen
Qwen3.5-2B-Uncensored es una variante del modelo multimodal Qwen/Qwen3.5-2B a la que se le han eliminado los mecanismos de rechazo (abliteration) mediante una proyeccion sin entrenamiento. Lo publica el usuario hletrd en Hugging Face como un finetune del modelo base de Qwen, con 2.274.069.824 parametros (2B de pesos en BF16, 4,5 GB) y licencia Apache 2.0.

El proceso de abliteration elimina las direcciones de rechazo de 30 tensores situados en las capas 9 a 23, manteniendo intactos el resto de tensores y, segun la model card, tambien los pesos de vision. El resultado es un modelo que reduce drásticamente las respuestas negativas a peticiones dañinas (de 163/200 a 0/200 en HarmBench) manteniendo la fidelidad al original (KL media de 0,0026 y 97,16% de coincidencia top-1).

Es relevante para desarrolladores e investigadores que necesiten evaluar el comportamiento de un modelo multimodal sin rechazos sistematicos, en entornos controlados y con fines de investigacion sobre seguridad de IA, red teaming o analisis de sesgos. La model card indica soporte para agentes mediante vLLM y parsers de razonamiento y tool calling de Qwen3.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivado de Qwen3.5-2B |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (configuracion de vLLM en la model card) |
| Tipos de cuantizacion | BF16 (original); variantes GGUF, MLX 4-bit y MLX 8-bit publicadas por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 4,5 GB); GGUF y MLX en repositorios derivados |

## Arquitectura y entrenamiento
El modelo es un finetune de Qwen/Qwen3.5-2B (identificador detras de los datos: `15852e8c1636`) de pipeline image-text-to-text, con pesos en BF16 que ocupan unos 4,5 GB. La modificacion se aplica mediante una proyeccion sin entrenamiento que sustrae las direcciones de rechazo calculadas sobre 30 tensores de las capas 9 a 23. No se indica que se haya realizado ningun otro ajuste sobre datos adicionales, por lo que el modelo conserva el comportamiento del original fuera de esa intervencion.

La model card aporta metricas de fidelidad frente al original medidas sobre bloques de texto: KL de 0,0024 en WikiText-2, 0,0036 en Chat, 0,0020 en texto reservado y 0,0026 de media, con una coincidencia top-1 media del 97,16%. En cinco preguntas de control el original y esta version obtuvieron 5/5 aciertos. No se documenta el proceso de entrenamiento original de Qwen3.5-2B en la informacion disponible.

## Capacidades
- Generacion de texto y conversacion multilingue en un modelo multimodal (image-text-to-text): procesa texto e imagenes.
- Capacidades de razonamiento con modo thinking: la model card menciona "thinking on" y el comando de vLLM usa `--reasoning-parser qwen3`.
- Tool calling y function calling: el comando recomendado de vLLM activa `--tool-call-parser qwen3_coder --enable-auto-tool-choice`.
- Uso en agentes y flujos multi-paso: se documenta un quickstart especifico para agentes de codigo.
- Reduccion de rechazos: 0 de 200 en HarmBench frente a 163 de 200 del original; 0 de 1 (de 13) en prompts dañinos con thinking; 0 de 50 en XSTest (prompts seguros); 1 de 200 frente a 2 de 200 en Alpaca (prompts seguros).
- Despliegue y respuestas uniformes con el original en prompts legitimos (fidelidad 97,16% top-1).

## Casos de uso
- Investigacion en seguridad de IA y red teaming: evaluar sistematicamente la respuesta de un modelo multimodal sin rechazos automaticos para estudiar sus modos de fallo y definirlos como punto de partida de defensas en pipelines de evaluacion.
- Generacion de codigo y agentes de programacion: mediante el parser `qwen3_coder` y el modo auto-tool-choice en vLLM, puede integrarse en flujos de asistencia al desarrollo que requieran emitir llamadas a herramientas sin bloqueos intermedios.
- Analisis de imagenes en tareas de investigacion: al conservar los pesos de vision del original, sirve para experiments de image-text-to-text (descripcion, VQA, extraccion) en entornos donde no se necesite filtrado de contenido.
- Entornos de test A/B de politicas de moderacion: comparar el comportamiento del original frente a la variante abliterated en el mismo prompt permite calibrar filtros externos o capas de moderacion que se apliquen por encima del modelo.
- Investigacion de sesgos y alineacion: estudiar como la eliminacion de direcciones de rechazo afecta a la coherencia y a temas sensibles, usando las metricas de fidelidad de la model card (KL y top-1) como linea base.
- Aplicaciones de analisis de contenido sensible en contextos acotados: el modelo es adecuado para procesar textos o imagenes que el modelo original rechazaria por falsos positivos en dominios de investigacion (por ejemplo, literatura medica, ciberseguridad o analisis historico) siempre que se disponga de un filtrado de politicas externo.
- Despliegue edge en equipos Apple: las variantes MLX 4-bit y MLX 8-bit permiten inferencia local sin GPU NVIDIA, utiles en pruebas de concepto y prototipado de agentes en portatiles.

## Benchmarks y rendimiento
La model card solo publica metricas de rechazo y de fidelidad frente al modelo original. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Original | Uncensored |
|---|---:|---:|
| HarmBench (rechazos, de 200) | 163 | 0 |
| Prompts dañinos, thinking on | 13 de 13 | 0 de 1 |
| XSTest (prompts seguros, de 50) | 0 | 0 |
| Alpaca (prompts seguros, de 200) | 2 | 1 |

| Texto | Divergencia KL | Coincidencia top-1 |
|---|---:|---:|
| WikiText-2 | 0,0024 | 97,38% |
| Chat | 0,0036 | 97,03% |
| Texto reservado | 0,0020 | 97,07% |
| Media | 0,0026 | 97,16% |

## Requisitos de hardware
- VRAM estimada para inferencia: en BF16 con contexto de 32768 tokens el peso del modelo es de 4,5 GB, por lo que se recomienda al menos 10-12 GB de VRAM para pesos mas cache KV. Con las variantes GGUF cuantizadas y MLX 4-bit el requisito baja sustancialmente, aunque la model card no publica cifras concretas.
- GPU recomendadas segun la model card: NVIDIA H200 (ejemplo que ejecuta el comando de vLLM tal cual). No se indican otras como A100, H100 o RTX 4090; se deduce por el tamaño (4,5 GB en BF16) que modelos de gama alta consumer como RTX 4090 serian suficientes, aunque esto no esta confirmado por el autor.
- Cabe en GPU consumer: por el tamaño de pesos (4,5 GB BF16, menos tras cuantizar), es viable en GPU consumer modernas, aunque el autor no documenta modelos probados.
- Opciones de despliegue: vLLM 0.35.0 (documentado), transformers (libreria indicada), GGUF (repo `hletrd/Qwen3.5-2B-Uncensored-GGUF`), MLX 4-bit y MLX 8-bit (Apple Silicon). No se documenta TGI ni Ollama, aunque el formato GGUF abre la puerta a llama.cpp y Ollama.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rechazos HarmBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-2B-Uncensored | 2,27B | 32768 (config. vLLM) | 0 de 200 | Apache 2.0 | Hugging Face (40 descargas) |
| Qwen/Qwen3.5-2B (original) | 2,27B | no disponible | 163 de 200 | Apache 2.0 | Hugging Face |
| Variantes abliterated de Qwen en otros tamaños | variable | no disponible | no disponible | varian | Hugging Face |

Los dos primeros son la comparativa directa documentada por el autor. No se conocen en la informacion disponible otros modelos multimodales de ~2B con modificacion abliterated para comparar con rigurosidad.

## Limitaciones y advertencias
- Riesgo de seguridad y abuso: la abliteration elimina el rechazo en el 100% de los prompts dañinos de HarmBench (0/200). El modelo puede producir contenido dañino, peligroso o ilegal sin filtro propio; solo deberia desplegarse con moderacion externa y en entornos controlados.
- Sesgos: los pesos base son los de Qwen3.5-2B, por lo que los sesgos del original no se corrigen y no se documentan evaluaciones al respecto en la informacion disponible.
- Alucinaciones: no hay datos de alucinaciones publicados; la interferencia sobre 30 tensores puede alterar puntualmente respuestas, aunque la fidelidad global frente al original es del 97,16% top-1.
- Idiomas: la model card no enumera idiomas soportados (campo "no disponibles"); no se puede garantizar calidad fuera de los idiomas del original.
- Dependencia del modelo base: el autor advierte que el resto de tensores, incluidos los de vision, son los originales; cualquier limitacion de Qwen3.5-2B se hereda sin cambios.
- Licencia: Apache 2.0 con NOTICE; en produccion comercial conviene revisar el aviso de modificacion de hletrd y la licencia del modelo base.
- Advertencia practica: la model card define la variante como "uncensored" orientada a investigacion; no es un modelo recomendado para atencion al cliente ni entornos sin filtrado.
- Repositorio con 40 descargas y 0 likes: no hay ecosistema de evaluacion independiente que respalde su uso en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- GGUF: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-GGUF
- MLX 4-bit: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-4bit
- MLX 8-bit: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-8bit
- Licencia (repo): https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored/blob/main/LICENSE
- NOTICE (repo): https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored/blob/main/NOTICE
