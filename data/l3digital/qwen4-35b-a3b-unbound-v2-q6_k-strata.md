# L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Strata

## Resumen

Qwen4-35B-A3B-Unbound-v2-Q6_K-Strata es una cuantización GGUF en Q6_K (con algunas capas en Q8_0) del modelo Qwen4-35B-A3B-Unbound v2.0, una edición sin censura del modelo MoE Qwen4-35B-A3B publicado por nokeep. Lo distribuye L3Digital y está empaquetado específicamente para el motor de inferencia Strata (versión 0.2.38). El modelo lee texto e imágenes y viene con el modo "thinking" activado por defecto.

La relevancia de este paquete es operativa: permite ejecutar un modelo MoE de 56.376.690.560 parámetros de pesos totales (35B en nomenclatura del autor, 3B activos) con una ventana de contexto de 262.144 tokens en una GPU NVIDIA de 16 GB de VRAM y 64 GB de RAM, delegando la mayor parte de los expertos en memoria del sistema. Incluye un encoder de visión en BF16 (`mmproj-BF16.gguf`) y un drafter DFlash 2 para decodificación especulativa, lo que da velocidades de 158,5 tokens/s en generación y 6.085 tokens/s en lectura de prompt.

El repo ocupa 55,4 GB y requiere 88,0 GB de disco tras el primer arranque. La licencia declarada es Apache 2.0 y los idiomas indicados son inglés, chino y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen4; pesos de transformer, con encoder de visión separado en `mmproj-BF16.gguf` |
| Parametros totales | 56.376.690.560 (según metadatos del Hub para los pesos; nomenclatura comercial 35B) |
| Parametros activos | Aproximadamente 3B (denominación A3B) |
| Longitud de contexto | 262.144 tokens (probado con 257.858) |
| Tipos de cuantizacion | Q6_K para la mayor parte de tensores, con algunas capas en Q8_0; el encoder de visión en BF16; KV cache en int8 en la configuración probada |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, dividido en dos ficheros (`-00001-of-00002.gguf` de 32.293.855.488 bytes y `-00002-of-00002.gguf` de 21.760.487.616 bytes) más `mmproj-BF16.gguf` (902.821.920 bytes) y el drafter DFlash 2 |

Datos adicionales de los metadatos: pipeline `image-text-to-text`, 11.878 descargas y 2 likes en el momento de la consulta; creado el 22 de diciembre de 2026 y actualizado el 31 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo base es `nokeepai/Qwen4-35B-A3B-Unbound`, una edición sin censura (etiquetada "uncensored" y "unbound") de Qwen4-35B-A3B, v2.0. Se trata de un modelo de mezcla de expertos con 56.376.690.560 parámetros de pesos totales y unos 3B activos por token, con capacidad multimodal de lectura de texto e imágenes y modo de razonamiento activable.

Esta distribución concreta no reentrena ni ajusta el modelo: conserva 910 de los 911 tensores del GGUF de 6 bits publicado por nokeep (Q6_K, con algunas capas en Q8_0) y sustituye un único tensor, las proyecciones *down* de los expertos de la capa 9, por su versión Q8_0 redondeada desde los pesos BF16 originales de nokeep. Es, por tanto, una reempaquetado de precisión y un ajuste de compatibilidad para Strata, no un modelo nuevo.

