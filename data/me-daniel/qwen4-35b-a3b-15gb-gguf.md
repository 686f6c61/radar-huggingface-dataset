# Me-Daniel/Qwen4-35B-A3B-15GB-GGUF

## Resumen

Qwen4-35B-A3B-15GB-GGUF es una quantización GGUF del modelo Qwen4-35B-A3B de Alibaba (Qwen), publicada por el usuario Me-Daniel para ejecución con llama.cpp en GPU y Apple Silicon. El modelo base es un Mixture-of-Experts de 35.000 millones de parámetros totales con 3.000 millones activos por token, que emplea una mezcla de atención lineal y atención dispersa cada cuatro capas y una tabla de n-gramas de 20.000 millones de parámetros que llama.cpp lee desde el SSD en lugar de mantenerla en VRAM.

El repositorio ofrece cinco tamaños de archivo (9,7, 11,9, 12,9, 15 y 20 GB) pensados para encajar en GPUs de 10 a 24 GB y Macs de 16 a 32 GB, todos con el mismo consumo de VRAM que sus equivalentes de Unsloth pero con una derivación menor frente al modelo original gracias a un método propio de asignación de bits denominado DMix (mixed by measured drift). La versión actual añade soporte multimodal de imagen (image-text-to-text) mediante un archivo `mmproj` independiente de 0,6 GB, por lo que el pipeline declarado en el Hub es image-text-to-text.

Es relevante ahora porque permite ejecutar un MoE de 35B con contexto de 32K–64K en hardware de consumo, incluido modo thinking, tool calling con `--jinja` y decodificación especulativa MTP, a partir de tensores afinados de Unsloth y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con capas de atención lineal y atención dispersa (una de cada cuatro), más tabla de n-gramas externa leída desde SSD |
| Parametros totales | 35B en el modelo base (56.376.690.560 según metadatos del Hub, incluyendo la tabla de n-gramas de 20B) |
| Parametros activos | 3B |
| Longitud de contexto | 32K por defecto en los comandos publicados; 64K con `--no-mmproj` en GPU de 16 GB; 16K con caché KV q8_0 en GPU de 10–12 GB |
| Tipos de cuantizacion | GGUF DMix: IQ1_S (9,7 GB), IQ2_XXS (11,9 GB), IQ2_XS (12,9 GB), IQ2_M (15 GB), IQ4_XS (20 GB); mmproj en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), repartido en dos archivos por tamaño: pesos GPU + tabla de n-gramas de 11,5 GB, más `mmproj-Qwen4-35B-A3B-Q8_0.gguf` (0,6 GB) para imagen |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts de 35B parámetros totales con 3B activos, compuesto por 40 capas en las que cada cuarta capa usa atención dispersa y las 30 restantes atención lineal. Incluye una tabla de n-gramas de 20B parámetros (11,5 GB) que llama.cpp carga desde el SSD y consulta en tiempo de inferencia, lo que reduce de forma sustancial la VRAM necesaria a cambio de depender del almacenamiento. Según la model card, el archivo de 15 GB mantiene en GPU las 40 capas (14,3 GB) y deja los embeddings de tokens (0,5 GB) en memoria de CPU.

Esta release no entrena el modelo: parte de los tensores ajustados de Unsloth (`unsloth/Qwen4-35B-A3B-GGUF`) y redistribuye los bits con el método DMix (mixed by measured drift), que asigna precisión según la deriva medida en texto reservado. El autor reporta mejoras de 3,2 % a 3,6 % frente a las quantizaciones Unsloth UD-IQ equivalentes (UD-IQ1_S, UD-IQ2_XXS, UD-IQ2_XS, UD-IQ2_M, UD-IQ4_XS) con el mismo consumo de memoria. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La versión añade capacidades multimodales de imagen y soporte de decodificación especulativa MTP mediante `--spec-type draft-mtp`.

## Capacidades

- Generación de texto conversacional con modo thinking activado por defecto (etiquetas think), con muestreo recomendado `--temp 1.0 --top-p 0.95 --top-k 20`.
- Comprensión de imágenes: fotos, capturas de pantalla y gráficos, mediante el `mmproj` Q8_0 optativo y `--no-mmproj` para desactivarlo.
- Tool calling y plantillas Jinja mediante `--jinja` en llama.cpp.
- Razonamiento multi-paso en modo thinking.
- Contexto largo de hasta 32K (y 64K en configuraciones concretas).
- Decodificación especulativa con borrador MTP (`--spec-type draft-mtp`).
- Compatibilidad con endpoints (`endpoints_compatible` en el Hub).
- Idiomas soportados no disponibles en la ficha del repositorio.

## Casos de uso

