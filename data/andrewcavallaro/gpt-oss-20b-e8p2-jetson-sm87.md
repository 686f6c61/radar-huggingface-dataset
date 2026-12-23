# andrewcavallaro/gpt-oss-20b-e8p2-jetson-sm87

## Resumen

`andrewcavallaro/gpt-oss-20b-e8p2-jetson-sm87` es una exportación mixta de precisión del modelo `openai/gpt-oss-20b` de OpenAI, empaquetada junto con un motor de inferencia propio en C++20 y CUDA para la arquitectura `sm_87` de las placas NVIDIA Jetson Orin Nano Super. El objetivo es permitir la ejecución local de un modelo MoE de 20 000 millones de parámetros en un dispositivo con 8 GB de memoria unificada LPDDR5, algo inviable con los pesos nativos MXFP4 y sin tensor cores FP4.

Para conseguirlo, el autor comprime los bloques MoE de 32 expertos a aproximadamente 2 bits por peso mediante cuantización vectorial en retícula E8 (`E8P12`) con procesado de incoherencia Hadamard/Kronecker (`H64 ⊗ Q45`), mientras mantiene las proyecciones de atención en INT8 y el `lm_head` en INT4. El resultado son ficheros de pesos de 6,38 GB (5,39 GiB de núcleo más embeddings) y un motor que no depende de PyTorch ni TensorRT, solo de CUDA y una librería compartida invocada mediante `ctypes` desde Python.

Es relevante porque demuestra una vía práctica de llevar modelos MoE grandes a hardware de borde con presupuesto de memoria muy ajustado, aunque con un compromiso claro: se preserva la fluidez, el formato de chat y la estructura de tool calling, pero se degrada el recuerdo paramétrico de hechos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `openai/gpt-oss-20b`): 24 capas, 32 expertos por capa, enrutamiento top-4 |
| Parametros totales | 20B (heredados del modelo base; el autor no publica desglose propio) |
| Parametros activos | no disponible (top-4 de 32 expertos por capa; el autor no indica cifra exacta) |
| Longitud de contexto | 4.096 tokens por defecto en el cliente y servidor incluidos, incluyendo tokens generados |
| Tipos de cuantizacion | Expertos MoE: E8P12 (2 bits/peso) con transformadas H64 ⊗ Q45 y balanceo SU/SV. Atención: INT8 simétrico por fila de salida. Embeddings: INT8 en grupos de 64, mapeados en memoria. Output `lm_head`: INT4 asimétrico en grupos de 64 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato binario propio del motor (`export/gpt-oss-20b-d3-sm87/`), no safetensors ni GGUF; incluye `SHA256SUMS.txt` para verificación |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del `openai/gpt-oss-20b` de OpenAI: un transformer con mezcla de expertos de 24 capas, 32 expertos por capa y enrutamiento top-4, con `hidden_size = 2880` e `intermediate_size = 2880`. No se publican datos sobre el entrenamiento del modelo base en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO): todo ello corresponde a OpenAI y queda fuera de esta ficha.

La innovación técnica de esta exportación está en la cuantización. Como 2880 no es potencia de dos, el autor factoriza `2880 = 64 × 45` y aplica una transformada Walsh-Hadamard rápida de 64 puntos (`H64`) combinada de forma Kronecker con una matriz ortogonal de 45×45 (`Q45`), siguiendo el enfoque de incoherencia de QuIP#, para repartir uniformemente la energía de los valores atípicos antes de cuantizar. Después agrupa los pesos de 8 en 8 y los mapea sobre la retícula E8 (el empaquetamiento de esferas más denso en ℝ⁸), codificados en palabras de 16 bits (`E8P12`, 2 bits por peso). Las proyecciones `gate` y `up` de cada experto se cuantizan por separado en lugar de fusionarse, para preservar la fidelidad del gating SwiGLU. El núcleo se carga en 25 asignaciones CUDA alineadas a 128 bytes (1 bloque global y 24 bloques por capa de unos 227 MB) para evitar fallos de asignación contigua en memoria unificada.

## Capacidades

- Generación de texto en inglés con formato Harmony (el cliente Python requiere `openai-harmony==0.0.8` para la codificación).
- Conversación multiturno y mantenimiento de estructura de tool calling y function calling, según indica el autor.
- Razonamiento y uso de herramientas en flujos agénticos, siempre que los hechos exactos provengan del contexto (RAG o herramientas) y no de la memoria paramétrica.
- Capacidad multilingüe limitada: la model card solo declara inglés.
- Inferencia local sin PyTorch ni TensorRT, mediante librería compartida `libgptoss_sm87.so` y servidor HTTP local incluido.
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido con etiquetas think en la información disponible.

## Casos de uso

