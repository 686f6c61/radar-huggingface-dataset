# divinetribe/Hermes-4-14B-abliterated-4bit-mlx

## Resumen

Hermes-4-14B-abliterated-4bit-mlx es una cuantizacion a 4 bits en formato MLX de `Babsie/Hermes-4-14B-BF16-abliterated`, un modelo de 14.000 millones de parametros construido sobre la arquitectura Qwen3 y con post-entrenamiento de NousResearch (familia Hermes 4). Lo publica el usuario `divinetribe` (Matt Macosko) dentro de su coleccion de modelos "abliterated" para Apple Silicon, y su objetivo es ejecutar un modelo conversacional de 14B en Macs de 16 GB de memoria unificada sin depender de la nube ni de claves de API.

La pieza diferencial es la "abliteracion": la proyeccion de la direccion de rechazo (Arditi et al., 2024) aplicada sobre los pesos BF16 por `Babsie`, que elimina los rechazos preventivos del modelo ante peticiones no daninas pero controvertidas. Sobre esa base, `divinetribe` aplica una cuantizacion afin de 4 bits con tamano de grupo 64 mediante `mlx-lm` 0.31.2, reduciendo el peso en disco a unos 8,3 GB (dos shards de safetensors de 5,35 GB y 2,95 GB) y manteniendo intacta la ventana de contexto de 40.960 tokens heredada del Hermes 4 14B original.