- Asistente local en estación de trabajo con GPU de 16 GB: el archivo DMix-IQ2_XS (12,9 GB) ocupa 13,1 de 16 GiB a 32K con margen para el escritorio, permitiendo conversaciones multi-turno con modo thinking sin servicios en la nube.
- Análisis de capturas y gráficos en portátil Apple Silicon de 24 GB: el archivo DMix-IQ2_M (15 GB) más el `mmproj` de 0,6 GB cabe en 16 GiB de memoria unificada (unos 15,3 GiB) y permite preguntar sobre imágenes por HTTP con `llama-server`.
- Automatización con tool calling: `--jinja` habilita plantillas de función en llama-server, de modo que el modelo puede invocar herramientas locales (shell, APIs, bases de datos) en flujos de agentes.
- Servidor de inferencia mixto para varios desarrolladores: el archivo DMix-IQ4_XS (20 GB) en una GPU de 24 GB ofrece la mejor fidelidad del catálogo (2,7 % de deriva frente a UD-IQ4_XS) y sirve varios clientes por HTTP.
- Generación de código asistida offline: con 3B parámetros activos por token, el coste de cómputo por token es comparable al de un modelo denso de 3B, lo que hace viable completar código en tiempo interactivo sobre una RTX 4070 con 16K de contexto y caché KV q8_0.
- Investigación de cuantizaciones: los archivos permiten reproducir la comparativa de deriva DMix frente a las variantes Unsloth sobre texto reservado, reutilizando el archivo de tabla de n-gramas común de 11,5 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No obstante, la model card aporta dos referencias cuantitativas del propio autor:

| Metrica reportada | Valor |
|---|---|
| Deriva frente a UD-IQ1_S (9,7 GB) | 3,2 % |
| Deriva frente a UD-IQ2_XXS (11,9 GB) | 3,2 % |
| Deriva frente a UD-IQ2_XS (12,9 GB) | 3,2 % |
| Deriva frente a UD-IQ2_M (15 GB) | 3,6 % |
| Deriva frente a UD-IQ4_XS (20 GB) | 2,7 % |
| Throughput en L40S con 32K context | 135 tokens/s (18 tokens/s si se descargan a CPU las últimas cuatro capas de expertos) |

## Requisitos de hardware

- VRAM: 9,9 GiB en una GPU de 10 GB a 32K (9,2 GiB a 16K con caché KV q8_0); 11,3 de 12 GiB con el archivo de 11,9 GB a 16K; 13,1 de 16 GiB con el de 12,9 GB a 32K (13,9 a 64K); 15,1 de 16 GiB con el de 15 GB; 20,0 de 24 GiB con el de 20 GB.
- Macs: unos 9,4 de 10,7 GiB con 16 GB de memoria unificada (archivo de 9,7 GB), 14,4 de 16 GiB con 24 GB (archivo de 15 GB) y 19,3 de 21,3 GiB con 32 GB (archivo de 20 GB).
- El lector de imágenes añade unos 0,9 GiB: cabe en GPU de 16 GB con el archivo de 12,9 GB a 32K y en las máquinas del archivo de 20 GB; el de 15 GB en Mac de 24 GB queda ajustado.
- GPUs mencionadas por el autor: RTX 3080 (10 GB), RTX 3060 12 GB y RTX 4070 (12 GB), RTX de 16 GB y de 24 GB, L40S para la medición de throughput.
- Despliegue: llama.cpp con soporte Qwen4 (b12973 o posterior), `llama-server` con `-hf`, `--jinja`, `-fa on`, `-ctk q8_0`, `-ctv q8_0`, `--no-mmproj` / `--no-mmproj-offload` y `--spec-type draft-mtp`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Descarga: los archivos por tamaño incluyen el de 0,6 GB de imagen; el repositorio completo ocupa 157,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Deriva relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Me-Daniel Qwen4-35B-A3B-15GB-GGUF (DMix) | 35B / 3B | 32K–64K según equipo | 2,7 %–3,6 % menor que UD-IQ equivalente | Apache 2.0 | Hub de Hugging Face, GGUF |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ) | 35B / 3B | No disponible | Línea base del autor | Apache 2.0 (heredada del base) | Hub de Hugging Face, GGUF |
| Qwen/Qwen4-35B-A3B (original) | 35B / 3B | No disponible | 0 % (referencia) | Apache 2.0 | Hub de Hugging Face |

## Limitaciones y advertencias

- Las cuantizaciones IQ1_S, IQ2_XXS e IQ2_XS implican pérdida de calidad medible (deriva del 3,2 % frente al modelo original frente a IQ4_XS); no se recomienda para tareas de código o razonamiento estricto sin validar.
- La tabla de n-gramas de 11,5 GB se lee desde el SSD, por lo que el almacenamiento lento penaliza la latencia; reutilizar el archivo desde otro tamaño o desde Unsloth evita una descarga repetida.
- Las configuraciones marcadas como "tight" exigen cerrar otras aplicaciones, usar `--no-mmproj` o bajar el contexto a 8192; un escritorio activo puede hacer fallar el arranque.
- Con 32K en GPU de 12 GB y cuatro capas de expertos en CPU el throughput cae de 135 a 18 tokens/s.
- En Mac, el GPU solo recibe por defecto una parte de la memoria unificada; los valores "about" de la tabla son estimaciones y no mediciones.
- Riesgo de alucinación y sesgos propios de un modelo de lenguaje: no se publican en la información disponible ni evaluaciones de sesgo ni pruebas de robustez.
- La ficha no declara los idiomas soportados, por lo que el comportamiento multilingüe no está verificado.
- Aunque la licencia es Apache 2.0, se trata de una quantización de terceros derivada de tensores de Unsloth y del modelo base de Qwen; conviene revisar las condiciones de ambos eslabones antes de uso comercial.
- Requiere llama.cpp b12973 o posterior; versiones anteriores no soportan Qwen4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-15GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Quantizaciones de referencia (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Paper, blog, repositorio de llama.cpp y demos: no disponibles en la información proporcionada.
