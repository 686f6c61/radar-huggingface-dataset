# MagmaStudios/VERO-Coder-V2.1

## Resumen

VERO-Coder-V2.1 es un modelo de generación de código de 8B parámetros desarrollado por Magma Studios, derivado de VERO-Coder-V2 mediante un ajuste fino con LoRA (r=16, α=32) fusionado en los pesos base. Su objetivo concreto es corregir una carencia de V2: las aplicaciones web se generaban funcionales pero con un diseño plano; V2.1 incorpora CSS y UI moderna manteniendo la lógica de JavaScript/DOM y el Python algorítmico.

El modelo se entrenó con QLoRA 4-bit en una Google Colab T4 sobre un dataset propio de 3281 conversaciones (3184 de entrenamiento, 97 de validación) en español e inglés. El resultado es mixto y el propio autor lo declara: mejora el acabado visual en 3 de 4 pruebas del showcase CSS/UI, pero su HumanEval pass@1 baja de 64,63 % (V2) a 61,59 % (V2.1), una caída de 3,05 puntos.

Es relevante porque documenta de forma transparente un caso de ajuste fino especializado (CSS/UI) sobre una base de código, con pérdida leve en capacidad algorítmica general y artefactos publicados (adaptador LoRA, dataset, shards en bf16). Ventana de contexto de 4096 posiciones, licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3 en Hugging Face; no se detalla configuración interna) |
| Parametros totales | 8B (según model card; recuento de parámetros sin verificar en el Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens de posición (entrenado con 2944) |
| Tipos de cuantizacion | Base cargada en 4-bit nf4 con doble cuantización para entrenamiento; pesos publicados en bf16 |
| Idiomas soportados | Español, inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), shards estándar; adaptador LoRA incluido en `lora_adapter/` |

Otros datos del repositorio: librería transformers, pipeline text-generation, tamaño de repo 16,6 GB, compatible con text-generation-inference y endpoints. Creado y actualizado el 2027-01-02, con 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

V2.1 es un LoRA (r=16, α=32, dropout 0,05) sobre las siete proyecciones (q, k, v, o, gate, up, down) de VERO-Coder-V2, con 43,6 M de parámetros entrenables. La base se cargó en 4-bit nf4 con doble cuantización para caber en una T4 de 15 GB, y el adaptador se fusionó en los pesos con verificación tensor por tensor de la fórmula base + B·A·(α/r) en 6 de 6 tensores de muestra. Los pesos finales son shards safetensors en bf16 con tokenizer, config.json y generation_config.json heredados de V2 (eos_token_id 151645, plantilla de chat sin cambios).

El dataset de ajuste, MagmaStudios/VERO-Coder-V2.1-CSS-Dataset, contiene 3281 conversaciones en formato de mensajes (818 en español, 2463 en inglés): 45,3 % CSS/UI moderno (1488 filas), 32,9 % Python y algoritmos (1080), 19,5 % JavaScript/DOM y reparación de bugs (640) y 2,2 % identidad y ejemplos cortos (73). Longitud media de 653,6 tokens, mediana 516, p90 1292, p99 2523, máximo 2798. Sin fugas con HumanEval (0 coincidencias de 164 prompts) ni con MagmaWeb-Bench (0 de 30 tareas), sin duplicados ni placeholders.

Entrenamiento: 3184 ejemplos, batch efectivo 16, longitud máxima 2944, LR 2,5e-5 con schedule coseno y 5 % de warmup, 1 época, pérdida calculada solo sobre la respuesta y la etiqueta de fin de turno. Resultado: 199/199 pasos en 129,1 minutos de T4, pérdida media final (últimos 50 pasos) 0,5514, sin pasos omitidos por OOM. No se menciona RLHF ni DPO.

## Capacidades

- Generación de código en HTML, CSS, JavaScript/DOM y Python.
- Generación de aplicaciones web completas con acabado CSS/UI moderno (landing pages, dashboards oscuros, calculadoras).
- Depuración de frontend y reparación de múltiples bugs JavaScript a la vez.
- Repaso de funciones, clases y estructuras de datos en Python.
- Tareas de «completa el CSS», rediseño de básico a moderno y fragmentos CSS.
- Conversación bilingüe español/inglés con identidad definida del modelo.
- Compatible con text-generation-inference y endpoints de Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito; la evaluación usa enable_thinking=False y no hay más detalle.
- No hay visión, audio ni otras modalidades.

## Casos de uso

- Generación de landing pages y SaaS completas: el modelo produce apps web funcionales con CSS moderno, como demuestra el showcase (saas_landing mejorado), útil para prototipado rápido de interfaces.
- Dashboards con tema oscuro: el showcase dark_dashboard mejoró claramente, por lo que encaja en generación de paneles administrativos con estilos oscuros.
- Creación de calculadoras web: caso calculator del showcase, con mejor acabado visual respecto a V2.
- Depuración de frontend: los 640 ejemplos de reparación y depuración JavaScript/DOM lo hacen útil para pegar snippets con errores y obtener correcciones múltiples.
- Soporte a desarrolladores hispanohablantes: entrenado con 818 ejemplos en español e identidad bilingüe, adecuado para asistentes de código en español.
- Refactorización de CSS heredado: los ejemplos de rediseño básico a moderno lo orientan a modernizar hojas de estilo existentes.
- Complemento Python para algoritmos: mantiene HumanEval en 61,59 %, por lo que sirve para funciones y estructuras de datos aunque su prioridad es CSS/UI.
- No conviene usarlo para tareas interactivas de contexto largo: su ventana de 4096 tokens lo limita a proyectos pequeños o conversaciones cortas.

