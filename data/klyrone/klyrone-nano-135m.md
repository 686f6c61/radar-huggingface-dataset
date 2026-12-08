# klyrone/Klyrone-Nano-135M

## Resumen

Klyrone Nano 135M es un modelo de lenguaje compacto de 135,89 millones de parámetros desarrollado por klyrone, pensado para ejecución local en dispositivos de borde (escritorio, móvil, hardware embebido) dentro de entornos de agentes. Se publica bajo licencia Apache 2.0 y se distribuye en safetensors BF16 con configuración estándar `Qwen3ForCausalLM`, lo que permite cargarlo con `AutoModelForCausalLM` sin código personalizado y convertirlo a GGUF o MLX sin capas propietarias.

Su propuesta no es competir en conocimiento general con modelos mayores, sino actuar como agente de primera línea y enrutador: delega la aritmética y los cálculos estructurados en un REPL de JavaScript en sandbox, enruta peticiones a herramientas locales mediante MCP (documentos, calendario, base de datos, correo, memoria), emite primitivas de automatización de navegador para Playwright y formula consultas de búsqueda fundamentadas en lugar de inventar hechos. La familia incluye además un adaptador de visión SigLIP-Base de 21,6 MB para preguntas sobre documentos, recibos y gráficos.

La arquitectura es un transformer decoder-only de 22 capas con atención GQA, 4.096 tokens de contexto y un vocabulario BPE de 16.384 entradas con tokens nativos de control de herramientas. El modelo está entrenado principalmente en inglés y su relevancia actual reside en el coste: la ejecución local de flujos rutinarios en aproximadamente 85 MB con cuantización INT4 permite escalar a la nube solo las tareas abiertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3ForCausalLM` compatible) |
| Parametros totales | 135.893.504 (12,58 M en embeddings atados + 123,31 M en transformer) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | BF16 (original), F16, Q8_0, Q4_K_M (~85 MB), MLX |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 272 MB); conversión a GGUF y MLX |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de 22 capas con `d_model = 768` y `d_ff = 1792` con activación SwiGLU. La atención es Grouped-Query Attention con 12 cabezas de consulta, 3 cabezas KV y `head_dim = 64`, con normalización QK-Norm. El codificado posicional es RoPE con `rope_theta = 50000.0` y ventana máxima de 4.096 tokens. El vocabulario es un BPE de 16.384 entradas descrito como "digit-safe", con tokens nativos de control para herramientas y ejecución. Los embeddings están atados, lo que explica la diferencia entre los 135,89 M totales y los 123,31 M del cuerpo transformer.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La innovación técnica declarada no está en el cuerpo del modelo sino en el diseño del arnés: el modelo emite tokens de control que el runtime interpreta para invocar un REPL de JavaScript en sandbox, herramientas MCP o primitivas de Playwright, de modo que los cálculos exactos y las consultas a datos locales se resuelven fuera de los pesos. El adaptador de visión `klyrone_nano_135m_vl_adapter.pt` es un SigLIP-Base nativo de 768 a 768 dimensiones que se acopla al modelo de texto.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat propia.
- Razonamiento aritmético delegado: emite código para un REPL de JavaScript en sandbox, lo que produce resultados exactos en operaciones con varios dígitos y cálculos financieros.
- Enrutamiento de herramientas mediante MCP: documentos (`docs.csv`, `docs.search`), calendario (`cal.list`), base de datos (`db.query`), correo (`mail.draft`) y memoria (`memory.save`).
- Automatización de navegador: emite primitivas estructuradas `web.open`, `web.click`, `web.fill` y `web.extract` para flujos acotados con Playwright.
- Búsqueda fundamentada: genera consultas de búsqueda ancladas a un sujeto en lugar de afirmar hechos estáticos de memoria.
- Encadenamiento de flujos de negocio en varios turnos.
- Cumplimiento de formato verificable (IFEval).
- Visión multimodal local mediante el adaptador VL: preguntas sobre documentos, recibos, gráficos y OCR.
- Capacidad de agente y razonamiento multi-paso dentro del arnés, no como razonamiento autónomo aislado.
- Capacidades multilingües: limitadas al inglés.

## Casos de uso

- Enrutador de agente de primera línea: el modelo clasifica la petición del usuario y decide si se resuelve en local con una herramienta o se escala a un modelo en la nube, reduciendo el gasto en API entre un 60 y un 80 % según el autor.
- Cálculo financiero y contable exacto: para presupuestos, liquidaciones o modelado de márgenes, el modelo emite código que se ejecuta en el REPL de JavaScript, eliminando los errores aritméticos típicos de modelos pequeños.
- Asistente documental local: con `docs.search` y `docs.csv` responde preguntas sobre ficheros del usuario sin enviar datos a un servidor, adecuado para entornos con requisitos de privacidad.
- Automatización de tareas web acotadas: rellenar formularios, extraer campos de una página o navegar un flujo interno mediante las primitivas de Playwright emitidas por el modelo.
- Procesamiento de recibos y documentos con OCR: el adaptador VL de 21,6 MB permite extraer importes y campos de imágenes o PDFs escaneados en el propio dispositivo.
- Gestión de correo y agenda: borradores de correo con `mail.draft` y consulta de eventos con `cal.list` dentro de un asistente personal embebido.
- Despliegue en móvil y hardware embebido: con Q4_K_M (~85 MB) cabe en dispositivos con poca memoria y sin GPU dedicada, útil para asistentes offline.
- Filtro y preprocesado en pipelines de agentes: al ser un modelo de 135 M, puede ejecutarse como paso previo de clasificación o normalización antes de invocar modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor, con decodificación greedy (`temperature=0.0`) sobre los mismos prompts. La comparación directa es con SmolLM2-135M-Instruct.

| Benchmark | Klyrone-Nano-135M | SmolLM2-135M-Instruct |
|---|---:|---:|
| Aritmética exacta con varios dígitos (10 tareas) | 100,0 | 0,0 |
| Matemáticas de negocio y finanzas multi-paso (10 tareas) | 90,0 | 0,0 |
| Encadenamiento de flujo de negocio en 3 turnos | 100,0 | 0,0 |
| IFEval, formato verificable (5 tareas) | 80,0 | 80,0 |
| Identidad + MCP + enrutamiento de búsqueda fundamentada (11 tareas) | 100,0 | no disponible |
| Adaptador de visión local (Klyrone Nano VL) | Incluido (21,6 MB) | no disponible |

Evaluación zero-shot estándar con `lm-evaluation-harness` sobre splits completos:

| Benchmark | Métrica | Klyrone-Nano-135M |
|---|---|---:|
| PIQA | acc_norm | 62,8 |
| Winogrande | acc | 50,7 |
| ARC-Easy | acc / acc_norm | 48,0 / 45,9 |
| ARC-Challenge | acc_norm | 25,8 |
| ARC (media) | acc_norm | 35,8 |
| HellaSwag | acc_norm | 33,0 |
| OpenBookQA | acc_norm | 30,8 |

Progresión dentro de la familia:

| Métrica | Klyrone-Nano-70M | Klyrone-Nano-135M |
|---|---:|---:|
| Parámetros (embeddings atados) | 68,25 M | 135,89 M |
| Ventana de contexto | 4.096 | 4.096 |
| Perplejidad de validación base (menor es mejor) | 6,93 | 6,34 |
| GSM8K test reservado, pass@1 con REPL JS en vivo | 4,0 | 10,0 |
| GSM8K test reservado, pass@4 con REPL JS en vivo | 15,0 | 18,0 |
| Identidad de marca (4/4) | 100,0 | 100,0 |
| Encadenamiento de flujo de negocio en 3 turnos | 100,0 | 100,0 |
| IFEval, formato verificable | 60,0 | 80,0 |
| Adaptador de visión | 14,5 MB (768→512) | 21,6 MB (768→768) |

## Requisitos de hardware

- VRAM estimada: aproximadamente 272 MB en BF16, unos 140 MB en Q8_0 y unos 85 MB en Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona también en CPU y en Apple Silicon vía MPS o MLX.
- Cabe en GPU de consumo: sí, en cualquier RTX, GTX o iGPU moderna, y en móviles de gama media con cuantización INT4.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`, llama.cpp, Ollama, LM Studio, MLX y text-generation-inference (el repo declara compatibilidad con endpoints).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---:|---:|---|---|
| Klyrone-Nano-135M | 135,89 M | 4.096 | Apache 2.0 | Agente local con REPL JS, MCP, Playwright y adaptador VL |
| SmolLM2-135M-Instruct | 135 M | 8.192 | Apache 2.0 | Instrucción general en inglés |
| Klyrone-Nano-70M | 68,25 M | 4.096 | Apache 2.0 | Versión reducida de la misma familia |

