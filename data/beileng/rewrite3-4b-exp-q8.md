# beileng/rewrite3-4b-exp-q8

## Resumen

rewrite3-4b-exp-q8 es un modelo de lenguaje de 4.300 millones de parametros especializado en la reescritura de texto generado por IA para que suene mas humano, orientado al sector de la novela web. Lo desarrolla el usuario beileng y se distribuye como cuantizacion GGUF Q8_0 de un modelo base Qwen3.5-4B afinado mediante LoRA SFT y fusionado posteriormente. Su proposito es eliminar los patrones de escritura tipicos de la generacion automatica (estructuras repetitivas, explicaciones innecesarias, paralelismos forzados y exceso de carga emocional) sin alterar el significado original.

La innovacion principal es un razonamiento en cadena (CoT) entrenado, no inducido por prompt: el modelo analiza oracion por oracion la calidad del texto antes de reescribirlo, apoyandose en puntuaciones de "probabilidad de texto artificioso" generadas por el modelo jevnovel. Esta version experimental ("exp") aplica una politica de compresion: la salida siempre es mas corta que la entrada (entre 0,4 y 1,0 veces, con mediana de 0,7), porque el texto humano de novela web es mas denso en informacion que el generado por IA. Es relevante ahora porque la acumulacion de texto IA en plataformas de novela web ha creado demanda de herramientas que restauren un estilo humano antes de la revision editorial final.

Incluye un cabezal MTP (multi-token prediction) integrado en los propios pesos para decodificacion especulativa, con una tasa de aceptacion teacher-forced top-1 del 72,8 % y accept_proxy del 83,7 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-4B) con cabezal MTP integrado (33 bloques, nextn_predict_layers=1) |
| Parametros totales | 4.326.350.848 (4,33 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens (valor de lanzamiento recomendado; el contexto nativo del base Qwen3.5-4B no se especifica) |
| Tipos de cuantizacion | GGUF Q8_0 incluida en el repositorio |
| Idiomas soportados | No disponible (el base Qwen3.5-4B es plurilingue, pero la model card no lo detalla) |
| Licencia | Sujeta a la licencia del base Qwen3.5; el tipo concreto no esta especificado en la informacion disponible |
| Formato de pesos | GGUF (Q8_0), tamano del repositorio 4,6 GB |

## Arquitectura y entrenamiento

El modelo parte del base Qwen3.5-4B y se afina con LoRA SFT seguido de fusion de pesos. Sobre los pesos se anade un cabezal MTP entrenado de forma independiente para decodificacion especulativa, cuya configuracion (block_count=33, nextn_predict_layers=1) permite usar la bandera `--spec-type draft-mtp` de llama.cpp sin un archivo draft separado.

Los datos de entrenamiento se construyeron en cuatro fases: (1) se recopilaron 20.000 textos originales de novela web escritos por humanos, tanto de generos habituales como perifericos; (2) se catalogaron mas de 100 patrones de "texto artifioso" (estructura, ritmo, tono, imagenes, transiciones y exceso explicativo) y se degradaron los textos buenos con DeepSeek v4.1 Flash 1017 para obtener pares (original, degradado); (3) se puntuo cada oracion degradada con el modelo profesor jevnovel3 27B para asignar una probabilidad de artificialidad; (4) Gemini 4 Argon construyo cadenas de analisis conectando el texto degradado, el tipo de patron, la puntuacion y el original, que se usaron como CoT de entrenamiento junto con los resultados de reescritura.

La consecuencia es que el modelo aprende dos cosas: reconocer los patrones de escritura IA y calibrar la agresividad de la reescritura segun la puntuacion jevnovel. El formato de entrada espera la puntuacion al final de cada oracion (por ejemplo, 【0.04】) o 【NA】 si no se dispone de ella.

## Capacidades

- Reescritura de texto con preservacion del significado y reordenacion del lenguaje.
- Razonamiento en cadena entrenado: genera un analisis editorial (oracion, severidad, motivo, plan de accion) antes de la version final.
- Uso de puntuaciones externas de artificialidad como senal de control, integradas en la entrada.
- Compresion de texto intencionada: la salida se situa entre 0,4 y 1,0 veces la entrada (mediana 0,7).
- Capacidad de manejar entradas largas de varios miles de caracteres sin segmentacion previa, gracias al CoT (mejora respecto a rewrite2-4b).
- Compatibilidad con el endpoint `/v1/chat/completions` de llama.cpp server, con separacion de la salida en `reasoning_content` y `content` mediante la etiqueta think.
- Tool calling y function calling: no documentados en la informacion disponible.
- Capacidades multimodales (vision, audio): no documentadas.
- Generacion de codigo, matematicas o agentes multietapa: no documentadas ni esperables en el caso de uso declarado.

## Casos de uso

- Reescritura editorial de manuscritos generados por IA en plataformas de novela web: se introduce el texto con puntuaciones jevnovel en los puntos finales de oracion y el modelo devuelve una version con lenguajes y ritmo mas cercanos a la escritura humana, conservando la trama.
- Filtro previo a la revision humana en editoriales: permite procesar capitulos completos de varios miles de palabras (con 8192 tokens de contexto) y reducir el tiempo de trabajo del editor a una pasada de ajuste fino.
- Integracion en el backend `bei-leng/rewrite`: la model card documenta que este modelo funciona con el backend open source `https://github.com/bei-leng/rewrite`, que proporciona localizacion de texto principal (`locate`), puntuacion por oracion (`JEVnovel`), interfaz web de edicion, conexion con SillyTavern y exposicion de API de reescritura.
- Reescritura interactiva en rol conversacional con SillyTavern: el backend permite conectar el modelo al cliente para que las respuestas del modelo se reescriban antes de mostrarse al usuario.
- Compresion de textos IA sobrecargados de contenido: con la politica de salida 0,4-1,0 veces la entrada, sirve para eliminar relleno en parrafos explicativos, transiciones redundantes y repeticiones sin perder informacion.
- Servicio de reescritura por API en un pipeline editorial: mediante llama.cpp server en modo OpenAI-compatible y las opciones de decodificacion especulativa (MTP), se puede desplegar como endpoint HTTP en un servidor modesto con GPU de gama media.
- Evaluacion comparativa de modelos de reescritura: al ser una version experimental congelada, permite reproducir experimentos frente a versiones posteriores o a rewrite2-4b, usando los archivos `samples_autotavern.jsonl` y `SHA256SUMS` incluidos.
- Filtrado de deteccion de patrones AIGC: el CoT genera un analisis explicito de los patrones detectados por oracion, lo que puede aprovecharse como senal auxiliar en sistemas de moderacion editorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no aparecen MMLU, HumanEval, GSM8K ni metricas cualitativas cuantitativas en la model card).