## Benchmarks y rendimiento

| Benchmark | VERO-Coder-V2.1 | VERO-Coder-V2 |
|---|---|---|
| HumanEval pass@1 | 61,59 % (101/164) | 64,63 % (106/164) |
| Showcase CSS/UI (4 prompts) | 3/4 mejorados (saas_landing, dark_dashboard, calculator; task_manager roto) | no disponible |

HumanEval medido con `openai/openai_humaneval` test (164 problemas), decodificación greedy, enable_thinking=False y max_new_tokens=400 (la información del protocolo se corta en ese punto). No hay MMLU, GSM8K ni otros benchmarks publicados en la información disponible. Tampoco hay números comparativos con modelos externos.

## Requisitos de hardware

- VRAM estimada: pesos publicados en bf16 con repo de 16,6 GB, lo que implica del orden de 16-17 GB para cargar el checkpoint completo en bf16; en 4-bit cabría en aproximadamente 5-6 GB (cálculo aproximado, no declarado por el autor).
- Entrenamiento verificado en una Google Colab T4 de 15 GB con QLoRA 4-bit nf4.
- Para inferencia bf16 completa hace falta una GPU de 24 GB o más (RTX 4090, A10G, L4 quedan justas; A100/H100 sobradas). En cuantizaciones de 4 u 8 bits (GGUF/AWQ, no publicadas oficialmente) cabría en consumer GPU de 8-12 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag text-generation-inference), endpoints compatibles de Hugging Face. No se ha confirmado soporte directo de vLLM, llama.cpp u Ollama; vLLM debería funcionar con safetensors según el modelo base qwen3, pero no está verificado en la ficha.
- Latencia y throughput: no disponible. El autor solo indica 129,1 minutos para 199 pasos de entrenamiento en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VERO-Coder-V2.1 | 8B | 4096 | HumanEval 61,59 %; showcase CSS 3/4 | Apache 2.0 | HF, 0 descargas |
| VERO-Coder-V2 | 8B | 4096 (heredado; no detallado) | HumanEval 64,63 % | Apache 2.0 | HF |
| VERO-Mini-V5 | 8B | no disponible | no disponible (descrito como el más capaz de la familia) | no disponible en la información | HF |
| VERO-Mini-V4-Expanded | 3B | no disponible | no disponible | no disponible en la información | HF |
| VERO-Mini-V3 | 1,5B | no disponible | no disponible | no disponible en la información | HF |

Alternativas fuera de la familia VERO: no disponible en la información proporcionada. La comparación más relevante es interna: V2.1 sacrifica 3,05 puntos de HumanEval frente a V2 a cambio de mejor CSS/UI.

## Limitaciones y advertencias

- Degradación de HumanEval de 3,05 puntos respecto a V2; si prima el rendimiento en Python, el autor recomienda V2.
- Inestabilidad documentada: en 1 de 4 prompts del showcase (task_manager) el modelo degeneró en un bucle de selectores CSS repetidos y la app quedó rota. Detalles menores de maquetación en el resto.
- Riesgo de alucinación en código: no hay evaluación de seguridad ni de ejecución de código generado; todo HumanEval es pass@1 sin ejecución verificada en producción.
- Sesgos conocidos: no documentados por el autor; el dataset es pequeño (3281 ejemplos) y desbalanceado hacia inglés (2463 vs 818), con solo 73 ejemplos de identidad en español.
- Ventana estrecha: 4096 tokens de posición, entrenado con 2944, insuficiente para repositorios grandes, documentos largos o conversaciones multi-turno extensas.
- Longitud máxima de generación evaluada: 400 tokens en HumanEval; apps web completas pueden superar ese límite.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantías ni avisos específicos sobre datos de entrenamiento de terceros en la base.
- Sin datos de benchmarks exhaustivos (MMLU, GSM8K, benchmarks de seguridad) ni verificación externa; 0 descargas y 0 likes en el Hub.
- Recuento de parámetros sin verificar por el Hub; no se debe inferir tamaño de pesos ni VRAM a partir de ese campo.
- El adaptador LoRA se incluye aparte, pero solo está indicado como fusionado y verificado; no se documenta su uso independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MagmaStudios/VERO-Coder-V2.1
- Modelo base: https://huggingface.co/MagmaStudios/VERO-Coder-V2
- Adaptador LoRA: https://huggingface.co/MagmaStudios/VERO-Coder-V2.1/tree/main/lora_adapter
- Dataset: https://huggingface.co/datasets/MagmaStudios/VERO-Coder-V2.1-CSS-Dataset
- Organización Magma Studios: https://huggingface.co/MagmaStudios
- Licencia: https://huggingface.co/MagmaStudios/VERO-Coder-V2.1 (Apache 2.0, badge enlazado en la model card)
- No se han encontrado papers, blogs ni repositorios adicionales en la información disponible.
