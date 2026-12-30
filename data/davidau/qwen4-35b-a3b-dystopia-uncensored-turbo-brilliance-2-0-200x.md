# DavidAU/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x

## Resumen
Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x es un ajuste fino (fine-tune) del modelo MoE Qwen/Qwen4-35B-A3B, publicado por el usuario DavidAU en Hugging Face. El autor lo describe como un derivado "abliterated" y "uncensored", entrenado sobre un dataset propio denominado DYSTOPIA y refinado con Unsloth sobre hardware local. Su pipeline declarado es image-text-to-text y la librería transformers.

El modelo conserva la arquitectura Mixture of Experts del base (35.000 millones de parámetros totales, 3.000 millones activos por token segun la nomenclatura A3B) y anade un sistema propietario de prompting denominado "Turbo Brilliance V2", con 54 modos de instruct, 54 de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento Xhigh, ademas de 15 "AI constructs", 5 "Super AI constructs" y 21 "AGI constructs" definidos en la model card. Es relevante para desarrolladores que buscan variantes sin filtros de seguridad y con modos de razonamiento conmutables, pero debe evaluarse con cautela: no hay benchmarks publicados y el autor no documenta el dataset de forma verificable.

La model card indica ademas una actualizacion "2.01" para corregir errores menores y recomienda escribir "help" en un chat nuevo para desplegar el menu interactivo de modos y sistemas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, familia Qwen4; tag `qwen4_moe` |
| Parametros totales | 56.823.261.843 (metadatos del Hub); nombre comercial 35B-A3B |
| Parametros activos | 3B segun la nomenclatura del base (Qwen4-35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 nativo; el autor menciona rendimiento a ~200 t/s en Q4KM (GGUF) |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); mencion de GGUF Q4KM en la model card |

Datos adicionales del Hub: tamano del repositorio de 113,7 GB, 462 descargas, 38 likes, creado el 2026-12-17 y actualizado el 2026-12-29. Tag `endpoints_compatible`, region `us`.

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, un transformer Mixture of Experts de 35.000 millones de parametros con 3.000 millones activos por token. La model card no detalla la arquitectura interna (numero de capas, expertos, atencion, etc.) mas alla de los tags `qwen4_moe` y `MOE`. Tampoco documenta la ventana de contexto efectiva ni el esquema de atencion.

El ajuste fino se realizo con Unsloth sobre un dataset propio llamado DYSTOPIA, descrito como "handcrafted, edited and refined", sin numero de tokens, composicion ni proceso de alineacion (RLHF/DPO) documentados. Los tags `abliterated` y `uncensored` indican que se aplico una tecnica de abliteration para reducir los rechazos del modelo base. La innovacion declarada es el sistema "Turbo Brilliance V2": un conjunto de plantillas de sistema de 2.000 a 4.000+ tokens ("AI constructs") y 6.000-8.000+ tokens ("AGI constructs") que se inyectan en el prompt para sesgar el modelo hacia tareas concretas (razonamiento, codigo, escritura creativa, roleplay, agente, docencia). El autor afirma que los cambios de modo se pueden aplicar en el prompt o via API, incluyendo "VLLM standard keyword changes protocols", aunque no se especifica el mecanismo exacto.

## Capacidades
- Generacion de texto en 16 idiomas declarados (incluido espanol).
- Pipeline image-text-to-text declarado, es decir, entrada multimodal texto-imagen.
- Razonamiento con modos conmutables: instruct, low reasoning, high reasoning y Xhigh reasoning (54 modos por categoria segun la model card).
- Tool calling y function calling (tag `tools`).
- Soporte de agentes y razonamiento de multiples pasos (tags `agents`, `harness`, "Agent AI Construct").
- Generacion de codigo (tag `coder` y "Coder AI Construct").
- Escritura creativa, narrativa y roleplay (tags `creative writing`, `fiction`, `roleplaying`, `all genres`).
- Modo thinking/reasoning con etiquetas think, segun la model card.
- Sistema interactivo de ayuda accesible escribiendo "help" en un chat nuevo.
- Constructos de personalidad y habilidad ("AI Constructs") y constructos combinados ("AGI Constructs") generados dinamicamente segun el prompt.

