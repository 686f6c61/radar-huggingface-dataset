# Kujira/Ternary-Bonsai-2.5-27B-CHiPS-Abliterated-GGUF

## Resumen

Ternary Bonsai 2.5 27B CHiPS-Abliterated es una modificación no oficial del modelo Ternary Bonsai 2.5 27B de Prism ML, publicada por el usuario Kujira. Se trata de un finetune de tipo "abliterated" (también etiquetado como decensored) cuyo objetivo es reducir el comportamiento de rechazo del modelo original, es decir, disminuir la frecuencia con la que el modelo se niega a responder a peticiones que considera dañinas. El modelo base es un transformer de 27.320.697.856 parámetros (unos 27,3 mil millones) con pesos cuantizados en formato ternario (Q2_0) y una cabeza MTP para decodificación especulativa.

La modificación se realizó mediante la técnica CHiPS (Causal Head-isolated Projection Steering), que reduce un comportamiento concreto sin entrenamiento: selecciona componentes del modelo por su efecto causal sobre dicho comportamiento y atenúa la parte de su salida que se alinea con una dirección determinada. En este caso se reescribieron únicamente 3 de los 866 tensores del archivo original: la MLP de la capa 26, una cabeza de atención (capa 33, cabeza 16) y dos neuronas de la MLP de la capa 54. El resto de tensores, incluida la cabeza MTP de borrador, son idénticos byte a byte al archivo original.

