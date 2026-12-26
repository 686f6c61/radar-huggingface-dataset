# ggufvault/Ornith-1.5-9B-GGUF

## Resumen

Ornith-1.5-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal ornith-ai/Ornith-1.5-9B, publicada por el usuario ggufvault el 23 de diciembre de 2026. Se trata de un modelo de 9,65 mil millones de parametros con arquitectura `Qwen3_5ForConditionalGeneration`, pensado para tareas de texto e imagen (pipeline `image-text-to-text`) y distribuido bajo licencia MIT.

El problema que resuelve es el despliegue local de un modelo multimodal de tamano medio: al ofrecer cuantizaciones estaticas K-quant (Q6_K, Q5_K_M, Q4_K_M) generadas con llama.cpp, permite ejecutar el modelo en equipos de consumo mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI, algo imposible con los pesos originales en precision completa. El repositorio incluye ademas el proyector multimodal (`mmproj`) y la plantilla de chat Jinja2 heredada del modelo base, lista para `--jinja`.

Es relevante ahora porque combina tres elementos poco frecuentes en un mismo paquete: vision (imagenes y videos con tokens `<|vision_start|>`), soporte de tool calling con formato explicito `<tool_call>` y una licencia permisiva MIT, todo en un unico artefacto GGUF de facil integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 9,65 B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-quant); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj para vision |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), Jinja2 embebida, 7.756 caracteres |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Calibracion | Corpus bartowski_v6 (Bartowski calibration_datav5 + OpenHermes-2.5 + GSM8K + python_code_instructions_18k_alpaca) |
| Tamano del repositorio | 22,6 GB |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3.5 para generacion condicional, es decir, un transformer de lenguaje acoplado a un codificador de vision y a un proyector multimodal que inserta representaciones visuales como tokens especiales (`<|vision_start|><|image_pad|><|vision_end|>` para imagenes y `<|video_pad|>` para video). La plantilla de chat gestiona la insercion de estas etiquetas y contabiliza imagenes y videos con identificadores opcionales.

Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El proceso de cuantizacion si esta documentado: ggufvault aplico una conversion estatica K-quant con llama.cpp y calibro los tensores con un corpus estratificado de cuatro dominios (chat multiturno, tool calling, matematicas con cadena de razonamiento y codigo Python). La plantilla de chat es "thinking-ready", lo que sugiere que el modelo base admite un modo de razonamiento mediante etiquetas think, aunque la model card no lo desarrolla.

## Capacidades

- Generacion de texto conversacional multirrunda en formato ChatML.
- Comprension de imagenes (image-text-to-text) mediante tokens de vision.
- Comprension de video por la misma via multimodal (`<|video_pad|>`).
- Tool calling / function calling con formato estructurado `<tool_call>{"name": "...", "arguments": {...}}</tool_call>` y bloque `# Tools` en el mensaje de sistema.
- Modo de razonamiento ("Thinking-Ready" segun la plantilla de chat).
- Razonamiento matematico con cadena de pensamiento, presente en el corpus de calibracion.
- Generacion de codigo Python y asistencia de programacion.
- Compatible con endpoints y con los principales runners locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Asistente de escritorio con vision: el modelo puede recibir capturas de pantalla o fotografias junto a una pregunta en texto y responder desde una aplicacion de escritorio construida sobre Ollama, sin enviar datos a la nube, gracias a la licencia MIT y al formato GGUF.
- Analisis de documentos escaneados en local: extraccion de informacion de facturas o formularios con imagenes `image_pad`, combinando la comprension visual con la salida textual del mismo modelo.
- Atencion al cliente automatizada: conversaciones multiturno con plantilla ChatML y tool calling para consultar pedidos o abrir incidencias mediante funciones definidas en el bloque `# Tools`.
- Agentes con acceso a herramientas: el formato explicito `<tool_call>` permite encadenar llamadas a funciones en un bucle de agente dentro de Open WebUI o un orquestador propio.
- Generacion y revision de codigo Python en un flujo de desarrollo local: el corpus de cuantizacion incluye `python_code_instructions_18k_alpaca`, lo que previsiblemente preserva calidad en tareas de programacion tras la cuantizacion Q4_K_M.
- Soporte a tareas de razonamiento matematico en un entorno educativo o de investigacion, aprovechando la modalidad de pensamiento y el ejemplo de GSM8K en la calibracion.
- Prototipado rapido de aplicaciones multimodales en portatiles con GPU de 16 GB o Apple Silicon, usando Q4_K_M para maximizar la velocidad de generacion.

