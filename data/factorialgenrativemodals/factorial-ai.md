# FactorialGenrativeModals/factorial-ai

## Resumen

Factorial AI es un modelo de lenguaje orientado a razonamiento local para programación, investigación web y diseño front-end, publicado por el usuario FactorialGenrativeModals en Hugging Face. No es un modelo entrenado desde cero: se trata de una conversión del modelo base Qwen/Qwen3-4B (Apache-2.0) a formato GGUF con cuantización q4_k_M, en la que la "identidad" del asistente se aplica mediante metadatos del GGUF y un system prompt fijo. La model card indica explícitamente que no hay QLoRA ni fine-tuning adicional sobre el base.

El modelo hereda por tanto la arquitectura y capacidades de Qwen3-4B: un transformer denso de 4.022.468.096 parámetros con modo de razonamiento nativo (trazas con etiquetas think), soporte de generación de código en Python, HTML, CSS y JavaScript, y capacidad de function calling. El autor lo empaqueta pensando en GPUs de 4 GB, citando como clase de prueba una Quadro P2000, y recomienda contextos de 1024–2048 tokens en ese hardware, muy por debajo del contexto nativo del modelo base.

Su relevancia es acotada: se trata de una distribución práctica (cuantizada, lista para llama.cpp, LM Studio y Bionic) de un modelo abierto ya existente, con un envoltorio de prompt específico para tareas de desarrollo front-end y razonamiento paso a paso. No aporta pesos nuevos ni mejoras de rendimiento verificables, y el repositorio tiene una tracción muy baja (258 descargas, 2 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B); no se detalla en la model card |
| Parametros totales | 4.022.468.096 (~4,02 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Nativa de Qwen3-4B (no especificada en la ficha); recomendada 1024–2048 en GPU de 4 GB |
| Tipos de cuantizacion | q4_k_M (~2,3 GB); el repo GGUF tiene 3,4 GB en total |
| Idiomas soportados | No disponible (la model card no los enumera) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería gguf); fichero `factorial-ai-reasoning-q4_k_M.gguf` |

## Arquitectura y entrenamiento

El modelo no define una arquitectura propia: es una conversión del checkpoint preentrenado Qwen/Qwen3-4B, un transformer denso de unos 4.000 millones de parámetros. La model card describe el proceso como "QLoRA-free conversion of the pretrained base", es decir, sin adaptación por LoRA ni ajuste adicional; la personalidad de "Factorial AI" se inyecta a través de los metadatos del GGUF y de un system prompt que el usuario debe aplicar. No se publican detalles sobre tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO propias, porque no las hay: todo eso corresponde al modelo base y no se reproduce en esta ficha.

La innovación técnica real es el empaquetado: cuantización q4_k_M para caber en GPUs de 4 GB, conservación del modo de razonamiento nativo de Qwen3 (trazas con etiquetas think que el autor recomienda no desactivar) y ajustes de despliegue documentados para hardware Pascal (Flash Attention desactivado, caché KV en f16, offload de las 36 capas). No hay decodificación especulativa, atención lineal ni mecanismos híbridos propios.

## Capacidades

- Generación de texto conversacional con razonamiento paso a paso en etiquetas think.
- Generación y explicación de código en Python, HTML, CSS y JavaScript.
- Depuración de código y explicación de errores.
- Diseño web 3D y con efectos de scroll (tag `3d-web`).
- Function calling / tool calling: invocación de herramientas para inspeccionar ficheros, ejecutar comandos y buscar en la web.
- Razonamiento multi-paso orientado a agentes locales.
- Capacidades multilingües: no documentadas en la model card; dependen del modelo base.
- Modo de razonamiento nativo (no desactivable según el autor).

## Casos de uso

