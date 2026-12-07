# jamescaden/Kestrel

## Resumen

Kestrel es un ajuste fino (finetune) del modelo Qwen4-35B-A3B, desarrollado por el autor independiente DudZ. Se distribuye como un derivado con pesos cuantizados y empaquetados en un formato propietario denominado KZ22, junto con un runtime de inferencia para Windows x64 basado en una compilación modificada de llama.cpp (b13007). El modelo base es una arquitectura de mezcla de expertos (MoE) de Qwen, de la que hereda la estructura y el conocimiento general, sobre la que DudZ aplica adaptaciones en las proyecciones y una cuantización mixta.

El modelo resuelve el caso de uso de inferencia local de texto en GPUs de consumo bajo Windows, con un enfoque en arranque rápido y decodificación especulativa. La model card reporta velocidades de decodificación de en torno a 268-308 tokens por segundo en una RTX 5090, con buffers de pesos en GPU de 9,89 GiB. La versión publicada (2.2) cambia el formato de almacenamiento y carga de los pesos, aunque los metadatos internos siguen indicando 1.8.

Es relevante porque combina un modelo MoE de 35B parámetros totales con un formato de empaquetado y un runtime cerrados que no son compatibles con llama.cpp estándar, Ollama ni Transformers. Esto condiciona por completo su evaluación y despliegue: no es un artefacto portable, sino un paquete autocontenido para Windows y GPU NVIDIA concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) heredada de Qwen4-35B-A3B |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, según nombre del modelo base) |
| Longitud de contexto | 4.096 tokens (configuración por defecto del runtime) |
| Tipos de cuantizacion | Cuantización mixta propietaria, empaquetada en formato KZ22 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | KZ22 (propietario); no compatible con GGUF, safetensors ni Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos, según la nomenclatura del identificador. Kestrel conserva esa arquitectura y aplica adaptaciones en las proyecciones junto con una cuantización mixta realizada por DudZ. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible.

La innovación técnica destacable es el empaquetado KZ22 y el runtime asociado, que integra decodificación especulativa mediante un "draft head" incluido en el mismo archivo. El runtime es una compilación modificada de llama.cpp b13007 orientada al backend CUDA SM120a (RTX 5090). La model card indica que el encoder de compresión, el proyecto de entrenamiento y la clave de firma son privados, y que se usó ingeniería asistida por IA. No se especifica la composición del dataset de ajuste fino ni el proceso exacto de cuantización más allá de "cuantización mixta" y "adaptación de proyecciones".

## Capacidades

- Generación de texto en local, con decodificación especulativa para acelerar la inferencia.
- Razonamiento y matemáticas: la model card reporta resultados en GSM8K y en un subconjunto de MATH-500 con respuesta entera.
- Capacidad multilingüe: no disponible (los idiomas no están declarados).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: modo thinking, visión o audio no disponibles; la model card indica explícitamente que esta versión es solo texto y no incluye proyector de visión.
- Inferencia offline tras la configuración inicial, sin cuenta en la nube ni clave de API.

## Casos de uso

- Asistencia de escritorio offline en Windows: un desarrollador puede ejecutar el modelo en una RTX 5090 y mantener conversaciones de texto sin conexión tras la instalación, útil en entornos con requisitos de privacidad o sin red.
- Generación de código asistida en local: el modelo puede integrarse en un flujo de trabajo de escritorio para autocompletar y explicar fragmentos de código, revisando siempre la salida antes de ejecutarla, dado que la model card advierte de código defectuoso.
- Resolución de problemas matemáticos de nivel escolar y competición: los resultados reportados en GSM8K (95,1%) y MATH-500 (82,6%) lo hacen adecuado para tutoría o verificación de ejercicios, con validación humana.
- Prototipado rápido de aplicaciones de texto: al no requerir Python, cuenta en la nube ni clave de API, sirve para validar ideas de producto con un servidor local en loopback.
- Evaluación de modelos MoE en hardware de consumo: útil para investigadores que quieran medir el comportamiento de un MoE de 35B con cuantización agresiva en una única GPU consumer.
- Experimentación con decodificación especulativa: el paquete incluye un draft head y métricas de velocidad, lo que permite estudiar el compromiso entre latencia y calidad en inferencia local.
- Procesamiento de documentos de hasta 4.096 tokens: resumen y extracción de información en textos cortos o medianos, con la limitación de contexto indicada.

## Benchmarks y rendimiento

Los datos son autodeclarados por el autor y no constituyen una clasificación global. La model card advierte que el solapamiento con el entrenamiento es desconocido.

