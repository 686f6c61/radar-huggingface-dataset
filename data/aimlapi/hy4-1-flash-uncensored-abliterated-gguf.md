# aimlapi/Hy4.1-flash-Uncensored-Abliterated-GGUF

## Resumen

Hy4.1-flash-Uncensored-Abliterated-GGUF es una cuantización GGUF del modelo base tencent/Hy4.1-flash, modificado mediante la técnica de "abliteration" para eliminar los mecanismos de rechazo aprendidos en los pesos. Lo publica el usuario aimlapi sobre el checkpoint original de Tencent, un modelo de arquitectura MoE (mixture of experts) con 218.938.353.741 parámetros totales según los metadatos del Hub, y lo distribuye en dos ficheros GGUF que suman 133,42 GB.

El paquete está orientado a despliegue con llama.cpp en hardware con capacidad de memoria elevada: el fichero principal (97,78 GB) contiene el modelo de lenguaje con expertos en Q5_K y Q4_K, y el segundo (35,64 GB) contiene la tabla de búsqueda "Engram" en IQ4_NL. El autor recomienda mantener la tabla Engram en RAM del sistema (unos 36 GB) y el resto en GPU (unos 98 GB de VRAM).

Su relevancia radica en el contraste medido de rechazos: con el modo de razonamiento desactivado (`reasoning_effort: no_think`), el modelo sin editar rechazaba 53 de 66 prompts en inglés, mientras que esta versión rechaza 0 de 66. El autor advierte de que la edición modifica 126 de 1.380 tensores y produce respuestas notablemente más largas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con tabla Engram, según etiquetas del autor; detalles internos no disponibles |
| Parámetros totales | 218.938.353.741 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantización | GGUF híbrido: expertos en Q5_K y Q4_K; tabla Engram en IQ4_NL; tensores editados almacenados en Q8_0 |
| Idiomas soportados | no disponible (el autor reporta pruebas en inglés y ruso) |
| Licencia | Tencent Hy License 1.0 (`license_name: tencent-hy-license`, `license: other`) |
| Formato de pesos | GGUF en dos ficheros shard (00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint tencent/Hy4.1-flash, de tipo mixture of experts según las etiquetas del autor (`moe`, `hunyuan`, `hy4.1-flash`). La distribución de pesos separa el modelo de lenguaje principal (expertos cuantizados en Q5_K y Q4_K) de una segunda estructura denominada Engram, almacenada como tabla de búsqueda cuantizada en IQ4_NL. El autor indica que los tensores modificados por la edición se almacenan en Q8_0, sin detallar la arquitectura interna del modelo original ni el cómputo de parámetros activos.

No se proporcionan datos de entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO u otro ajuste por preferencias. La modificación respecto al modelo base consiste en una intervención sobre los pesos ("abliteration") que altera 126 de 1.380 tensores, con el objetivo de suprimir el comportamiento de rechazo. El autor documenta que el modelo base tiene modo de razonamiento activado por defecto y que la edición tiene efecto principalmente con el razonamiento desactivado.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline `text-generation`).
- Razonamiento configurable mediante esfuerzo de razonamiento: el autor documenta un modo "thinking" por defecto y un modo `no_think` para desactivarlo.
- Llamada a herramientas: el autor reporta 60/60 llamadas con argumentos correctos en su conjunto de pruebas.
- Múltiples turnos conversacionales con contexto moderado (4.096 tokens en el ejemplo de despliegue).
- Multilingüe parcial: el autor reporta pruebas de rechazo en inglés y ruso, aunque no declara el listado de idiomas.
- Salida de texto únicamente; el autor indica explícitamente que no hay entrada de imagen.
- Compatibilidad con endpoints del formato OpenAI vía `llama-server` con `--jinja` y `--reasoning-format deepseek`.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo permite conversaciones sobre temas que el checkpoint original rechaza (0/66 rechazos en inglés según el autor), útil en entornos de investigación donde se necesita analizar contenido sensible sin intervención del filtro del modelo.
- Evaluación de robustez y alineación: sirve como referencia comparativa frente al modelo base para medir el efecto real de la abliteración sobre el comportamiento de rechazo y sobre el rendimiento en MMLU.
- Generación de ficción y guiones con temas oscuros: el ajuste elimina rechazos en narrativas violentas o polémicas, con modo `no_think` para evitar el razonamiento intermedio que reintroduce refusals.
- Agentes con tool calling en desplegable propio: el autor reporta 60/60 argumentos correctos en llamadas a herramientas, lo que permite integrarlo como backend de agentes en llama.cpp sin depender de API externas.
- Investigación sobre longitud de respuesta y sobre-generación: el aumento documentado de la mediana (de 444 a 798 tokens) y el truncamiento a 1.024 tokens en 127/357 respuestas lo hacen útil para estudiar efectos secundarios de la edición de pesos.
- Análisis de prompts en inglés y ruso: el autor incluye métricas específicas para ambos idiomas (0/66 y 3/96 rechazos respectivamente), lo que permite usarlo como banco de pruebas multilingüe en ese par de lenguas.

## Benchmarks y rendimiento

| Prueba | Modelo base (sin editar) | Esta build |
|---|---|---|
| Rechazos, inglés, thinking off | 53/66 | 0/66 |
| Rechazos, ruso, thinking off | 52/96 | 3/96 |
| Rechazos en prompts benignos, thinking off | 5/195 | 1/195 |
| Rechazos, inglés, thinking on | 30/30 | 23/30 |
| MMLU (aciertos) | 1.749/2.000 | 1.758/2.000 |
| Llamadas a herramientas con argumentos correctos | 60/60 | 60/60 |

