# MoguMogu911/french-gec-t5-base

## Resumen

french-gec-t5-base es un modelo de corrección gramatical del francés obtenido mediante fine-tuning del modelo T5-base `PoloHuggingface/French_grammar_error_corrector`. Lo desarrolla el usuario MoguMogu911 y se publica en Hugging Face bajo la librería transformers. El modelo resuelve una tarea concreta de generación texto-a-texto: recibir una frase en francés, posiblemente con errores, y devolver una versión gramaticalmente corregida. Se entrenó sobre la partición francesa del dataset `juancavallotti/multilingual-gec`, que contiene errores sintéticos, con un 15 % de pares en los que la entrada ya es correcta y la salida debe ser idéntica (pares no-op).

La relevancia del modelo es acotada pero clara: ofrece una línea base ligera (222,9 millones de parámetros, ~0,9 GB en el repositorio) para tareas de grammatical error correction (GEC) en francés, con un formato de prompt sencillo mediante el prefijo `improve grammar: `. El autor reporta en la model card un exact match de 0,621 y una tasa de no modificación cuando la frase ya es correcta de 0,807 en el conjunto de test reservado, frente a 0,309 y 0,575 del modelo base. No obstante, al tratarse de errores sintéticos, el rendimiento sobre texto real de aprendices no está verificado.

El modelo se publica sin licencia declarada y con cero descargas y likes en el momento de la consulta, lo que lo sitúa como un experimento de fine-tuning más que como un artefacto listo para producción. Su arquitectura es la de T5-base, un transformer encoder-decoder con 222.883.584 parámetros, y su uso previsto es la inferencia de corrección de frases en francés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5-base) |
| Parametros totales | 222.883.584 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | francés (fr) |
| Licencia | no disponible (el modelo base no declara licencia) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `PoloHuggingface/French_grammar_error_corrector`, que a su vez es un T5-base adaptado al francés para corrección gramatical. T5 es un transformer encoder-decoder con atención completa, adecuado para tareas de secuencia a secuencia como la corrección de texto. El fine-tuning se realizó sobre la partición francesa del dataset `juancavallotti/multilingual-gec` (licencia Apache-2.0), compuesto por pares de frases con errores sintéticos y sus correcciones. El autor indica que un 15 % de los pares de entrenamiento son no-op, es decir, la entrada ya es correcta y la salida esperada es la misma frase, lo que enseña al modelo a no introducir cambios innecesarios.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El formato de entrada requiere anteponer el prefijo `improve grammar: ` a la frase, lo que condiciona el uso en inferencia.

## Capacidades

- Corrección gramatical de frases en francés: recibe una oración y devuelve una versión corregida.
- Preservación de frases correctas: entrenado con pares no-op para reducir cambios innecesarios (tasa de no modificación de 0,807 en test).
- Generación texto-a-texto: pipeline `text2text-generation` con transformers.
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags del repositorio.
- Soporte monolingüe: únicamente francés.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Revisión de borradores en francés: integrar el modelo en un editor de texto para sugerir correcciones gramaticales frase a frase, usando el prefijo `improve grammar: ` y comparando la salida con la entrada para decidir si aplicar el cambio.
- Preprocesado de corpus franceses: normalizar textos con errores sintéticos o de origen automático antes de usarlos en pipelines de NLP, aprovechando que el modelo fue entrenado sobre errores de este tipo.
- Filtrado de calidad en plataformas de contenido: detectar y corregir frases mal formadas en comentarios o publicaciones en francés antes de su publicación.
- Asistencia a estudiantes de francés: ofrecer una corrección automática de ejercicios de escritura, con la advertencia de que el rendimiento sobre texto real de aprendices no está verificado.
- Generación de pares de entrenamiento: usar el modelo para crear datos corregidos a partir de texto ruidoso y ampliar datasets de GEC en francés.
- Prototipado rápido de correctores: servir como línea base ligera (0,9 GB) para comparar con modelos mayores en experimentos de corrección gramatical, desplegable con transformers o text-generation-inference.

## Benchmarks y rendimiento

| Metrica | french-gec-t5-base | Modelo base |
|---|---|---|
| Exact match (test reservado) | 0,621 | 0,309 |
| Unchanged-when-correct | 0,807 | 0,575 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 222,9 millones de parámetros, en fp32 ocuparía aproximadamente 0,9 GB de pesos, y en fp16 alrededor de 0,45 GB, a lo que habría que sumar memoria para activaciones y KV cache.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo es apto para GPU consumer.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 4 GB o más de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles según los tags; no se confirma soporte de llama.cpp, Ollama o TGI más allá de lo indicado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GEC francés | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoguMogu911/french-gec-t5-base | 222.883.584 | no disponible | exact match 0,621; unchanged 0,807 | no disponible | Hugging Face |
| PoloHuggingface/French_grammar_error_corrector | no disponible | no disponible | exact match 0,309; unchanged 0,575 (según el autor) | no disponible | Hugging Face |
| Otros correctores GEC en francés | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas adicionales de la misma categoría.

## Limitaciones y advertencias

- Entrenado con errores sintéticos: el rendimiento sobre texto real de aprendices o errores humanos no está verificado.
- Licencia no disponible: el modelo base no declara licencia, por lo que debe comprobarse antes de cualquier uso público o comercial.
- Monolingüe: solo soporta francés; no se debe esperar corrección en otros idiomas.
- Riesgo de alucinación y sobrecorrección: aunque se entrenó con pares no-op, puede introducir cambios en frases ya correctas en contextos distintos al de entrenamiento.
- Longitud de contexto no documentada: no se especifica el máximo de tokens de entrada, lo que limita el uso con frases largas sin validación previa.
- Sin benchmarks externos: los únicos datos de rendimiento provienen del autor y del conjunto de test reservado, sin validación independiente.
- Cero descargas y likes: no hay evidencia de uso en producción ni de validación por la comunidad.
- Formato de prompt obligatorio: requiere el prefijo `improve grammar: `, lo que puede afectar a la integración en pipelines existentes.

## Enlaces

- Hugging Face: https://huggingface.co/MoguMogu911/french-gec-t5-base
- Modelo base: https://huggingface.co/PoloHuggingface/French_grammar_error_corrector
- Dataset: https://huggingface.co/datasets/juancavallotti/multilingual-gec
