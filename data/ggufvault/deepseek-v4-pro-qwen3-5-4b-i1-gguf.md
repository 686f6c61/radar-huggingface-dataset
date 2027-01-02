# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF es la edición cuantizada en formato GGUF del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, publicada por ggufvault el 20 de diciembre de 2026. Se trata de una destilación sobre la arquitectura Qwen3.5-4B (clase `Qwen3_5ForConditionalGeneration`) orientada a razonamiento, matemáticas, STEM y generación de código, con soporte de prompt de tipo ChatML y etiquetas think para modo de razonamiento. El paquete pesa 2,8 GB y contiene ficheros `IQ4_XS` con protección de tensores de salida y embeddings en `Q8_0`.

El valor práctico de esta ficha es que permite ejecutar un modelo de razonamiento de ~4,3-4,7 mil millones de parámetros en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin necesidad de infraestructura de servidor. El repositorio declara compatibilidad con endpoints y una plantilla Jinja2 de 9.058 caracteres que habilita `--jinja`, además de soporte de tool calling y de contenido multimodal en la plantilla (imagen y vídeo), aunque la ficha no detalla la torre de visión.

La relevancia inmediata es doble: por un lado, la cuantización utiliza una metodología iMatrix con corpus de calibración híbrido (chat, tool calling, código y cadena de pensamiento); por otro, el modelo declara licencia Apache 2.0, lo que lo hace apto para uso comercial sin las restricciones habituales de otros pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 4.326.350.848 segun metadatos del Hub; la model card declara 4,66B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `IQ4_XS` con tensores de salida y embeddings en `Q8_0` (edicion i1-GGUF / iMatrix); el autor publica K-Quants estandar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) en un repositorio separado |
| Idiomas soportados | ingles (`en`) y chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B |
| Linaje ascendente | unsloth/Qwen3.5-4B |
| Plantilla de chat | ChatML / Qwen, con soporte de razonamiento (`--jinja`), 9.058 caracteres |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Tamano del repositorio | 2,8 GB |
| Pipeline | text-generation (tags adicionales: `image-text-to-text`) |
| Metodo de cuantizacion | Cuantizacion no lineal compacta `IQ*`, perfil `kaggle_27b_q8`, corpus de referencia `bartowski_v6` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa de la familia Qwen3.5, identificada en la model card como `Qwen3_5ForConditionalGeneration`, con aproximadamente 4,3 a 4,7 mil millones de parámetros y más de 4,32 mil millones en los tensores registrados en los metadatos del Hub. No hay indicios de arquitectura MoE; la nomenclatura `mtp` y `image-text-to-text` en los tags sugiere soporte de predicción multi-token y capacidad multimodal en la plantilla, si bien la ficha no explicita la composición del codificador visual.

El proceso consta de dos fases. La primera es la destilación y el ajuste supervisado (SFT) que produjo Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B a partir de unsloth/Qwen3.5-4B, orientados específicamente a razonamiento, matemáticas, STEM y código. La segunda es la cuantización en i1-GGUF llevada a cabo por ggufvault mediante llama.cpp y un corpus de calibración denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este corpus mezcla conversación multiturno, function calling, razonamiento matemático de cadena de pensamiento y fragmentos de código, lo que permite una cuantización más equilibrada por dominio que los calibradores genéricos. No se documenta el uso de RLHF ni de DPO en el proceso.

## Capacidades

- Generación de texto y conversación multiturno con prompt ChatML.
- Razonamiento explícito mediante etiquetas think; la plantilla está lista para modo Thinking.
- Matemáticas y problemas STEM, con calibración específica sobre `openai/gsm8k`.
- Generación de código, alineada con instrucciones de Python del corpus de calibración.
- Tool calling / function calling en formato `<tools>` y `<tool_call>` con JSON de argumentos.
- Soporte de agentes y razonamiento multi-paso gracias al modo de razonamiento y al protocolo de herramientas.
- Capacidad multilingüe limitada a inglés y chino.
- Multimodalidad declarada en la plantilla Jinja2 (bloques `image` y `video` con `<|vision_start|>`, `<|image_pad|>` y `<|video_pad|>`), aunque la ficha no detalla el alcance real de la torre de visión cuantizada.

## Casos de uso

- **Asistente local de razonamiento y estudio:** con 2,8 GB en disco y unos 4 mil millones de parámetros, puede ejecutarse en un portátil con 8-16 GB de RAM sin GPU dedicada. El modo de razonamiento y la calibración sobre GSM8K lo hacen útil para resolver problemas matemáticos paso a paso y explicar la derivación.
- **Generación de código en entornos sin conexión:** la plantilla ChatML y el soporte de tool calling permiten integrarlo en extensiones de editor o CLIs locales tipo Ollama y LM Studio, para autocompletar, explicar y refactorizar código sin salir del entorno.
- **Automatización de flujos con function calling:** el repositorio expone ejemplos de `tools_json` y salida `<tool_call>`, por lo que se puede conectar a APIs locales o wrappers de herramienta en pipelines de agentes ligeros con llama.cpp y `--jinja`.
- **Soporte multilingüe en inglés y chino:** útil para asistentes de atención al cliente bilingüe o traducción asistida intermedia; no está pensado para otros idiomas.
- **Procesamiento de documentos con imagen en prototipos:** la plantilla declara bloques de imagen y vídeo, así que se puede experimentar con tareas image-text-to-text siempre que el runtime y la cuantización IQ4_XS conserven el projector visual (conviene verificar que el GGUF incluya esos tensores antes de comprometerse en producción).
- **Investigación y fine-tuning educativa:** al ser un paquete de 2,8 GB con licencia Apache 2.0, es un punto de partida cómodo para validar prompts de razonamiento o medir el deterioro de calidad respecto al modelo base sin cuantizar.
- **Integración con Open WebUI o Jan:** los tags `ollama`, `lmstudio` y `endpoints_compatible` permiten desplegarlo como backend conversacional en entornos de escritorio y con formato de la API de OpenAI.

