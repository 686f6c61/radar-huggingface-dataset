# ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-i1-GGUF

## Resumen

`gemma-3-1b-it-heretic-extreme-uncensored-abliterated-i1-GGUF` es un paquete de cuantizaciones GGUF publicadas por el usuario ggufvault sobre el modelo DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated, que a su vez deriva de google/gemma-3-1b-it. Se trata, por tanto, de una variante de 1.000 millones de parametros de la familia Gemma 3 orientada a generacion de texto conversacional, con los filtros de seguridad del modelo original eliminados mediante tecnicas de abliteration y fine-tuning, y posteriormente cuantizada con el metodo iMatrix de llama.cpp en formatos IQ4_NL, IQ4_XS e IQ3_M.

El modelo resuelve un problema muy concreto: ofrecer una version de Gemma 3 de 1B que responde sin rechazos por contenido sensible y que cabe en cualquier equipo, incluidos portatiles sin GPU dedicada, gracias a ficheros que parten de unos 0,72 GB en IQ4_XS. La arquitectura declarada es Gemma3ForCausalLM (gemma3_text) con una ventana de contexto maxima de 32.768 tokens, plantilla de chat Gemma embebida y soporte directo en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Su relevancia actual radica en que combina un modelo pequeno de ultima generacion con cuantizaciones de baja precision protegidas por iMatrix, lo que permite ejecutar inferencia local en CPU o GPU de gama baja con un equilibrio razonable entre calidad y consumo de memoria. El repositorio acumula 2.360 descargas y el paquete completo ocupa 2,1 GB, con la licencia "other" heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma3ForCausalLM (gemma3_text), transformer decoder-only |
| Parametros totales | 999.885.952 (~1.000 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (metodo iMatrix/i1-GGUF con proteccion de tensores Q8_0 en salida y embeddings); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en otro repositorio |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | other |
| Formato de pesos | GGUF (repo principal); el modelo base se distribuye en formato compatible con transformers |

Datos adicionales de la model card: el fichero de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, tool calling, codigo y chain-of-thought); el perfil de cuantizacion es "tensor-protected" con corpus de referencia `bartowski_v6`; los parametros de muestreo de origen en `generation_config.json` son top_p=0.95 y top_k=64; el token EOS es `<end_of_turn>`.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 3 de texto (`gemma3_text`), un transformer decoder-only con 999.885.952 parametros y ventana de 32.768 tokens. Sobre el checkpoint instruct original `google/gemma-3-1b-it`, el autor DavidAU aplico un proceso de abliteration y fine-tuning etiquetado como "heretic extreme uncensored" para retirar las capas y direcciones asociadas a los rechazos del modelo alineado. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset de abliteration ni si se emplearon tecnicas de RLHF o DPO en ese proceso.

La capa aportada por ggufvault es puramente de cuantizacion: los pesos se han comprimido con llama.cpp usando cuantizaciones no lineales IQ (IQ4_NL, IQ4_XS, IQ3_M) calibradas con iMatrix sobre un corpus mixto que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. Se aplica proteccion en tensores de salida y embeddings en Q8_0 para limitar la perdida de calidad en las capas mas sensibles. La plantilla Jinja de chat de Gemma (1.577 caracteres) va embebida en el campo `tokenizer.chat_template` del GGUF y es compatible con `--jinja`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Gemma y token de parada `<end_of_turn>`.
- Razonamiento basico y matematicas elementales; el corpus de calibracion incluye GSM8K, aunque no se aportan metricas de evaluacion.
- Generacion de codigo en Python y otros lenguajes, favorecida por la inclusion de `python_code_instructions_18k_alpaca` en la calibracion.
- Soporte de tool calling y function calling en el formato de la plantilla embebida, con etiquetas Gemma estandar.
- Conversaciones sin rechazos por contenido sensible gracias a la abliteration del checkpoint base.
- Inferencia local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidad multimodal no confirmada: la plantilla Jinja contempla `image` con `<start_of_image>`, pero el repositorio es de tipo `gemma3_text` y no declara vision.

## Casos de uso