Es relevante ahora porque permite inferencia local de nivel 14B en hardware de consumo de Apple con un footprint de ~8 GB, y porque su licencia Apache 2.0 facilita el uso comercial, algo poco habitual en la categoria de modelos "uncensored". El publicador lo integra en su stack `claude-code-local` para servir un endpoint compatible con la API de OpenAI y con la API de Anthropic en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen3 con post-entrenamiento Hermes 4 |
| Parametros totales | 14B (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens (~40 K) |
| Tipos de cuantizacion | 4-bit afin, group size 64 (MLX) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (heredada de Hermes 4 / Qwen3) |
| Formato de pesos | Safetensors MLX (dos shards: 5,35 GB + 2,95 GB) |
| Tamano en disco | ~8,3 GB |
| Modelo base | `Babsie/Hermes-4-14B-BF16-abliterated` (BF16, ~28 GB) |
| Libreria | mlx-lm (0.31.2 para la conversion) |
| Pipeline | text-generation |
| Plataforma objetivo | Apple Silicon (memoria unificada) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 de Alibaba, con tope de contexto de 40.960 tokens y el tokenizador y plantilla de chat de Qwen3. Sobre esa base, NousResearch aplica su post-entrenamiento Hermes 4, orientado a uso de herramientas, salida estructurada y seguimiento de instrucciones. Despues, `Babsie` aplica abliteracion sobre los pesos BF16: una proyeccion del vector de direccion de rechazo segun el metodo de Arditi et al. (2024, arXiv:2406.11717), que suprime la tendencia del modelo a rechazar peticiones benignas pero potencialmente incomodas sin eliminar sus capacidades generales.

Finalmente, `divinetribe` convierte esos pesos a MLX con cuantizacion afin de 4 bits y tamano de grupo 64 usando `mlx-lm` 0.31.2, produciendo un repositorio de 8,3 GB en dos ficheros safetensors. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Seguimiento de instrucciones y salida estructurada, segun el post-entrenamiento Hermes 4.
- Uso de herramientas (tool calling) y function calling, heredado del entrenamiento de Hermes 4.
- Razonamiento de varios pasos y flujos de agente, con contexto de hasta 40.960 tokens.
- Razonamiento y generacion de codigo, dado que la base Qwen3 esta fuertemente orientada a codigo.
- Ejecucion local en Apple Silicon mediante `mlx-lm`, con servidor compatible con OpenAI (`/v1/chat/completions`) y adaptacion para clientes de API de Anthropic a traves de `claude-code-local`.
- Eliminacion de rechazos preventivos por abliteracion: no se niega a responder peticiones no daninas pero controvertidas.
- Capacidades multilingues: solo ingles declarado; no se documenta soporte de otros idiomas.
- No se documentan capacidades de vision ni de audio en este repositorio.

## Casos de uso

- Asistente local en un Mac de 16 GB: el modelo ocupa ~8 GB en disco y cabe en memoria unificada, permitiendo mantener un chat conversacional en local sin conexion a internet, lo que resulta adecuado para datos sensibles o entornos sin red.
- Sustitucion de Claude Code por un modelo local: el stack `claude-code-local` enruta clientes con API de Anthropic hacia este modelo via un servidor MLX nativo, util para desarrollo asistido sin telemetria ni coste por token.
- Automatizacion de agentes con tool calling: el entrenamiento Hermes 4 sobre Qwen3 prioriza el uso de herramientas y la salida estructurada, lo que permite orquestar llamadas a funciones dentro de pipelines locales.
- Generacion de codigo en local: la base Qwen3 rinde bien en tareas de programacion y el contexto de ~40 K tokens permite incluir ficheros completos o varios fragmentos de codigo en la ventana.
- Auditoria de seguridad y red teaming: al no tener rechazos preventivos, el modelo es util para simular prompts adversarios y evaluar filtros o clasificadores de contenido, siempre dentro de un marco responsable.
- Procesado de documentos largos en local: la ventana de 40.960 tokens admite resumen, extraccion de entidades o pregunta-respuesta sobre informes extensos sin salir del equipo.
- Despliegue en flujos con requisitos de confidencialidad (NDA, legal, sanidad): el publicador promociona un modo "AirGap AI" para entornos aislados, donde el modelo se ejecuta sin red ni claves externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~8 GB en disco; el modelo cabe en un Mac con 16 GB de memoria unificada y funciona con holgura en equipos de 32 GB o mas.
- GPU recomendadas: Apple Silicon exclusivamente (MLX no funciona sobre CUDA). En Macs de 32 GB o mas se pueden mantener varios modelos cargados simultaneamente, segun lamodel card.
- Cabe en GPU de consumo: si, en cualquier Mac con 16 GB de memoria unificada o superior. No esta destinado a GPUs NVIDIA/AMD porque requiere la libreria MLX.
- Opciones de despliegue: `mlx-lm` (Python y `mlx_lm.server` en el puerto 8080), servidor compatible con OpenAI y servidor adaptado para la API de Anthropic dentro de `claude-code-local`.
- Latencia y throughput: no se dispone de cifras concretas; la model card solo indica "flyes on 32 GB+", sin dar tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Licencia | Plataforma |
|---|---|---|---|---|---|
| Hermes-4-14B-abliterated-4bit-mlx (este) | 14B | ~8 GB | 40.960 | Apache 2.0 | Apple Silicon (MLX) |
| Llama-3.3-70B-Instruct-abliterated-8bit-mlx (`divinetribe`) | 71B | ~75 GB | No disponible | No disponible | Apple Silicon (MLX), 96 GB+ |
| gemma-4-31b-it-abliterated-4bit-mlx (`divinetribe`) | 31B | ~16 GB | No disponible | No disponible | Apple Silicon (MLX), 32 GB+ |
| Hermes-4-14B-BF16-abliterated (`Babsie`) | 14B | ~28 GB | 40.960 | Apache 2.0 | Multiplataforma (BF16) |

Los tres primeros forman la propia linea del publicador, orientada a Apple Silicon con cuantizacion 4 u 8 bits: el 70B para razonamiento mas exigente con Macs de 96 GB+, el 31B para programacion diaria en Macs de 32 GB+ y este 14B para Macs de 16 GB e inferencia con uso de herramientas. El BF16 de Babsie es el equivalente sin cuantizar de este modelo, con ~28 GB de footprint y mayor fidelidad numerica a costa de requerir mucha mas memoria.

## Limitaciones y advertencias

- Abliteracion: elimina los rechazos preventivos del modelo; el usuario pasa a ser el moderador y es responsable del contenido generado. No conviene exponerlo sin filtros en aplicaciones publicas.
- La abliteracion no es una mejora general de capacidades; puede degradar ligeramente el rendimiento en algunas tareas respecto al modelo sin abliterar.
- Riesgo de alucinacion habitual en modelos de 14B, especialmente con contexto largo o preguntas sobre hechos poco representados.
- Solo ingles declarado; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto de 40.960 tokens: si el uso requiere ventanas mayores, hay que truncar o dividir el contenido, porque no esta documentada ninguna extension.
- Cuantizacion a 4 bits: introduce perdida de precision respecto al BF16 original, aunque el autor no publica mediciones de dicha perdida.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el publicador recuerda que se siguen aplicando las licencias de Hermes 4 y Qwen3 aguas arriba.
- Plataforma: solo Apple Silicon via MLX; no sirve para desplegar en GPUs NVIDIA sin reconvertir los pesos.
- El recuento de parametros de 14B procede de la denominacion del modelo y no esta verificado; no conviene inferir VRAM a partir del tamano del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Hermes-4-14B-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/Babsie/Hermes-4-14B-BF16-abliterated
- Paper de abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Repositorio del stack claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Github del autor: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Coleccion de modelos abliterated MLX: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Robinson / NousResearch en Hugging Face: https://huggingface.co/NousResearch
- Qwen en Hugging Face: https://huggingface.co/Qwen
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Sitio del autor: https://nicedreamzwholesale.com/software/huggingface/