## Casos de uso
- Atencion al cliente automatizada: la variante sin filtros permite gestionar conversaciones multi-turno con politicas de empresa amplias, aunque no hay latencia ni ventana de contexto certificadas por lo que habria que validar en pruebas propias.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y codigo permite integrar el modelo en agentes que ejecuten pruebas y correctivos automaticos sobre repositorios, usando el "Coder AI Construct" para sesgar el modo.
- Agentes de investigacion multi-paso: la combinacion de modos Xhigh y etiquetas think encaja con bucles de planificacion y ejecucion de tareas largas, siempre que se anada gestion de contexto propia.
- Escritura creativa y narrativa: los modos de "high reasoning" y los constructos narrativos estan pensados para ficcion y roleplay, con control fino del estilo mediante prompt.
- Asistente docente personalizado: el "Universal Teacher AI Construct" (bloque de sistema de miles de tokens) sugiere uso como tutor adaptado a nivel, idioma y tematica.
- Analisis multimodal imagen-texto: el pipeline declarado permite describir o razonar sobre imagenes, util en revision de documentacion o prototipos de interfaz.
- Brainstorming de negocio: existe un "Brainstorm Business AI Construct" orientado a ideacion estructurada de productos y estrategias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la afirmacion del autor de velocidades superiores a 200 t/s en cuantizacion Q4KM, sin entorno de medida especificado (GPU, batch, longitud de contexto).

## Requisitos de hardware
- VRAM estimada: el repositorio en bfloat16 ocupa 113,7 GB, por lo que la inferencia completa requiere al menos 120 GB de VRAM (dos A100/H100 de 80 GB o similar). En cuantizacion Q4KM, un MoE de 35B activa pocos parametros por token pero debe cargar todos los expertos; el peso cuantizado rondaria los 20-25 GB, mas overhead de contexto.
- GPU recomendadas: para bfloat16, H100 80GB, A100 80GB o AMD MI300X. Para Q4KM, una unica RTX 4090 de 24 GB es ajustada y previsiblemente no suficiente si el archivo cuantizado supera los 24 GB, por lo que se necesitarian dos RTX 4090 o una RTX 5090 (32 GB).
- Capa consumer: viable solo en configuraciones multi-GPU o con cuantizaciones Q4/Q3 agresivas; no cabe en una unica GPU de gama consumidor con margen.
- Opciones de despliegue: vLLM (el autor menciona compatibilidad con protocolos de cambio de modo por keyword), llama.cpp u Ollama via GGUF, y transformers para inferencia directa. La model card menciona `endpoints_compatible`.
- Latencia y throughput: ~200 t/s declarados por el autor en Q4KM; el resto de metricas no estan disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Apache-2.0 | Modelo original; sin ajuste uncensored ni sistema Turbo Brilliance |
| Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x | 56,8B totales segun metadatos / 3B activos | No disponible | Apache-2.0 | Fine-tune abliterated con modos y constructos |
| Otras variantes uncensored de Qwen (mismo autor) | Variable | No disponible | Apache-2.0 en su mayoria | DavidAU publica multiples finetunes con el mismo enfoque, sin benchmarks |

## Limitaciones y advertencias
- El etiquetado "uncensored" y "abliterated" implica que el modelo presumiblemente responde a solicitudes que el base rechazaria; esto representa un riesgo legal y reputacional en produccion, especialmente en entornos regulados.
- Riesgo de alucinacion no cuantificado: al no haber benchmarks ni evaluaciones independientes, no hay datos objetivos de fiabilidad.
- La ventana de contexto no esta documentada; no se puede garantizar el comportamiento en prompts del orden de miles de tokens, pese a que los "AGI constructs" referencian 6.000-8.000 tokens.
- La model card no documenta el dataset DYSTOPIA (composicion, licencias de origen, tamano o posible contaminacion), lo que dificulta la trazabilidad.
- El numero de parametros del Hub (56,8B) no coincide con la nomenclatura del base (35B); conviene verificar los archivos de pesos antes de dimensionar hardware.
- Los "constructos" y "modos" son prompts extensos incrustados en la model card, no capacidades nativas del modelo: exigen tokens de contexto y podrian degradar tareas si se inyectan indiscriminadamente.
- Aunque la licencia es Apache-2.0, no hay certeza de que el modelo base Qwen4 y el dataset DYSTOPIA permitan todas las combinaciones de uso comercial; revisar terminos del base y del dataset.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Modelos en tendencia del autor: https://huggingface.co/models?sort=trending&search=DavidAU
- Preguntas frecuentes y soporte del autor: https://huggingface.co/DavidAU/support
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Apoyo al autor: https://buymeacoffee.com/davidbelton
