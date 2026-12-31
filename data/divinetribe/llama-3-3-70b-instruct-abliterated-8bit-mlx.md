# divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx

## Resumen

Llama-3.3-70B-Instruct-abliterated-8bit-mlx es una cuantización en 8 bits del modelo huihui-ai/Llama-3.3-70B-Instruct-abliterated, publicada por el usuario divinetribe y empaquetada en el formato MLX para ejecución local en hardware Apple Silicon. El modelo original deriva de Llama 3.3 70B Instruct de Meta, al que se le ha aplicado la técnica de "abliteración" (eliminación de direcciones de rechazo en los pesos), lo que elimina buena parte de las barreras de rechazo del modelo Instruct original. Esta versión añade una cuantización a 8 bits y el formato MLX, orientado a MacBooks y equipos con chip Apple serie M.

Resuelve un caso de uso muy concreto: ejecutar un modelo de 70B parámetros sin censura editorial en una máquina Apple Silicon, sin necesidad de GPUs NVIDIA ni de infraestructura en la nube. El repo ocupa 75 GB, coherente con un 70B en 8 bits más ficheros auxiliares, y está disponible bajo licencia Llama 3.3 Community License. Es relevante ahora porque demuestra que modelos de 70B cuantizados en 8 bits son viables en equipos de escritorio de gama alta con memoria unificada de 96 GB o más, y porque el ecosistema MLX (mlx-lm) ha madurado lo suficiente como para soportar modelos de este tamaño de forma nativa.