## Benchmarks y rendimiento

La ficha del cuantizador remite a figuras del modelo base `unsloth/Qwen3.5-4B` (imagen hospedada en aliyuncs.com) pero no reproduce cifras numéricas en la información disponible. Por tanto:

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,5-3 GB con `IQ4_XS` (2,8 GB en disco) incluyendo overhead de contexto y caché KV; ~3,5-4,5 GB si se usa una cuantización K-Quant tipo `Q5_K_M` o `Q6_K` del repositorio hermano.
- GPU recomendadas por clase:
  - RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090: holgadas, permiten contexto amplio y decodificación especulativa.
  - A100 40/80 GB y H100: sobredimensionadas para un 4B, adecuadas solo para servicio con muchos usuarios concurrentes.
  - L4, T4 (16 GB) y A10G: cómodas para servidores pequeños y despliegues en la nube.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más, e incluso en GPUs de 6 GB (RTX 2060, GTX 1660 6 GB) si se reduce la longitud de contexto o se recurre a CPU offload parcial.
- CPU: los 2,8 GB de `IQ4_XS` funcionan en un portátil con 8 GB de RAM; 16 GB es el mínimo cómodo para contextos largos.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con `--jinja`), Ollama (importando el GGUF con un `Modelfile`), LM Studio, Jan, Open WebUI como cliente y backends compatibles con chat completions de OpenAI.
- Latencia y throughput: no disponible en la información proporcionada; los tags `imatrix` e `iq4_xs` suelen permitir decodificación de unos cuantos tokens por segundo en CPU y decenas en GPU, pero no hay cifras publicadas por el cuantizador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF (objeto de esta ficha) | 4,33B (metadatos) / 4,66B (card) | no disponible | sin cifras numéricas publicadas en la ficha | Apache 2.0 | GGUF en llama.cpp, Ollama, LM Studio |
| ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF (edición K-Quants estándar) | mismo archivo base | no disponible | cuantizaciones de mayor precisión (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) | Apache 2.0 | GGUF en los mismos runtimes |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B (modelo base sin cuantizar) | 4,66B | no disponible en esta ficha | máxima fidelidad, mayor consumo de VRAM (~9 GB en bf16) | Apache 2.0 | Transformers, safetensors en el Hub |
| unsloth/Qwen3.5-4B (linaje ascendente) | ~4B | no disponible | referencia pre-destilación; la ficha remite a sus figuras | Apache 2.0 | Transformers, GGUF en terceros |

No se dispone de datos de benchmarks comparativos numéricos ni de otros 4B con los que comparar: la información disponible se limita a la del linaje declarado.

## Limitaciones y advertencias

- **Idioma:** solo inglés y chino están declarados; el rendimiento en castellano no está respaldado por la model card y no debe asumirse.
- **Alucinación:** el modelo está ajustado para razonamiento, pero no hay documentación sobre verificación de hechos ni sobre tasas de alucinación; para producción conviene validar con pruebas propias.
- **Cuantización agresiva:** `IQ4_XS` reduce el tamaño a 2,8 GB pero introduce pérdidas de precisión frente al modelo base; servicios sensibles deberían comprobar primero las variantes K-Quant del repositorio hermano.
- **Contexto no documentado:** la longitud máxima de secuencia no aparece en los metadatos facilitados; hay que consultar el config.json del modelo base antes de fijar configuraciones de despliegue.
- **Multimodalidad incierta:** los tags `image-text-to-text` y los bloques de visión de la plantilla sugieren capacidad multimodal, pero la ficha no detalla si el GGUF incluye tensores de la torre de visión ni con qué calidad.
- **Destilación de un modelo mayor no equivalente:** aunque el nombre mencione DeepSeek-V4-Pro, se trata de un 4B destilado; la calidad se mide frente a Qwen3.5-4B, no frente al modelo grande original.
- **Aviso visual del autor:** la propia model card advierte que el contenido citado son datos del autor, no instrucciones; conviene revisar la plantilla Jinja2 completa antes de integrarla en producción, porque el fragmento publicado está truncado.
- **Licencia Apache 2.0:** permite uso comercial, pero conviene revisar si la base `Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B` mantiene la misma licencia, cosa que sí declara.
- **Soporte limitado del cuantizador:** solo hay 2.266 descargas y 0 likes en el momento de los datos; no es un repositorio ampliamente adoptado y no hay historial de mantenimiento más allá del 29 de diciembre de 2026.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Linaje ascendente: https://huggingface.co/unsloth/Qwen3.5-4B
- Repositorio K-Quants del mismo cuantizador: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF
- Autor y marca: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Figura de benchmarks del modelo base (referenciada en la card): https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
- Corpus de calibración `OpenHermes-2.5`: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Corpus de calibración `GSM8K`: https://huggingface.co/datasets/openai/gsm8k
- Corpus de calibración `python_code_instructions_18k_alpaca`: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Logotipo y recursos de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
- Paper o blog técnico adicional: no disponible en la información proporcionada.