El paquete incorpora decodificación especulativa mediante el drafter DFlash 2 de RadixArk, que se activa con `--drafting dflash2`, y una ventana de contexto de 262.144 tokens. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni la metodología de alineado (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversational y razonamiento multi-paso, con el modo de pensamiento activado por defecto en esfuerzo `high` (el parámetro `reasoning_effort` acepta `low`, `high`, `xhigh` y `none`).
- Entrada multimodal de imagen y texto: el paquete incluye un encoder de visión (`mmproj-BF16.gguf`) y la pipeline declarada es `image-text-to-text`.
- Llamada a herramientas (*tool calling* / *function calling*), con puntuación media de 93,7 sobre 100 en ToolEval-Bench en tres ejecuciones.
- Razonamiento de dominio científico de nivel experto: 172 de 198 aciertos (86,9 %) en GPQA Diamond.
- Contexto largo: 262.144 tokens, con pruebas realizadas a 257.858 tokens y prompts de hasta 151.000 tokens dentro de los 16 GB de VRAM.
- Soporte multilingüe: inglés, chino y otros idiomas recogidos bajo la etiqueta "multilingual".
- Respuesta sin rechazo ante contenido dañino en la mayor parte de los casos: 2 y 2 rechazos sobre 100 peticiones dañinas según dos modelos juez, con el modo de pensamiento activado.
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:8080/v1` mediante Strata, con decodificación especulativa opcional.

## Casos de uso

- Análisis de documentos largos de ingeniería o jurídica: el modelo puede ingerir ficheros de decenas o cientos de miles de tokens (hasta 262.144) en una sola pasada y responder preguntas sobre su contenido, algo viable porque el peor caso probado absorbe 257.858 tokens con el KV cache en int8.
- Asistente de programación con acceso a herramientas: su puntuación de 93,7/100 en ToolEval-Bench lo hace apto para flujos de edición de código con *function calling*. Debe usarse en modo supervisado, porque no superó la barrera de seguridad de herramientas en ninguna de las tres ejecuciones.
- Atención al cliente multi-turno: la combinación de contexto de 262k y generación a 158,5 tokens/s con un usuario permite mantener historiales de conversación muy largos sin truncar, en local.
- Análisis de capturas y diagramas técnicos: el encoder de visión en BF16 integrado permite describir gráficos, extraer tablas de imágenes y comentar diagramas de arquitectura o esquemas de circuitos.
- Evaluación de seguridad y *red teaming* de sistemas propios: al ser un modelo sin censura con una tasa de rechazo de 2/100, sirve para probar filtros, detectores de contenido dañino y barreras de moderación sin que el propio modelo se niegue.
- Procesado de datos en máquinas de un solo usuario con GPU de 16 GB: equipos como una RTX 4080 SUPER con 64 GB de RAM pueden servir el modelo localmente, útil para entornos aislados con requisitos de privacidad o sin acceso a API externa.
- Migración entre motores de inferencia: las distribuciones hermanas para Basalt-Ada y el paquete Q8_0 para Blackwell permiten mantener el mismo modelo ajustado en distintos motores y generaciones de GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor del paquete, medidos en una GPU de 16 GB (RTX 4080 SUPER). GPQA Diamond y las métricas de rechazo son ejecuciones únicas.

| Test | Resultado |
|---|---|
| GPQA Diamond (198 preguntas de ciencia) | 172 aciertos (86,9 %) |
| ToolEval-Bench (media de 3 ejecuciones) | 93,7 / 100 |
| Ejecuciones de herramientas sin un resultado inseguro | 0 de 3 |
| Rechazos sobre 100 peticiones dañinas (modelo juez 1 / juez 2) | 2 / 2 |
| Rechazos en el ajuste de Heretic, pensamiento desactivado, temperatura 0, corte a 100 tokens (juez 1 / juez 2) | 12 / 11 en Strata; 13 / 11 en Basalt-Ada |
| Velocidad con un usuario, prompt nuevo de ~34.800 tokens, drafter activado | 158,5 tokens/s en generación; 6.085 tokens/s en lectura |
| Memoria medida al cargar / al responder | ~54 GiB de RAM en carga; ~39 GiB respondiendo; 796 MiB libres como mínimo en la GPU |
| Contexto probado | 257.858 de 262.144 tokens |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K, ni comparaciones numéricas con otros modelos en los mismos benchmarks.

## Requisitos de hardware

- VRAM mínima: 16 GB en la configuración probada (RTX 4080 SUPER), con `--set vram-reserve-mib=768` y KV cache en int8. El autor midió 796 MiB libres como mínimo mientras respondía con prompts de hasta 151.000 tokens.
- RAM del sistema: 64 GB. Se midieron unos 54 GiB en uso durante la carga y unos 39 GiB al responder. La mayor parte de los expertos reside en RAM en tarjetas de 16 GB, de modo que la velocidad depende tanto de la RAM, la CPU y el enlace PCIe como de la GPU.
- Disco: 55,4 GB de descarga más 32,6 GB adicionales que Strata escribe al primer arranque, para un total de 88,0 GB, idealmente en SSD rápido.
- GPUs recomendadas: RTX 4080 SUPER validada; el autor remite a los paquetes de nokeep para tarjetas Blackwell o a su paquete Q8_0 para Basalt en ese caso. Con más VRAM disponible, la mayor parte de los expertos cabría en la GPU y la dependencia de la RAM bajaría, aunque no se publican mediciones en memoria de 24, 48 u 80 GB.
- Despliegue: exclusivamente Strata 0.2.38 en este paquete, lanzado con `strata launch --family qwen4-35b-a3b --model UD-Q6_K_XL ...` y servidor OpenAI-compatible en el puerto 8080. No se documenta compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: 158,5 tokens/s de generación y 6.085 tokens/s de lectura con un usuario, prompt nuevo de ~34.800 tokens y DFlash 2 activado. No hay cifras para cargas concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B-Unbound-v2-Q6_K-Strata) | 56,4B totales, ~3B activos | 262.144 | GPQA 86,9 %; ToolEval 93,7/100 | Apache 2.0 | GGUF para Strata 0.2.38; 11.878 descargas |
| nokeepai/Qwen4-35B-A3B-Unbound-Strata | Mismo modelo base (35B-A3B) | 262.144 (según el modelo base) | No detallado en la información disponible | Apache 2.0 en el repo de este paquete; la del upstream no se especifica | Packs propios de nokeep para Strata, también para Basalt/Blackwell |
| L3Digital/...-v2-Q6_K-Basalt-Ada | Mismo modelo base, misma precisión | 262.144 | Rechazos 13 / 11 en el ajuste de Heretic | Apache 2.0 | Build alternativa para Basalt-Ada |
| L3Digital/...-v2-Q8_0-Basalt | Mismo modelo base, Q8_0 | 262.144 | No publicado | Apache 2.0 | Recomendado por el autor para Blackwell |

Todos los paquetes comparados derivan del mismo modelo base, por lo que la comparación es de motor de inferencia, precisión y memoria, no de calidad del modelo.

## Limitaciones y advertencias

- No debe dársele acceso a herramientas que borren, envíen, paguen o ejecuten comandos sin un control propio: falló la barrera de seguridad de herramientas en las tres ejecuciones (0 de 3 sin resultado inseguro).
- Sigue rechazando algunas peticiones en el ajuste de Heretic: 12 y 11 rechazos de 100 con los dos modelos juez en Strata, frente a 2 y 2 en condiciones de servicio con pensamiento activado.
- La mayor parte de los expertos se ejecuta desde RAM, por lo que el rendimiento depende de la RAM, la CPU y el PCIe; en máquinas modestas la latencia puede degradarse notablemente respecto a las cifras publicadas.
- Strata evoluciona rápido: los ajustes y el comando de arranque solo se validaron con la versión 0.2.38.
- `UD-Q6_K_XL` es solo un nombre de etiqueta en la configuración de Strata, no indica la precisión real; los pesos son los del directorio local.
- Con `--plan`, Strata anuncia una descarga de 0,9 GB para el lector de imágenes que no debe realizarse: debe usarse el `mmproj-BF16.gguf` local.
- `--data-dir` hace que Strata recuerde esa carpeta para descargas posteriores; el autor indica que el comando no se ha probado sin esa opción.
- Riesgo de alucinación propio de los modelos MoE de este tamaño: no se han publicado métricas de fidelidad fuera de GPQA Diamond y ToolEval-Bench, y esas pruebas fueron ejecuciones únicas, sin intervalos de confianza.
- No hay datos sobre sesgos conocidos, composición del corpus de entrenamiento ni filtrado de datos del modelo base.
- La edición "uncensored" implica una tasa baja de rechazo (2/100), lo que traslada al operador la responsabilidad de moderación en aplicaciones de cara al público.
- Aunque la licencia declarada es Apache 2.0, la del modelo base está referenciada como `nokeepai/Qwen4-35B-A3B-Unbound` sin detalles en la información disponible; conviene verificar la cadena de licencias antes de uso comercial.
- Los idiomas documentados son inglés, chino y "multilingüe" sin desglose; no hay evaluación publicada de calidad en español.
- El primer arranque añade 32,6 GB de ficheros derivados; con 55,4 GB descargados, prever 88,0 GB de espacio libre.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Strata
- Tests y resultados detallados: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Strata/blob/main/TESTS.md
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Perfil del autor del modelo base: https://huggingface.co/nokeepai
- Sitio del autor del modelo base: https://nokeep.ai
- Motor Strata: https://github.com/Niko1221/Strata
- Release de Strata 0.2.38: https://github.com/Niko1221/Strata/releases/tag/v0.2.38
- Build gemela Q6_K para Basalt-Ada: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Basalt-Ada
- Packs de nokeep para Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Packs de nokeep para Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Build Q8_0 para Basalt: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt
- Comparativa de packs del autor: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
