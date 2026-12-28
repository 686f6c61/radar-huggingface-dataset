# ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF

## Resumen

Qwen2.5-7B-Instruct-abliterated-v2-GGUF es una redistribución en formato GGUF de pesos cuantizados del modelo huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2, una variante "abliterated" de Qwen2.5-7B-Instruct (Alibaba Cloud / Qwen). El modelo original tiene 7.615.616.512 parámetros, arquitectura Qwen2ForCausalLM (transformer decoder-only con atención por grupos y RoPE) y una ventana de contexto máxima de 32.768 tokens. La variante abliterated elimina deliberadamente las direcciones de rechazo en los pesos, lo que reduce los filtros de negativa del modelo a cambio de rebajar las salvaguardas alineadas.

El repositorio lo publica la cuenta ggufvault y ofrece únicamente cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, pensadas para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El repositorio ocupa 25,5 GB e incluye plantilla ChatML en el campo `tokenizer.chat_template` del GGUF, lista para usar con `--jinja`. La licencia declarada es Apache 2.0, heredada del modelo upstream Qwen2.5-7B-Instruct.

Su relevancia práctica es doble: permite ejecutar un modelo de 7,6B con 32K de contexto en GPU de consumo y, además, cubre el caso de uso de un asistente conversacional con function calling sin las restricciones de contenido del modelo alineado original. Es un repositorio de cuantización de terceros, no oficial de Qwen ni de huihui-ai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only, atención GQA, RoPE) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estático); iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M) en repositorio aparte |
| Idiomas soportados | zho, eng, fra, spa, por, deu, ita, rus |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repositorio) |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only Qwen2 con atención por grupos (GQA) y embeddings rotatorios (RoPE). El modelo base Qwen2.5-7B-Instruct fue entrenado por Alibaba Cloud con datos multilingües (chino e inglés como idiomas principales, ocho idiomas declarados) y posteriormente ajustado con instrucciones y preferencias (SFT y etapas de alineación tipo RLHF/DPO, según la documentación pública de Qwen2.5, no detallada en esta información).

La variante "abliterated" de huihui-ai aplica una intervención de ortogonalización sobre las direcciones de rechazo detectadas en los pesos, en lugar de editar el dataset de alineación: el modelo conserva la capacidad conversacional, la lógica de razonamiento y el function calling del Qwen2.5-7B-Instruct original, pero rebaja el comportamiento de negativa ante solicitudes sensibles. Esta cuantización de ggufvault aplica conversión K-Quant estática con llama.cpp; el corpus de calibración declarado es `bartowski_v6` (mezcla Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración).

## Capacidades

- Generación de texto y conversación multi-turno con plantilla ChatML, con tokens de parada `<|im_end|>` y `<|im_start|>`.
- Razonamiento y matemáticas de nivel Qwen2.5-7B-Instruct (el corpus de calibración incluye gsm8k, aunque no hay benchmarks publicados en la información disponible).
- Generación de código (el corpus de calibración incluye `python_code_instructions_18k_alpaca`).
- Function calling / tool calling mediante etiquetas XML `<tool_call>` y bloque `<tools>`, ya soportado en la plantilla Jinja del repositorio.
- Modo conversacional orientado a agentes simples y flujos de varios pasos, con razonamiento de cadena de pensamiento en el formato de calibración.
- Multilingüe en ocho idiomas: chino, inglés, francés, español, portugués, alemán, italiano y ruso.
- Sin capacidades de visión, audio ni razonamiento multimodal: el pipeline es exclusivamente text-generation.
- Comportamiento "uncensored": se ha reducido el rechazo ante solicitudes delicadas mediante abliteración, no mediante desactivación de tokens especiales.

## Casos de uso

