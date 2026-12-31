# ggufvault/Qwen3.5-2B-Base-i1-GGUF

## Resumen

Qwen3.5-2B-Base-i1-GGUF es un paquete de cuantizaciones GGUF del modelo base Qwen/Qwen3.5-2B-Base, publicado por el repositorio ggufvault (tercero independiente, no por el equipo de Qwen). Empaqueta los pesos originales en formato GGUF con cuantizaciones no lineales de tipo IQ (la variante principal del repo es IQ4_XS), calibradas con un corpus híbrido de chat, tool calling, código y razonamiento, e incorpora la plantilla de chat ChatML de Qwen lista para usar con `--jinja`.

El objetivo del repositorio es facilitar el despliegue local del modelo en runtimes de consumo: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de infraestructura de GPU de datacenter. Con aproximadamente 1,94 mil millones de parámetros en los metadatos del Hub (2,27B según la model card) y un repo de 1,4 GB, está pensado para ejecutarse íntegramente en hardware doméstico o en entornos con recursos limitados.

Su relevancia actual radica en que permite probar un modelo de la generación 3.5 de Qwen en un tamaño de 2B con licencia Apache 2.0, lo que abre el uso comercial sin restricciones, a diferencia de otras familias de modelos abiertos con licencias condicionadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformers) |
| Parametros totales | 1.942.653.248 (~1,94B) segun metadatos del Hub; 2,27B segun la model card |
| Parametros activos | No aplica (modelo denso; no indicado como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion IQ4_XS (imatrix); perfil kaggle_27b_q8 con proteccion Q8_0 en tensores de salida/embedding |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien compatible con transformers segun library_name) |

## Arquitectura y entrenamiento

El repositorio no contiene un entrenamiento propio: es una cuantizacion del modelo base Qwen/Qwen3.5-2B-Base. La arquitectura declarada en la model card es `Qwen3_5ForConditionalGeneration`, la clase de transformers asociada a la generacion 3.5 de Qwen, y la plantilla Jinja embebida incluye marcadores de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video, lo que sugiere que la familia base contempla entrada multimodal imagen-texto, aunque la model card no detalla ni confirma las capacidades efectivas del checkpoint cuantizado.

