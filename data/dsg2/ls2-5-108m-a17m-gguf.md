# Dsg2/LS2.5-108M-A17M-GGUF

## Resumen

LS2.5-108M-A17M es un modelo de lenguaje de tipo Mixture of Experts (MoE) de escala muy reducida, desarrollado por el usuario Dsg2 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de la evolución de la familia LS2, que introduce un tokenizador de 16.000 tokens en lugar del de 8.000 de la versión anterior, lo que reduce en aproximadamente un 12 % el número de tokens necesarios para procesar el mismo dataset y aumenta los parámetros activos en unos 3 millones. El modelo está pensado como un experimento de eficiencia extrema: entrenar un MoE funcional con recursos de consumo.

La arquitectura combina un conjunto de parámetros del modelo (66 M) con una tabla de ngramas de 42 M, sumando 108 M de parámetros totales y 17 M activos por token, con enrutamiento top-2 sobre los expertos. El entrenamiento se realizó sobre aproximadamente 5.700 millones de tokens en una única GPU RTX 5060 Ti durante unas 26 horas, lo que sitúa al modelo en la categoría de "tiny language models" orientados a investigación y experimentación más que a producción.

Su relevancia actual es acotada pero clara: sirve como banco de pruebas de bajo coste para estudiar enrutamiento MoE, tokenizadores eficientes y dinámicas de entrenamiento con presupuestos mínimos. No obstante, sus capacidades reales son muy limitadas: la ventana de contexto es de 1.024 tokens y los resultados en benchmarks apenas superan el azar en varias tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con enrutamiento top-2, combinada con tabla de ngramas |
| Parametros totales | 108 M (66 M del modelo + 42 M de tabla de ngramas) |
| Parametros activos | 17 M |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | GGUF (el repo incluye variantes como Q4_K_M) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); safetensors en el checkpoint base original |

## Arquitectura y entrenamiento

El modelo es un MoE de 108 M de parámetros totales con 17 M activos por token, mediante enrutamiento top-2 sobre los expertos. Una particularidad destacable es la inclusión de una tabla de ngramas de 42 M de parámetros, lo que sugiere un componente de modelado estadístico de secuencias combinado con la red neuronal. El tokenizador emplea un vocabulario de 16.000 tokens, el doble que la generación anterior, lo que mejora la eficiencia de compresión del texto.

El preentrenamiento utilizó aproximadamente 5.700 millones de tokens procedentes de una mezcla de fuentes: Ultrafineweb, GitHub-Python, Cosmopedia-v2, ufw-l3, finemath, Hermes-2.5, UltraChat, ToolACE, Hermes-FC, Glaive-v2, Hermes-single, Hermes-gl5k y apigen-mt. El entrenamiento completo se ejecutó en una RTX 5060 Ti en unas 26 horas. Existen variantes posteriores al SFT (Base, Chat y Coder), aunque la model card indica que el ajuste fino no aporta conocimiento nuevo, sino que modifica el formato y la longitud de las respuestas. No se documenta el uso de RLHF o DPO.

## Capacidades

- Generación de texto básica en inglés, con calidad limitada y propensión a respuestas incoherentes en preguntas factuales.
- Razonamiento muy elemental: los benchmarks muestran resultados cercanos al azar en tareas de sentido común y comprensión lectora.
- Aritmética simple incluida en el benchmark interno del autor, con rendimiento modesto.
- Soporte de tool calling y function calling en el dataset de entrenamiento (ToolACE, Hermes-FC, apigen-mt), aunque no se documenta una interfaz de herramientas funcional en producción.
- Capacidad multilingüe: únicamente inglés declarado.
- Variantes especializadas: Base, Chat y Coder, con diferencias en formato de salida y longitud de respuesta.
- No dispone de modo de razonamiento extendido, visión ni audio.

## Casos de uso