Frente a SmolLM2-135M-Instruct, Klyrone Nano ofrece peor rendimiento en conocimiento general (PIQA 62,8, HellaSwag 33,0, ARC-Challenge 25,8) pero superior en tareas ejecutables gracias a la delegación en herramientas. La comparación con modelos de la misma categoría en benchmarks estándar no está disponible más allá de los datos del autor.

## Limitaciones y advertencias

- Modelo entrenado principalmente en inglés; el rendimiento en castellano u otros idiomas no está caracterizado y probablemente sea deficiente.
- Ventana de contexto de solo 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Conocimiento del mundo muy limitado: no debe usarse como fuente de hechos sin la ruta de búsqueda fundamentada.
- Los benchmarks del autor son internos, con prompts propios y sin replicación independiente; la comparación con SmolLM2 en tareas de aritmética mide el arnés con REPL, no el modelo en aislamiento.
- El rendimiento real depende críticamente del arnés (REPL, MCP, Playwright); sin él, el modelo es un generador de texto de 135 M con capacidades generales modestas.
- Riesgo de alucinación en cualquier consulta que no se enrute a una herramienta; el autor lo mitiga emitiendo consultas de búsqueda, pero no lo elimina.
- El adaptador de visión es un fichero `.pt` separado que requiere cargarlo explícitamente; no está integrado en los pesos principales.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantías del autor sobre exactitud en dominios regulados (finanzas, salud, legal).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/klyrone/Klyrone-Nano-135M
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
