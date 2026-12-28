# canoz3/eristem-voice-intent-router-berturk-int8

## Resumen

Eristem Voice Intent Router es un clasificador de intenciones en turco, con 60 clases, desarrollado por el usuario canoz3 para el proyecto ErişSTEM. Se ha entrenado a partir de `dbmdz/bert-base-turkish-cased` (BERTurk, 110M de parámetros) y se distribuye en formato ONNX Dynamic INT8 de 106,3 MB. Su propósito es enrutar comandos de voz en aplicaciones accesibles para personas ciegas o con baja visión, de forma completamente offline y sin GPU.

El modelo resuelve un problema de ingeniería concreto: la clasificación de comandos de voz delimitados por contexto de pantalla, con una latencia de 33,7 ms p50 (35,6 ms p95) y 204,9 MB de RAM en una CPU de portátil (AMD Ryzen 7 5700U). Frente a alternativas generativas como Qwen2.5-1.5B-Instruct en Ollama (Q4_K_M), reporta 22,4 veces menos latencia p50 y aproximadamente 5 veces menos consumo de memoria.

Es relevante porque demuestra que un modelo pequeño, cuantizado a INT8 y ejecutado con `onnxruntime`, supera en precisión a modelos generativos 14 veces más grandes en una tarea de clasificación cerrada, y lo hace en hardware de consumo sin conexión a la nube, un requisito habitual en tecnología asistencial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), derivado de `dbmdz/bert-base-turkish-cased` |
| Parámetros totales | 110M (modelo base BERTurk) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | ONNX Dynamic INT8 |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | ONNX (106,3 MB) |

## Arquitectura y entrenamiento

El modelo parte de `dbmdz/bert-base-turkish-cased`, un encoder BERT de 110M de parámetros preentrenado en turco con vocabulario cased. Sobre esa base se ha realizado un fine-tuning de clasificación de secuencias con 60 clases de intención, y posteriormente se ha convertido a ONNX con cuantización dinámica INT8. La entrada tiene el formato `[ekran: <etiqueta_de_pantalla>] <comando>`, lo que introduce contexto de pantalla en la clasificación; los valores admitidos son `giris`, `ana_menu`, `deneme_kurulum`, `deneme_aktif`, `deneme_sonuc`, `soru_bankasi`, `tarih_kitabi` y `yazma_alani`.

El autor declara un conjunto de entrenamiento de 4.165 ejemplos y un split held-out de 519 ejemplos sin fuga de datos ("leak-free"). No se especifica en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO; al tratarse de un clasificador, lo habitual sería un ajuste supervisado con entropía cruzada, pero no se confirma en la model card. La innovación técnica destacable es la combinación de un umbral de confianza configurable (por defecto 0,55) con una clase de rechazo `none` que permite descartar comandos fuera de dominio, y el empaquetado en ONNX INT8 para inferencia en CPU sin dependencias de PyTorch.

## Capacidades

- Clasificación de texto en turco en 60 clases de intención, con etiquetas agrupadas en tres bloques: accesibilidad y voz (18), navegación y lectura (14) y notas, examen y aprendizaje (28).
- Enrutamiento consciente de pantalla: la etiqueta de pantalla se incorpora al texto de entrada y condiciona la predicción.
- Rechazo de comandos fuera de dominio mediante la clase `none` y un umbral de confianza ajustable (por defecto 0,55).
- Extracción de slots numéricos en algunas intenciones, como `go_page`, que devuelve `slot_number` (por ejemplo, 53 para "elli üçüncü sayfaya bakmak istiyorum").
- Filtrado de etiquetas permitidas mediante el parámetro `allowed_kinds`, para reutilizar el modelo en aplicaciones que solo necesitan un subconjunto de las 60 clases.
- Inferencia offline en CPU con `onnxruntime` y `tokenizers`, sin GPU ni API en la nube.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio; es un clasificador de texto, no un modelo generativo.

## Casos de uso