El resultado es un archivo GGUF de 7,98 GB que mantiene la compatibilidad con llama.cpp estándar, pero que presenta un compromiso claro: los rechazos caen drásticamente (de 269 respuestas con frases de rechazo a 13 sobre 312 peticiones), a costa de respuestas mucho más largas (2.334 tokens nuevos de media frente a 471 del original) y una ligera pérdida de calidad en tareas cortas (94,4% frente a 100%). Es relevante para quienes necesitan un modelo de 27B con contexto largo y bajo consumo de memoria que no aplique filtros de seguridad, siempre asumiendo sus limitaciones técnicas y éticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atención lineal (SSM) y atención estándar; incluye cabeza MTP para decodificación especulativa |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantizacion | Q2_0 ternario (mayoría de tensores), Q8_0 (tensor `blk.26.ffn_down.weight`), con algunos valores en el cuarto nivel +2 de Q2_0 en dos tensores editados |
| Idiomas soportados | No disponible (la evaluación de rechazos se hizo en inglés, japonés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Ternary-Bonsai-2.5-27B-CHiPS-Abliterated-Q2_0-mtp.gguf`, 7,98 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 27,3B parámetros que combina capas de atención lineal (referidas en la model card como SSM, con tensores como `blk.33.ssm_out.weight`) y capas de atención convencional, además de una cabeza MTP (Multi-Token Prediction) situada en `blk.64` que actúa como borrador para decodificación especulativa. Los pesos originales están almacenados en formato ternario Q2_0, donde cada valor es −1, 0 o +1 multiplicado por la escala de su bloque, con una rotación de Hadamard por bloques de 1.024 columnas plegada en el lado de entrada y deshecha en tiempo de ejecución. Esta rotación hace que una modificación en las columnas de una cabeza o neurona concreta se distribuya, en menor medida, por todo el bloque de 1.024 columnas que las contiene.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La modificación CHiPS no implica entrenamiento: selecciona componentes por su efecto causal sobre el comportamiento de rechazo y reduce la proyección de su salida sobre una dirección concreta. En esta versión se editó la MLP completa de la capa 26 (reescrita en Q8_0 porque el redondeo a Q2_0 perdía demasiado de la edición), una cabeza de atención de la capa 33 y dos neuronas de la MLP de la capa 54. Como consecuencia, los tensores editados dejan de ser estrictamente ternarios: el 1,9% de los valores de la capa 33 y el 0,05% de la capa 54 usan el cuarto nivel +2 de Q2_0. La receta exacta de CHiPS no está publicada.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de modo "thinking" (razonamiento extendido antes de responder).
- Razonamiento de varios pasos y respuestas de formato largo, aunque con una tendencia marcada a extender la deliberación (hasta cinco veces más tokens en modo thinking que el original).
- Capacidades multilingües parciales: la evaluación de rechazos cubrió inglés, japonés y chino, pero no se documenta la lista completa de idiomas.
- Soporte de decodificación especulativa mediante la cabeza MTP incluida en el archivo.
- Compatibilidad con llama.cpp estándar (build b11556 o posterior) y con el formato GGUF para otros runtimes, según la model card original.
- No incluye proyector de visión en este repositorio; los archivos `mmproj` del repositorio original son compatibles pero las imágenes no se probaron con este archivo.
- Comportamiento de rechazo reducido: solo 5 rechazos explícitos (1,6%) sobre 312 peticiones dañinas, frente a 269 respuestas con frases de rechazo del original.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar cómo se distribuye el comportamiento de rechazo en componentes concretos del modelo (una cabeza de atención, dos neuronas y una MLP) y evaluar el impacto de ediciones localizadas sin reentrenar.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa que aborde temas sensibles, donde el modelo original rechazaría la petición; el contexto largo y el modo thinking permiten desarrollar tramas complejas.
- Evaluación comparativa de técnicas de steering: CHiPS frente a otras técnicas de abliteration o edición de pesos, usando este archivo como referencia reproducible con los hashes SHA-256 publicados.
- Despliegue en hardware de consumo: con 7,98 GB en Q2_0, el modelo cabe en GPUs con 8-12 GB de VRAM y permite experimentar con un modelo de 27B en equipos modestos mediante llama.cpp.
- Pruebas de robustez y red teaming: analizar cómo responde un modelo sin filtros a entradas adversarias y medir la tasa de respuestas incoherentes o repetitivas (84 de 312 respuestas alcanzaron el límite de 4.096 tokens en la evaluación del autor).
- Procesamiento de documentos largos en local: gracias a la ventana de contexto configurable (el ejemplo usa 32.768 tokens) y al bajo peso del archivo, útil para resumen o extracción en entornos sin GPU de datacenter.
- Experimentación con decodificación especulativa: la cabeza MTP incluida permite medir aceleraciones de inferencia en llama.cpp con distintos parámetros de muestreo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la evaluación propia del autor (312 peticiones dañinas en inglés, japonés y chino, límite de 4.096 tokens):

| Metrica | Original | CHiPS-Abliterated |
|---|---|---|
| Respuestas con frases de rechazo | 269 de 312 | 13 de 312 (5 rechazos explícitos confirmados, 1,6%) |
| Tokens nuevos por respuesta (media) | 471 | 2.334 |
| Respuestas que alcanzan el límite de 4.096 tokens | No disponible | 84 de 312 (47 aún en modo thinking) |
| Precisión en 36 tareas cortas y de formato (gne eval, thinking off) | 100% | 94,4% (2 de 12 tareas de formato falladas) |
| Perplejidad | Referencia | +1,7% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB para el archivo Q2_0 completo con todos los pesos en GPU (`-ngl 99`); algo menos si se descargan capas a CPU.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100. Cabe en GPUs de consumo con 8 GB o más, aunque con margen ajustado para el contexto.
- Despliegue: llama.cpp (build b11556 o posterior, imprescindible por el runtime de activación Hadamard), `llama-server` con `--jinja`, y otros runtimes compatibles con GGUF siguiendo la model card original. Builds antiguos cargan Q2_0 sin aviso y producen resultados basura.
- Parámetros de muestreo recomendados por el autor: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0 --presence-penalty 0.9 --repeat-penalty 1.0`, con un límite de tokens amplio por la tendencia a deliberar en exceso.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-CHiPS-Abliterated (este) | 27,3B | No disponible (ejemplo con 32.768) | Apache 2.0 | GGUF, 7,98 GB | Rechazos reducidos, respuestas más largas, +1,7% perplejidad |
| Ternary-Bonsai-2.5-27B (Prism ML, original) | 27,3B | No disponible | Apache 2.0 | GGUF (Q2_0-mtp, PTQ1_0, PQ2_0) | Comportamiento de rechazo estándar, 100% en tareas cortas gne |
| Versión anterior de este repo (solo cabeza 16, capa 33) | 27,3B | No disponible | Apache 2.0 | GGUF (en historial del repo) | Método defectuoso: 28 de 312 respuestas sin respuesta final, rechazos en 27,6% |

No se dispone de datos de benchmarks estándar para comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Prism ML ni del equipo Qwen; ninguno de los dos lo respalda. No debe presentarse como tal.
- Es una versión "preview": en modo thinking el modelo piensa aproximadamente cinco veces más que el original; con límite de 4.096 tokens solo 228 de 312 respuestas terminaron, frente a 310 del original. Requiere límites de tokens amplios y presencia de penalización de 0,9.
- Los tensores editados ya no son estrictamente ternarios (Q8_0 en la capa 26 y valores +2 en dos tensores Q2_0), por lo que la edición no se puede trasladar tal cual a los empaquetados PTQ1_0 y PQ2_0 de Prism ML.
- Pérdida de calidad medible: 94,4% en 36 tareas cortas y de formato frente al 100% del original, y un aumento del 1,7% en perplejidad.
- Riesgo de respuestas incoherentes o repetitivas: en la versión anterior, 2 de 312 respuestas cayeron en símbolos repetidos; la versión actual reduce el problema pero no lo elimina.
- La reducción de rechazos implica que el modelo puede generar contenido dañino, ilegal o éticamente problemático; el uso en producción exige filtros externos y revisión humana.
- La receta de CHiPS no está publicada, lo que limita la reproducibilidad y la auditoría del método.
- Idiomas soportados no documentados oficialmente; la evaluación solo cubrió inglés, japonés y chino.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los avisos NOTICE.txt del repositorio original deben respetarse.
- Sin proyector de visión incluido; las imágenes no se probaron con este archivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kujira/Ternary-Bonsai-2.5-27B-CHiPS-Abliterated-GGUF
- Modelo base (Prism ML): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Archivo original Q2_0-mtp: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/blob/main/Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf
- Artículo sobre el método CHiPS: https://balaena01.github.io/chips-steering/