- Asistente conversacional local con contexto largo: la ventana de 32.768 tokens permite gestionar conversaciones multi-turno con historial extenso en un solo bloque, útil para atención pseudoalmacenada o análisis de transcripciones largas sin técnicas de truncado agresivo.
- Generación de código en local: el modelo base Qwen2.5-7B es un generador de código competentemente entrenado; con Q4_K_M o Q5_K_M se puede integrar en un IDE local o en un pipeline CI/CD para revisión automática de fragmentos, sin necesidad de GPU de centro de datos.
- Investigación sobre alineación y censura: el modelo permite estudiar el efecto de la abliteración frente al Qwen2.5-7B-Instruct original con las mismas cuantizaciones y el mismo runtime (llama.cpp), como control para experimentos de robustez y evaluación de sesgo.
- Automatización de herramientas vía function calling: las etiquetas `<tool_call>` y la plantilla ChatML permiten construir flujos que invocan APIs, calculadoras o consultas a bases de datos desde un servidor local con vLLM o llama.cpp Server.
- Evaluación de cuantizaciones K-Quant: los cuatro niveles (Q8_0 a Q4_K_M) permiten medir la pérdida de fidelidad de la cuantización frente al modelo en fp16/bf16 del repositorio base, usando el mismo corpus de calibración ya publicado en la model card.
- Despliegue en entornos aislados y off-grid: con un GGUF Q4_K_M (~4,5 GB) es viable en una estación de trabajo o portátil con 8-12 GB de VRAM/RAM, sin conexión a servicios en la nube y con licencia Apache 2.0.
- Redacción y revisión de contenido sin filtros: usos editoriales o de análisis de contenido sensible donde el modelo alineado rechazaría la tarea; la abliteración permite procesar el contenido, aunque conviene revisar la salida.
- Prototipado de agentes conversacionales en español: uno de los ocho idiomas declarados es el español, por lo que es una opción viable de bajo coste para pruebas en castellano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye datos de MMLU, HumanEval, GSM8K ni de pruebas de perplejidad de las cuantizaciones.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (modelo denso de 7,62B, análisis según cuantización):
  - Q8_0: ~8,5 GB de pesos, ~9-10 GB de VRAM/RAM total para inferencia.
  - Q6_K: ~6,5 GB de pesos, ~7-8 GB de VRAM/RAM.
  - Q5_K_M: ~5,5 GB de pesos, ~6-7 GB de VRAM/RAM.
  - Q4_K_M: ~4,7 GB de pesos, ~5-6 GB de VRAM/RAM.
  - Añadir aproximadamente 2-4 GB adicionales si se quiere KV cache para el contexto completo de 32.768 tokens (con GQA el KV cache es reducido, pero escala con la longitud).
- GPU recomendadas:
  - Datacenter: A100 40/80 GB, H100 y L40S podrían ejecutar el modelo en Q8_0 holgadamente y con paralelismo; sin embargo, para un modelo de 7,6B el coste de centro de datos no se justifica salvo para lotes grandes.
  - Consumer: RTX 4090 24 GB ejecuta Q8_0 con contexto completo; RTX 4080/4070 Ti (16/12 GB) ejecutan Q8_0 o Q6_K con margen; RTX 3060 12 GB ejecuta Q5_K_M o Q4_K_M con contexto medio.
  - Apple Silicon: M1/M2/M3 con 16 GB ejecutan Q5_K_M o Q4_K_M con Metal; con 24-32 GB se llega a Q8_0.
  - CPU-only: posible en Q4_K_M con 8-16 GB de RAM y buena velocidad de memoria, aunque latencia más alta.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con ≥12 GB (Q4_K_M, Q5_K_M) y en ≥16 GB para Q8_0. También en placas integradas con VRAM compartida si el sistema tiene ≥16 GB de RAM.
