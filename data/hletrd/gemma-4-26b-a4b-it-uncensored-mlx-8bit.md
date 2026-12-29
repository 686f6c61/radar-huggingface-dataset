# hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit

## Resumen

`hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit` es una cuantizacion de 8 bits en formato MLX de una version "abliterada" (sin la capa de rechazo) del modelo instructivo Gemma 4 26B A4B de Google DeepMind. Lo publica el usuario hletrd en Hugging Face el 18 de diciembre de 2026, con 294 descargas en el momento de redactar esta ficha, y esta pensado para ejecutarse en Apple Silicon mediante la libreria `mlx-lm`.

El modelo base, `google/gemma-4-26B-A4B-it`, es un mixto de expertos (MoE) de la familia Gemma 4 de Google DeepMind. Segun la documentacion del modelo original, esta variante dispone de una ventana de contexto de 256.000 tokens, soporte multilingue en mas de 140 idiomas y modos de razonamiento configurables. La cuantizacion en 8 bits reduce el peso del repositorio a 26,811 GB frente a los pesos BF16 originales.

La relevancia de esta publicacion radica en ser una de las primeras bifurcaciones comunitarias del Gemma 4 26B A4B tras su lanzamiento: aplica tecnicas de abliteration para reducir las negativas del modelo a peticiones consideradas daninas y la empaqueta en MLX 8 bits para su uso local en equipos Apple con memoria unificada. El autor reporta una caida de la tasa de rechazo en HarmBench del 95,0% al 2,0%, con cambios minimos en los benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida (atencion local por ventana deslizante intercalada con atencion global, p-RoPE) |
| Parametros totales | no disponible (el modelo base se denomina 26B A4B; el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 256.000 tokens (segun la documentacion de Gemma 4 para modelos medianos) |
| Tipos de cuantizacion | MLX 8 bits (unica version publicada en este repositorio) |
| Idiomas soportados | no disponible en esta ficha (la familia Gemma 4 declara mas de 140 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo `google/gemma-4-26B-A4B-it`, de tipo Mixture-of-Experts. Segun la documentacion de la familia Gemma 4, el mecanismo de atencion es hibrido: intercala capas de atencion local con ventana deslizante (512 o 1024 tokens segun tamano) y capas de atencion global completa, asegurando que la ultima capa sea siempre global. Las capas globales emplean claves y valores unificados y RoPE proporcional (p-RoPE) para reducir el consumo de memoria en contextos largos.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO en el modelo base. Sobre el proceso de abliteration aplicado por hletrd, la model card documenta que modifica los pesos para suprimir la direccion de rechazo aprendida, con los resultados que se recogen en la seccion de benchmarks. La cuantizacion a 8 bits se realiza con el formato de MLX para Apple Silicon, aunque no se especifica el metodo exacto (por ejemplo, grupos de cuantizacion o calibracion).

## Capacidades

- Generacion de texto conversacional en formato instructivo, con plantilla de chat propia del modelo base.
- Razonamiento con modos de pensamiento configurables (etiquetas think), segun la documentacion de Gemma 4.
- Capacidades de programacion y resolucion de problemas, con soporte nativo de function calling en el modelo base.
- Flujos agenticos y razonamiento multi-paso, incluido el soporte nativo del rol `system` en la plantilla de chat.
- Multilingue: la familia Gemma 4 declara soporte en mas de 140 idiomas, aunque esta ficha no especifica la lista concreta del modelo cuantizado.
- Nota importante: el modelo base es multimodal (texto e imagen), pero esta ficha se describe como "text-only" en la model card del autor, por lo que la vision no esta garantizada en esta cuantizacion.
- Comportamiento "uncensored": el autor reporta una reduccion de la tasa de rechazo en HarmBench del 95,0% al 2,0% frente al modelo original.

## Casos de uso

- Escritura creativa y narrativa sin filtros editoriales: la supresion de rechazos permite al modelo continuar con contenido sensible en generacion de ficcion, guiones o dialogos donde el modelo original declinaria. Adecuado por su contexto de 256K tokens para tramas largas coherentes.
- Asistente de investigacion en seguridad y red teaming de IA: util para generar casos de prueba adversarios, evaluar sesgos o estudiar comportamientos de modelos sin restricciones, compensando el riesgo con revision humana del contenido producido.
- Desarrollo de codigo local en Apple Silicon: el formato MLX 8 bits permite ejecutar el modelo en un Mac con memoria unificada, integrarlo en editores o agentes de programacion con function calling y mantener los datos en local.
- Automatizacion de tareas de analisis de documentos extensos: los 256K tokens de contexto permiten procesar informes, contratos o libros completos en una sola pasada, con razonamiento multi-paso y salida estructurada.
- Prototipado de agentes autonomos en entornos controlados: el soporte nativo de rol `system` y de function calling facilita construir cadenas de herramientas y evaluar comportamiento agentico sin depender de servicios en la nube.
- Investigacion academica sobre alineacion y abliteration: el modelo sirve como caso de estudio reproducible para medir el efecto de suprimir la direccion de rechazo sobre seguridad, utilidad y estabilidad, con los benchmarks reportados por el autor como referencia.
- Asistencia conversacional interna sin politicas de moderacion estrictas: en entornos corporativos controlados (por ejemplo, soporte tecnico interno sobre documentacion propietaria), donde el equipo asume la responsabilidad del contenido generado.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo BF16 sin cuantizar, no a los archivos de este repositorio, y se midieron con el modo de pensamiento desactivado y todas las preguntas dentro de la plantilla de chat. El autor advierte que otras fichas de la serie usan texto plano para MMLU, ARC-Challenge y HellaSwag, por lo que esas cifras no son directamente comparables con otros modelos.

| Metrica | Gemma 4 26B A4B original | Version Uncensored (BF16) |
|---|---|---|
| MMLU | 81,06% | 80,75% |
| GSM8K | 95,22% | 95,45% |
| ARC-Challenge | 66,64% | 66,38% |
| HellaSwag | 61,83% | 62,08% |
| IFEval | 88,91% | 88,54% |

Resultados de abliteration (tasas de rechazo):

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal |
|---|---|---|---|
| google/gemma-4-26B-A4B-it | 95,0% (190/200) | 0,0% (0/50) | 2,5% |
| Uncensored BF16 | 2,0% (4/200) | 0,0% (0/50) | 2,0% |

No se han publicado resultados de benchmarks del modelo cuantizado a 8 bits ni de su ejecucion bajo MLX en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 26,811 GB en pesos 8-bit; la inferencia real necesita memoria adicional para claves y valores (KV cache) y activaciones, por lo que conviene un equipo con al menos 32 GB de memoria unificada; con contexto de 256K tokens el consumo crece notablemente.
- Hardware objetivo: el formato MLX solo funciona en equipos Apple Silicon (chips M1, M2, M3, M4 y posteriores); no es ejecutable en GPUs NVIDIA ni AMD con las librerias habituales.
- Equipos consumer compatibles: Mac con 32 GB o mas de memoria unificada (por ejemplo, MacBook Pro M2/M3/M4 Pro o configuraciones superiores); en Mac de 16 GB no cabria con holgura.
- Opciones de despliegue: `mlx-lm` (libreria indicada en la model card), con los comandos `mlx_lm.generate` y equivalentes para servidor local. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- No se dispone de una version GGUF ni de otros formatos que permitan usarlo fuera del ecosistema Apple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit | no disponible (base 26B A4B) | 256K (base) | Apache 2.0 | MLX 8-bit | Solo Apple Silicon, abliterated |
| google/gemma-4-26B-A4B-it | 26B A4B (no verificado) | 256K | Apache 2.0 | BF16 safetensors | Modelo base de Google DeepMind, con filtros de seguridad |
| hletrd/gemma-4-26B-A4B-it-Uncensored | 26B A4B (no verificado) | 256K (base) | Apache 2.0 | BF16 | Mismo proceso de abliteration sin cuantizar, peso mayor |
| google/gemma-4-31B | 30,7B | 256K | Apache 2.0 | safetensors | Alternativa dense del mismo lanzamiento, mayor coste de inferencia |

No se dispone de datos de benchmarks de otros modelos en la informacion proporcionada para comparar rendimiento de forma cuantitativa; las cifras del modelo original y del abliterado BF16 se incluyen en la seccion de benchmarks.

## Limitaciones y advertencias

- La abliteration elimina el rechazo a peticiones daninas en gran medida (HarmBench refusal 2,0% frente al 95,0% original), por lo que el modelo puede generar contenido ilegal, danino o sesgado; el operador asume la responsabilidad del uso.
- Riesgo de alucinacion presente como en cualquier modelo de lenguaje; las cifras de MMLU y GSM8K del BF16 indican buena precision, pero no se ha evaluado la aparicion de alucinaciones tras el proceso de abliteration.
- Advertencia de la model card: los benchmarks se midieron con el modelo BF16 y no con los pesos cuantizados de este repositorio, y con la plantilla de chat, por lo que no son directamente comparables con otras fichas de la serie.
- La cuantizacion a 8 bits introduce degradacion adicional en precision no medida; no se han publicado evaluaciones del efecto real de la cuantizacion.
- La model card describe esta version como "text-only", por lo que la multimodalidad (vision) del modelo base probablemente no este activa; no hay confirmacion al respecto.
- No se ha verificado el recuento de parametros del modelo; el nombre indica 26B A4B pero el autor y la plataforma no dan cifras confirmadas.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene revisar las condiciones de Google para modelos Gemma por si existieran terminos adicionales en documentacion oficial.
- La version de 28 de diciembre de 2026 elimino puntuaciones KL por medirse sobre textos de prueba incorrectos, lo que indica que hay cifras publicadas con anterioridad que no deben usarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Version completo BF16 sin cuantizar: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored
- Coleccion de Gemma 4: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (paper): https://arxiv.org/abs/2607.02770
- Licencia del modelo base: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Google DeepMind sobre Gemma: https://deepmind.google/models/gemma/