Datos de rendimiento si especificados:

| Metric | Valor |
|---|---|
| Tasa de aceptacion MTP teacher-forced top-1 | 72,8 % |
| Tasa accept_proxy MTP | 83,7 % |
| Factor de compresion de salida | 0,4 - 1,0 veces la entrada (mediana 0,7) |
| Longitud tipica del CoT | 3.000 - 4.000 tokens |

## Requisitos de hardware

- VRAM estimada para inferencia: la cuantizacion GGUF Q8_0 ocupa 4,6 GB en disco; con 8192 tokens de contexto en llama.cpp, el consumo total suele situarse entre 5 y 7 GB de VRAM en funcion del batch y los buffers de KV cache.
- GPU recomendadas: para uso comodo en el contexto de 8.192 tokens, GPUs con 8 GB o mas de VRAM (por ejemplo, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090). En A100/H100 funciona con holgura, aunque el modelo es pequeno para estas GPUs y se infrautilizaria.
- Cabe en GPU de consumo: si, con 8 GB o mas de VRAM en cuantizacion Q8_0. Con cuantizaciones inferiores (Q4_K_M, Q5_K_M) cabe en GPUs de 6 GB, aunque el repositorio solo proporciona Q8_0.
- Opciones de despliegue: llama.cpp server (recomendado por el autor, con soporte Qwen3.5 MTP a partir del build b11946), compatible con el endpoint OpenAI `/v1/chat/completions`; sin datos sobre soporte en vLLM, TGI o Ollama en la informacion proporcionada.
- Aceleracion: opciones de decodificacion especulativa `--spec-type draft-mtp --spec-draft-n-max 3` integradas en los propios pesos.
- Comando de ejemplo documentado:
  ```bash
  llama-server -m rewrite3-exp-4B-Q8.gguf \
    --spec-type draft-mtp --spec-draft-n-max 3 \
    --jinja -ngl 99 -c 8192 --port 8080
  ```
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-4b-exp-q8 | 4,33 B | 8.192 tokens (recomendado) | Reescritura de texto AIGC con CoT entrenado y compresion | Sujeta a la del base Qwen3.5 | GGUF Q8_0 en Hugging Face |
| rewrite2-4b | 4 B | No disponible | Reescritura sin CoT, requiere segmentacion previa | No disponible | GGUF en Hugging Face (beileng/rewrite2-4b-gguf) |
| jevnovel3 27B | 27 B | No disponible | Puntuacion de artificialidad por oracion (profesor) | No disponible | Uso interno en el entrenamiento de rewrite3 |
| jev-novel-3-0.8b-fp8 | 0,8 B | No disponible | Puntuacion rapidaza de artificialidad por oracion | No disponible | FP8 en Hugging Face (beileng/jev-novel-3-0.8b-fp8) |

