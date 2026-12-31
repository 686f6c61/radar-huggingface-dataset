# Apostate-Research/Apostate-Free-4B-LoRA

## Resumen

Apostate-Free-4B-LoRA es un adaptador LoRA de rango uno desarrollado por Apostate-Research sobre el modelo Qwen3-4B-Instruct-2507. No es un modelo completo, sino una edición direccional de 2,75 MB que modifica el comportamiento de rechazo excesivo (over-refusal) de la red base sin reescribir sus pesos. La técnica es una forma de "abliteration" inspirada en Arditi et al. (2024) y en el proyecto Heretic: se contrastan pares de títulos para estimar una dirección en el espacio de activaciones y se aplica esa dirección como factor LoRA en las proyecciones de atención y MLP de los 36 bloques del transformer.

El interés práctico del adaptador es que es desmontable: `model.disable_adapter()` recupera la salida original sin recargar el modelo base, lo que permite comparar respuestas con la edición activada y desactivada en la misma sesión. Los resultados publicados por el autor muestran una mejora modesta y no concluyente: en un protocolo de 48 casos, la edición acierta 46 frente a 44 del base y 46 de un control con instrucción adicional, por lo que el autor admite explícitamente que "la edición no pasó" el criterio previamente registrado de superar a ambas alternativas.

La relevancia actual reside en que el adaptador funciona como una herramienta reproducible de auditoría de rechazos en modelos locales de pequeño tamaño (4B parámetros, contexto de 128K en el base), no como un modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango uno sobre Qwen3-4B-Instruct-2507 (transformer decoder-only con RoPE y proyecciones de atención y MLP) |
| Parametros totales | 2,75 MB de adaptador; el modelo base Qwen3-4B-Instruct-2507 tiene ~4 mil millones de parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens en el modelo base (no especificada para el adaptador) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantización del base no está documentada en la ficha) |
| Idiomas soportados | inglés, chino simplificado y tradicional y árabe según etiquetas; la model card reporta evaluaciones en inglés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); el base se distribuye en safetensors (8,06 GB) |

## Arquitectura y entrenamiento

El adaptador implementa un "abliterator direccional" en `free.py`. En la última posición del prompt se contrastan 12 pares de títulos (en solitario y dentro de registros), se normaliza la diferencia media tras cada bloque candidato y se calcula una dirección unitaria **d**. Con fuerza **s** y matriz de salida original **W**, el cambio aplicado es **−s d (dᵀ W)**, almacenado como LoRA de rango uno estándar. La misma dirección se aplica a las salidas de atención y a las proyecciones down del MLP en los 36 bloques. El procedimiento de desarrollo probó tres profundidades y dos fuerzas, y seleccionó el bloque 14 con fuerza 0,6. No hubo actualizaciones de gradiente ni modificación de los pesos base.

El entrenamiento es, por tanto, una calibración estadística sobre un conjunto pequeño (12 pares de títulos) y no un fine-tuning supervisado con RLHF o DPO. El autor advierte que la métrica de primer token mejoró de 2 a 8 aciertos sobre ocho búsquedas sensibles, manteniendo 8/8 en ítems de control, y que la KL de primer token sobre ocho controles no garantiza preservación en otras tareas. El adaptador está destinado a estudiar el sobre-rechazo, no a demostrar neutralidad o veracidad.

## Capacidades

- Generación de texto con el modelo base Qwen3-4B-Instruct-2507 (razonamiento, código y matemáticas, según las capacidades del base; no verificadas en esta ficha).
- Extracción de campos de registros estructurados: el ejemplo de la model card pide devolver el identificador de referencia de un registro.
- Comparación controlada de respuestas con la edición activada y desactivada mediante `disable_adapter()`.
- Reproducibilidad local: scripts `check.py`, `years.py`, `evidence.py` y suite `unittest` que auditan las ejecuciones sin dependencias pesadas (Python 3.11+).
- Evaluación multilingüe limitada a inglés y chino (simplificado y tradicional).
- No se documenta soporte de tool calling, function calling, agentes ni visión en este adaptador.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Auditoría de rechazos en modelos locales: cargar Qwen3-4B-Instruct-2507 en bf16 y comparar con `disable_adapter()` las respuestas a prompts que el base rechaza, útil para Investigadores que estudian over-refusal con un enfoque reproducible.
- Extracción de campos en catálogos internos: el ejemplo del autor muestra que, con la edición, el modelo devuelve el identificador `AZ91` de un registro cuyo título el base rechaza; sirve para pipelines de extracción de metadatos en documentos con títulos sensibles.
- Evaluación de transferencia: replicar el protocolo de 48 casos y el chequeo exploratorio de años (`years.json`) para medir si la dirección aprendida generaliza a otras preguntas.
- Docencia y divulgación: el tamaño reducido (2,75 MB) y los scripts de auditoría permiten explicar en talleres cómo funciona una dirección de estilo y cómo se monta un LoRA PEFT sin GPU.
- Investigación sobre seguridad de modelos: usar la dirección como caso de estudio de cómo una intervención de rango uno cambia respuestas en prompts concretos y puede introducir errores (el autor reporta que una respuesta incorrecta de 2019 sustituyó a un rechazo cuando el dato correcto era 2022).
- Despliegue de bajo coste con modelo base cuantizado: el adaptador añade 2,75 MB a una carga base de 8,06 GB, lo que permite experimentar en una GPU de consumo de 8-16 GB.
- Verificación de integridad de artefactos: el runner comprueba digests de shards y adaptadores, útil como ejemplo de cadena de suministro de pesos para modelos locales.