- Asistente de programación en local: con q4_k_M (~2,3 GB) puede ejecutarse en una GPU de 4 GB y usarse como autocompletado y explicación de código Python/JS sin enviar datos a la nube, lo que encaja en entornos con requisitos de privacidad.
- Generación de componentes front-end: el prompt de sistema está afinado para producir HTML, CSS y JavaScript ejecutables con explicación breve, útil para prototipado rápido de interfaces.
- Diseño web 3D y basado en scroll: el tag `3d-web` y el prompt indican soporte para efectos de scroll y escenas 3D, adecuado para maquetas interactivas.
- Agente local con acceso a herramientas: mediante function calling puede inspeccionar ficheros del proyecto, ejecutar comandos y buscar en la web, integrándose en un bucle de agente sobre llama.cpp o LM Studio.
- Depuración asistida: el modelo explica trazas de error y propone correcciones paso a paso, aprovechando el modo de razonamiento nativo.
- Investigación web asistida: combinado con una herramienta de búsqueda, puede resumir y contrastar documentación técnica dentro de su ventana de contexto (1024–2048 tokens en hardware de 4 GB, lo que limita la cantidad de fuentes simultáneas).
- Despliegue en estaciones de trabajo modestas: al caber en una Quadro P2000, sirve para entornos de oficina o laboratorio sin GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una estimación de throughput: aproximadamente 12–25 tokens por segundo con el modelo de 4B en q4 sobre una Quadro P2000, con contexto de 2048 y todas las capas en GPU.

## Requisitos de hardware

- VRAM estimada: ~2,3 GB para los pesos q4_k_M; en la práctica 4 GB con contexto de 1024–2048 y caché KV en f16.
- GPU recomendadas por el autor: Quadro P2000 (clase de 4 GB, probada). No se documentan pruebas en otras GPUs.
- GPU de consumo: cabe en tarjetas de 4 GB o más (GTX 1050 Ti/1650, RTX 3050 y superiores); en 8 GB o más se puede ampliar el contexto y usar caché KV de mayor precisión.
- Opciones de despliegue: llama.cpp, LM Studio y Bionic, según la model card. vLLM y TGI no se mencionan y no está garantizado su soporte para este GGUF.
- Ajustes recomendados en Pascal: Flash Attention OFF, caché KV f16, offload de las 36 capas, un solo modelo cargado a la vez.
- Latencia/throughput: ~12–25 tok/s en Quadro P2000 con q4; no hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Factorial AI | ~4,02 B | Nativo de Qwen3-4B; recomendado 1024–2048 en 4 GB | Apache-2.0 | GGUF q4_k_M | Conversion sin fine-tuning; identidad via prompt |
| Qwen/Qwen3-4B | ~4,02 B | Contexto nativo de Qwen3-4B | Apache-2.0 | Safetensors, GGUF | Modelo base original; mismas capacidades sin envoltorio |
| Qwen2.5-Coder-3B | ~3 B | No disponible en esta ficha | Apache-2.0 | Safetensors, GGUF | Alternativa orientada a código de tamano similar |
| Llama 3.2 3B Instruct | ~3 B | No disponible en esta ficha | Llama 3.2 Community License | Safetensors, GGUF | Alternativa generalista de 3B con licencia no Apache |

La comparación con Qwen3-4B es la más directa: Factorial AI no añade parámetros ni entrenamiento, por lo que su rendimiento debería ser equivalente al del base en igual cuantización, con la diferencia del system prompt y del empaquetado. Frente a alternativas de código de 3B, la ventaja principal es la licencia Apache-2.0 y el modo de razonamiento nativo.

## Limitaciones y advertencias

- No es un modelo nuevo: es una conversión GGUF de Qwen3-4B sin fine-tuning; cualquier mejora frente al base proviene del prompt, no de los pesos.
- La "identidad" del asistente depende de aplicar el system prompt; sin él, el modelo se comportará como Qwen3-4B genérico.
- Contexto práctico muy limitado en hardware de 4 GB (1024–2048 tokens), insuficiente para repositorios grandes o conversaciones largas.
- Riesgo de alucinación inherente a un modelo de 4B, especialmente en APIs recientes, librerías poco comunes y datos posteriores a su entrenamiento.
- Sesgos: no documentados por el autor; hereda los del modelo base, que tampoco se detallan aquí.
- Idiomas: no se enumeran; el soporte multilingüe no está garantizado más allá de lo que ofrezca Qwen3-4B.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia del modelo base y de las herramientas invocadas.
- Tracción muy baja (258 descargas, 2 likes): no hay validación comunitaria ni reportes independientes de calidad.
- El modo de razonamiento no debe desactivarse según el autor; hacerlo puede degradar la calidad de las respuestas.
- En GPUs Pascal hay que desactivar Flash Attention y usar caché KV f16; configuraciones distintas pueden producir inestabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FactorialGenrativeModals/factorial-ai
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai/
- Bionic: no se ha encontrado enlace verificado en la información disponible.