- Asistente conversacional local sin conexion: con 32.768 tokens de contexto y unos 0,72 GB en IQ4_XS, puede ejecutarse en un portatil con 8 GB de RAM como chatbot de escritorio en Ollama o LM Studio.
- Generacion y reescritura de texto creativo sin filtros editoriales: el modelo base abliterado evita rechazos en tematicas sensibles, lo que resulta util para prototipado de narrativa o guiones en entornos controlados.
- Resumen y extraccion de informacion de documentos largos: la ventana de contexto permite procesar articulos, transcripciones o informes de decenas de miles de tokens en una sola pasada.
- Automatizacion de tareas de codigo en pipelines ligeros: puede generar fragmentos de Python o scripts de shell como paso previo a validacion humana, integrandose via llama.cpp o el servidor compatible con OpenAI de Ollama.
- Prototipado de agentes conversacionales con tool calling: la plantilla Gemma embebida y los ejemplos de function calling en el corpus de calibracion permiten construir demos de llamadas a herramientas sin coste de API.
- Investigacion sobre alineacion y seguridad: sirve como referencia empirica para estudiar el efecto de la abliteration sobre el comportamiento de un modelo pequeno frente a su version instruct original.
- Pruebas de cuantizacion y benchmarking en local: la disponibilidad conjunta de IQ3_M, IQ4_NL e IQ4_XS permite comparar la degradacion de calidad frente al modelo sin cuantizar en tareas de chat y codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la composicion del corpus de calibracion y no incluye metricas de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM/RAM minima estimada: el fichero IQ4_XS ocupa 0,72 GB y la model card indica un minimo de memoria por cuantizacion; IQ3_M seria inferior a 0,72 GB y IQ4_NL ligeramente superior. En la practica, con 2 GB de RAM o VRAM disponibles sobra para inferencia en GPU y se recomienda al menos 8 GB de RAM si se ejecuta en CPU junto al sistema operativo.
- Compatible con GPU de consumo: cabe en cualquier GPU con 2 GB o mas de VRAM, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores; tambien en Apple Silicon y en equipos sin GPU mediante CPU.
- GPU de centro de datos (A100, H100, L40S) es innecesaria para este tamano y no se recomienda por eficiencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el repositorio incluye la plantilla Jinja lista para `--jinja` en llama.cpp y soporta endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano (1B) y cuantizacion 4 bits, en GPU de consumo se espera una generacion claramente superior a tiempo real, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gemma-3-1b-it (original) | ~1.000 M | 32K | Gemma Terms of Use | HF, Ollama, llama.cpp | Version alineada y con rechazos de seguridad |
| gemma-3-1b-it-heretic-extreme-uncensored-abliterated (DavidAU) | ~1.000 M | 32K | other | HF (safetensors/transformer) | Modelo base de este repositorio, sin cuantizar |
| gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF (ggufvault, K-quants) | ~1.000 M | 32K | other | HF | Variante con Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Este repositorio (i1-GGUF, iMatrix) | ~1.000 M | 32K | other | HF, llama.cpp, Ollama, LM Studio | Cuantizaciones IQ de menor tamano y calibracion hibrida |

No se dispone de datos de rendimiento comparativo entre el modelo abliterado y el original de Google.

## Limitaciones y advertencias

- Un modelo de 1B presenta una capacidad de razonamiento limitada y una tendencia elevada a la alucinacion en tareas factuales, matematicas complejas o cadenas largas de razonamiento; no es adecuado para uso autonomo en producción sin verificacion.
- La abliteration elimina parcialmente los mecanismos de rechazo de seguridad del modelo original: puede generar contenido sensible, ofensivo o danino, y la responsabilidad de su uso recae en el desplegador. No se recomienda en entornos con menores ni en aplicaciones sujetas a moderacion obligatoria.
- La licencia "other" remite a los terminos del modelo original de Google (Gemma Terms of Use) mas las condiciones de los autores intermedios; es obligatorio revisar las restricciones de uso comercial, el requisito de redistribucion y las clausulas de uso prohibido antes de desplegar.
- El proceso de cuantizacion IQ degrada la calidad respecto al checkpoint en precision original; aunque existe proteccion en tensores sensibles, IQ3_M puede afectar especialmente a tareas de codigo y matematicas.
- Los idiomas soportados no estan declarados en la informacion disponible; se asume la cobertura multilingue de Gemma 3, pero no hay datos verificados.
- La plantilla Jinja incluye soporte para `<start_of_image>`, pero el modelo es de texto: las entradas con imagenes no deben asumirse funcionales.
- El repositorio tiene un unico like y fue creado en diciembre de 2026, por lo que su validacion por la comunidad es minimima; conviene probar los ficheros antes de integrarlos en flujos en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-i1-GGUF
- Fichero recomendado IQ4_XS: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-i1-GGUF/resolve/main/gemma-3-1b-it-heretic-extreme-uncensored-abliterated.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-i1-GGUF/blob/main/gemma-3-1b-it-heretic-extreme-uncensored-abliterated.i1-IQ4_NL.gguf
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF
- Modelo base abliterado: https://huggingface.co/DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated
- Modelo original de Google: https://huggingface.co/google/gemma-3-1b-it
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