- Asistente conversacional en el propio dispositivo Jetson: el cliente de chat y el servidor HTTP incluidos permiten desplegar un asistente local en inglés con 4.096 tokens de contexto, sin depender de la nube y sin PyTorch ni TensorRT.
- Automatización agéntica con tool calling en robótica de borde: el modelo conserva la estructura de llamadas a herramientas, por lo que puede orquestar funciones locales (sensores, actuadores, scripts) en un Orin Nano Super donde no caben modelos MoE de 20B en precisión nativa.
- RAG sobre documentación técnica embebida: dado que el autor recomienda explícitamente flujos con base documental por la degradación del recuerdo paramétrico, encaja en asistentes que responden consultas de manuales o runbooks recuperados por búsqueda vectorial.
- Clasificación y enrutamiento de tickets o consultas en inglés: con temperatura baja (`0.15–0.3`, `top_p 0.85`) el modelo produce salidas técnicas más estrictas, adecuadas para etiquetado y extracción estructurada.
- Prototipado de pipelines de CI/CD para modelos de borde: el repositorio incluye herramientas de verificación y sumas SHA256, útil para validar exportaciones y medir rendimiento antes de integrar el motor en un producto.
- Evaluación comparativa de cuantización extrema: sirve como banco de pruebas para medir el impacto de 2 bits E8P12 frente a MXFP4 en tareas de formato, tool calling y recuperación factual en hardware `sm_87`.
- Generación de resúmenes y borradores en inglés en entornos sin conectividad: al ejecutarse íntegramente en local con 8 GB de memoria unificada, es apto para escenarios aislados de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es la velocidad de decodificación: aproximadamente 20,25 tokens por segundo con 64 tokens de contexto, limitada por el desempeño de los kernels MoE E8P12 (unos 18,6 GB/s efectivos frente a un techo medido de LPDDR5 de unos 92,9 GB/s).

## Requisitos de hardware

- VRAM/memoria: presupuesto práctico de 6,50 GiB en Jetson Orin Nano Super (8 GB de LPDDR5 unificada). Los ficheros de núcleo y embeddings suman 6.382.897.024 bytes (unos 5,94 GiB); el núcleo son 5,39 GiB cargados en 25 asignaciones CUDA.
- GPU objetivo: NVIDIA Jetson Orin Nano Super con arquitectura Ampere `sm_87`, sin tensor cores FP4 nativos.
- No cabe en GPU de consumo convencional en este formato: los pesos están en un formato binario propio para `sm_87` y no son compatibles con llama.cpp, Ollama, vLLM ni TGI.
- Despliegue: motor propio en C++20 y CUDA con CMake 3.24 o superior, compilador C++20, cabeceras de OpenSSL, JSON-C y Python 3. Un solo proceso de modelo a la vez en la placa de 8 GB.
- Latencia y throughput: unos 20,25 tok/s en decodificación con contexto de 64; el autor señala margen de mejora mediante kernels fusionados `gate+up+SwiGLU`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `andrewcavallaro/gpt-oss-20b-e8p2-jetson-sm87` | 20B MoE (top-4 de 32 expertos) | 4.096 tokens (por defecto en el cliente) | Binario propio para `sm_87` | Apache 2.0 | 0 descargas, 1 like en Hugging Face |
| `openai/gpt-oss-20b` | 20B MoE | no disponible en esta ficha | MXFP4 nativo, safetensors | Apache 2.0 | Modelo base oficial de OpenAI |
| `andrewcavallaro/gpt-oss-20b-d3-sm87` | 20B MoE (misma familia de cuantización) | no disponible | Binario propio | Apache 2.0 | Referenciado como exportación previa en el propio repositorio |
| Alternativas GGUF de 20B para borde | no disponible | no disponible | GGUF | variable | no disponible en la información proporcionada |

## Limitaciones y advertencias

- La compresión a 2 bits E8P12 degrada el recuerdo paramétrico: trivia oscura, flags exactos de línea de comandos y comparaciones numéricas. El autor recomienda explícitamente flujos con herramientas o RAG para hechos exactos.
- Ajustes de muestreo: los valores por defecto de OpenAI (`temperature=1.0`, `top_p=1.0`) generan ruido de cola con un vocabulario de 201.088 tokens a 2 bits. Se recomienda `--temperature 0.5 --top-p 0.9 --repeat-penalty 1.05`, o `--temperature 0.15–0.3 --top-p 0.85` para salida técnica estricta.
- Solo inglés: la model card declara únicamente `en`.
- Contexto limitado a 4.096 tokens por defecto en el cliente y servidor incluidos.
- Compatibilidad restringida: el formato binario propio y los kernels `sm_87` impiden usar vLLM, llama.cpp, Ollama o TGI; el despliegue exige compilar el motor con CUDA dirigido a `sm_87`.
- Ejecución secuencial: hay que cerrar el cliente de chat antes de arrancar el servidor y ejecutar un solo proceso de modelo a la vez en la placa de 8 GB.
- Riesgo de alucinación incrementado en datos factuales aislados por la cuantización de 2 bits, aunque se preserva la fluidez y el formato.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el formato de chat Harmony tienen sus propias condiciones que conviene revisar.
- Repositorio con 0 descargas y 1 like: no hay evidencia pública de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/andrewcavallaro/gpt-oss-20b-e8p2-jetson-sm87
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Documentación del formato binario: `docs/jetson_sm87_format.md` (dentro del repositorio)
- API C del motor: `engine/gptoss_c_api.h` (dentro del repositorio)
