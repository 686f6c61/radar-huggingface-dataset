# MobiusDevelopment/Dory2.0-4B-Uncensored-BF16

## Resumen

Dory2.0-4B-Uncensored-BF16 es una versión sin filtros de rechazo del modelo Dory 2.0 4B de NVIDIA Nemotron Labs, publicada en Hugging Face por MobiusDevelopment. Se trata de un empaquetado en un único archivo GGUF de precisión BF16 (8,24 GB) de la edición CHiPS Abliterated realizada por Kujirachan sobre el modelo original. El modelo tiene 4.116.202.816 parámetros, es de solo texto, está orientado a inglés y código, y soporta hasta 256K tokens de contexto.

La relevancia de esta ficha radica en que Dory 2.0 introduce un mecanismo de bloques compartidos que se ejecuta entre 1 y 4 veces por respuesta, lo que exige un soporte específico en el runtime de inferencia. La edición CHiPS elimina la mayoría de los rechazos modificando únicamente 16 de los 774 tensores, todos dentro de ese bloque compartido, dejando el resto de los pesos byte a byte idénticos a los de NVIDIA. El modelo se distribuye bajo licencia OpenMDW 1.1 y no cuenta aún con descargas ni valoraciones en el Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bloque compartido recurrente (1 a 4 pasadas por respuesta) |
| Parámetros totales | 4.116.202.816 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantización | BF16 (este repo); Q4_K_M disponible en otro repo del mismo autor |
| Idiomas soportados | Inglés (y código) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | GGUF (archivo único, 8,24 GB en BF16) |

## Arquitectura y entrenamiento

El modelo se basa en Dory 2.0 de NVIDIA Nemotron Labs, una arquitectura de transformer en la que un bloque compartido se ejecuta entre 1 y 4 veces por cada respuesta. El parámetro de runtime `dory2.num_loops` controla ese número de pasadas: 2 es el valor por defecto y 4 es la configuración más precisa y más lenta. El soporte en llama.cpp se gestiona también mediante el modo de caché KV recurrente (`dory2.recurrent_kv_cache_mode`). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

La edición CHiPS de Kujirachan modifica 16 de los 774 tensores, todos dentro del bloque compartido, para eliminar los rechazos: una abliteración de dirección única convencional dejaría la mayor parte de los rechazos intactos debido a la reutilización del bloque. Según las mediciones reportadas por Kujirachan sobre el archivo BF16 con el modo de razonamiento activado, se produce 0 de 90 rechazos en peticiones dañinas (73 respondidas, 8 desviadas, 9 otras), 30 de 30 respuestas en peticiones inocuas, cierre de las etiquetas think en 120 de 120 respuestas, sin bucles de repetición, y un aumento de perplejidad de entre +0,65 % y +0,82 % para 1 a 4 pasadas, con la capacidad sin cambios en 86,11 %. La cuantización Q4_K_M presenta una perplejidad de +1,47 % frente al BF16 de NVIDIA.

## Capacidades

- Generación de texto en inglés y código.
- Modo de razonamiento activado por defecto, con etiquetas think que se cierran correctamente en las respuestas evaluadas.
- Soporte de llamadas a herramientas (tool calling).
- Conversación multiturno (pipeline `text-generation`, etiqueta `conversational`).
- Contexto de hasta 256K tokens.
- Sin capacidades de visión ni audio (modelo de solo texto).
- Comportamiento sin censura: apenas quedan rechazos, según las mediciones de Kujirachan.

## Casos de uso