La ficha describe la versión cuantizada y su linaje; los datos de arquitectura y entrenamiento corresponden al modelo base Llama 3.3 70B de Meta, ya que el repo no aporta detalles adicionales sobre el proceso de abliteración ni de cuantización más allá de lo indicado en los tags.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.3, segun el modelo base) |
| Parametros totales | 70B (segun el nombre y el modelo base; recuento no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8-bit (MLX), segun el nombre del repo |
| Idiomas soportados | en, fr, it, pt, hi, es, th, de |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | safetensors para MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es Llama 3.3 70B Instruct de Meta, un transformer decoder-only denso de 70.000 millones de parámetros con atención por grupos (GQA) y una ventana de contexto que la documentación de Meta sitúa en 128.000 tokens (dato no incluido en la información proporcionada en este repo, por lo que no se afirma como verificado aquí). Sobre ese modelo, huihui-ai aplicó abliteración, una técnica que identifica la dirección de activación asociada al comportamiento de rechazo y la proyecta fuera de los pesos, reduciendo la tendencia del modelo a negarse a responder. Posteriormente, divinetribe cuantizó los pesos a 8 bits y los convirtió al formato MLX para su uso con mlx-lm en Apple Silicon.

El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos pertenecen al modelo Instruct original de Meta y no se reproducen en la model card de esta cuantización. Tampoco se detalla el método exacto de cuantización (por ejemplo, si es group-wise, con qué tamaño de grupo o si se calibró con un dataset concreto). Lo que sí queda claro por los tags es que se trata de una cuantización de 8 bits pensada para ejecución on-device en MacBooks con Apple Silicon, con el objetivo de reducir el espacio en memoria y hacer viable un 70B en un equipo de escritorio.

## Capacidades

- Generación de texto y conversación multi-turno en modo instruct.
- Razonamiento, matemáticas y generación de código heredados del modelo base Llama 3.3 70B Instruct.
- Multilingüe: inglés, francés, italiano, portugués, hindi, español, tailandés y alemán (según los idiomas declarados en la card).
- Comportamiento "uncensored": la abliteración reduce los rechazos del modelo Instruct original, lo que permite respuestas más directas ante temáticas que el modelo base suele declinar.
- Ejecución local en Apple Silicon mediante mlx-lm, sin dependencia de CUDA ni de servicios en la nube.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (se heredaría del modelo base, pero el repo no lo documenta).
- Capacidades de visión, audio o modo "thinking": no disponibles; el pipeline es text-generation.

## Casos de uso

- Investigación de seguridad y red-teaming de modelos: el modelo permite estudiar comportamientos que el Instruct original bloquea, útil para analizar sesgos, jailbreaks y dinámicas de rechazo en un entorno local y controlado.
- Evaluación de cuantización en Apple Silicon: sirve para medir la degradación de calidad de un 70B al pasar a 8 bits MLX frente al modelo original, con benchmarks propios en tareas de generación y razonamiento.
- Generación de texto creativo sin filtros editoriales: escritura de ficción, guiones o contenido que el modelo base rechazaría por sus políticas de seguridad, ejecutado íntegramente en local.
- Desarrollo y prueba de pipelines de agentes en Mac: con 70B de capacidad y ejecución on-device, se pueden prototipar flujos multi-paso y de tool calling sin coste de API ni envío de datos a terceros.
- Procesamiento de documentos confidenciales: al ejecutarse en local, el modelo puede resumir, extraer y transformar texto sensible sin que los datos salgan del equipo.
- Asistencia de código en local: generación y revisión de código en un entorno de desarrollo con memoria unificada amplia, útil para equipos que no pueden usar GPUs dedicadas.
- Traducción y generación multilingüe: cubre los ocho idiomas declarados, con especial utilidad para español, francés, italiano y portugués en contextos europeos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 75 GB en disco; un 70B en 8 bits requiere aproximadamente 70-75 GB de memoria para cargar los pesos, más overhead de contexto y KV cache. No hay estimaciones oficiales en la información proporcionada.
- GPU recomendadas: hardware Apple Silicon con memoria unificada amplia (Mac Studio o MacBook Pro con 96 GB o más) para cargar el modelo completo. No es compatible de forma nativa con GPUs NVIDIA al estar en formato MLX.
- ¿Cabe en consumer GPU? En GPUs NVIDIA de consumo, no en formato MLX; en Apple Silicon de gama alta (memoria unificada de 96 GB o superior), sí es viable.
- Opciones de despliegue: mlx-lm (librería declarada en el repo). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este formato en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx (este) | 70B | no disponible | MLX 8-bit | llama3.3 | Hugging Face, 3686 descargas |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated (base) | 70B | no disponible | safetensors (sin cuantizar) | llama3.3 | Hugging Face |
| Llama 3.3 70B Instruct (Meta) | 70B | 128K (según documentación de Meta) | safetensors, GGUF (comunidad) | llama3.3 | Hugging Face, llama.com |
| Otras cuantizaciones MLX de 70B (comunidad) | 70B | no disponible | MLX 4/6/8-bit | llama3.3 | Hugging Face |

La comparativa se limita a lo verificable: el modelo base sin cuantizar y el Instruct original. No se dispone de datos de benchmarks para comparar rendimiento numérico entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina direcciones de rechazo, lo que puede degradar la calidad general del modelo y aumentar la probabilidad de respuestas problemáticas o inseguras. No se han publicado evaluaciones que cuantifiquen esa degradación.
- Riesgo de alucinación: como cualquier Llama 3.3 70B, el modelo puede inventar datos; la cuantización a 8 bits puede acentuar ligeramente este efecto.
- Restricciones de licencia: Llama 3.3 Community License exige mostrar "Built with Llama" en productos y documentación, incluir "Llama" al inicio del nombre de modelos derivados, y solicitar licencia a Meta si el producto supera 700 millones de usuarios mensuales activos. El uso debe cumplir la Acceptable Use Policy de Meta.
- El modelo está en formato MLX, por lo que no se ejecuta directamente en GPUs NVIDIA sin reconversión.
- El repositorio tiene 75 GB; la descarga y el almacenamiento requieren espacio considerable.
- No se documentan parámetros de cuantización (tamaño de grupo, calibración), lo que dificulta reproducir o auditar la pérdida de calidad.
- El alcance del recuento de parámetros no está verificado en el repo; los 70B provienen del nombre y del modelo base.
- Idiomas: aunque se declaran ocho, el rendimiento en tailandés o hindi puede ser inferior al de inglés; no hay datos de evaluación por idioma en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx
- Modelo base abliterado: https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Documentación de Llama: https://www.llama.com/docs/overview
- Descarga de Llama: https://www.llama.com/llama-downloads
- Política de uso aceptable de Llama 3.3: https://www.llama.com/llama3_3/use-policy
