# cattt-labs/cute-cat_v4.1

## Resumen

cute cat v4.1 es un adaptador LoRA de PEFT desarrollado por cattt-labs sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE con bucle (24 capas, 128 expertos, 8 activos) de 26,4B parámetros totales y aproximadamente 5,4B activos. El adaptador está orientado a generación de código y razonamiento, con especialización en Python, Rust, Node.js y desarrollo frontend (React, TypeScript, HTML, CSS, Tailwind y Svelte), priorizando código accesible y de calidad de producción.

El modelo se distribuye como adaptador (requiere los pesos base de Inkling-2-Mini) en dos formatos: un LoRA GGUF en FP16 de 405 MB para llama.cpp y un safetensors en FP32 de 810 MB para Unsloth con PEFT. Con el GGUF base UD-Q2_K_XL más el adaptador, los pesos ocupan unos 9,6 GB, lo que permite ejecutarlo en un portátil Apple Silicon de 16 GB de memoria unificada.

Su relevancia actual radica en que demuestra que un ajuste LoRA de rango 8 entrenado con QLoRA sobre una sola GPU NVIDIA L4 de 24 GB y 740 conversaciones de código puede mejorar de forma medible al modelo base en tareas de programación ejecutables: 27/30 (90,0%) frente a 25/30 (83,3%) del base en una suite propia de Rust, Node.js y UI/UX, y 161/164 (98,2%) en HumanEval con cuantización Q3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE con bucle (base: 24 capas, 128 expertos, 8 activos) |
| Parametros totales | 26,4B (modelo base); adaptador con 202.555.392 parámetros entrenables |
| Parametros activos | ~5,4B (modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (presupuesto de generación evaluado: 4.096 tokens en suite propia y 8.192 tokens en HumanEval; longitud máxima de entrenamiento: 1.024 tokens) |
| Tipos de cuantizacion | Base en GGUF UD-Q2_K_XL y UD-Q3_K_XL; adaptador en FP16 (GGUF) y FP32 (safetensors); entrenamiento con base en 4 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) y GGUF (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Mini, un transformer MoE con bucle de 26,4B parámetros totales y unos 5,4B activos. El LoRA tiene rango 8, alpha 8 y dropout 0, y ataca las proyecciones q/k/v/o de atención, `gate_proj` y los expertos enrutados del MoE (`gate_up_proj`, `down_proj`). El entrenamiento se realizó con QLoRA sobre una base cuantizada a 4 bits, con una longitud máxima de secuencia de 1.024 tokens, 160 pasos de optimizador (1,72 épocas), tamaño de lote 1 con 8 pasos de acumulación de gradiente, optimizador `adamw_8bit`, tasa de aprendizaje máxima de 1e-4 con 15 pasos de calentamiento y decaimiento lineal, semilla 3407 y pérdida media de entrenamiento de 0,316. Todo se ejecutó en una única NVIDIA L4 de 24 GB (pico reservado de 20,3 GB).

El conjunto de entrenamiento contiene 740 conversaciones de código de un solo turno (más 16 ejemplos reservados para validación): 234 tareas de Python, 173 de Rust, 146 de Node.js, 163 de UI/UX frontend (React/TSX, Tailwind/HTML, Svelte) y 24 de TypeScript general. Los datos proceden de conjuntos de instrucciones de código de código abierto con licencias permisivas (MIT, Apache-2.0 y CC-BY-4.0) y de los ejemplos Python originales de cute cat v4. 354 filas incluyen trazas de razonamiento concisas; la plantilla de chat de Inkling mapea `reasoning_effort="high"` a un nivel de esfuerzo de pensamiento de 0,9, y solo los tokens del asistente contribuyen a la pérdida. Entre las innovaciones destacables del ecosistema base están el decodificador especulativo DSpark para llama.cpp (`--spec-type draft-dspark`, +0,4 GB) y el soporte de motores basados en MLX para Apple Silicon.

## Capacidades

- Generación de código en Python, Rust, Node.js, TypeScript, React, HTML, CSS, Tailwind y Svelte, con énfasis en código accesible y de calidad de producción.
- Razonamiento de un solo turno con trazas de razonamiento opcionales (etiquetas think) controladas mediante el parámetro de esfuerzo de razonamiento de la plantilla de chat.
- Resolución de tareas de programación con pruebas ejecutables: compilación con `rustc`, ejecución de módulos ESM con `node` y verificación de DOM, ARIA, foco y teclado en jsdom.
- Generación de interfaces frontend accesibles: modales, pestañas, formularios, acordeones, toasts, desplegables, búsqueda con debounce, secciones de precios responsivas, skip-links y modo oscuro.
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistente de programación en Rust para proyectos de sistemas: el adaptador obtuvo 9/10 en tareas Rust autocontenidas compiladas con `rustc --edition 2021`, por lo que es adecuado para generar funciones `std`-only verificables en pipelines de revisión.
- Generación de módulos Node.js ESM: con 8/10 en tareas Node.js con módulos ocultos de prueba, puede emplearse para escribir utilidades backend (por ejemplo, fusiones profundas seguras) que se validan automáticamente con `node`.
- Desarrollo de componentes frontend accesibles: su 10/10 en UI/UX lo hace apto para producir modales, formularios y widgets con estados ARIA, gestión de foco y navegación por teclado verificados en jsdom.
- Autocompletado y refactorización de código Python en editores locales: con 161/164 (98,2%) en HumanEval usando UD-Q3_K_XL y 158/164 (96,3%) con UD-Q2_K_XL, puede integrarse en asistentes de edición sobre portátiles Apple Silicon de 16 GB.
- Generación de código en entornos con memoria limitada: los pesos con UD-Q2_K_XL más el adaptador ocupan unos 9,6 GB, lo que permite desplegarlo en un MacBook Air de 15 pulgadas con M5 y 16 GB de memoria unificada dejando espacio para la caché de contexto.
- Aceleración de inferencia en Apple Silicon: combinado con el decodificador especulativo DSpark en llama.cpp o con motores MLX (MLX-VLM, mlx-serve, oMLX, LM Studio), sirve para reducir latencia en flujos de generación de código interactivos.
- Evaluación comparativa de adaptadores: al publicar una suite de 30 tareas con pruebas ejecutables y los resultados del base y de v4, sirve como referencia reproducible para medir el efecto de un LoRA de rango 8 en tareas de código.

## Benchmarks y rendimiento

Suite propia de 30 tareas retenidas con pruebas ejecutables (GGUF base UD-Q2_K_XL, decodificación greedy, una pasada, presupuesto uniforme de 4.096 tokens):

| Modelo | Rust (10) | Node.js (10) | UI/UX (10) | Total (30) |
|---|---:|---:|---:|---:|
| Inkling-2-Mini base | 9 / 10 | 7 / 10 | 9 / 10 | 25 / 30 (83,3%) |
| cute cat v4 | 10 / 10 | 8 / 10 | 8 / 10 | 26 / 30 (86,7%) |
| cute cat v4.1 | 9 / 10 | 8 / 10 | 10 / 10 | 27 / 30 (90,0%) |

HumanEval (single pass, greedy, presupuesto uniforme de 8.192 tokens, pruebas canónicas):

| Modelo / configuración | Resultado |
|---|---:|
| cute cat v4.1 con UD-Q3_K_XL | 161 / 164 (98,2%) |
| cute cat v4.1 con UD-Q2_K_XL | 158 / 164 (96,3%) |
| Inkling-2-Mini base | 155 / 164 (94,5%) |
| GLM-5.3-Flash (mejor resultado externo greedy publicado, referencia del autor) | 160 / 164 (97,6%) |

Los tres fallos de cute cat v4.1 en la suite propia fueron `node_deep_merge_safe` y `rust_parse_duration`, ambos por agotar el presupuesto de generación de 4.096 tokens antes de emitir la respuesta (el tercer fallo no se detalla en la información disponible).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos con GGUF base UD-Q2_K_XL más el adaptador ocupan unos 9,6 GB; el adaptador GGUF en FP16 pesa 405 MB y el safetensors en FP32, 810 MB.
- Cabe en portátiles consumer Apple Silicon de 16 GB de memoria unificada (validado en un MacBook Air de 15 pulgadas con M5), dejando margen para la caché de contexto y macOS.
- GPU recomendadas: NVIDIA L4 de 24 GB fue suficiente para el entrenamiento QLoRA (pico reservado de 20,3 GB); para inferencia no se especifican GPU NVIDIA concretas en la información disponible.
- Opciones de despliegue: llama.cpp (adaptador GGUF y decodificador especulativo DSpark con `--spec-type draft-dspark`, +0,4 GB), Unsloth con PEFT (adaptador safetensors) y motores MLX en Apple Silicon (MLX-VLM, mlx-serve, oMLX y el motor MLX de LM Studio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en suite propia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cute cat v4.1 (adaptador sobre Inkling-2-Mini) | 26,4B totales / ~5,4B activos | No disponible | 27/30 (90,0%); HumanEval 161/164 (98,2%) con Q3 | Apache-2.0 | Hugging Face (adaptador; requiere base) |
| Inkling-2-Mini base | 26,4B totales / ~5,4B activos | No disponible | 25/30 (83,3%); HumanEval 155/164 (94,5%) | No disponible en la información proporcionada | Hugging Face |
| cute cat v4 | Misma base | No disponible | 26/30 (86,7%) | Apache-2.0 (según el adaptador actual) | No disponible en la información proporcionada |
| GLM-5.3-Flash | No disponible | No disponible | HumanEval 160/164 (97,6%), resultado greedy de referencia | No disponible | No disponible |

## Limitaciones y advertencias

- Requiere obligatoriamente los pesos base de thinkingmachines/Inkling-2-Mini; no es un modelo autónomo.
- Entrenado exclusivamente con conversaciones de un solo turno y una longitud máxima de secuencia de 1.024 tokens, por lo que el comportamiento en diálogos multi-turno o contextos largos no está validado.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación en código no verificado: los benchmarks se basan en pruebas ejecutables y el adaptador puede emitir código sintácticamente plausible pero incorrecto fuera de los dominios entrenados (Python, Rust, Node.js, TypeScript y frontend).
- En la suite propia, dos de los tres fallos se debieron a agotar el presupuesto de generación de 4.096 tokens, lo que indica que tareas complejas pueden truncarse con presupuestos cortos.
- El conjunto de entrenamiento es pequeño (740 ejemplos), lo que limita la generalización a dominios ajenos a los lenguajes y frameworks cubiertos.
- Licencia Apache-2.0 en el adaptador; las condiciones de uso comercial del modelo base deben verificarse en su propia ficha, ya que no se detallan en la información disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/cattt-labs/cute-cat_v4.1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de llama.cpp (runtime del adaptador GGUF): no se proporciona enlace en la información disponible
- Repositorio de Unsloth (runtime del adaptador PEFT): no se proporciona enlace en la información disponible
- Paper, blog o demo: no disponibles en la información proporcionada
