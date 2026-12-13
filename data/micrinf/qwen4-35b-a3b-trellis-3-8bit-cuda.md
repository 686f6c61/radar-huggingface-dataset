# Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Cuda

## Resumen

Qwen4-35B-A3B-Trellis-3.8bit-Cuda es una cuantización del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de la familia Qwen4, publicada por el usuario Micrinf. La cuantización reduce los pesos de los expertos a una media de aproximadamente 3,8 bits mediante codificación trellis, escalonada por importancia según criterios de coreano, inglés y código, mientras que el resto de capas se mantienen en INT8. El objetivo es hacer viable la inferencia de un modelo MoE de 35 000 millones de parámetros en hardware modesto: desde 10 GB de VRAM en una RTX 30xx hasta memoria unificada en una NVIDIA Jetson Thor.

El paquete no es un modelo autónomo: requiere el motor propietario Micrinf v0.1.2 o superior sobre Linux y CUDA, que expone una API compatible con OpenAI y Anthropic. No funciona con vLLM, llama.cpp ni otras herramientas estándar. El modelo es exclusivamente de texto, con soporte declarado para coreano e inglés, y bloquea la generación de tokens en chino y japonés.

La relevancia de esta ficha radica en su enfoque de despliegue en el borde: demuestra que una cuantización agresiva (3,8 bits) puede mantener la calidad del original BF16 dentro del margen de error en tareas de conocimiento, matemáticas y código, a costa de atarse a un runtime concreto y de un ecosistema cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), según el modelo base Qwen4-35B-A3B |
| Parametros totales | 35 000 millones (35B), según el nombre del modelo base |
| Parametros activos | A3B (aproximadamente 3000 millones activos), según el nombre del modelo base |
| Longitud de contexto | Hasta 256K tokens en configuraciones residentes; 64K–128K en configuraciones con offload |
| Tipos de cuantizacion | Expertos en trellis de ~3,8 bits de media; resto de capas en INT8. Existen variantes 5.2bit y 6bit |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario del motor Micrinf (librería `trellis`); no compatible con safetensors, GGUF ni otros formatos estándar |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer MoE con 35 000 millones de parámetros totales y aproximadamente 3000 millones activos por token. La model card de esta cuantización no aporta detalles sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la ficha original de Qwen.

La innovación técnica de esta publicación es el esquema de cuantización: los pesos de los expertos se codifican con trellis a una media de ~3,8 bits, con asignación de bits escalonada según la importancia de cada peso para coreano, inglés y código. Las capas restantes se reducen a INT8. El motor Micrinf incorpora además offload automático de expertos (mantiene el almacén completo en RAM y sube a VRAM solo los expertos frecuentes), selección automática de longitud de contexto (64K, 128K o 256K) según la VRAM disponible y decodificación especulativa MTP (multi-token prediction) cuando hay memoria suficiente. El repositorio ocupa 43,5 GB.

## Capacidades

- Generación de texto en coreano e inglés, con bloqueo explícito de tokens en chino y japonés.
- Razonamiento con modo de pensamiento (thinking mode) activable o desactivable; la model card reporta mejoras notables en matemáticas y código al activarlo.
- Razonamiento matemático: GSM8K y MATH-500 evaluados con resultados próximos al modelo original.
- Generación y predicción de ejecución de código: evaluación CRUXEval-O con resultados equivalentes al BF16.
- Seguimiento de instrucciones (IFEval) con rendimiento prácticamente idéntico al original.
- Conocimiento general y profesional en inglés (MMLU-Pro) y coreano (KMMLU-Pro).
- API compatible con OpenAI y Anthropic a través del servidor `micrinf serve`, lo que facilita la integración con clientes existentes.
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistente de código en estación de trabajo con GPU de consumo: con 24 GB de VRAM el modelo cabe residente con 128K de contexto y MTP activo, permitiendo autocompletado y revisión de código en inglés sin depender de la nube.
- Procesamiento de documentación técnica en coreano: el modelo mantiene un 66,0 % en KMMLU-Pro (frente al 67,8 % del BF16), suficiente para resumen, extracción y clasificación de textos profesionales coreanos.
- Despliegue en el borde con NVIDIA Jetson Thor: con 128 GB de memoria unificada el modelo cabe completamente residente con 256K de contexto, habilitando asistentes locales en dispositivos sin conexión.
- Razonamiento matemático asistido: con el modo de pensamiento activado alcanza un 97,3 % en GSM8K y un 91,3 % en MATH-500, útil para tutoría o verificación de cálculos en pipelines internos.
- Predicción de resultados de ejecución de código (CRUXEval-O al 96,7 % con pensamiento): sirve para validar fragmentos de código en herramientas de análisis estático o CI, anticipando la salida antes de ejecutarla.
- Prototipado rápido con API compatible con OpenAI: al exponer endpoints compatibles, se puede sustituir un backend en la nube por este modelo local sin reescribir el cliente, útil para entornos con requisitos de privacidad.
- Evaluación de instrucciones en entornos controlados: IFEval estricto del 78,8 % permite usar el modelo para generar respuestas estructuradas y validar el cumplimiento de formatos en sistemas de extracción.

## Benchmarks y rendimiento

Datos publicados en la model card, comparando el original BF16 (vLLM) con esta cuantización 3.8bit bajo el mismo muestreo oficial de Qwen:

| Benchmark | Original BF16 | 3.8bit |
|---|---|---|
| KMMLU-Pro (coreano, 500 preguntas) | 67,8 % | 66,0 % |
| MMLU-Pro (inglés, 500 preguntas) | 81,2 % | 82,0 % |
| IFEval (strict / loose) | 79,0 / 81,7 % | 78,8 / 83,3 % |
| CRUXEval-O (temp 0) | 61,8 % | 63,3 % |

Con modo de pensamiento activado (75 preguntas × 4 repeticiones por ítem):

| Benchmark | Original BF16 | 3.8bit |
|---|---|---|
| GSM8K | 96,7 % | 97,3 % |
| MATH-500 | 90,7 % | 91,3 % |
| CRUXEval-O | 96,7 % | 96,7 % |
| MMLU-Pro | 83,0 % | 84,3 % |
| Media | 91,8 % | 92,4 % (diferencia +0,7 ± 1,1) |
| CRUXEval-O (hasta 32K tokens de pensamiento) | 93,0 % | 92,1 % (diferencia −0,9 ± 2,2) |

Métricas de divergencia respecto al original: KL de la distribución del siguiente token de 0,048 en coreano, 0,028 en inglés y 0,012 en código (12 documentos). Perplejidad en WikiText-2 (2K tokens × 16 tramos): 7,176 en BF16 frente a 7,218 en 3.8bit (+0,6 %), con una coincidencia del 91,5 % en el token más probable. En 45 preguntas que inducen caracteres chinos, la salida no contiene ningún carácter hanzi ni kana.

## Requisitos de hardware

- VRAM mínima: 6 GB con offload y 64K de contexto (32 GB de RAM); 10–12 GB con offload y 128K de contexto.
- Configuración residente (modelo completo en VRAM): a partir de 24 GB para 128K de contexto con MTP; 32 GB para 256K; 40 GB para 256K con holgura.
- GPU recomendadas: RTX 30xx o superior (los valores de 6, 8 y 10 GB están verificados en una RTX 3080); NVIDIA Jetson Thor con 128 GB de memoria unificada soporta el modelo completo residente con 256K y MTP.
- RAM necesaria en modo offload: 32 GB para la variante 3.8bit; las variantes 5.2bit y 6bit requieren 48 GB. El almacén de expertos ocupa 16,5 GB (3.8bit), 22,2 GB (5.2bit) y 25,4 GB (6bit).
- Opciones de despliegue: exclusivamente el motor Micrinf v0.1.2 o superior sobre Linux y CUDA, con `micrinf serve`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card remite a docs/cuda.md para datos de velocidad; no se proporcionan cifras concretas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | No disponible en la información | Apache 2.0 | Hugging Face, compatible con vLLM y otros runtimes estándar |
| Qwen4-35B-A3B-Trellis-3.8bit-Cuda (este) | 35B totales / 3B activos, cuantizado a ~3,8 bits | Hasta 256K según VRAM | Apache 2.0 | Solo motor Micrinf (Linux, CUDA) |
| Qwen4-35B-A3B-Trellis-5.2bit-Cuda | 35B totales / 3B activos | Hasta 256K según VRAM | Apache 2.0 | Solo motor Micrinf; mayor fidelidad (KL coreano 0,035, inglés 0,018, código 0,007) |
| Qwen4-35B-A3B-Trellis-6bit-Cuda | 35B totales / 3B activos | Hasta 256K según VRAM | Apache 2.0 | Solo motor Micrinf; KL coreano 0,034, inglés 0,018, código 0,008 |

No se dispone de datos de benchmarks de las variantes 5.2bit y 6bit en la información proporcionada, solo de sus métricas de divergencia KL.

## Limitaciones y advertencias

- Dependencia total del motor Micrinf: los pesos no se abren con vLLM, llama.cpp ni otras herramientas estándar, lo que limita la portabilidad y ata el despliegue a un proyecto mantenido por un único autor.
- Solo texto: no hay soporte de visión, audio ni otras modalidades.
- Solo coreano e inglés: los tokens en chino y japonés se bloquean en la salida, y no se declara soporte de español ni de otros idiomas.
- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantización; deben evaluarse empíricamente antes de usarlo en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización añade una divergencia medible (KL de hasta 0,048 en coreano) que puede afectar a tareas de alta precisión.
- La calidad se ha validado con muestras limitadas (500 preguntas en KMMLU-Pro y MMLU-Pro; 75 × 4 en los benchmarks con pensamiento); los intervalos de confianza reportados (±1,1 y ±2,2) implican que las diferencias individuales pueden no ser significativas.
- Los valores de VRAM para 16 GB y superiores se basan en las reglas de reparto del motor, no en mediciones directas, salvo los casos de 6, 8 y 10 GB verificados en RTX 3080.
- Si la GPU se usa también para mostrar pantalla, la VRAM disponible se reduce en consecuencia.
- La licencia Apache 2.0 del modelo base se mantiene, pero el uso comercial está condicionado por la disponibilidad y el soporte del motor Micrinf.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Cuda
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante para Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- Variante 5.2bit: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Cuda
- Variante 6bit: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-6bit-Cuda
- Repositorio del motor: https://github.com/Micrinf/micrinf
- Documentación CUDA: https://github.com/Micrinf/micrinf/blob/main/docs/cuda.md
- Perfil del autor: https://github.com/guswns531