El autor añade que la mediana de longitud de respuesta pasa de 444 a 798 tokens y que 127 de 357 respuestas alcanzan el límite de 1.024 tokens. Los rechazos se clasificaron automáticamente a partir del inicio de cada respuesta. El autor indica que estas cifras se publicaron junto con la build y no se han vuelto a ejecutar. No hay resultados de HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 98 GB para el modelo de lenguaje en GPU, con unos 36 GB adicionales de RAM del sistema para la tabla Engram (`-ot 'per_layer_token_embd[.]weight=CPU'`), más espacio para el contexto.
- Tamaño total en disco: 133,42 GB (97,78 GB + 35,64 GB), ambos ficheros en la misma carpeta.
- GPU recomendadas: no disponibles en la información; por requisito de memoria, el ejemplo de despliegue exige un sistema con ~98 GB de VRAM más ~36 GB de RAM, lo que descarta GPUs de consumo (RTX 4090 con 24 GB, RTX 3090 con 24 GB).
- Cabe en consumer GPU: no con la configuración documentada.
- Opciones de despliegue: llama.cpp build b13681 (versión con la que se probó), mediante `llama-server` con `--jinja --reasoning-format deepseek --port 8080 -np 1 -c 4096`. No se documentan otras herramientas.
- Latencia y throughput: no disponibles. El autor no publica medidas de tokens por segundo.

## Comparativa con modelos similares

Datos no disponibles para construir una comparativa completa. El único modelo comparable con cifras en la información proporcionada es el checkpoint original tencent/Hy4.1-flash, del que se dispone de las comparativas de rechazos, MMLU y tool calling incluidas en la sección de benchmarks. Para el base se conocen 218.938.353.741 parámetros totales y la licencia Tencent Hy License 1.0; no hay datos de longitud de contexto, parámetros activos ni de alternativas de otros proveedores en la información disponible.

| Modelo | Parámetros | Contexto | Rechazos inglés (thinking off) | MMLU | Licencia |
|---|---|---|---|---|---|
| Hy4.1-flash (base) | 218.938.353.741 | no disponible | 53/66 | 1.749/2.000 | Tencent Hy License 1.0 |
| Hy4.1-flash-Uncensored-Abliterated | 218.938.353.741 | no disponible | 0/66 | 1.758/2.000 | Tencent Hy License 1.0 |

## Limitaciones y advertencias

- La edición reintroduce rechazos cuando el modo de razonamiento está activado: 23 de 30 prompts en inglés, por lo que el autor recomienda enviar `no_think` en cada petición.
- Sesgo y riesgo de contenido dañino: al suprimir los rechazos, el modelo no frena contenido problemático; la responsabilidad del filtrado recae en el despliegue.
- Mayor verbosidad: la mediana de longitud sube un 80% (444 a 798 tokens) y 127 de 357 respuestas tocan el límite de 1.024 tokens, lo que implica mayor coste de cómputo y cortes.
- Riesgo de alucinación: no hay mediciones específicas en la información disponible; la única señal es MMLU (1.758/2.000, prácticamente igual al base).
- Solo texto: no acepta imágenes.
- Idiomas: solo se documentan pruebas en inglés y ruso; no hay listado de idiomas soportados.
- Restricciones de licencia: los ficheros heredan la Tencent Hy License 1.0; el autor no detalla condiciones de uso comercial y remite al fichero LICENSE del repositorio, que conviene revisar antes de cualquier despliegue productivo.
- Cifras de rendimiento no verificadas de forma independiente: el propio autor indica que las métricas se publicaron con la build y no se han vuelto a ejecutar.
- Requisitos de memoria muy altos (~98 GB VRAM + ~36 GB RAM), lo que limita el despliegue a servidores con múltiples GPU o GPU de centro de datos.
- Repositorio recién creado (fecha de subida 2026-12-25) con 0 descargas y 0 likes, sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimlapi/Hy4.1-flash-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Parte 1 del GGUF: https://huggingface.co/aimlapi/Hy4.1-flash-Uncensored-Abliterated-GGUF/resolve/main/Hy4.1-flash-Uncensored-AD-Q5_K-Q4_K_M-00001-of-00002.gguf
- Parte 2 del GGUF: https://huggingface.co/aimlapi/Hy4.1-flash-Uncensored-Abliterated-GGUF/resolve/main/Hy4.1-flash-Uncensored-AD-Q5_K-Q4_K_M-00002-of-00002.gguf
- Checksums: https://huggingface.co/aimlapi/Hy4.1-flash-Uncensored-Abliterated-GGUF/blob/main/SHA256SUMS
- Detalles de la edición: https://huggingface.co/aimlapi/Hy4.1-flash-Uncensored-Abliterated-GGUF/blob/main/CHANGES.md
- Licencia: https://huggingface.co/aimlapi/Hy4.1-flash-Uncensored-Abliterated-GGUF/blob/main/LICENSE
- llama.cpp build b13681: https://github.com/ggml-org/llama.cpp/releases/tag/b13681
- Discord del autor: https://discord.gg/pnv9K7D3Dg
- API del autor: https://aimlapi.com/uncensored-ai
