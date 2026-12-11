# amit00516/qwen4-35b-a3b-cad-v19-lora

## Resumen

El modelo `amit00516/qwen4-35b-a3b-cad-v19-lora` es un adaptador LoRA en formato GGUF de 6,6 MB, desarrollado por Amit Mishra y Kinan Mahdi, que se aplica sobre el modelo base `Qwen/Qwen4-35B-A3B` (arquitectura MoE con 35B parámetros totales y 3B activos). Su propósito es especializar el modelo base en generación determinista de CAD paramétrico mediante OpenCASCADE y CadQuery, edición quirúrgica de features en ficheros `.step` y respuesta a preguntas sobre diseño para fabricación (DFM). El adaptador pesa apenas unos megabytes porque solo contiene los pesos delta del entrenamiento LoRA, no el modelo completo.

La relevancia de esta ficha radica en su enfoque: un adaptador minúsculo que, combinado con un modelo MoE cuantizado y ejecutado localmente con `llama.cpp`, busca igualar o superar a modelos propietarios en la nube en tareas de generación de CAD. El autor reporta que se ejecuta íntegramente en local sobre Apple Silicon o GPUs con 8 GB o más de VRAM, sin llamadas a servicios externos, lo que resulta atractivo para entornos con requisitos de privacidad o sin conectividad.

No obstante, conviene señalar desde el principio que el repositorio no incluye pesos del modelo base, no publica la model card completa en la información disponible y presenta un tamaño de repositorio de 0,0 GB, lo que sugiere que el artefacto LoRA podría no estar efectivamente subido o que el contenido es meramente descriptivo. Los datos de benchmarks que se citan provienen exclusivamente de la model card del autor y no han podido verificarse de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base Qwen4-35B-A3B) |
| Parámetros totales | 3.440.640 (dato reportado en safetensors del repo; el modelo base declara 35B totales) |
| Parámetros activos | 3B (según model card del modelo base) |
| Longitud de contexto | 24.576 tokens (valor sugerido en el ejemplo de arranque con `llama.cpp`) |
| Tipos de cuantización | GGUF (adaptador LoRA); el modelo base se distribuye en cuantizaciones GGUF tipo UD-Q4_K_XL según el quickstart |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA); el modelo base en safetensors/GGUF |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `Qwen/Qwen4-35B-A3B`, un modelo de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B pese a la capacidad total. El LoRA en sí es un adaptador de bajo rango en formato GGUF de 6,6 MB, pensado para cargarse junto al modelo base cuantizado mediante `llama.cpp` con la opción `--lora`. La model card menciona el uso de una proyección multimodal (`--mmproj`) en el arranque, lo que sugiere que el modelo base podría tener capacidades de visión, aunque no se detalla en la información disponible.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La especialización declarada es en CadQuery y OpenCASCADE para generación de CAD paramétrico, edición de features en `.step` y preguntas DFM. El autor describe el entrenamiento como orientado a resultados "deterministas" y "verificados", con evaluación sobre un harness propio de verificación multiagente, pero no se aportan detalles sobre la metodología de entrenamiento ni sobre el proceso de curación de datos.

## Capacidades

- Generación de código CadQuery y OpenCASCADE para crear geometría 3D paramétrica a partir de descripciones en lenguaje natural.
- Edición quirúrgica de features en ficheros `.step` (modificación de operaciones concretas sin regenerar el modelo completo).
- Respuesta a preguntas sobre diseño para fabricación (DFM), con un resultado reportado de 10/10 en el conjunto DFM-10.
- Generación 2D a 3D (según la métrica "2D->3D Generation" del benchmark CADGenBench).
- Ejecución totalmente offline mediante `llama.cpp`, sin llamadas a la nube.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible (aunque el quickstart carga un `mmproj`, no se detalla su función).

## Casos de uso

- Generación de piezas paramétricas para prototipado: el modelo traduce una descripción textual de una pieza (por ejemplo, una brida con taladros y chaflanes) a código CadQuery ejecutable que produce un `.step` válido, lo que acelera la iteración en diseño mecánico.
- Edición de ficheros STEP existentes: permite modificar un feature concreto (un radio, una extrusión, un patrón de taladros) sin rehacer el modelo, útil en flujos de ingeniería inversa o mantenimiento de bibliotecas de piezas.
- Asistencia DFM en producción: responde preguntas sobre viabilidad de fabricación (ángulos de desmoldeo, espesores mínimos, radios) integrado en una herramienta de revisión de diseños, con el resultado reportado de 10/10 en DFM-10.
- Automatización de bibliotecas de componentes: generar variantes de una familia de piezas (tornillería, soportes, carcasas) a partir de una plantilla y parámetros, reduciendo el trabajo manual de modelado.
- Entornos con requisitos de confidencialidad: al ejecutarse 100% offline en hardware local (8 GB+ VRAM o Apple Silicon), es apto para estudios de diseño que no pueden enviar propiedad intelectual a servicios en la nube.
- Verificación y cross-review automatizada: combinado con el harness multiagente del autor, puede emplearse para validar geometría generada por otros sistemas y detectar errores de ejecución o mallas no estancas.
- Formación y documentación técnica: generar ejemplos de código CadQuery comentados para manuales o tutoriales de CAD programático.

