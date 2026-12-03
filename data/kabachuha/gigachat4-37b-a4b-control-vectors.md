# kabachuha/GigaChat4-37B-A4B-control-vectors

## Resumen

GigaChat4-37B-A4B-control-vectors es una colección de vectores de control (control vectors) para el modelo base ai-sage/GigaChat4-37B-A4B, publicada por el usuario kabachuha en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un conjunto de adaptadores de dirección de activaciones (activation steering) que permiten modular el comportamiento del modelo base sin reentrenamiento. Su propósito es ajustar el tono narrativo, el enfoque de los personajes y elementos estilísticos en tareas de escritura creativa y roleplay.

Los vectores disponibles cubren seis ejes semánticos bipolares: optimismo frente a nihilismo, compasión frente a sadismo, empatía frente a sociopatía, honestidad frente a maquiavelismo, humildad frente a narcisismo y lenguaje simple frente a recargado. Cada eje cuenta con un vector positivo, uno negativo y un vector de debias que debe aplicarse conjuntamente. Los vectores se han generado a partir de 1024 tripletas de muestra, por debajo de las aproximadamente 3592 recomendadas, lo que el autor reconoce que puede introducir cierto ruido.

El modelo base sobre el que operan, GigaChat4-37B-A4B, es un transformer de tipo Mixture of Experts con 37 mil millones de parámetros según su denominación, aunque el dato real de safetensors reportado en el repositorio es de 76.800 parámetros totales (cifra que probablemente refleja solo los tensores del adaptador, no el modelo completo). Los vectores son relevantes para investigadores en interpretabilidad mecanicista y para desarrolladores que necesiten control fino del estilo en generación de texto sin recurrir a fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (activation steering) sobre modelo base transformer MoE (GigaChat4-37B-A4B) |
| Parametros totales | 76.800 (dato de safetensors del repositorio de adaptadores; el modelo base declara 37B en su denominación) |
| Parametros activos | No disponible (el modelo base es A4B, lo que sugiere aproximadamente 4B activos, pero no se confirma en la información) |
| Longitud de contexto | No disponible para el adaptador; el ejemplo de uso con llama.cpp emplea `--ctx-size 180000` |
| Tipos de cuantizacion | GGUF (los vectores se distribuyen en formato GGUF); el modelo base admite cuantizaciones GGUF como Q4_K_M |
| Idiomas soportados | Inglés (declarado); los ejemplos de la model card incluyen ruso |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (vectores); safetensors en el repositorio (76.800 parámetros) |

## Arquitectura y entrenamiento

Los control vectors son direcciones en el espacio de activaciones de un modelo que, al sumarse o restarse durante la inferencia, desplazan el comportamiento del modelo hacia un polo semántico concreto. Se generan a partir de tripletas de contraste (prompt, respuesta positiva, respuesta negativa) y se calibran contra un vector de debias que neutraliza la dirección base. En este caso, el autor empleó 1024 tripletas por eje en lugar de las aproximadamente 3592 recomendadas, lo que puede introducir ruido en la separación de direcciones.

La implementación se ha realizado y probado sobre un fork personal del proyecto Project Maya (github.com/kabachuha/project-maya, rama gigachat4), aunque el autor indica que deberían funcionar con Project Maya estándar mediante `--control-vector-scaled` y son plenamente compatibles con llama.cpp vanilla. El modelo base GigaChat4-37B-A4B es un transformer de tipo Mixture of Experts; no se dispone en la información proporcionada de detalles sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Modulación del tono narrativo mediante seis ejes bipolares: optimismo/nihilismo, compasión/sadismo, empatía/sociopatía, honestidad/maquiavelismo, humildad/narcisismo y lenguaje simple/recargado.
- Aplicación de vectores en dominios diversos: el autor demuestra que los conceptos se transfieren a la generación de SVG (por ejemplo, un gato dibujado con sesgo nihilista frente a optimista).
- Escritura creativa y roleplay con control fino del estilo sin reentrenamiento.
- Compatibilidad con llama.cpp y Project Maya, incluyendo decodificación especulativa (`--spec-type draft-mtp`) y attention flash (`-fa on`).
- Soporte de conversación multi-turno heredado del modelo base.
- No se declaran capacidades de tool calling, agentes, visión ni audio en la información disponible.
- El control vector no funciona de forma aislada: requiere el vector de debias a escala 1.0 junto con el vector positivo o negativo del eje elegido.