La cuantizacion se genero con llama.cpp mediante cuantizacion no lineal IQ con matriz de importancia (imatrix) y perfil de proteccion de tensores `kaggle_27b_q8`, usando como corpus de calibracion el `bartowski_v6` (GGUFVault v6 Hybrid). Ese corpus combina `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de conversacion multi-turno, function/tool calling, razonamiento matematico y codigo. No se detallan en la informacion disponible datos de preentrenamiento, numero de tokens, composicion del dataset original ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML de Qwen (etiquetas think "thinking-ready" segun la model card).
- Soporte de tool calling y function calling mediante el formato `<tool_call>` con parametros `<function>` / `<parameter>` documentado en la plantilla Jinja.
- Compatibilidad con flujos de agentes multi-paso a traves del chat template embebido y el modo `--jinja` de llama.cpp.
- Capacidad multimodal declarada en los tags (`image-text-to-text`) y en la plantilla (imagenes y video), si bien no se confirma en la informacion disponible que el cuantizado en GGUF conserve dichas capacidades en todos los runtimes.
- Razonamiento matematico y de cadena de pensamiento favorecido por la inclusion de GSM8K en el corpus de calibracion.
- Generacion de codigo, reforzada por el subconjunto de instrucciones de Python del corpus de calibracion.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en portatil o sobremesa: con ~1,94B de parametros en IQ4_XS (repo de 1,4 GB), el modelo cabe en memoria RAM convencional y se puede ejecutar con Ollama o llama.cpp sin GPU dedicada, cubriendo tareas de resumen, redaccion y Q&A.
- Automatizacion de atencion al cliente en el borde: la plantilla ChatML con soporte de tool calling permite encadenar consultas a APIs internas (pedidos, tickets, estado de cuenta) en un chatbot desplegado on-premise.
- Generacion de codigo asistida en entornos sin nube: el corpus de calibracion incluye instrucciones de Python (18k ejemplos) y el modelo soporta plantillas de chat, integrándose en editores con LM Studio o Jan para autocompletado y explicacion de codigo.
- Prototipado de agentes con function calling: el formato `<tool_call>` embebido permite probar pipelines de agentes multi-paso con llamadas a herramientas JSON antes de escalar a modelos mayores, reduciendo coste de iteracion.
- Investigacion sobre cuantizacion: el repositorio permite reproducir y evaluar el efecto de IQ4_XS con imatrix frente a K-quants estaticos (Q4_K_M, Q5_K_M), util para estudios comparativos de calidad percibida y perplexidad en modelos pequenos.
- Clasificacion y etiquetado de texto por lotes en batch offline: el modelo puede procesarse con llama.cpp batch para generar resumenes o etiquetas sobre corpus internos sin enviar datos a terceros, aprovechando la licencia Apache 2.0 para uso comercial.
- Educacion y demostraciones en aula: al caber en equipos de estudiante y ser de codigo abierto, sirve para ensenar tecnicas de prompting, plantillas Jinja y despliegue GGUF sin cuotas de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,4 GB para el archivo IQ4_XS, mas overhead de contexto y runtime (tipicamente 2-3 GB en total con contextos moderados).
- Compatible con CPU unicamente mediante llama.cpp u Ollama; el cuantizado esta disenado para ejecucion local.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3060, RTX 4060, RTX 4090), siendo las tarjetas de >=8 GB las que ofrecen mayor margen para contextos largos. No requiere A100 ni H100.
- Si cabe en GPU consumer: si, en practicamente todas las tarjetas modernas con 4 GB VRAM o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (segun la model card). La biblioteca declarada es transformers, aunque el formato distribuido es GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Base-i1-GGUF (esta ficha) | ~1,94B (metadatos) / 2,27B (model card) | no disponible | Apache 2.0 | GGUF IQ4_XS | Cuantizacion de tercero (ggufvault) de Qwen/Qwen3.5-2B-Base |
| Qwen/Qwen3.5-2B-Base | ~2B (segun nombre; exacto no disponible) | no disponible | Apache 2.0 | transformers | Modelo base original; requiere cuantizar para local |
| ggufvault/Qwen3.5-2B-Base-GGUF | ~2B | no disponible | Apache 2.0 | GGUF K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo autor, perfil estatico; alternativa a IQ4_XS |
| Alternativas de ~2B para local (p. ej. familias Llama/Qwen de generacion previa) | no disponible | no disponible | variable | GGUF | Comparacion cuantitativa no disponible en la informacion |

## Limitaciones y advertencias

- Al ser un modelo de 2B, su capacidad de razonamiento profundo, adherencia a instrucciones complejas y conocimiento factual es estructuralmente limitada; puede alucinar hechos, citas y datos con mayor frecuencia que modelos de mayor tamano.
- La cuantizacion IQ4_XS introduce perdida de precision respecto al modelo base en punto flotante; se recomienda evaluar calidad en la tarea objetivo antes de llevarlo a produccion.
- La model card indica compatibilidad con tool calling y con entrada de imagenes/video en la plantilla, pero la informacion disponible no confirma que esa capacidad se mantenga en el runtime GGUF ni que el checkpoint cuantizado exponga realmente el encoder visual.
- Los metadatos del Hub (1,94B) y la model card (2,27B) difieren en el conteo de parametros; puede existir ambiguedad sobre el tamano real del modelo o sobre si la cifra incluye tensores multimodales.
- La longitud de contexto no esta documentada en la informacion disponible, por lo que el diseno de aplicaciones con contexto largo debe validarse empiricamente.
- El soporte de idiomas no esta documentado; no hay garantia de calidad uniforme fuera del ingles y el chino tipicos de la familia Qwen.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el repositorio es una cuantizacion no oficial de un tercero; conviene verificar la integridad de los pesos y la trazabilidad frente al repositorio original de Qwen antes de desplegar.
- La cuantizacion se calibro con un corpus mayoritariamente en ingles; puede degradar la calidad en castellano respecto a cuantizaciones calibradas con datos en espanol.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-2B-Base-i1-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Perfil de cuantizaciones K-quants del mismo autor: https://huggingface.co/ggufvault/Qwen3.5-2B-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
