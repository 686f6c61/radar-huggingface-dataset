# aikexue170/rewrite3-4b-exp-q4km

## Resumen
rewrite3-exp-4B es un modelo de lenguaje de 4.326 millones de parametros (4,326 M) especializado en reescritura de texto narrativo generado por IA (webnovel chino) para reducir marcas estilisticas tipicas de AIGC. Lo desarrolla el usuario aikexue170 como distribucion GGUF Q4_K_M del proyecto rewrite de bei-leng, y esta afinado sobre la base Qwen3.5-4B mediante LoRA SFT con fusion posterior. Su tarea especifica es recibir texto con marcas de puntuacion por frase y devolver una version reescrita en un rango de 0,4 a 1,0 veces la longitud original (mediana ~0,7), acompanada de una cadena de razonamiento entrenada (etiquetas think).

La relevancia de esta ficha es acotada: se trata de una version experimental ("exp") archivada, sin actualizaciones previstas, cuya utilidad depende de integrarse con el backend externo bei-leng/rewrite y de un modelo auxiliar de puntuacion (jev-novel-3-0.8b). La distribucion incluye un cabezal MTP para decodificacion especulativa dentro del propio archivo GGUF, lo que reduce la necesidad de un modelo draft separado en GPUs de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base Qwen3.5-4B) con cabezal MTP integrado |
| Parametros totales | 4.326.350.848 (4,33 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; la configuracion de ejemplo usa `-c 8192` |
| Tipos de cuantizacion | GGUF Q4_K_M (esta distribucion) |
| Idiomas soportados | no disponible (el material de la model card esta en chino y la tarea es sobre webnovel en chino) |
| Licencia | no disponible en metadatos; la model card indica "权重遵循 Qwen3.5 基座的许可" (los pesos siguen la licencia de la base Qwen3.5) |
| Formato de pesos | GGUF (tamano del repositorio: 2,8 GB) |

## Arquitectura y entrenamiento
El modelo es un transformer denso derivado de Qwen3.5-4B, ajustado con LoRA SFT y fusionado. Se anade un cabezal MTP entrenado aparte para decodificacion especulativa, embebido en el archivo principal (`block_count=33`), con metricas declaradas de teacher-forced top1 del 72,8 % y accept_proxy del 83,7 %.

El entrenamiento es especifico de dominio: se parte de 20.000 textos humanos de webnovel, se cataloga un centenar de patrones de "八股" (formulismo AIGC) y se genera un corpus de pares (texto bueno, texto degradado) mediante un modelo externo. Un modelo profesor de puntuacion (jevnovel3 27B) asigna a cada frase una probabilidad de "estar mal escrita"; un modelo generador construye las cadenas de analisis que vinculan frase degradada, tipo de formulismo, puntuacion y referencia humana. La cadena de razonamiento (etiquetas think) se entrena, no se inyecta por prompt. Esta variante exp aplica el objetivo de "outcome corto": comprimir la salida al 0,4-1,0 del texto de entrada.

## Capacidades
- Reescritura de texto narrativo en chino con preservacion del sentido original y reorganizacion estilistica.
- Cadena de razonamiento entrenada (etiquetas think) que analiza por frase el tipo de formulismo, su gravedad y el plan de edicion antes de escribir.
- Interpretacion de puntuaciones por frase insertadas en el prompt (`【0.04】`), con `【NA】` como alternativa; las puntuaciones altas inducen reescrituras mas agresivas.
- Generacion de salida en formato de dos secciones: analisis y texto reescrito, separados por `</think>`.
- Procesamiento de textos de varios miles de caracteres sin fragmentacion previa (mejora de generalizacion frente a rewrite2-4b).
- Decodificacion especulativa interna via cabezal MTP (aceleracion en GPU de gama baja y media).
- Compatibilidad conversacional declarada en los tags (`conversational`, `endpoints_compatible`).
- No se declaran capacidades de vision, audio, tool calling, agentes ni generacion de codigo.

## Casos de uso
- Limpieza de manuscritos generados con IA: una editorial o plataforma de webnovel pasa cada capitulo por el modelo con las puntuaciones de jev-novel para reducir formulismos, devolviendo un texto comprimido (0,7 veces de media) que el autor revisa ligeramente.
- Integracion en el backend de edicion en linea bei-leng/rewrite: el modelo actua como motor de reescritura detras de una interfaz web que ya incorpora la localizacion de cuerpo (`locate`) y el puntuador `JEVnovel`, sin trabajo de preprocesado por parte del usuario.
- Extension para SillyTavern (autotavem): el repositorio incluye `samples_autotavern.jsonl` con tres casos reales, lo que permite pilotar la reescritura dentro de un flujo conversacional de escritura asistida.
- Servicio API de postprocesado textual: expuesto con `llama-server` en el puerto 8080, un pipeline de generacion de contenido puede enviar borradores, parsear por `</think>` y almacenar tanto el analisis (analitica de estilo) como el texto final.
- Analisis de estilo y auditoria: al separar la salida en analisis y cuerpo, equipos de calidad pueden registrar que tipos de formulismo dominan en un lote de textos y priorizar correcciones editoriales.
- Aceleracion de revision en equipos con hardware modesto: la cuantizacion Q4_K_M (2,8 GB) y el cabezal MTP permiten ejecutar la reescritura en una GPU de 16 GB con decodificacion especulativa, evitando infraestructura de servidor dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas del cabezal MTP: teacher-forced top1 72,8 % y accept_proxy 83,7 %.

## Requisitos de hardware
- VRAM estimada: el archivo GGUF Q4_K_M ocupa 2,8 GB; con contexto de 8.192 tokens y margen para KV cache, el consumo realista se situa en torno a 4-6 GB, dependiendo de la implementacion.
- Segun la propia model card, "16GB 显卡就能舒服跑" (16 GB de VRAM es suficiente para ejecutarlo con comodidad).
- Compatible con GPUs de consumo de 8 GB o mas, siempre que la ventana de contexto se recorte por debajo de 8.192 tokens.
- GPU recomendadas: no se especifican; para el cabezal MTP y la carga completa, cualquier GPU con 12-16 GB o mas es adecuada. No hay datos para A100/H100.
- Despliegue: llamacpp/llama-server con soporte de Qwen3.5 MTP (build b11946 o posterior), indicado en la model card con `--spec-type draft-mtp --spec-draft-n-max 3 -ngl 99 --jinja -c 8192`. No hay instrucciones para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; la model card solo afirma que la decodificacion especulativa supone una mejora notable en tarjetas de gama baja.
- Parametros de muestreo recomendados: `temperature=0.9`, `top_p=0.95`, `repetition_penalty=1.05`, `max_tokens=6144`; con `max_tokens` inferior la cadena de razonamiento puede consumir la salida completa y no producir texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rewrite3-exp-4B Q4_K_M (este) | 4,33 B | no disponible (ejemplo: 8.192) | no disponible (hereda Qwen3.5) | GGUF, 155 descargas, 0 likes | Especializado en reescritura anti-AIGC en chino; CoT entrenada; MTP embebido |
| rewrite2-4b GGUF (beileng) | ~4 B | no disponible | no disponible | GGUF en Hugging Face | Generacion anterior sin CoT; requiere fragmentacion del texto; este repro aporta mejora de generalizacion |
| jev-novel-3-0.8b-fp8 (beileng) | ~0,8 B | no disponible | no disponible | FP8 en Hugging Face | Complementario, no alternativo: puntua el texto, no reescribe |

No se dispone de datos de benchmarks para ninguno de los tres, por lo que no es posible establecer comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias
- Version experimental archivada: la propia model card advierte que la version estable de rewrite3 llegara con mejoras significativas y que esta variante no recibira actualizaciones.
- La salida siempre es mas corta que la entrada (0,4-1,0 veces, mediana ~0,7). No es posible conservar la longitud original, por lo que no sirve para tareas de expansion o parafrasis neutra.
- Dependencia de un modelo externo para el puntuado de frases: sin puntuaciones (todo `【NA】`) la reescritura es menos agresiva y el resultado se degrada.
- Dependencia de un backend externo (bei-leng/rewrite) y de un prompt de sistema especifico de esta version; mezclar prompts entre generaciones degrada el resultado.
- Riesgo de alucinacion: no se documenta. El objetivo de compresion puede eliminar informacion util si el original ya era denso.
- Ambito idiomatico limitado: los datos de entrenamiento y el dominio son webnovel en chino; no hay informacion sobre comportamiento en castellano.
- Licencia: los metadatos de Hub no indican licencia; la model card remite a la licencia de Qwen3.5, cuyo texto no se cita. Verificar antes de uso comercial.
- Contexto: no se especifica longitud maxima; la configuracion de ejemplo (8.192) es responsabilidad del usuario y un valor mal dimensionado con `max_tokens` insuficiente produce salida truncada sin texto reescrito.
- Estado de metadatos pobre (0 likes, sin pipeline declarado, sin idiomas declarados): escasa validacion externa de terceros.

## Enlaces
- Hugging Face: https://huggingface.co/aikexue170/rewrite3-4b-exp-q4km
- Backend y utilidades: https://github.com/bei-leng/rewrite
- Generacion anterior (rewrite2-4b GGUF): https://huggingface.co/beileng/rewrite2-4b-gguf
- Puntuador de frases (jev-novel-3-0.8b-fp8): https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
