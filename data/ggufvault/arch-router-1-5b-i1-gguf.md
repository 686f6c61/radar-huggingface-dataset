# ggufvault/Arch-Router-1.5B-i1-GGUF

## Resumen

Arch-Router-1.5B-i1-GGUF es la versión cuantizada en formato GGUF del modelo katanemo/Arch-Router-1.5B, un modelo de 1.543.714.304 parámetros (1,54B) orientado a enrutamiento de consultas y preferencias, construido sobre la arquitectura Qwen2ForCausalLM y con una ventana de contexto de 32.768 tokens. La cuantización la ha realizado el usuario ggufvault mediante llama.cpp usando cuantizaciones no lineales del tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) con protección de tensores de salida y embeddings en Q8_0, calibradas con el corpus bartowski_v6.

El modelo resuelve un problema específico: decidir a qué modelo, ruta o política debe enviarse una petición en un sistema con múltiples LLM o múltiples flujos de trabajo, tarea conocida como routing o preference routing. Su utilidad práctica reside en que, con solo 1,54B de parámetros y cuantizaciones de 3 a 4 bits, puede ejecutarse localmente en hardware modesto (incluso en portátiles con GPU de gama media) y actuar como capa de decisión previa a modelos mucho más grandes, reduciendo coste y latencia.

