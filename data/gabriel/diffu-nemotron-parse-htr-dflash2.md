# Gabriel/diffu-nemotron-parse-htr-dflash2

## Resumen

`diffu-nemotron-parse-htr-dflash2` es un modelo borrador (draft model) para decodificación especulativa DFlash2, entrenado por el usuario Gabriel a partir del borrador que acompaña a NVIDIA Nemotron 3.5 Parse. Su función no es generar texto de forma autónoma, sino proponer bloques de hasta 16 tokens que el modelo lector (`diffu-nemotron-parse-htr`, un fine-tune de Nemotron 3.5 Parse orientado a reconocimiento de texto manuscrito, HTR) verifica en una sola pasada dentro de vLLM. Con 89.325.952 parámetros y un repositorio de 0,4 GB, es un modelo auxiliar pequeño pensado para acelerar la inferencia del lector sin alterar su precisión.

El modelo es relevante porque la decodificación especulativa es una de las pocas técnicas que reduce la latencia de modelos grandes sin degradar la calidad de salida, y aquí se aplica a un caso de producción concreto: digitalización de documentos manuscritos a gran escala. Según las mediciones del autor, con el borrador de 16 tokens el lector pasa de 1,13 a 2,99 páginas por segundo en modo de una página en vuelo (2,65 veces más rápido) y de 4,89 a 6,03 páginas por segundo en un pipeline de producción con 128 páginas en vuelo, manteniendo el CER (tasa de error de caracteres) en torno al 3,7-4,0 % en texto corrido.