## Benchmarks y rendimiento

Los siguientes resultados provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Métrica | Resultado reportado |
|---|---|---|
| CADGenBench (n=81, offline) | Overall | 0,2917 (#412/1225) |
| CADGenBench | Validity | 91,4% (74/81) |
| CADGenBench | STEP Editing | 0,3948 |
| CADGenBench | 2D->3D Generation | 0,2244 |
| drwahl/cadqueryeval (CQE-25) | k=1 estricto | 72,0% (18/25) |
| drwahl/cadqueryeval | Ejecutable | 96,0% |
| drwahl/cadqueryeval | Watertight | 92,0% (mediana 6,76 s) |
| STEP-Edit-20 (n=20) | k=1 | 70,0% (14/20) |
| STEP-Edit-20 | +1-REP | 90,0% (18/20) |
| STEP-Edit-20 | Watertight | 100,0% |
| CADTestBench (CTB-200) | Pass completo | 53,5% (107/200) |
| CADTestBench | Micro unit tests | 84,2% (96,5% exec OK, mediana 5,39 s) |
| DFM-10 | Aciertos | 10/10 |

Comparaciones citadas en la model card (CADGenBench): Claude Sonnet 4.6 (0,2830, 84,0% válido), Gemini 3.1 Flash-Lite (0,2489) y Qwen3-VL 235B-A22B (0,1677).

## Requisitos de hardware

- VRAM estimada: 8 GB o más para el modelo base cuantizado (UD-Q4_K_XL) junto con el LoRA; el adaptador en sí ocupa 6,6 MB.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona GPUs con 8 GB+ de VRAM y Apple Silicon.
- Cabe en GPU de consumo: sí, según el autor, con 8 GB+ de VRAM (por ejemplo, RTX 3060 8 GB o superiores; no confirmado para modelos concretos).
- Opciones de despliegue: `llama.cpp` (`llama-server`) con `--lora`, `--mmproj` y `--jinja`; el quickstart usa `--ctx-size 24576` y `-ngl 99`.
- Latencia y throughput: no disponibles de forma agregada; los benchmarks reportan medianas de 6,76 s (CQE-25) y 5,39 s (CTB-200) por tarea en el harness del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CADGenBench (overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-cad-v19-lora (este) | 35B MoE / 3B activos + LoRA | 24.576 (sugerido) | 0,2917 | Apache 2.0 | Hugging Face (adaptador) |
| Claude Sonnet 4.6 | No disponible | No disponible | 0,2830 | Propietaria | API en la nube |
| Gemini 3.1 Flash-Lite | No disponible | No disponible | 0,2489 | Propietaria | API en la nube |
| Qwen3-VL 235B-A22B | 235B MoE / 22B activos | No disponible | 0,1677 | No disponible en la información | Hugging Face |

Los datos de comparación proceden de la model card del autor; no se han verificado de forma independiente.

## Limitaciones y advertencias

- El repositorio declara un tamaño de 0,0 GB y no se confirma que el adaptador LoRA esté efectivamente disponible para descarga; conviene verificar los ficheros antes de usarlo.
- Los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente; deben tomarse como indicativos.
- El adaptador requiere el modelo base `Qwen/Qwen4-35B-A3B` y un arranque específico con `llama.cpp` (`--lora`, `--mmproj`, `--jinja`); no es un modelo autónomo.
- La especialización es muy estrecha (CAD paramétrico, STEP, DFM); fuera de ese dominio el comportamiento del adaptador no está documentado.
- No se detallan sesgos conocidos, composición del dataset ni riesgos de alucinación específicos; como todo modelo generativo, puede producir código CadQuery sintácticamente válido pero geométricamente incorrecto.
- Los idiomas soportados no están documentados; no se garantiza un rendimiento adecuado en castellano.
- Licencia Apache 2.0 permite uso comercial, pero al derivar del modelo base Qwen4-35B-A3B deben respetarse también las condiciones de dicho modelo base.
- El contexto sugerido (24.576 tokens) es una recomendación de arranque, no una especificación oficial del adaptador.
- No se aportan datos sobre tool calling, agentes o razonamiento multi-paso, por lo que no deben asumirse en producción.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/amit00516/qwen4-35b-a3b-cad-v19-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Harness de verificación multiagente: https://huggingface.co/amit00516/cadgenbench-multiagent-v4-harness
