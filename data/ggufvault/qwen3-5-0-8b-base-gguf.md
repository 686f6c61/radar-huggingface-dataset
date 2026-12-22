# ggufvault/Qwen3.5-0.8B-Base-GGUF

## Resumen

`ggufvault/Qwen3.5-0.8B-Base-GGUF` es una coleccion de pesos cuantizados en formato GGUF del modelo base `Qwen/Qwen3.5-0.8B-Base`, publicada por el usuario ggufvault. No es un modelo entrenado desde cero, sino una conversion estatica mediante `llama.cpp` a los formatos `Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`, pensada para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo subyacente pertenece a la familia Qwen3.5 y esta etiquetado en el Hub como `image-text-to-text`, con arquitectura `Qwen3_5ForConditionalGeneration` y aproximadamente 873 millones de parametros.

Su relevancia practica es la de un modelo multimodal muy pequeno (menos de 1.000 millones de parametros) con licencia Apache 2.0, lo que permite ejecutarlo en portatiles, mini-PC y GPUs de gama de entrada, incluso en CPU, sin restricciones de uso comercial. El repositorio incluye la plantilla de chat ChatML de Qwen con soporte de tool calling y de contenido multimodal (imagenes y video mediante tokens de vision), ademas de un archivo `mmproj` para el proyector visual en llama.cpp.

El repo ocupa 3,0 GB e incluye las cuatro variantes de cuantizacion K-quant, con 1.433 descargas y 0 likes en el momento de la consulta. Existe una variante adicional con cuantizaciones ponderadas iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`, etc.) en un repositorio hermano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal con proyector de vision, familia Qwen3.5) |
| Parametros totales | 772.845.888 segun metadatos del Hub; la model card declara 873M |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` (K-quants estaticos); iQuants (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con `mmproj` para vision); el modelo base original esta en safetensors |
| Plantilla de chat | ChatML de Qwen, lista para thinking, con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Corpus de calibracion | `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + codigo + CoT) |
| Tamano del repositorio | 3,0 GB |
| Pipeline (Hub) | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5 con arquitectura declarada `Qwen3_5ForConditionalGeneration`, que en Qwen corresponde a un modelo de lenguaje con cabecera multimodal: el texto se procesa con el transformer y las imagenes o videos se insertan como tokens especiales (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`) que se proyectan al espacio de embeddings del modelo. La plantilla Jinja incluida en el GGUF confirma soporte de contenido mixto texto-imagen-video en los mensajes, con contadores de imagenes y videos y la opcion `add_vision_id` para prefijar identificadores como "Picture 1:".

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base recibio RLHF, DPO u otra fase de alineamiento; la model card del repositorio cuantizado no lo detalla. La unica informacion de entrenamiento disponible es la del proceso de cuantizacion: conversion estatica K-quant con `llama.cpp` y calibracion con un corpus hibrido `bartowski_v6` que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado de esa mezcla es cubrir chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Procesamiento de imagenes y video como entrada (pipeline `image-text-to-text`, tokens de vision y archivo `mmproj`).
- Tool calling / function calling con formato estructurado `<tool_call>` y `<function=...>` / `<parameter=...>`.
- Modo de razonamiento tipo thinking, ya que la plantilla se describe como "Thinking-Ready" y el corpus de calibracion incluye CoT.
- Razonamiento matematico basico y resolucion de problemas aritmeticos (el corpus de calibracion incluye GSM8K).
- Generacion de codigo en Python y otros lenguajes, con instrucciones de codigo en el corpus de calibracion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints y runtimes: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.

## Casos de uso

- Asistente local en portatil o mini-PC: al tener menos de 1.000 millones de parametros y variantes desde `Q4_K_M`, el modelo cabe en memoria RAM de 2-4 GB y puede ejecutarse en CPU, lo que permite un asistente conversacional sin conexion ni coste de API.
- Descripcion y etiquetado de imagenes en local: el pipeline `image-text-to-text` con `mmproj` permite generar descripciones, etiquetas o respuestas sobre capturas y fotos sin enviar datos a la nube, util en flujos con requisitos de privacidad.
- Clasificacion y enrutado de tickets con tool calling: el formato `<tool_call>` permite que el modelo decida llamar a una funcion (crear ticket, consultar estado, escalar) en una aplicacion de soporte, usando el ChatML y el bloque `# Tools` de la plantilla.
- Prototipado rapido de agentes en entornos de desarrollo: con LM Studio, Ollama o Jan se puede montar un agente de un solo paso o multi-paso para validar prompts, herramientas y formatos de salida antes de migrar a un modelo mayor.
- Generacion y autocompletado de codigo en editores locales: el modelo puede integrarse via llama.cpp u Ollama para sugerencias de codigo en Python, con la ventaja de no requerir GPU dedicada.
- Analisis de documentos con imagenes (capturas de pantalla, formularios, diagramas): combinando entrada de imagen y texto se pueden extraer datos estructurados de capturas en un pipeline local, por ejemplo para digitalizar formularios o leer graficos sencillos.
- Educacion y demostraciones: por su tamano reducido y licencia Apache 2.0, es adecuado para talleres, notebooks y entornos de aula donde se necesita inferencia reproducible en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia por tamano de pesos (menos de 1.000 millones de parametros), las variantes `Q4_K_M` y `Q5_K_M` ocupan del orden de 0,5-0,7 GB y `Q8_0` alrededor de 0,9-1,0 GB; a ello hay que sumar el `mmproj` para vision y la cache KV, cuyo tamano depende de la longitud de contexto (no disponible).
- GPU recomendadas: no se especifican en la informacion proporcionada. Por tamano, cualquier GPU con 2-4 GB de VRAM es suficiente; tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y cualquier runtime compatible con GGUF; el repo declara compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato disponible |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Base (GGUF, este repo) | ~773M-873M | no disponible | Si (imagen y video) | Apache 2.0 | GGUF (K-quants e iQuants) |
| Qwen3.5-0.8B-Base (original) | ~773M-873M | no disponible | Si | Apache 2.0 | safetensors |
| Alternativas de <1B con vision | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento frente a alternativas de la misma categoria; la comparativa se limita a parametros, licencia y formatos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo base de menos de 1.000 millones de parametros, es esperable una calidad inferior en razonamiento complejo y conocimiento factual, aunque no hay datos que lo cuantifiquen.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en modelos de este tamano conviene validar salidas factuales y usar tool calling o recuperacion externa cuando la precision importe.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; no se debe asumir un contexto largo ni un multilingue robusto sin verificarlo en el modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el repositorio es una cuantizacion de terceros (ggufvault), no una publicacion oficial de Qwen; la calidad de la cuantizacion depende del corpus de calibracion y del proceso de `llama.cpp`. La model card declara 873M de parametros mientras los metadatos del Hub indican 772.845.888, una discrepancia que conviene tener en cuenta. Las variantes iQuant no estan en este repo sino en uno separado. Para vision es necesario cargar tambien el archivo `mmproj`; sin el, el modelo funciona solo como modelo de texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-0.8B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio iQuant (variantes ponderadas): https://huggingface.co/ggufvault/Qwen3.5-0.8B-Base-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