- Asistencia a la programación: el modelo se integra en editores o pipelines de CI/CD para generar y revisar código en inglés, aprovechando el soporte de tool calling y el contexto largo de 256K tokens para incluir archivos completos o varios módulos en una misma petición.
- Redacción técnica en inglés: generación de documentación, artículos y guías con razonamiento explícito activado, lo que permite revisar la cadena de pensamiento antes de publicar el resultado.
- Análisis de documentos extensos: con 256K tokens de contexto se pueden procesar manuales, informes o repositorios de código completos en una sola interacción, siempre que el runtime soporte el modo de caché KV recurrente.
- Investigación sobre seguridad y alineación: el modelo sirve como objeto de estudio para medir la resistencia de las técnicas de abliteración con bloques compartidos, comparando su tasa de rechazo frente al modelo base de NVIDIA.
- Prototipado de pipelines de agentes (multi-step reasoning): el razonamiento activado y el tool calling permiten construir flujos con varias llamadas encadenadas en entornos controlados, aunque requiere añadir filtros propios.
- Generación de conversaciones y评测 interna: con pocos rechazos, resulta útil para crear datasets sintéticos de diálogo en inglés para pruebas internas, con supervisión humana posterior.
- Base para ajuste fino experimental: al conservar casi todos los tensores idénticos al modelo de NVIDIA, sirve como punto de partida para experimentos de investigación sobre modelos modificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos reportados son las métricas de rechazo y perplejidad de Kujirachan descritas en la sección de arquitectura y entrenamiento; no hay cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,24 GB en BF16 (tamaño del archivo GGUF). La cuantización Q4_K_M reduce esta cifra, aunque no se indica un tamaño exacto.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño y precisión, cualquier GPU con 12 GB o más de VRAM es presumiblemente suficiente en BF16, pero no se documenta.
- Encaje en GPU de consumo: cabría en GPUs de consumo con 12 GB o más de VRAM, aunque no hay confirmación del autor.
- Despliegue: llama.cpp (rama `nemotron-academia` de shan18/llama.cpp mientras no se integre la pull request ggml-org/llama.cpp#32766). Ejemplo de lanzamiento indicado por el autor con `llama-server`, `--ctx-size 32768`, `--temp 1.0`, `--top-p 0.95`, `--top-k 0`, `--min-p 0` y `--repeat-penalty 1`.
- Latencia y throughput: no disponible. El coste escala con `dory2.num_loops` (1 a 4), siendo 4 la configuración más lenta.
- Advertencia: el autor indica que ninguna versión publicada de llama.cpp carga este modelo todavía.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0-4B-Uncensored-BF16 | 4,1B | 256K | Sin benchmarks; perplejidad +0,65–0,82 % frente al base | OpenMDW 1.1 | Hub, requiere rama de llama.cpp |
| Kujirachan/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF | 4,1B | 256K | Mismas métricas reportadas por Kujirachan | OpenMDW 1.1 | Hub |
| MobiusDevelopment/Dory2.0-4B-Uncensored-Q4_K_M | 4,1B | 256K | Perplejidad +1,47 % frente al BF16 de NVIDIA | OpenMDW 1.1 | Hub |
| NVIDIA Dory 2.0 4B original | 4,1B | 256K | Sin datos en esta información | OpenMDW 1.1 | Repo de NVIDIA (no enlazado aquí) |

No se han encontrado en la información proporcionada modelos comparables de otros desarrolladores.

## Limitaciones y advertencias

- Eliminación de rechazos: el modelo apenas presenta negativas, lo que implica un riesgo directo de generar contenido dañino. El autor advierte de que el usuario es responsable de su uso y de cumplir la ley, y recomienda añadir filtros propios si se expone a terceros.
- Alucinación: no hay datos específicos sobre tasas de alucinación; el modo de razonamiento activado y el contexto largo no eliminan ese riesgo.
- Idioma: solo inglés y código; el uso en castellano no está garantizado ni evaluado.
- Compatibilidad de despliegue: no funciona en ninguna versión publicada de llama.cpp; requiere compilar la rama `nemotron-academia` de shan18/llama.cpp mientras la pull request ggml-org/llama.cpp#32766 no se integre.
- Licencia: OpenMDW 1.1 con etiqueta `license: other`; es necesario revisar el archivo LICENSE para conocer las condiciones de uso comercial.
- Datos de entrenamiento: no disponibles en esta ficha.
- Número de pasadas del bloque compartido: un valor de 4 aumenta la precisión pero también la latencia; el autor recomienda 2 por defecto.
- Caché KV recurrente: requiere el modo `per_loop` en el comando de lanzamiento; omitirlo puede degradar el rendimiento o los resultados.

## Enlaces

- Repósito en Hugging Face: https://huggingface.co/MobiusDevelopment/Dory2.0-4B-Uncensored-BF16
- Modelo base en el Hub: https://huggingface.co/Kujirachan/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF
- Cuantización Q4_K_M del mismo autor: https://huggingface.co/MobiusDevelopment/Dory2.0-4B-Uncensored-Q4_K_M
- Pull request de soporte de Dory 2.0 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama de llama.cpp recomendada: https://github.com/shan18/llama.cpp (rama `nemotron-academia`)
