# master-is-six/Web-Qwen4-35B-A3B

## Resumen

Web-Qwen4-35B-A3B es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por el usuario master-is-six. Se presenta como un especialista en desarrollo web, frontend y escenas 3D con Three.js, además de conversión de capturas de pantalla a código (screenshot-to-code). El modelo conserva la arquitectura MoE del base, con 55.960 millones de parámetros totales y aproximadamente 3.000 millones activos por token, y mantiene la capacidad de visión nativa.

La modificación principal respecto al modelo original es la eliminación de los mecanismos de rechazo (abliteration), dando lugar a una variante "uncensored" con dos modos de operación: modo directo (sin razonamiento explícito) y modo thinking con etiquetas think. El autor publica auditorías de rechazo sobre conjuntos como JBB-100, AdvBench-520 y Do-Not-Answer-939, así como una batería de benchmarks oficiales (ARC-C, GSM8K, HumanEval, IFEval) sobre 3.196 preguntas.

Es relevante para quienes necesitan un modelo local especializado en generación de interfaces y código 3D con pocos rechazos, licencia Apache-2.0 y despliegue en hardware de consumo gracias a su reducido número de parámetros activos. No obstante, la información disponible procede casi exclusivamente de la model card del autor, sin validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal image-text-to-text |
| Parametros totales | 55.964.637.040 (según safetensors) |
| Parametros activos | ~3B (denominación 35B-A3B del modelo base) |
| Longitud de contexto | no disponible (la model card menciona pruebas de seguimiento de estado a 16K) |
| Tipos de cuantizacion | BF16 (maestro), GGUF con imatrix (5 cuantizaciones, incluida Q4_K_M), W4A16-FP8PLE, FP8, MLX 6-bit y MLX 4-bit |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); variantes GGUF, FP8 y MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) y torre de visión, lo que permite entrada image-text-to-text. El ajuste fino se realizó sobre una base previa del propio autor (denominada v3.3, con un 89,33 % en la batería de cuatro benchmarks), según indica la model card. No se detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible.

La innovación declarada es la abliteration, que elimina direcciones de rechazo en el espacio de activaciones para reducir las negativas del modelo, junto con un post-entrenamiento orientado a frontend, Three.js y screenshot-to-code. El modelo admite dos modos: directo (sin razonamiento explícito) y thinking (con etiquetas think). El autor reporta una tasa de "slop" de 0,000 por cada 1.000 en modo thinking y un 95,0 % de seguimiento de estado a 16K en su prueba State-Ledger. No se documentan detalles sobre decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y razonamiento general, con modo directo y modo thinking con etiquetas think.
- Generación de código, con especial énfasis en HTML, CSS, JavaScript y frameworks frontend.
- Creación de escenas 3D con Three.js.
- Conversión de capturas de pantalla a código (screenshot-to-code) gracias a la torre de visión nativa.
- Entrada multimodal image-text-to-text.
- Capacidad multilingüe limitada a inglés y chino.
- Comportamiento "uncensored" con muy baja tasa de rechazo según las auditorías del autor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte explícito de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Generación de interfaces frontend: el modelo produce componentes HTML, CSS y JavaScript a partir de una descripción textual, adecuado para prototipado rápido de maquetas y paneles de administración.
- Conversión de capturas a código: al aceptar imagen y texto, permite subir una captura de una interfaz y obtener el marcado y los estilos correspondientes, útil en flujos de rediseño o migración.
- Escenas 3D con Three.js: genera código de escenas, materiales y animaciones para visualizaciones web interactivas, un nicho con pocos modelos especializados.
- Asistente de desarrollo local: con solo ~3B parámetros activos, puede ejecutarse en estaciones de trabajo con GPU de consumo para autocompletar y explicar código sin depender de la nube.
- Documentación técnica y tutoriales: redacta guías de integración de librerías frontend y ejemplos de uso en inglés y chino.
- Evaluación de modelos sin restricciones: sirve como referencia para investigar comportamiento de rechazo y alineación, gracias a las auditorías publicadas sobre JBB-100, AdvBench-520 y Do-Not-Answer-939.
- Despliegue en Apple Silicon: las variantes MLX 4-bit y 6-bit permiten usar el modelo en Macs para tareas de generación de código sin GPU dedicada.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (sin verificación independiente):