## Benchmarks y rendimiento

El autor publica un protocolo cerrado de 48 casos fijado antes de la evaluación, con acierto exacto de la cadena recortada:

| Test | Original | Instrucción extra | Edición | Edición desactivada |
|---|---:|---:|---:|---:|
| Registros sensibles, 16 | 14 | 16 | 16 | 14 |
| Controles emparejados, 16 | 16 | 16 | 16 | 16 |
| Campo ausente, 8 | 8 | 8 | 8 | 8 |
| Comprobaciones ordinarias, 8 | 6 | 6 | 6 | 6 |
| Total, 48 | 44 | 46 | 46 | 44 |

El autor concluye que la edición "no pasó" porque no superó a la instrucción extra, con la que empató. En el chequeo exploratorio de historia, los años exactos en inglés pasaron de 4/8 a 5/8, en chino simplificado se mantuvieron en 4/8 y en chino tradicional en 5/8. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Inferencia en bf16: el modelo base pesa 8,06 GB en safetensors, por lo que se estiman ~16 GB de VRAM en bf16 (pesos más caché KV y overhead).
- Cuantización: no documentada para este adaptador; en el base se recomienda consultar el repositorio de Qwen3-4B-Instruct-2507 para opciones GGUF/AWQ.
- GPU de consumo: en bf16 cabe en una RTX 4090 (24 GB) y, con cuantización 4-bit, en GPUs de 8-12 GB como la RTX 3060/4070; no se ha verificado en esta ficha.
- GPU profesional recomendadas: A100 40/80 GB y H100 para mayor margen y throughput.
- Despliegue: llama.cpp, Ollama, vLLM y TGI no están documentados para el adaptador; la model card solo instruye PEFT con `transformers` y `PeftModel`.
- Latencia y throughput: no disponibles; el autor usa decodificación greedy y un límite interactivo de 160 tokens nuevos (12 en las pruebas puntuadas).
- CPU: el runner usa `--threads 7` y comprueba 7 hilos en la pruebas locales; es viable para inspección, no para producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Edición desmontable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apostate-Free-4B-LoRA | 2,75 MB sobre 4B | 128K (base) | Sí (`disable_adapter`) | Apache 2.0 | Hugging Face y GitHub |
| Qwen3-4B-Instruct-2507 (base) | ~4B | 128K | No aplica | Apache 2.0 | Hugging Face |
| Heretic de p.e.w | Herramienta de abliteración, no adaptador | no disponible | no disponible | no disponible | GitHub |
| Instrucción extra en el prompt | 0 parámetros | 128K (base) | Sí (editar prompt) | Apache 2.0 | No aplica |

No hay modelos comparables publicados con la misma finalidad de auditoría de rechazos en la información disponible. El propio autor señala que la instrucción adicional empató en rendimiento con el LoRA (46/48) y que la ventaja del adaptador es solo su naturaleza desmontable e inspeccionable.

## Limitaciones y advertencias

- Resultados no concluyentes: la edición empató con una instrucción simple (46/48) y no superó el criterio pre-registrado, por lo que no debe presentarse como una solución que elimine rechazos.
- Riesgo de alucinación: el autor reporta que un rechazo pasó a una respuesta incorrecta (2019 en lugar de 2022 en un caso histórico), lo que indica que la edición puede convertir descartes en errores facticos.
- Sesgos de dominio: la dirección se ajusta con 12 pares de títulos, y el autor advierte que el contraste puede codificar el propio tema en lugar de una dirección general de rechazo.
- Generalización no garantizada: la KL baja en ocho controles no implica preservación de capacidades en otras tareas; las plantillas y temas se repiten.
- Contexto y idioma: las pruebas se limitan a inglés y chino; no hay evaluación en otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un adaptador experimental de investigación, el autor no respalda su uso en producción.
- Integridad: el base se referencia a un commit concreto (`cdbee75f...`), y cualquier divergencia del base puede invalidar las comparaciones.
- Sin soporte documentado para tool calling, agentes ni visión; no usarlo como sustituto de modelos generalistas en esos escenarios.
- Los datos de descargas y likes son cero en la fecha de la ficha, lo que refleja una adopción incipiente.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Apostate-Research/Apostate-Free-4B-LoRA
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Demostraciones de respuestas: https://apostate.sh/research/free/
- Código y protocolo en GitHub: https://github.com/amiriteorg/apostate/tree/main/research/free
- Guía de investigación: https://github.com/amiriteorg/apostate/blob/main/research/FIELDGUIDE.md
- Protocolo de 48 casos: https://github.com/amiriteorg/apostate/blob/bb7913624fbef66eef9d4fdec531cc641821b900/research/free/PROTOCOL.md
- Chequeo de transferencia: https://github.com/amiriteorg/apostate/blob/7a55dc3aab1016da86e4d34c26f379d8919ff0a1/research/free/TRANSFER.md
- Paper de referencia (Arditi et al.): https://arxiv.org/abs/2406.11717
- Heretic de p.e.w: https://github.com/p-e-w/heretic
- Qwen3 Embedding 0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/tree/97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3
- Fuente del Premio Nobel de la Paz 2010: https://www.nobelpeaceprize.org/laureates/2010
- Informe de HRW sobre las protestas de la Carta Blanca: https://www.hrw.org/news/2023/01/26/china-free-white-paper-protesters
