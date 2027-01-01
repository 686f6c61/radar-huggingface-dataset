# ggufvault/Lumine2-i1-GGUF

## Resumen

Lumine2-i1-GGUF es la version cuantizada en formato GGUF del modelo Lumine2, desarrollado por LumineResearch y derivado de la linea Qwen3.5-9B. La cuantizacion la firma ggufvault mediante el metodo i1-GGUF basado en matrices de importancia (imatrix), con el objetivo de permitir el despliegue local del modelo en entornos como Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo base tiene aproximadamente 9.197 millones de parametros (9,65 B segun la model card) y esta orientado a tareas de generacion de texto, agente generalista y control de raton y teclado en tiempo real.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada lista para consumidores con hardware modesto, manteniendo las capacidades del modelo original, incluyendo soporte multimodal (imagen y video) y un chat template compatibl con herramientas (tool calling) en formato ChatML de Qwen con preparacion para razonamiento. El modelo soporta ingles y chino y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-9B, con soporte multimodal y plantilla de chat ChatML) |
| Parametros totales | 9,197,093,888 (~9,65 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (imatrix); variantes K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repositorio separado |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente proviene de Qwen3.5-9B, un transformer de aproximadamente 9,65 mil millones de parametros con soporte multimodal (imagen y video, segun la plantilla de chat que incluye marcadores de vision). La model card indica que la cuantizacion emplea el metodo i1-GGUF de ggufvault, basado en matrices de importancia (imatrix), con proteccion de tensores criticos mediante "sota_protect". La calibracion se realizo con un corpus hibrido llamado bartowski_v6, que combina chat multiturno, tool calling, codigo y chain-of-thought matematico, con 40 chunks de 512 tokens (~20.480 tokens de calibracion).

No se dispone de informacion detallada sobre el proceso de entrenamiento del modelo base (numero total de tokens, composicion exacta del dataset, uso de RLHF o DPO). La plantilla de chat indica que el modelo fue entrenado con "add_non_thinking_prefix=False", lo que sugiere que no antepone un prefijo de razonamiento implicito. El dataset asociado se identifica como LumineResearch/Lumine2-data.

## Capacidades

- Generacion de texto en ingles y chino, con soporte de conversaciones multiturno mediante plantilla ChatML.
- Razonamiento y chain-of-thought, con capacidad de modo de pensamiento (thinking-ready) segun la plantilla de chat.
- Tool calling y function calling, con formato especifico para herramientas en el prompt (bloque `<tools>` y `<tool_call>`).
- Capacidades de agente generalista y agente de juego, incluyendo control de raton y teclado en tiempo real (segun los tags del repositorio).
- Soporte multimodal de imagen y video a traves de marcadores de vision en la plantilla de chat.
- Capacidades de generacion de codigo y matematicas, reforzadas por el corpus de calibracion que incluye codigo Python y GSM8K.
- Compatibilidad con endpoints y despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

## Casos de uso

- Agentes de juego y automatizacion de escritorio: el modelo puede interpretar capturas de pantalla y generar acciones de raton y teclado en tiempo real, gracias a su orientacion como game-agent y generalist-agent y al soporte multimodal.
- Asistentes conversacionales locales en ingles y chino: el chat template ChatML con soporte de herramientas permite construir asistentes con memoria multiturno y llamadas a funciones en entornos sin conexion.
- Automatizacion de tareas con tool calling: integracion en pipelines donde el modelo invoca funciones externas (APIs, bases de datos) mediante el formato `<tool_call>`, adecuado para agentes multi-paso.
- Generacion de codigo asistida: el corpus de calibracion incluye instrucciones de codigo Python y el modelo mantiene capacidades de generacion de codigo, util para asistentes de programacion locales.
- Razonamiento matematico y resolucion de problemas: la inclusion de GSM8K en la calibracion y el modo de pensamiento permiten abordar problemas aritmeticos y de logica paso a paso.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ4_NL, IQ4_XS e IQ3_M reducen el peso a un rango manejable para GPUs como RTX 4090 o incluso GPUs de 16 GB, facilitando prototipado e investigacion local.
- Integracion en interfaces web locales (Open WebUI): el formato GGUF y la compatibilidad con Ollama permiten servir el modelo como backend de chat en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de ~9,65 B en cuantizacion IQ4 (aprox. 4 bits por peso), el peso ronda los 5-6 GB, aunque la model card no proporciona cifras exactas de VRAM.
- GPU recomendadas: no especificadas en la informacion; por tamano, el modelo puede ejecutarse en GPUs de consumo como RTX 4090 (24 GB) con margen, y probablemente en GPUs de 12-16 GB con cuantizaciones IQ3_M o IQ4_XS.
- Cabe en GPU de consumo: si, segun el tamano de la cuantizacion; las variantes IQ3_M e IQ4_XS estan pensadas para ello.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2-i1-GGUF (este) | ~9,65 B | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-9B (base upstream) | ~9 B | no disponible | no disponible | no disponible | Hugging Face |
| Lumine2 (modelo base) | ~9,65 B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Lumine2-GGUF (K-Quants) | ~9,65 B | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado principalmente en ingles y chino, puede presentar sesgos linguisticos y culturales en otros idiomas.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; no se documentan tasas especificas.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; la longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo con garantias.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base LumineResearch/Lumine2 y la del upstream Qwen3.5-9B, ya que la model card no detalla las condiciones de estas.
- Caveat importante: la cuantizacion con imatrix puede degradar ligeramente la calidad frente al modelo base en tareas sensibles (razonamiento, codigo); las variantes IQ3_M son mas agresivas y pueden afectar el rendimiento.
- El chat template incluye soporte de vision, pero no se detalla si las cuantizaciones GGUF conservan los proyectores multimodales necesarios para inferencia de imagen y video en llama.cpp.
- La fecha de creacion del repositorio (diciembre de 2026) y la ausencia de benchmarks publicados limitan la validacion independiente del rendimiento.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/Lumine2-i1-GGUF
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Upstream Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variantes K-Quants: https://huggingface.co/ggufvault/Lumine2-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Calibracion imatrix: https://huggingface.co/ggufvault/Lumine2-i1-GGUF/resolve/main/imatrix.dat
- Dataset: no disponible (referenciado como LumineResearch/Lumine2-data)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper: no disponible
- Demo: no disponible