## Benchmarks y rendimiento

La model card remite a una imagen de evaluacion del modelo base (`ornith_9b_eval.png`) pero no incluye cifras en texto. No se han publicado resultados de benchmarks en la informacion disponible.

| Benchmark | Ornith-1.5-9B-GGUF | Notas |
|---|---|---|
| MMLU | no disponible | solo figura de evaluacion en el repo base |
| HumanEval | no disponible | no se han publicado cifras |
| GSM8K | no disponible | no se han publicado cifras |

## Requisitos de hardware

- VRAM estimada para inferencia (pesos, sin contar KV cache ni mmproj): aproximadamente 8,3 GB en Q4_K_M, 9,8 GB en Q5_K_M y 11,5 GB en Q6_K, calculados a partir de los 9,65 B de parametros y la profundidad de bits de cada K-quant.
- Proyector multimodal: el archivo `mmproj` anade aproximadamente entre 1 y 1,5 GB de VRAM cuando se carga vision.
- GPU recomendadas: NVIDIA RTX 4090, RTX 3090, A100, H100 o cualquier tarjeta con 16 GB o mas para Q5_K_M/Q6_K con vision; las variantes Q4_K_M con contexto corto pueden ajustarse en GPUs de 12 GB.
- Consumo en Apple Silicon: con cuantizacion Q4_K_M encaja en equipos de 16 GB de memoria unificada; con Q6_K se recomienda 24 GB o mas.
- Compatible con GPU de consumo si se usa Q4_K_M; Q6_K puede exceder los 12 GB si se activa el proyector de vision y una ventana de contexto larga.
- Opciones de despliegue: llama.cpp (con `--jinja` obligatorio para la plantilla), Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones especificas para esta cuantizacion.
- Variantes adicionales: ggufvault publica en un repositorio separado los iQuants (IQ4_NL, IQ4_XS, IQ3_M) para equipos con menos memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Distribucion |
|---|---|---|---|---|---|
| Ornith-1.5-9B-GGUF (este) | 9,65 B | no disponible | Si (imagen y video) | MIT | GGUF Q4/Q5/Q6 + iQuant |
| ornith-ai/Ornith-1.5-9B (base) | 9,65 B | no disponible | Si | MIT | Pesos completos en safetensors |
| Otros modelos multimodales de ~9 B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento contra alternativas de la misma categoria en la informacion suministrada.

## Limitaciones y advertencias

- No hay resultados numericos de benchmarks publicados; la evaluacion del modelo base solo aparece como imagen y no es verificable con cifras en esta ficha.
- No se documenta la longitud de contexto soportada, lo que impide planificar dimensionamientos de KV cache o prompt largos.
- No se documenta la lista de idiomas soportados; no se puede asumir cobertura multilingue amplia mas alla del ingles y castellano habituales en los corpus de Qwen.
- Al ser una cuantizacion Q4_K_M o inferior, cabe degradacion en tareas de razonamiento matematico y generacion de codigo frente al modelo original; conviene validar antes de usar en produccion.
- El modelo base no describe sesgos conocidos ni politicas de mitigacion; hay riesgo de alucinacion en tareas visuales de precision, como leer texto pequeno en imagenes.
- La licencia MIT permite uso comercial, pero se recomienda revisar los terminos del modelo base en ornith-ai/Ornith-1.5-9B antes de redistribuir artefactos derivados.
- El repositorio no incluye variantes en FP16; para verificar regresiones de calidad conviene comparar contra el modelo base antes de desplegar.
- Los archivos GGUF son "estaticos" (no iQuant); no se han publicado estadisticas de perplejidad por cuantizacion en la model card.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/ggufvault/Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variantes iQuant de ggufvault: https://huggingface.co/ggufvault/Ornith-1.5-9B-i1-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- Imagen de evaluacion del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/resolve/main/assets/ornith_9b_eval.png
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