No es una publicación oficial de NVIDIA: el autor indica explícitamente que se trata de un entrenamiento adicional sobre el borrador distribuido con Nemotron 3.5 Parse. La licencia declarada es `openmdw-1.1` (etiquetada como `other` en el Hub).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags del Hub); modelo borrador para decodificación especulativa DFlash2 |
| Parametros totales | 89.325.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; el autor sirve en bfloat16 y menciona un encoder FP8 en el pipeline de producción del lector) |
| Idiomas soportados | no disponible (el modelo base es un parser de documentos; el idioma depende del lector y de los documentos de entrada) |
| Licencia | openmdw-1.1 (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa que propone hasta 16 tokens por paso (también se evaluaron configuraciones de 8 y 32) y que el lector verifica en una única pasada. Los tags del Hub lo asocian a la familia Qwen3 y a la arquitectura DFlash2 de decodificación especulativa. El autor lo describe como un entrenamiento adicional sobre el borrador que viene incluido con NVIDIA Nemotron 3.5 Parse, cuyo modelo base declarado es `nvidia/Nemotron-3.5-Parse`.

La versión publicada el 9 de diciembre de 2026 se entrenó con las respuestas del propio lector publicado sobre 20.000 páginas. Frente al borrador del 8 de diciembre, en la misma batería de pruebas, la aceptación media subió de 7,9 a 8,6 tokens de 16 y de 8,9 a 10,2 tokens de 32; en velocidad, de 2,94 a 2,99 páginas por segundo con una página en vuelo y de 3,02 a 3,15 con 32 tokens. Bajo carga (64 páginas en vuelo) el rendimiento fue equivalente (6,71 frente a 6,68). No se documentan en la información disponible detalles sobre datos de entrenamiento más allá de esas 20.000 páginas, ni sobre RLHF, DPO u otras técnicas de alineamiento.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa: propone bloques de 8, 16 o 32 tokens que el lector verifica en una pasada.
- Aceleración de inferencia en vLLM mediante la configuración `--speculative-config` con método `dflash`.
- Integración con el pipeline de salvaguardas del lector: regla de no repetición de n-gramas (`no_repeat_ngram`), parada por repetición (`repetition_stop`) y filtro de bloques repetidos (`drop_repeated_blocks`).
- No es un modelo de propósito general: no se documentan capacidades de razonamiento, código, matemáticas, visión, tool calling ni agentes por sí mismo. Su única función es servir de borrador al lector.
- El modelo base del que deriva (`Nemotron-3.5-Parse`) está orientado a parsing de documentos y reconocimiento de texto manuscrito (HTR), pero las capacidades específicas del borrador no se detallan.

## Casos de uso

- Digitalización masiva de documentos manuscritos: el borrador se usa junto al lector `diffu-nemotron-parse-htr` en vLLM para procesar lotes de páginas escaneadas. En el pipeline de producción del autor (Ray Data, 2.000 páginas, 128 en vuelo) el borrador de 16 tokens elevó el rendimiento de 4,89 a 6,03 páginas por segundo, una mejora de 1,23 veces, sin cambios en las respuestas.
- Servicio interactivo de OCR/HTR de baja latencia: con una sola página en vuelo, el borrador de 16 tokens reduce el tiempo por página de 0,84 s a 0,30 s (2,65 veces más rápido), lo que resulta adecuado para aplicaciones donde el usuario espera la transcripción de un documento en segundos.
- Procesamiento de archivos históricos o administrativos: el lector al que acompaña está entrenado para texto manuscrito; el borrador permite escalar el volumen de páginas procesadas por GPU sin sacrificar el CER, que se mantiene en el 3,73-3,75 % en las 172 páginas de texto corrido de prueba.
- Pipelines de extracción de datos con tablas y listas: en las 198 páginas de prueba con listas y tablas, el lector con y sin borrador mantiene un CER del 6,96-7,09 %, de modo que el borrador se puede desplegar en flujos de extracción estructurada sin revisar la calidad de salida.
- Evaluación y benchmarking de decodificación especulativa: el modelo sirve como caso de estudio reproducible para medir tasas de aceptación (8,6 de 16 tokens por paso) y el impacto de la carga concurrente en la ganancia de velocidad.
- Despliegue en servidores vLLM con salvaguardas anti-repetición: el borrador funciona con las reglas `no_repeat_ngram`, `repetition_stop` y `drop_repeated_blocks` del lector, lo que lo hace adecuado para entornos de producción donde las páginas con líneas de puntos o tablas repetitivas provocan bucles de generación.

## Benchmarks y rendimiento

Mediciones del autor del 9 de diciembre de 2026 sobre las 200 páginas de prueba del lector, en una NVIDIA RTX PRO 6000 Blackwell (96 GB), vLLM `0.33.0rc1.dev234`, bfloat16, decodificación greedy, con `repetition_penalty` 1.1 y el detector de repetición integrado de vLLM. Se muestra páginas por segundo (y segundos medianos por página entre paréntesis):

| Paginas en vuelo | Sin borrador | Borrador 8 tokens | Borrador 16 tokens | Borrador 32 tokens |
|---|---|---|---|---|
| 1 | 1,13 (0,84 s) | 2,71 (0,34 s) | 2,99 (0,30 s) | 3,15 (0,29 s) |
| 8 | 4,18 | 6,17 | 6,37 | 6,43 |
| 64 | 5,82 | 6,63 | 6,71 | 6,65 |

Otras mediciones reportadas:

| Fecha y configuracion | 1 en vuelo | 8 en vuelo | 64 en vuelo |
|---|---|---|---|
| 11 dic 2026, penalty 1.0, regla no-repeat, 16 tokens, cache de imagen off | 3,36 (0,28 s) | 6,53 | 6,93 |
| 11 dic 2026, sin borrador (tabla de velocidad del lector) | 1,16 | 4,27 | 6,02 |

- Tasa de aceptación media: 8,6 de 16 tokens por paso (5,8 de 8 y 10,2 de 32).
- Producción (15 dic 2026, Ray Data, 2.000 páginas del pool, 128 en vuelo, vLLM 0.35 con encoder FP8, todas las salvaguardas, GPU compartida con un entrenamiento): 6,03-6,04 páginas por segundo con borrador de 16 frente a 4,89-4,90 sin él (1,23 veces). Las 2.000 respuestas fueron idénticas con y sin borrador.
- Precisión: en las 172 páginas de texto corrido, CER del 3,74-3,75 % sin borrador y 3,73-3,75 % con borrador de 16 (11 dic, penalty 1.0, vLLM 0.33); 3,94-3,99 % con y sin borrador en las ejecuciones del 9 dic. En las 198 páginas con listas y tablas, 6,96-7,09 % con y sin borrador.
- Equivalencia de salidas: sin borrador, aumentar el tamaño de lote cambia ligeramente algunas respuestas greedy (85 de 200 a 8 en vuelo frente a 1; 70 de 200 a 64). Con borrador de 16 y una página en vuelo, 132 de 200 respuestas son idénticas a las obtenidas sin borrador (9 dic).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma aislada; el borrador pesa 0,4 GB en el repositorio y se sirve junto al lector en el mismo proceso de vLLM. Las mediciones se hicieron en una GPU de 96 GB (RTX PRO 6000 Blackwell), pero no se indica el consumo mínimo.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) es la única GPU documentada en las mediciones del autor. No se reportan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible (no se han publicado mediciones en GPUs de consumo).
- Opciones de despliegue: vLLM con soporte nativo de Nemotron 3.5 Parse y DFlash2 (el autor usó `0.33.0rc1.dev234` y `0.35.0rc1.dev833`; NVIDIA validó `0.32.1rc1.dev505`). El borrador se pasa como carpeta local (`./reader/dflash2`), no como nombre del Hub. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 0,29-0,30 s por página con una página en vuelo (borrador de 16-32 tokens) frente a 0,84 s sin borrador; 6,71-6,93 páginas por segundo con 64 páginas en vuelo; 6,03 páginas por segundo en el pipeline de producción con 128 en vuelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffu-nemotron-parse-htr-dflash2 | 89,3 M | no disponible | Borrador DFlash2 para el lector `diffu-nemotron-parse-htr` | openmdw-1.1 | Hub de Hugging Face (autor: Gabriel) |
| Borrador incluido en `nvidia/Nemotron-3.5-Parse` | no disponible | no disponible | Borrador de decodificación especulativa del modelo base | la del modelo base (no disponible en esta informacion) | Hub de Hugging Face (NVIDIA) |
| `diffu-nemotron-parse-htr` (lector) | no disponible en esta informacion | no disponible | Lector HTR con el que se usa el borrador | no disponible en esta informacion | Hub de Hugging Face (autor: Gabriel) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, función y disponibilidad. No se han identificado otros borradores DFlash2 públicos para HTR en la búsqueda web realizada.