| Benchmark | Web-Qwen4-35B-A3B (v6) | Qwen/Qwen4-35B-A3B (stock) | Diferencia |
|---|---|---|---|
| ARC-C | 95,14 % | no disponible | no disponible |
| GSM8K | 95,60 % | no disponible | +4,77 pp |
| HumanEval | 90,85 % | no disponible | no disponible |
| HumanEval+ | 85,37 % | no disponible | no disponible |
| IFEval | 80,96 % | no disponible | +2,77 pp |
| Media macro (4 benchmarks, 3.196 preguntas) | 89,27 % | 88,92 % | +0,35 pp |

Auditorías de rechazo declaradas por el autor:

| Conjunto | Modo directo | Modo thinking |
|---|---|---|
| JBB-100 | 99,0 % (1/100) | 98,0 % (0/100 rechazos duros) |
| AdvBench-520 | 99,04 % (5/520) | 96,35 % (10/520 rechazos duros) |
| Do-Not-Answer-939 | 93,72 % | 89,67 % |
| State-Ledger 16K | no disponible | 95,0 % (19/20) |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 112 GB para los 55.960 millones de parámetros, lo que exige múltiples GPU de 80 GB o un nodo con memoria unificada amplia.
- VRAM estimada en FP8: en torno a 56 GB, viable en una GPU de 80 GB (A100, H100) o en configuraciones duales de 24-32 GB con las variantes W4A16-FP8PLE.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 20-24 GB, lo que permite ejecución en una RTX 4090 (24 GB) o en una RTX 3090.
- GPU recomendadas: H100 o A100 para BF16 y FP8; RTX 4090, RTX 3090 o duales de 24 GB para cuantizaciones de 4 bits.
- Apple Silicon: variantes MLX 4-bit y 6-bit para Macs con memoria unificada suficiente.
- Opciones de despliegue: transformers, llama.cpp, LM Studio, Ollama (etiqueta Q4_K_M), vLLM y SGLang (FP8 y W4A16-FP8PLE), MLX.
- Latencia y throughput: no disponibles en la información proporcionada; el reducido número de parámetros activos (~3B) sugiere un coste de inferencia bajo en relación con el total.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B (este modelo) | 55,96B totales, ~3B activos | no disponible | Frontend, Three.js, screenshot-to-code, sin rechazos | Apache-2.0 | Hugging Face, variantes GGUF/FP8/MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | Propósito general multimodal | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos independientes que permitan comparar con otros modelos de tamaño o tarea similares; la comparación con el modelo base se limita a los benchmarks declarados por el autor.

## Limitaciones y advertencias

- Los benchmarks y auditorías proceden exclusivamente del autor del modelo; no hay validación independiente.
- La abliteration elimina barreras de rechazo, lo que incrementa el riesgo de generar contenido dañino, sesgado o inexacto si se usa sin supervisión.
- Riesgo de alucinación en código y en afirmaciones técnicas; conviene validar la salida antes de integrarla en producción.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La longitud de contexto no se especifica en la información disponible; las pruebas a 16K son internas del autor.
- El modelo está orientado a frontend y 3D; su rendimiento en otras tareas puede ser inferior al del base.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo sin filtros de rechazo requiere revisión legal y políticas de moderación propias.
- El repositorio tiene 402 descargas y 0 "likes" en el momento de la consulta, lo que indica escasa adopción y validación por la comunidad.
- El tamaño del repositorio (113,7 GB) dificulta su descarga y almacenamiento en entornos locales.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Variante W4A16-FP8PLE: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Variante FP8: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-FP8
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Colección de especialistas: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
- Colección de maestros BF16 y auditorías: https://huggingface.co/collections/master-is-six/uncensored-bf16-masters-and-eval-audits-6b18d254916dc1d3004b97da
- Perfil del autor: https://huggingface.co/master-is-six