- Enrutamiento de comandos de voz en aplicaciones de accesibilidad para personas ciegas: el modelo recibe la transcripción del comando junto con la pantalla activa y devuelve la intención y, si procede, el número de página o pregunta, con 33,7 ms p50 en CPU de portátil, lo que permite respuesta en tiempo real sin conexión.
- Lectura de pantalla y control de audio en lectores de pantalla: las clases `read_screen`, `read_selected`, `repeat_last`, `stop_audio`, `speech_faster`, `speech_slower` y `speech_normal` cubren las operaciones más frecuentes de un lector, y el filtrado con `allowed_kinds` evita que el modelo devuelva etiquetas irrelevantes para esa aplicación.
- Navegación por documentos y libros de texto: las clases `next_page`, `previous_page`, `go_page`, `next_unit`, `previous_unit` y `select_region` permiten saltar a una página concreta mediante voz; el slot numérico extraído (`slot_number`) evita un segundo paso de análisis.
- Gestión de exámenes y bancos de preguntas en aplicaciones educativas: las 28 clases del grupo de notas, examen y aprendizaje (`start_exam`, `finish_exam`, `next_question`, `next_unanswered`, `next_wrong`, `show_choices`, `select_choice`, `flag_question`, `ask_hint`, `explain_answer`) permiten operar un examen completo sin ver la pantalla, con la pantalla `deneme_aktif` como contexto.
- Asistente de escritura por voz: las clases `open_writing`, `focus_writing` y `read_written` con la pantalla `yazma_alani` habilitan dictado y revisión de texto en un editor, manteniendo el modelo en 106 MB y sin salida a red.
- Despliegue en dispositivos de bajo consumo o sin conectividad: al ejecutarse con `onnxruntime` y 204,9 MB de RAM, el modelo cabe en portátiles antiguos, mini-PC y dispositivos embebidos, lo que lo hace adecuado para aulas, bibliotecas o entornos con red restringida.
- Filtro de comandos fuera de dominio en asistentes de voz: la clase `none` con umbral 0,55 rechaza 37 de 41 casos fuera de dominio en el conjunto held-out, y con umbral 0,75 rechaza 41 de 41, lo que permite derivar esas entradas a un modelo generativo o a un mensaje de ayuda sin activar acciones erróneas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split held-out de 519 ejemplos del conjunto "ErişSTEM Leak-Free Turkish Voice Intent Held-Out Split" (clasificación de intenciones de voz en turco con contexto de pantalla, 60 clases). No están verificados de forma independiente.

| Modelo (mismo conjunto de 4.165 ejemplos de entrenamiento) | Tamaño | Exactitud held-out (n=519) | Macro-F1 | Rechazo de `none` (n=41) |
|---|---|---|---|---|
| BERTurk 110M ONNX INT8, umbral 0,55 (producción) | 106,3 MB | 97,30 % | 0,9470 | 37/41 |
| BERTurk 110M ONNX INT8, umbral 0,45 | 106,3 MB | 97,69 % | 0,9485 | 37/41 |
| BERTurk 110M ONNX INT8, umbral 0,75 (modo estricto) | 106,3 MB | 95,76 % | 0,9141 | 41/41 |
| BILGEM-AI/Bilge-embedding-1B (LoRA, umbral 0,35) | ~1.213 MB | 96,72 % | 0,9588 | 40/41 |
| Qwen2.5-1.5B-Instruct (SFT generativo, Q4_K_M) | 940,4 MB | 96,15 % | 0,8844 | 36/41 |
| Qwen2.5-1.5B-Instruct (clasificador LoRA, umbral 0,35) | ~1.476 MB | 95,18 % | 0,9037 | 40/41 |