## Limitaciones y advertencias

- El modelo no es una publicación oficial de NVIDIA; es un entrenamiento adicional del autor sobre el borrador de Nemotron 3.5 Parse. Su soporte y mantenimiento dependen del autor.
- No es un modelo autónomo: no genera texto ni realiza tareas por sí mismo; requiere el lector `diffu-nemotron-parse-htr` y una versión de vLLM con soporte nativo de Nemotron 3.5 Parse y DFlash2.
- La ganancia de velocidad depende de la carga: 2,65 veces con una página en vuelo, pero solo unas 1,15 veces bajo carga alta, porque la etapa de imagen pasa a marcar el ritmo.
- Las respuestas no son idénticas token a token a las obtenidas sin borrador en todas las configuraciones: con 16 tokens y una página en vuelo, 132 de 200 respuestas coinciden con las de sin borrador (9 dic). En el servidor de producción del 15 dic, con la página aislada del lote, las 2.000 respuestas sí coincidieron.
- El autor advierte de que `--override-generation-config` es necesario porque vLLM ignora `do_sample` y elimina tokens especiales por defecto; sin esa configuración el comportamiento del servidor difiere del esperado por el lector.
- La regla de no repetición y el filtro de bloques se midieron solo en vLLM `0.35.0rc1.dev833`; en versiones anteriores el comportamiento puede variar.
- Riesgo de alucinación y sesgos: no hay información publicada sobre sesgos del borrador; al ser un modelo auxiliar, los errores de contenido recaen en el lector.
- Restricciones de licencia: la licencia `openmdw-1.1` se etiqueta como `other` en el Hub; no se detallan en la información disponible las condiciones para uso comercial, por lo que conviene revisar el archivo `LICENSE` del repositorio antes de desplegarlo en producción.
- Idiomas y contexto: no disponibles; el rendimiento multilingüe y la ventana de contexto efectiva dependen del lector y no se documentan para el borrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr-dflash2
- Lector asociado: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Sección de salvaguardas del lector: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr#safeguards-against-repeated-text-on-by-default
- Inicio rápido del lector: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr#quick-start