| Evaluación local | Correctas | Precisión |
|---|---:|---:|
| Preguntas de habilidades retenidas | 216 / 240 | 90,0% |
| Diagnóstico de taller | 167 / 200 | 83,5% |
| GSM8K (respuesta final estricta) | 1.254 / 1.319 | 95,1% |
| MATH-500 (subconjunto de respuesta entera) | 257 / 311 | 82,6% |

Rendimiento de inferencia en RTX 5090 (Windows 11 x64, SSD):

| Archivo | Tamaño | Arranque en caché | Decodificación corta | Decodificación larga |
|---|---:|---:|---:|---:|
| Fast | 13,673 GB | 2,42 s | 268,2 tok/s | 307,2 tok/s |
| Compact | 13,227 GB | 6,04 s | 266,2 tok/s | 308,5 tok/s |
| Kestrel 1.8 GGUF (referencia) | 13,843 GB | 3,16 s | 272,1 tok/s | 314,9 tok/s |

La model card también reporta que ambos archivos restauraron el mismo SHA-256 que el GGUF ya cuantizado de Kestrel 1.8 y coincidieron en la respuesta final y el estado de parada en 2.070 de 2.070 preguntas, incluidos los errores.

## Requisitos de hardware

- VRAM estimada: buffers de pesos en GPU de 9,89 GiB; el aumento muestreado de uso total de GPU fue de aproximadamente 10,77 GiB. Se recomienda dejar margen para Windows y otras aplicaciones.
- GPU recomendadas: RTX 5090 (probada, backend CUDA SM120a). Otras GPU, otros sistemas operativos e inferencia solo con CPU no están verificados.
- Cabe en GPU consumer: sí, al menos en RTX 5090 según las mediciones del autor; no hay datos para otras GPU consumer.
- Almacenamiento: unos 16 GB libres para un modelo, runtime y descargas de configuración; se recomienda SSD.
- Opciones de despliegue: exclusivamente el runtime incluido en Kestrel-Windows.zip y el formato KZ22. No es compatible con vLLM, llama.cpp estándar, Ollama, TGI ni Transformers; renombrar el archivo a GGUF no lo hace compatible.
- Latencia y throughput: arranque en caché de 2,42 s (Fast) y 6,04 s (Compact); decodificación de 266-308 tok/s en RTX 5090 según longitud.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kestrel (DudZ) | 35B totales / ~3B activos (MoE) | 4.096 tokens | GSM8K 95,1%; MATH-500 82,6% (autodeclarado) | Apache 2.0 | Solo Windows x64 + RTX 5090 vía runtime propietario |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos (MoE) | no disponible | no disponible | no disponible | Pesos estándar en Hugging Face |
| Kestrel 1.8 GGUF (referencia interna) | 35B totales / ~3B activos (MoE) | no disponible | 272,1 tok/s decodificación corta | Apache 2.0 (según derivado) | GGUF, según la model card |

No se dispone de datos de benchmarks del modelo base Qwen4-35B-A3B en la información proporcionada, por lo que no es posible una comparación cuantitativa directa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización previa fue con pérdida respecto a los pesos originales de Qwen; los resultados no garantizan retención perfecta de habilidades en todas las tareas.
- El modelo puede producir hechos incorrectos, código defectuoso, texto sesgado y explicaciones engañosas; la model card recomienda revisar respuestas importantes y el código generado antes de ejecutarlo.
- Contexto limitado a 4.096 tokens en la configuración por defecto y un solo slot de chat.
- Solo texto: no incluye proyector de visión ni capacidades de audio.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- Formato KZ22 propietario y runtime cerrado: no portable a llama.cpp estándar, Ollama, Transformers ni vLLM; el widget de inferencia alojado de Hugging Face no es compatible.
- Solo verificado en Windows 11 x64 con RTX 5090 (CUDA SM120a); otras GPU, sistemas operativos e inferencia solo con CPU no están verificados.
- El proyecto usa un certificado de firma autoemitido; la huella SHA-256 debe confirmarse de forma independiente antes de confiar en la firma.
- No hay certificación de seguridad independiente; se recomienda mantener el servidor local en loopback.
- Los benchmarks son autodeclarados, incluyen diagnósticos de desarrollo y el solapamiento con el entrenamiento es desconocido.
- La licencia declarada es Apache 2.0, pero el paquete incluye binarios de inferencia y avisos de terceros que conviene revisar antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamescaden/Kestrel
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime llama.cpp b13007: https://github.com/ggml-org/llama.cpp/tree/b13007