Notas: rewrite2-4b carece de CoT y generaliza peor en longitudes, por lo que necesita segmentacion previa; rewrite3-exp trabaja con entradas de varios miles de caracteres sin dividir. jev-novel es un modelo encadenado (puntuador) mas que un competidor directo. No se dispone de datos sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Version experimental congelada ("exp"): segun la model card, la version oficial de rewrite3 esta por salir con mejoras significativas y este modelo no recibira actualizaciones posteriores.
- Politica de compresion obligatoria: el modelo siempre reduce la longitud (0,4-1,0 veces la entrada, mediana 0,7). No es posible pedirle que conserve la longitud original; cualquier caso de uso que requiera expansion o preservacion del numero de palabras queda fuera del alcance de esta version.
- Dependencia critica de las puntuaciones jevnovel: la propia model card advierte que, si todas las oraciones se marcan como 【NA】, el modelo subestima la severidad y reescribe con demasiada suavidad. Para resultados adecuados es necesario preprocesar con jev-novel.
- Prompt de sistema especifico: la model card indica que cada version de rewrite exige un prompt de sistema distinto y que usar el equivocado degrada el resultado. No se incluye aquel prompt como archivo independiente en el repositorio (viene el archivo `INSTRUCTION.txt` que hay que anteponer).
- Necesidad de max_tokens amplio: con menos de 6144 tokens el CoT consume todo el presupuesto y no se emite texto reescrito; con 8192 de contexto util, entradas largas deben dimensionarse con cuidado.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada. El modelo reescribe, no inventa contenido, pero el CoT puede producir interpretaciones no contrastadas de las oraciones mas severamente puntuadas.
- Sesgos conocidos: no documentados. El entrenamiento se realizo sobre novelas web chinas en lengua china (se infiere de las referencias a la industria y a modelos con nombre en chino), por lo que el estilo de escritura esperado es el de la novela web en chino; su aplicacion a otros idiomas o generos no esta documentada.
- Restricciones de licencia: la licencia exacta de Qwen3.5-4B no esta detallada en la informacion proporcionada. Conviene revisar los terminos del base Qwen3.5 antes de uso comercial.
- Advertencia de hardware: la decodificacion especulativa con MTP requiere compilaciones de llama.cpp recientes (b11946 o posteriores segun la model card); compilaciones antiguas no aprovecharan el cabezal integrado y pueden causar errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite3-4b-exp-q8
- Backend complementario (GitHub): https://github.com/bei-leng/rewrite
- Modelo anterior rewrite2-4b: https://huggingface.co/beileng/rewrite2-4b-gguf
- Puntuador jev-novel-3-0.8b-fp8: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Archivos incluidos en el repositorio: `INSTRUCTION.txt`, `samples_autotavern.jsonl`, `SHA256SUMS`