## Casos de uso

- Escritura creativa con control de tono: un autor puede aplicar el vector de optimismo a escala 1.75 para generar relatos con final esperanzador, o el de nihilismo para narrativas pesimistas, manteniendo la coherencia del modelo base.
- Roleplay de personajes: en un chatbot de rol, aplicar el eje empatía/sociopatía permite ajustar la calidez del personaje sin cambiar el prompt de sistema, útil para simulaciones de interacción social.
- Generación de interfaces y SVG con sesgo estético: el autor demuestra que el vector de optimismo o nihilismo altera el diseño de un SVG de un gato, lo que puede emplearse en herramientas de generación gráfica con estilo controlado.
- Investigación en interpretabilidad mecanicista: los vectores permiten estudiar cómo se representan conceptos abstractos (honestidad, narcisismo) en las activaciones de un MoE de 37B, comparando la respuesta del modelo con y sin steering.
- Ajuste de tono en atención al cliente creativa: para respuestas a reseñas o comunicaciones de marca, el eje lenguaje simple/recargado permite adaptar el registro sin reentrenar el modelo.
- Prototipado rápido de estilos narrativos: un equipo de guionistas puede comparar variantes de una misma escena aplicando distintos vectores con llama.cpp, sin necesidad de múltiples fine-tunings.
- Docencia y demostraciones de activation steering: al ser compatible con llama.cpp vanilla, sirve para ilustrar en clase cómo se modifica el comportamiento de un LLM mediante direcciones de activación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador en sí es mínimo (76.800 parámetros en safetensors, repo de 0.0 GB); el requisito real lo marca el modelo base GigaChat4-37B-A4B.
- Para el modelo base en cuantización Q4_K_M se requiere aproximadamente 20-24 GB de VRAM, estimación basada en el tamaño típico de un MoE de 37B en 4 bits; no confirmada en la información.
- El ejemplo del autor emplea `--load-mode mlock` y `--fit on`, lo que sugiere que el modelo completo puede requerir más memoria que la disponible en GPU consumer y apoyarse en RAM del sistema.
- GPU recomendadas: no disponibles en la información; para un MoE de 37B en 4 bits serían necesarias GPUs de 24 GB o superiores (RTX 4090, A100, H100), sin confirmación del autor.
- Despliegue mediante llama.cpp (`llama-server`) con los flags `--control-vector-scaled`, `--lora-scaled` y decodificación especulativa `--spec-type draft-mtp`.
- Compatible con Project Maya (fork del autor y mainline con `--control-vector-scaled`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaChat4-37B-A4B-control-vectors | Adaptador sobre 37B (A4B) | No disponible (ejemplo con 180k) | Control vectors GGUF | CC-BY-4.0 | Hugging Face |
| ai-sage/GigaChat4-37B-A4B (base) | 37B (A4B) | No disponible | MoE transformer | No disponible | Hugging Face |
| Otros conjuntos de control vectors (p. ej. Project Maya) | Depende del modelo base | Depende del modelo base | Control vectors | Varía | GitHub / Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los vectores se generaron con 1024 tripletas frente a las aproximadamente 3592 recomendadas, por lo que pueden presentar ruido en la separación de direcciones.
- El vector de debias es obligatorio y debe fijarse a escala 1.0 junto con el vector positivo o negativo; usarlos por separado produce resultados incorrectos.
- Aplicar simultáneamente ambos polos de un eje los cancela mutuamente.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo base GigaChat4-37B-A4B puede tener su propia licencia que condicione el uso conjunto; no se detalla en la información.
- El idioma declarado es inglés, aunque los ejemplos incluyen ruso; el soporte multilingüe no está garantizado más allá de lo mostrado.
- Riesgo de alucinación heredado del modelo base, no evaluado específicamente para estos vectores.
- Los vectores modulan estilo y tono, no conocimiento factual; no deben emplearse como mecanismo de corrección de sesgos sin validación.
- No hay benchmarks publicados que cuantifiquen la eficacia del steering ni su impacto en la calidad general del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabachuha/GigaChat4-37B-A4B-control-vectors
- Modelo base: https://huggingface.co/ai-sage/GigaChat4-37B-A4B
- Fork de Project Maya del autor: https://github.com/kabachuha/project-maya/tree/gigachat4
- Project Maya original: https://github.com/mw00/project-maya
