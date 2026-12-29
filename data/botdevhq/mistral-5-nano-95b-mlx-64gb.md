# botdevhq/Mistral-5-Nano-95B-MLX-64GB

## Resumen

Mistral 5 Nano 95B MLX 64GB es una conversión en formato MLX del modelo Mistral NemoChonk Nano 95B (A7B), preparada por botdevhq para ejecutarse en Macs con Apple Silicon de 64 GB de memoria unificada. Se trata de un modelo de mezcla de expertos (MoE) con etiqueta A7B, es decir, un modelo grande con alrededor de 7.000 millones de parámetros activos por token, derivado del checkpoint preliminar publicado por Mistral AI.

La relevancia de este artefacto reside en que permite ejecutar el modelo íntegro en hardware de consumo (un Mac M4 Pro de 64 GB) con una ventana de contexto de 262.144 tokens y sin usar swap, según las mediciones del autor. El repositorio ocupa 196,8 GB en total y el autor documenta una descarga de 43,33 GiB en disco, con 40,20 GiB cargados para texto y un shard de visión separado de 3,11 GiB que permanece descargado durante el chat de solo texto.

El build utiliza decodificación especulativa basada en predicción multi-token (MTP-3) activada automáticamente por el runtime botdev-metal, y conserva la licencia Mistral 5 Ecosystem Open-Weight License del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base se etiqueta como A7B; se infiere un transformer de mezcla de expertos, sin confirmar en la información disponible) |
| Parametros totales | No disponible (recuento sin verificar; no debe inferirse del tamaño del repo) |
| Parametros activos | No disponible (la nomenclatura A7B sugiere ~7B activos, sin confirmar en la información disponible) |
| Longitud de contexto | 262.144 tokens (documentado y verificado en un M4 Pro de 64 GB) |
| Tipos de cuantizacion | Formato MLX propio del repositorio; el autor indica mayor precisión que el build de 48 GB y una fidelidad del 98,5 % respecto a los pesos publicados por Mistral. No se detallan bits por peso |
| Idiomas soportados | 44 idiomas declarados: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta "other") |
| Formato de pesos | MLX con safetensors |
| Biblioteca | mlx |
| Tamano del repo | 196,8 GB |
| Descarga documentada | 43,33 GiB en disco; 40,20 GiB cargados en memoria para texto; shard de visión de 3,11 GiB |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

No se dispone de detalles sobre el entrenamiento del modelo base en la información proporcionada: no consta el número de tokens, la composición del dataset ni si hubo etapas de RLHF, DPO o aprendizaje por refuerzo. La nomenclatura A7B del checkpoint de Mistral indica una formulación de mezcla de expertos con aproximadamente 7.000 millones de parámetros activos, pero la arquitectura exacta (número de expertos, configuración de atención, capas) no está documentada en la información disponible.

El valor diferencial de esta conversión es de naturaleza técnica de despliegue: el autor ha reorganizado el almacenamiento de los pesos para MLX en Apple Silicon, manteniendo todos los expertos del modelo con una precisión superior a la del build de 48 GB. Las mediciones de fidelidad del autor, realizadas sobre 70 textos de 10 materias, 71.454 posiciones y las 262.144 opciones de token siguientes, sitúan la conversión en un 98,5 % respecto a los pesos publicados por Mistral. La decodificación especulativa MTP-3 (predicción de tres tokens por paso) se activa automáticamente en el runtime botdev-metal.

## Capacidades

- Generación de texto en 44 idiomas, con cobertura amplia de idiomas europeos, asiáticos y de Oriente Medio.
- Razonamiento y resolución de problemas matemáticos: el autor mide rendimiento en prompts de matemáticas y de código.
- Generación de código, incluido C++, Python y tareas de depuración sobre código propio del usuario.
- Capacidades de visión: el repositorio incluye un shard de visión de 3,11 GiB que permanece descargado durante el chat de solo texto y puede cargarse por separado.
- Recuperación de información en contexto largo: en una prueba de cinco agujas ("five-needle") sobre 200,2K tokens con ventana de 262K, el modelo recuperó 5/5.
- Conversaciones multiturno de contexto extenso, con reutilización de caché de hasta el 99,97 % en el seguimiento de una prueba de contexto largo.
- Decodificación especulativa MTP-3 activada automáticamente en el runtime del autor.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Soporte de agentes o razonamiento multi-paso explícito: no disponible en la información proporcionada.
- Modo "thinking" u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: con una ventana de 262.144 tokens y 99,97 % de reutilización de caché documentado, el modelo puede mantener conversaciones multiturno muy largas con historial completo en un Mac de 64 GB, sin necesidad de infraestructura de servidor.
- Programación asistida en local: el autor documenta 44,9 tok/s de media con decodificación especulativa MTP-3 en prompts cortos de C++ y Python, lo que permite asistencia de código interactiva en un portátil con Apple Silicon.
- Análisis de documentos extensos en local: la recuperación de 5/5 agujas en una prueba de 200,2K tokens con 262K de contexto permite resumir, consultar y extraer datos de contratos, informes o bases de conocimiento completas sin salida de datos a la nube.
- Depuración de código propietario: al ejecutarse íntegramente en el Mac del usuario, el modelo puede analizar código que no puede enviarse a servicios externos; el autor recomienda probar con un bug del propio proyecto para evaluar calidad.
- Investigación y prototipado con contexto masivo: 262K tokens permiten cargar artículos completos, especificaciones técnicas o transcripciones largas para tareas de extracción y razonamiento sobre el documento.
- Evaluación comparativa de modelos en hardware de consumo: investigadores pueden ejecutar el modelo base de Mistral en MLX y comparar resultados frente a builds de menor precisión (por ejemplo, el de 48 GB) con un entorno reproducible.
- Traducción y generación multilingüe local: con 44 idiomas declarados, es adecuado para tareas de traducción y redacción en entornos con requisitos de privacidad.
- Procesamiento de documentos con imagen: cargando el shard de visión de 3,11 GiB, el modelo puede abordar tareas de descripción o extracción sobre imágenes en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de velocidad y fidelidad realizadas en un Mac M4 Pro de 64 GB:

