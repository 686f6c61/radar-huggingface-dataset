# HadrianLabs/Qwen4-35B-A3B-Single-GPU-Aether

## Resumen

Qwen4-35B-A3B-Single-GPU-Aether es una cuantización creada por Hadrian Labs (Nueva Zelanda) del modelo multimodal y de mezcla de expertos Qwen/Qwen4-35B-A3B. Su objetivo es permitir la ejecución íntegra de un modelo MoE de 35.000 millones de parámetros totales y 3.000 millones activos en una única GPU Blackwell de 16 GB (RTX 5060 Ti, 5070 Ti o 5080), sin necesidad de derramar expertos a la memoria RAM del sistema.

La pieza central es el cuantizador propietario STQ-PAIR1 v8, un esquema Trellis de Viterbi exacto para arquitecturas Blackwell (sm_120) que asigna a cada experto enrutado su propia tasa de bits entre 2,50 y 4,00 bpw, con una media de 3,102 bpw. El repositorio ocupa 57,9 GB e incluye la torre de visión en BF16 embebida; el autor declara que el conjunto cabe en 27,38 GiB, con 0,0 GiB de derrame de expertos y 100 % de residencia en VRAM.

Es relevante ahora porque demuestra que un MoE multimodal de esta escala puede servir en hardware de consumo con decodificación especulativa DFlash2, visión dinámica y contexto largo verificado de 134K tokens, manteniendo o superando en la mayoría de benchmarks la variante de 4 bits completa del mismo autor. La licencia es Apache 2.0 y el formato de pesos es `.aether`, gestionado por la librería `aether`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) de tipo transformer, con torre de visión embebida en BF16 |
| Parametros totales | 35.000 millones (denominación del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones |
| Longitud de contexto | Verificada hasta 134.220 tokens en la variante Aether según el autor; longitud de contexto nominal del modelo base no disponible |
| Tipos de cuantizacion | STQ-PAIR1 v8 Trellis con tasa mixta por experto entre 2,50 y 4,00 bpw (media 3,102 bpw); torre de visión en BF16 |
| Idiomas soportados | Inglés, chino, francés, alemán y japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aether` (librería `aether`); tamaño del repo 57,9 GB, conjunto declarado de 27,38 GiB |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un MoE multimodal con 35.000 millones de parámetros totales y 3.000 millones activos, que combina generación de texto con entrada de imagen y texto (pipeline `image-text-to-text`). Hadrian Labs no entrena el modelo desde cero: aplica una cuantización post-entrenamiento de tipo Trellis con Viterbi exacto sobre los expertos enrutados, optimizada específicamente para el ISA Blackwell (sm_120). Cada experto recibe una tasa de bits individual, lo que permite mantener la calidad en los expertos más sensibles y comprimir más los redundantes.

La compilación incluye soporte para grafos CUDA sin sincronizaciones (zero-doorbell), decodificación especulativa DFlash2 con parámetro `--spec 12` y visión dinámica (`--vision dynamic`), que no reserva pesos de visión permanentes en VRAM. El autor indica que la torre de visión está embebida en BF16 dentro del paquete. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto en cinco idiomas: inglés, chino, francés, alemán y japonés.
- Razonamiento científico de nivel experto, evaluado en GPQA Diamond.
- Generación de código con ejecución estricta (HumanEval, HumanEval+, MBPP+).
- Razonamiento matemático con evaluación de equivalencia simbólica (MATH-500).
- Comprensión de imagen y texto (entrada multimodal, pipeline `image-text-to-text`), con visión dinámica que evita reservar pesos de visión en VRAM.
- Modo de razonamiento explícito activable con etiquetas think, con mejora medida en IFEval y MMLU-Pro.
- Llamada a herramientas y salida estructurada JSON: 92,50 % en la evaluación de JSON y tool calling declarada por el autor.
- Recuperación en contexto largo, con 45/45 aciertos en la prueba NIAH multiclave hasta 134.220 tokens.
- Decodificación especulativa DFlash2 con `--spec 12` para acelerar la generación.

## Casos de uso

- Asistente de código en una sola GPU de consumo: el modelo alcanza 92,07 % en HumanEval y 87,20 % en HumanEval+ a 250,1 tok/s en code, lo que permite autocompletado y generación en tiempo real en un equipo con RTX 5060 Ti de 16 GB.
- Revisión de código en pipelines de CI/CD: el modelo genera y evalúa fragmentos con tool calling y salida JSON estructurada; su velocidad en JSON (291,2 tok/s) facilita la integración en automatizaciones.
- Agente de resolución con contexto largo: la ventana verificada de 134.220 tokens permite cargar repositorios completos, documentación extensa o tickets con historial largo sin perder coherencia.
- Atención al cliente automatizada: conversaciones multiturno con contexto prolongado, a 187,3 tok/s conversacionales y con soporte multilingüe en cinco idiomas.
- Análisis de documentos con imagen: la torre de visión embebida permite procesar capturas, diagramas, facturas o informes escaneados junto con texto en la misma pasada.
- Razonamiento científico y matemático para asistencia a investigadores: 69,19 % en GPQA Diamond y 82,20 % en MATH-500 permiten usarlo como borrador de hipótesis, verificación de derivaciones o resolución de problemas de nivel avanzado.
- Generación de texto de prosa a 128,6 tok/s para redacción y resumen de documentos con requisitos de instrucciones estrictas (79,67 % estricto y 84,66 % laxo en IFEval sin modo de razonamiento).
- Servidor local de inferencia para desarrolladores que quieren probar un MoE multimodal de 35B sin depender de la nube ni de memoria del sistema par Excellence.

## Benchmarks y rendimiento

Resultados declarados por el autor (verificación no confirmada, campo `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| WikiText-2 Raw (ctx=512) | Perplejidad | 7,6128 |
| GPQA Diamond | Accuracy (pass@1, thinking=off) | 69,19 % |
| HumanEval | pass@1 estricto (thinking=off) | 92,07 % |
| HumanEval+ | pass@1 EvalPlus estricto (thinking=off) | 87,20 % |
| MBPP+ | pass@1 EvalPlus estricto (thinking=off) | 77,78 % |
| MATH-500 | Accuracy (equivalencia SymPy, thinking=off) | 82,20 % |
| IFEval | Prompt-Level Strict (thinking=off) | 79,67 % |
| IFEval | Prompt-Level Loose (thinking=off) | 84,66 % |
| IFEval | Prompt-Level Strict (thinking=on) | 83,36 % |
| IFEval | Prompt-Level Loose (thinking=on) | 87,43 % |
| MMLU-Pro (estratificado, n=700) | Accuracy (thinking=on) | 83,14 % |

Otras métricas declaradas en la model card por el autor: 92,50 % en JSON y tool calling, 100 % (45/45) en NIAH multiclave hasta 134.220 tokens, y MMLU-Pro con intervalo de confianza al 95 % de [80,2 %, 85,7 %]. No hay comparación tabular con modelos externos publicada por el autor.

## Requisitos de hardware

- VRAM estimada: 27,38 GiB en el paquete `.aether` según el autor, con 11,78 GiB correspondientes a expertos enrutados; el conjunto cabe en una única GPU de 16 GB merced al uso de memoria unificada o a la gestión específica del runtime, según indica la ficha. No se publica el desglose exacto de memoria por componente.
- GPU recomendadas: RTX 5060 Ti 16 GB, RTX 5070 Ti y RTX 5080 (arquitectura Blackwell, `sm_120`); el cuantizador está optimizado para este ISA.
- Caben en GPU de consumo exclusivamente modelos Blackwell de 16 GB en una sola tarjeta; el autor advierte que la variante Aether completa (32,81 GiB) supera esa capacidad y derrama expertos a la memoria del sistema.
- Despliegue: librería `aether` (no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible). Opciones de runtime: `--spec 12` para decodificación especulativa DFlash2, `--vision dynamic` para visión y grafos CUDA sin sincronizaciones.
- Rendimiento declarado: 187,3 tok/s en conversación, 250,1 tok/s en código, 291,2 tok/s en JSON estructurado, 128,6 tok/s en prosa y 434,1 tok/s de mediana en HumanEval y HumanEval+; con thinking=on, 210,6 tok/s de mediana en decodificación. En 3.241 peticiones de evaluación no se registraron errores de servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Residencia en 16 GB |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Single-GPU-Aether (este) | 35B totales / 3B activos | 134K verificados | `.aether` (STQ-PAIR1 v8, 3,102 bpw) | Apache 2.0 | 100 % en VRAM, 0 % de derrame |
| Qwen4-35B-A3B-Aether | 35B totales / 3B activos | 134K verificados (según el autor) | `.aether` (4 bits completos) | Apache 2.0 | No cabe; 32,81 GiB |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Pesos originales del modelo base | Apache 2.0 | No cabe en 16 GB sin cuantizar |

En la comparación que hace el propio autor, esta versión supera o iguala a la Aether de 4 bits en 7 de 8 benchmarks con thinking=off: +0,50 pp en GPQA Diamond, +1,22 pp en HumanEval+, +1,59 pp en MBPP+, +1,48 y +2,04 pp en IFEval estricto y laxo, empate en HumanEval y en JSON y tool calling, y diferencia estadísticamente no significativa en MATH-500 (p=0,184); además queda por delante de la cuantización estándar NVFP4 de 4 bits (81,20 % en MATH-500) y de la GGUF Compact-IQ4 (80,80 % en MATH-500). No se dispone de comparación con modelos de terceros.

## Limitaciones y advertencias

- Todos los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index; la model card indica que los datos proceden del propio autor.
- El cuantizador está optimizado para Blackwell (`sm_120`); no hay información sobre su funcionamiento en GPUs Hopper, Ada o AMD.
- El formato `.aether` y la librería `aether` son propietarios de Hadrian Labs; no se documenta compatibilidad con ecosistemas habituales como GGUF, safetensors o vLLM.
- Los idiomas oficialmente soportados son inglés, chino, francés, alemán y japonés; no se declara español, lo que puede degradar la calidad en castellano.
- El tamaño de repo (57,9 GB) excede la capacidad de una GPU de 16 GB; la ficha del autor habla de 27,38 GiB para el conjunto, pero no se detalla el mecanismo de residencia ni de paginación, por lo que conviene validarlo antes de usar en producción.
- La variante de 4 bits completa y la base del modelo no tienen datos verificados de uso comercial más allá de la licencia Apache 2.0; al derivar de Qwen/Qwen4-35B-A3B conviene revisar también la licencia y condiciones del modelo base.
- Los porcentajes de acierto en tool calling, NIAH y MMLU-Pro estratificado no tienen número de muestra suficiente en la información disponible para reproducir la evaluación salvo en MMLU-Pro (n=700); la metodología de las demás no se detalla.
- No hay información sobre sesgos, tasa de alucinación ni evaluación de seguridad del modelo base en la documentación proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Single-GPU-Aether
- Variante de 4 bits completa: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Aether
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organización Hadrian Labs en GitHub: https://github.com/hadrian-labs