La relevancia actual del repositorio es la distribución de esta capacidad de enrutamiento en formato GGUF, compatible con Ollama, llama.cpp, LM Studio, Jan y Open WebUI, además de su integración con Transformers. El repositorio tiene 4.052 descargas y la licencia del modelo es "other".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parámetros totales | 1.543.714.304 (1,54B) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | IQ4_NL, IQ4_XS, IQ3_M (edición i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en ggufvault/Arch-Router-1.5B-GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | other |
| Formato de pesos | GGUF (cuantizado), con plantilla de chat ChatML embebida en tokenizer.chat_template |
| Modelo base | katanemo/Arch-Router-1.5B |
| Linaje | Qwen/Qwen2.5-1.5B-Instruct |
| Tamaño del repositorio | 2,8 GB |
| Etiquetas de parada / EOS | `<im_end|>`, `<im_start|>` (etiquetas ChatML; se escriben sin escapado en la model card) |
| Ajustes de generación por defecto | temperature=0,7, top_p=0,8, top_k=20, repetition_penalty=1,1 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base mantiene la arquitectura de Qwen2.5-1.5B-Instruct, un transformer decoder-only con mecanismo de atención estándar (no es MoE ni SSM híbrido). El repo GGUF preserva la arquitectura Qwen2ForCausalLM, la plantilla de chat ChatML de 2.506 caracteres copiada de katanemo/Arch-Router-1.5B y la configuración de generación del modelo original. No consta en la información disponible el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF, DPO u otras; únicamente el modelo base está etiquetado como "conversational" y orientado a routing/preference.

En cuanto a la cuantización, el proceso utiliza iMatrix (matrices de importancia) con el corpus de calibración bartowski_v6, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La combinación es deliberada: chat multi-turno, llamadas a herramientas/funciones, cadena de pensamiento matemática y código. Se aplica protección de tensores de salida y embeddings en Q8_0 (perfil sota_protect), lo que reduce la degradación típica de las cuantizaciones IQ de bajo bit-width.

## Capacidades

- Generación de texto con plantilla ChatML, orientada a conversación multi-turno.
- Routing de consultas y preferencias: la finalidad declarada del modelo es categorizar o enrutar peticiones.
- Soporte de tool calling / function calling mediante las etiquetas XML `<tool_call></tool_call>` y el bloque `<tools>` (formato integrado en la plantilla Jinja2).
- Plantilla lista para `--jinja` en llama.cpp, con bloques de herramientas y respuestas de herramienta `<tool_response>`.
- Capacidad conversacional en inglés (el modelo se declara solo en inglés).
- No se documentan capacidades de visión, audio, razonamiento matemático avanzado ni azilidad de agentes multi-paso en la información disponible.

## Casos de uso

- Enrutamiento de peticiones entre múltiples LLM: el modelo clasifica la consulta del usuario y decide a qué modelo o endpoint derivarla, aprovechando sus 32.768 tokens de contexto para incluir el historial reciente en la decisión.
- Capa de decisión previa en arquitecturas mixtas: desplegar Arch-Router-1.5B en local (GGUF + Ollama o llama.cpp) y encaminar solo las consultas complejas a modelos de mayor tamaño, reduciendo coste y latencia.
- Clasificación de preferencias en sistemas de recomendación o asignación de tareas: el modelo evalúa la consulta y selecciona la ruta o política más adecuada.
- Integración con LM Studio, Jan y Open WebUI: al tener plantilla ChatML embebida, el modelo puede cargarse como backend de decisión en estos entornos sin configuración adicional.
- Tool calling encadenado: el soporte de `<tool_call>` permite que el modelo emita llamadas estructuradas a funciones de enrutamiento o consulta de catálogo antes de derivar la petición.
- Filtrado y enrutamiento en pipelines de atención al cliente: decidir si una consulta va a un modelo de chat, a uno de código o a uno de matemáticas, usando el requerimiento en inglés que soporta el modelo.
- Prototipado de routers personalizados: la cuantización de 3-4 bits permite ejecutarlo en un portátil para experimentar con lógicas de enrutamiento sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9-1,1 GB con IQ3_M, 1,1-1,3 GB con IQ4_XS y 1,2-1,4 GB con IQ4_NL (estimación a partir de 1,54B parámetros y cuantización de 3-4 bits; el repo completo ocupa 2,8 GB porque incluye varias cuantizaciones).
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM es suficiente; RTX 3060 12GB, RTX 4060 8GB, RTX 4070 y similares funcionan con holgura. En hardware profesional (A100, H100) es viable pero sobredimensionado para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, y también en CPU (inferencia viable por el tamaño reducido).
- Opciones de despliegue: llama.cpp (nativo, con soporte `--jinja`), Ollama, LM Studio, Jan, Open WebUI y Transformers (pipeline text-generation). El repositorio indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño (1,54B) y las cuantizaciones de 3-4 bits, se espera una latencia baja en GPU consumer, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Arch-Router-1.5B-i1-GGUF (este) | 1,54B | 32.768 | other | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantización iMatrix; routing/preference; solo inglés |
| ggufvault/Arch-Router-1.5B-GGUF | 1,54B | 32.768 | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estándar del mismo base model |
| katanemo/Arch-Router-1.5B | 1,54B | 32.768 | other | safetensors | Modelo base original sin cuantizar |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | no disponible | safetensors | Linaje del modelo; conversacional general, no específico de routing |

## Limitaciones y advertencias

- Idioma: el modelo declara solo inglés; no garantiza comportamiento correcto en castellano ni en otros idiomas.
- Especialización: está orientado a routing/preference y conversación; no se documentan capacidades de razonamiento matemático o código avanzadas, y su rendimiento fuera de la tarea de enrutamiento no está verificado.
- Riesgo de alucinación: al ser un modelo de 1,54B y cuantizado a 3-4 bits, la probabilidad de respuestas incorrectas o incoherentes aumenta, especialmente con cuantizaciones IQ3_M.
- Cuantización agresiva: IQ3_M e IQ4_XS pueden degradar la precisión respecto al modelo base; conviene validar el impacto en la tarea de enrutamiento con muestras propias antes de producción.
- Licencia "other": no se especifican términos en la información disponible; es necesario revisar la licencia del modelo base katanemo/Arch-Router-1.5B antes de uso comercial.
- Etiquetas de parada: la model card lista `<im_start|>` y `<im_end|>` sin el escape habitual de Markdown; al integrar la plantilla en otros runtimes conviene verificar que las etiquetas se procesan correctamente.
- Longitud: el contexto de 32.768 tokens debe verificarse con el runtime concreto, ya que algunas cuantizaciones y versiones de llama.cpp pueden limitarlo.
- No se han publicado benchmarks en la información disponible, por lo que no se puede comparar objetivamente frente a alternativas.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/ggufvault/Arch-Router-1.5B-i1-GGUF
- Modelo base: https://huggingface.co/katanemo/Arch-Router-1.5B
- Linaje: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Cuantizaciones K-quants estándar: https://huggingface.co/ggufvault/Arch-Router-1.5B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibración: https://huggingface.co/teknium/OpenHermes-2.5, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