| Medicion | Valor |
|---|---|
| Lectura de prompt de 4K (mediana de 3 ejecuciones) | 551,7; 552,0 y 551,8 tok/s |
| Lectura de prompt, agregado en prueba de 200,2K con contexto de 262K | 396,6 tok/s |
| Generación en prompts de código (base, sin MTP) | 36,7 tok/s de media |
| Generación en prompts de código (MTP-3 automático) | 44,9 tok/s de media (46,2 y 43,5 tok/s) |
| Generación con prompts sin formato y en formato chat (código + matemáticas) | 45,0 tok/s y 43,7 tok/s respectivamente |
| Ejecución multiturno de 32K en código | 46,0 tok/s de media |
| Prueba de cinco agujas de 200,2K con ventana de 262K | 5/5 agujas recuperadas; escritura a 39,1 tok/s |
| Caché reutilizada en seguimiento de la prueba anterior | 99,97 % (0,77 s de primer token; 36,5 tok/s) |
| Fidelidad frente a pesos publicados de Mistral | 98,5 % (lossless comparado) |
| Memoria GPU en arranque / pico en prueba de 262K | 41,46 GiB / 42,19 GiB |
| Memoria cableada adicional (una ranura de caché / dos ranuras) | 42,59 GiB / 42,70 GiB |
| Uso de swap durante las pruebas | 0 (cero swap) |

## Requisitos de hardware

- Memoria unificada: 64 GB es el requisito que da nombre al build; el autor verifica que no se usa swap en un M4 Pro de 64 GB con ventana de 262.144 tokens.
- Memoria en ejecución: el modelo ocupa 43,33 GiB en disco, carga 40,20 GiB para texto y añade 3,11 GiB si se carga el shard de visión.
- Memoria pico documentada: 42,19 GiB de memoria GPU y hasta 42,70 GiB de memoria cableada adicional con dos ranuras de caché.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en Macs de memoria inferior a 64 GB en esta configuración. El autor menciona un build alternativo de 48 GB de menor precisión.
- Plataforma: Apple Silicon exclusivamente (formato MLX); requiere el runtime botdev-metal y seguir la guía de configuración en bot.dev/local.
- Despliegue: librería MLX con el runtime botdev; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Decodificación especulativa: MTP-3 se activa automáticamente en botdev-metal, sin flags adicionales.
- Latencia y throughput: primer token de 0,77 s en el seguimiento de la prueba de 262K con caché; generación entre 36,7 y 46,0 tok/s según el escenario medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mistral 5 Nano 95B MLX 64GB (botdevhq) | No disponible (etiquetado A7B) | 262.144 tokens | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX para Apple Silicon de 64 GB | Fidelidad del 98,5 % frente a los pesos publicados de Mistral |
| Mistral NemoChonk Nano 95B A7B Preview (modelo base) | No disponible (etiquetado A7B) | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face | Pesos originales de Mistral AI |
| Build MLX 48GB del mismo modelo (mencionado por el autor) | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Mencionado en la model card | Menor precisión que el build de 64 GB; requiere menos memoria |

No hay datos de benchmarks comparativos con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License requiere leer las secciones 2 y 3 antes del uso si el usuario o un afiliado ofrece modelos como servicio o si el grupo supera los mil millones de dólares de ingresos en 12 meses consecutivos; en ese caso puede necesitar una licencia separada.
- Atribución obligatoria a Mistral y a la conversión; la licencia y la atribución deben conservarse con el modelo.
- Conversión no oficial: el repositorio es de botdevhq y no de Mistral AI; la fidelidad del 98,5 % implica que el 1,5 % restante es pérdida respecto a los pesos originales, con impacto potencial en tareas sensibles de precisión.
- Plataforma restringida: solo Apple Silicon mediante MLX; no puede ejecutarse en GPUs NVIDIA ni AMD con los formatos habituales.
- Requisito de memoria elevado para consumo: 64 GB de memoria unificada; en Macs de menor capacidad habrá que recurrir a builds alternativos de menor precisión.
- El shard de visión de 3,11 GiB no se carga por defecto en chat de texto; para tareas de imagen hay que cargarlo expresamente.
- Riesgo de alucinación: no se documenta en la información disponible; como con cualquier modelo de lenguaje, debe validarse en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Rendimiento en idiomas: aunque se declaran 44 idiomas, no se documentan métricas por idioma; el rendimiento fuera del inglés o del francés puede variar.
- Los datos de velocidad corresponden a un único dispositivo (M4 Pro de 64 GB); los resultados variarán según generación de chip y estado de memoria del sistema.
- Advertencia del propio autor: la prueba de calidad más fiable es ejecutar el modelo sobre un bug del proyecto propio del evaluador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/botdevhq/Mistral-5-Nano-95B-MLX-64GB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Guía de configuración para Mac: https://bot.dev/local
- Contacto para licencias de Mistral: https://mistral.ai/contact/
- Archivo de licencia: LICENSE.md en el repositorio de Hugging Face