Métricas de latencia y memoria declaradas por el autor en AMD Ryzen 7 5700U: 33,7 ms p50 y 35,6 ms p95, con 204,9 MB de RAM. Frente a `qwen2.5:1.5b` en Ollama (Q4_K_M) sobre el mismo hardware, el autor reporta 22,4 veces menos latencia p50 (755 ms frente a 33,7 ms) y aproximadamente 5 veces menos consumo de RAM.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU con `onnxruntime`. El consumo de RAM declarado es de 204,9 MB en el entorno medido.
- GPU recomendadas: no aplica; no se documenta ejecución en GPU.
- GPU de consumo: el modelo está diseñado para CPU. En la medición del autor se ejecuta en un AMD Ryzen 7 5700U integrado en portátil.
- Opciones de despliegue: `onnxruntime` con `tokenizers`, `numpy` y `huggingface_hub`. El repositorio incluye `inference.py` con la clase `EristemIntentRouter` y el método `from_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: 33,7 ms p50 y 35,6 ms p95 en Ryzen 7 5700U. No se publica throughput en peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud held-out | Macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BERTurk 110M ONNX INT8 (este modelo) | 110M | No disponible | 97,30 % (umbral 0,55) | 0,9470 | MIT | ONNX, 106,3 MB |
| BILGEM-AI/Bilge-embedding-1B (LoRA) | ~1B | No disponible | 96,72 % | 0,9588 | No disponible | ~1.213 MB |
| Qwen2.5-1.5B-Instruct (SFT generativo, Q4_K_M) | 1,5B | No disponible | 96,15 % | 0,8844 | No disponible | 940,4 MB |
| Qwen2.5-1.5B-Instruct (clasificador LoRA) | 1,5B | No disponible | 95,18 % | 0,9037 | No disponible | ~1.476 MB |

La comparación procede de la model card del autor, que fine-tuneó los tres modelos sobre el mismo conjunto de 4.165 ejemplos. El modelo de este ficha es el más pequeño (entre 9 y 14 veces menor que las alternativas) y obtiene la mayor exactitud, aunque Bilge-embedding-1B le supera en Macro-F1 (0,9588 frente a 0,9470) y en rechazo de `none` (40/41 frente a 37/41). No se dispone de comparativas con otros clasificadores turcos publicados fuera de este experimento.

## Limitaciones y advertencias

- Ámbito restringido: es un clasificador de 60 intenciones cerradas para un dominio concreto (accesibilidad y educación en turco). No genera texto, no responde preguntas abiertas y no admite comandos fuera de esas 60 clases.
- Dependencia del contexto de pantalla: la entrada debe incluir una de las ocho etiquetas de pantalla admitidas; usarlo con etiquetas distintas o sin etiqueta degrada la precisión y no está documentado.
- Sesgos: no se documentan análisis de sesgo. El conjunto de entrenamiento (4.165 ejemplos) es pequeño y proviene de un proyecto concreto, por lo que la distribución de usuarios, acentos y formulaciones puede no representar al conjunto de hablantes de turco.
- Alucinación: al ser un clasificador, no alucina texto, pero puede asignar una intención incorrecta con alta confianza cuando el comando es ambiguo o está fuera de dominio; el umbral de 0,55 deja pasar 4 de 41 casos `none` en el conjunto held-out, y el modo estricto (0,75) reduce la exactitud al 95,76 %.
- Licencia MIT: permite uso comercial y modificación con atribución y sin garantía; no se documentan restricciones adicionales, pero conviene revisar la licencia del modelo base `dbmdz/bert-base-turkish-cased` antes de redistribuir.
- Métricas no verificadas: los resultados de benchmarks están declarados por el autor (`verified: false`) y no se han reproducido de forma independiente.
- Longitud de contexto no disponible: no se especifica el máximo de tokens de entrada, lo que limita el diseño de comandos largos.
- Solo turco: no hay soporte multilingüe; el modelo no está entrenado para otros idiomas.
- Mantenimiento: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, y no se documenta una comunidad activa ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canoz3/eristem-voice-intent-router-berturk-int8
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Archivo de inferencia incluido en el repositorio: https://huggingface.co/canoz3/eristem-voice-intent-router-berturk-int8/blob/main/inference.py
- Gráfica de benchmarks citada en la model card: https://huggingface.co/canoz3/eristem-voice-intent-router-berturk-int8/blob/main/assets/benchmark_tr.svg