- Investigación sobre enrutamiento MoE: el modelo permite estudiar el comportamiento de un enrutador top-2 con 17 M de parámetros activos en un entorno de bajo coste, comparando la distribución de expertos entre dominios.
- Experimentación con tokenizadores eficientes: la transición de 8.000 a 16.000 tokens ofrece un caso práctico para medir el impacto en la compresión del corpus y en el número de tokens vistos.
- Docencia y divulgación: sirve para ilustrar el funcionamiento interno de un MoE y de una tabla de ngramas en charlas o cursos, dado su tamaño reducido y su entrenamiento reproducible en una GPU de consumo.
- Pruebas de infraestructura de inferencia: al ser un GGUF de 0,1 GB, es útil para validar pipelines con llama.cpp o el runtime tinylm del autor antes de escalar a modelos mayores.
- Generación de texto de relleno o prototipos: para demos internas donde la coherencia factual no es crítica y se prioriza la velocidad (el autor reporta más de 1.000 tokens/s en su hardware).
- Benchmarking de cuantizaciones: comparar Q4_K_M y otras variantes GGUF en un modelo pequeño para estudiar la degradación de calidad por cuantización.
- Estudio de alineación y SFT: las variantes Base, Chat y Coder permiten analizar cómo el ajuste fino cambia el formato sin añadir conocimiento, un fenómeno documentado por el autor.

## Benchmarks y rendimiento

Resultados en tareas de accuracy normalizada (acc_norm) según la model card:

| Tarea | LS-220M-A25M | LS2-266M-A14M | LS2.5-108M-A17M-Base | LS2.5-108M-A17M-Coder | LS2.5-108M-A17M-Chat | Azar |
|---|---|---|---|---|---|---|
| arc_easy | 35,8 % | 36,2 % | 35,8 % | 34,4 % | 33,8 % | 25,1 % |
| hellaswag | 31,8 % | 30,0 % | 29,2 % | 26,6 % | 27,4 % | 25,0 % |
| piqa | 60,8 % | 60,0 % | 57,4 % | 58,4 % | 58,0 % | 50,0 % |
| lambada | 19,2 % | 19,6 % | 14,4 % | 16,6 % | 18,6 % | 0 % |

Benchmark interno del autor (118 preguntas de opción múltiple y 24 prompts abiertos):

| Modelo | Opción múltiple (ajustada por longitud) | Termina sola | Bucles | Variedad de redacción | Depende de la pregunta |
|---|---|---|---|---|---|
| LS2.5-108M-A17M-Chat | 59,3 % | 49 % | 1 % | 0,93 | +0,47 |
| LS2.5-108M-A17M-Coder | 55,9 % | 34 % | 5 % | 0,90 | +0,40 |
| LS2.5-108M-A17M-Base | 55,9 % | 42 % | 1 % | 0,89 | +0,38 |

El autor afirma que el modelo retiene el 94 % de la precisión de los modelos insignia de la familia siendo 2,4 veces más pequeño. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantización Q4_K_M; el repo completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU de consumo moderna; el autor entrenó con una RTX 5060 Ti.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1660, RTX 3060, RTX 4060 y superiores, así como en CPU.
- Opciones de despliegue: el autor proporciona el runtime propio tinylm (build desde fuente en GitHub); al ser GGUF, también puede ejecutarse con llama.cpp y herramientas compatibles.
- Latencia y throughput: el autor reporta entre 1.090 y 1.454 tokens/s en su hardware con el runtime tinylm.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LS2.5-108M-A17M | 108 M | 17 M | 1.024 | Apache 2.0 | Hugging Face (GGUF) |
| LS-220M-A25M | 220 M | 25 M | no disponible | no disponible | Familia LS del mismo autor |
| LS2-266M-A14M | 266 M | 14 M | no disponible | no disponible | Familia LS del mismo autor |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- Calidad factual muy baja: el ejemplo de la model card responde "The capital of France is Pope Francis", lo que evidencia alucinaciones graves.
- Resultados cercanos al azar en hellaswag (29,2 % frente al 25 % de azar) y bajos en lambada (14,4 %), lo que limita su uso en tareas de comprensión.
- Ventana de contexto de solo 1.024 tokens, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Solo soporta inglés; no se declaran otros idiomas.
- El ajuste fino no añade conocimiento: las variantes Chat y Coder mejoran el formato pero no la precisión en benchmarks.
- Riesgo de bucles en la generación, especialmente en la variante Coder (5 % según el benchmark interno).
- Requiere un runtime específico (tinylm) para un uso óptimo; la integración con ecosistemas estándar depende de la compatibilidad GGUF.
- Aunque la licencia Apache 2.0 permite uso comercial, la calidad del modelo hace inviable su empleo en producción real sin supervisión humana.
- El modelo tiene 21 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Dsg2/LS2.5-108M-A17M-GGUF
- Repositorio del runtime tinylm: https://github.com/Dsg2/tinylm-c/