- Opciones de despliegue: llama.cpp (runtime de referencia, `--jinja` para usar la plantilla ChatML), Ollama, LM Studio, Jan, Open WebUI. Compatible con transformers (tag declarada) cargando el GGUF con el soporte correspondiente. No se indica en la información disponible si vLLM o TGI admiten el GGUF directamente en la versión actual.
- Latencia y throughput estimados: no disponible en la información proporcionada. En términos orientativos y no verificados por la model card, un modelo denso de 7,6B en Q4_K_M suele producir decenas de tokens por segundo en GPU de consumo y un único dígito de tokens por segundo en CPU de 8 núcleos, pero son estimaciones genéricas y no datos publicados por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-abliterated-v2-GGUF (este) | 7,62B denso | 32.768 | Apache 2.0 | Repo ggufvault; cuantizaciones K-Quant estáticas | Variante abliterated, 8 idiomas, tool calling |
| Qwen2.5-7B-Instruct (GGUF de terceros, p. ej. oficial o bartowski) | 7,62B denso | 32.768–128K según versión | Apache 2.0 | Múltiples repos GGUF | Modelo alineado, con rechazos activos; sin abliteración |
| Llama 3.1 8B Instruct (GGUF) | 8,03B denso | 128K | Licencia comunitaria Llama 3.1 | Repos GGUF ampliamente disponibles | Alineación estándar; sin variante abliterated oficial |
| Mistral 7B Instruct v0.3 (GGUF) | 7,24B denso | 32.768 | Apache 2.0 | Repos GGUF disponibles | Alternativa de 7B con licencia permisiva |
| Qwen2.5-7B-Instruct-abliterated-v2 (safetensors) | 7,62B denso | 32.768 | Apache 2.0 | huihui-ai en HF | Modelo base del que deriva esta cuantización |

No se dispone de comparativas de benchmark cuantitativas en la información proporcionada; la tabla recoge únicamente datos estructurales publicados en el repositorio y en las model cards de los modelos de referencia.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo base Qwen2.5 presenta sesgos derivados de su corpus de entrenamiento; la abliteración no elimina sesgos de contenido, solo reduce las direcciones de rechazo, y tiende a amplificar la reproducción literal de estereotipos.
- Riesgo de alucinación: como cualquier modelo de 7B, puede generar afirmaciones plausibles pero falsas, especialmente en contextos largos (>8K tokens) y en idiomas distintos del inglés y el chino.
- Limitaciones de contexto e idioma: los 32.768 tokens son oficiales para el Qwen2.5-7B-Instruct original; aunque la familia Qwen2.5 soporta contextos mayores en otras variantes, este repositorio declara 32K. El rendimiento en español, alemán, ruso y portugués es aprovechable pero inferior al de inglés y chino.
- Restricción de licencia: Apache 2.0 es permisiva para uso comercial; sin embargo, al derivar de una variante abliterated de terceros, conviene verificar las condiciones del upstream (huihui-ai) y del Qwen2.5-7B-Instruct original antes de productivizar, y no asumir garantía alguna sobre el contenido generado.
- Caveat importante de producción: la abliteración reduce la negativa del modelo ante solicitudes sensibles y puede producir contenido inapropiado o no conforme con políticas corporativas o regulatorias. En despliegues de cara al público, es necesario añadir una capa de filtrado y moderación externa, así como un system prompt con instrucciones de seguridad.
- Calidad de cuantización: Q4_K_M introduce pérdida respecto a Q8_0 y a la versión en fp16/bf16; en tareas matemáticas o de código conviene usar Q6_K o Q8_0 cuando el hardware lo permita.
- Plantilla específica: el GGUF incluye la plantilla ChatML con soporte `<tool_call>`; usos sin `--jinja` o con plantillas mal alineadas producen respuestas degradadas o errores de formato.
- Es un repositorio de cuantización de terceros: no hay benchmarks propios, ni garantía de mantenimiento, ni revisión de seguridad por parte de Qwen o de huihui-ai.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2
- Repositorio de cuantizaciones ponderadas iQuants: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF
- Modelo upstream: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- Jan: https://jan.ai
- Open WebUI: https://openwebui.com
