# DanicProgrammer/Tur-V1.2

## Resumen

Tur v1.2 es la tercera generación de TurtleLM, una familia de modelos desarrollada por DanicProgrammer que convierte una instrucción en ruso o en inglés, junto con el historial de la conversación, en un script listo para ejecutar con el módulo `turtle` de la biblioteca estándar de Python. El modelo está pensado para un nicho muy concreto: la generación de código de dibujo procedimental con órdenes en lenguaje natural, incluidas etiquetas de texto colocadas sobre el lienzo.

El modelo tiene 22 315 200 parámetros y una arquitectura transformer decoder-only de 16 capas, con `d_model=320`, 8 cabezas de atención, FFN de 1280, dropout de 0,05 y una ventana de contexto de 1024 tokens. El vocabulario es compacto (7205 tokens) y está compuesto por palabras en ruso e inglés, fragmentos de código de `turtle` y un token especial de marcador de posición para las etiquetas `write("...")`.

Es relevante ahora porque muestra un caso de uso estrecho y bien acotado: un modelo pequeño, entrenado en una GPU de portátil de 8 GB (RTX 4060 Laptop), que alcanza un 91,80% de precisión por token en validación y una coincidencia exacta del 100% en las etiquetas generadas sobre 100 diálogos de validación. Es un ejemplo útil de ajuste fino incremental con datos sintéticos dialogados y de ingeniería de vocabulario para un dominio cerrado.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT, 16 capas, `d_model=320`, 8 cabezas, FFN 1280, dropout 0,05, embeddings de entrada y salida vinculados (weight tying) |
| Parámetros totales | 22 315 200 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | No disponible (el autor solo publica el checkpoint en precisión de entrenamiento, `tur_v1.2.pt`, 89,31 MB / 85,17 MiB) |
| Idiomas soportados | Ruso e inglés (instrucciones y texto de las etiquetas) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`tur_v1.2.pt`), más `model_card.json` como pasaporte del modelo |
| Vocabulario | 7205 tokens: 6 de servicio, 5674 palabras (ruso e inglés), 1524 líneas de código y 1 token de marcador de posición de etiqueta (`__CAPTION__`) |
| Tamaño del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de 22,3 millones de parámetros, con atención completa y embeddings de entrada y salida compartidos. El vocabulario de 7205 tokens se construyó específicamente para el dominio: incluye palabras rusas e inglesas, líneas de código de `turtle` y un token de marcador de posición (`__CAPTION__`) que sustituye cualquier llamada `write("...")` durante el entrenamiento. En la generación, la herramienta `core/captions.py` extrae el texto de la etiqueta de la instrucción del usuario (por ejemplo, `с подписью «кошка»`, `with the caption "rocket"`, `label it "cat"`) o lo hereda del historial, y el script final contiene un `write("...")` convencional; la plantilla `generate.py` añade una función `def write(text)` envolvente sobre `turtle.Turtle.write`.

El entrenamiento parte de Tur v1.1 y se divide en dos etapas. La primera adapta el modelo al vocabulario de 7204 tokens: 10 000 pasos, `lr` de `3e-4` a `2e-5`, warmup de 400, batch de 32 diálogos, `max_tokens_batch=8192`, `grad_accum=2`, precisión `bf16`, alrededor de 33 minutos en una RTX 4060 Laptop de 8 GB. La segunda etapa añade el marcador de posición de etiquetas (vocabulario de 7204 a 7205) durante 3000 pasos con `lr` de `1e-4` a `1e-5` y warmup de 150, unos 11 minutos. En total se usaron 699 392 diálogos y 2 450 177 turnos de entrenamiento (133 738 733 tokens), más 14 279 diálogos y 49 823 turnos de validación (2 713 614 tokens). El optimizador fue AdamW con weight decay de 0,01, recorte de gradiente de 1,0 y semillas 42 y 43 por etapa; no se menciona RLHF, DPO ni ajuste por refuerzo.

## Capacidades

- Traducción de instrucciones en ruso o inglés a scripts Python de `turtle` válidos, con una sola biblioteca estándar como dependencia (`turtle`).
- Generación de código procedimental de dibujo: figuras simples, movimientos `forward(...)`/`circle(...)` con ángulos y coordenadas, colores, `penup()`/`pendown()`.
- Gestión de conversaciones multi-turno: el modelo tiene en cuenta el historial para modificar el lienzo o añadir nuevas figuras (los resultados de coincidencia aumentan del 58,9% LCS-F1 en el primer turno al 79,2% en los turnos de seguimiento).
- Reconocimiento y colocación de etiquetas `write("...")`: el modelo decide dónde va la etiqueta e inserta el marcador de posición, mientras la tubería de generación recupera el texto de la instrucción del usuario o del historial.
- Sin capacidades de razonamiento extendido, visión, audio, matemáticas avanzadas ni llamada a herramientas (tool calling) documentadas.
- Usa etiquetas think de manera explícita en el formato de entrenamiento, según la generación de un token de marcador de posición y los flujos de diálogo descritos; no hay un modo de razonamiento narrado independiente.
- Capacidades multilingües limitadas a ruso e inglés, con el vocabulario construido a partir de ambos.

## Casos de uso

- Enseñanza de programación con `turtle`: un profesor o un alumno describe en lenguaje natural una figura y el modelo devuelve un script ejecutable para practicar y comparar resultados; el contexto de 1024 tokens cubre instrucciones cortas y varios turnos.
- Generación de scripts de dibujo para tutoriales y documentación: la tubería puede crear fragmentos reproducibles de `turtle` a partir de descripciones detalladas, con etiquetas colocadas según lo pedido.
- Bots de conversación educativos sobre dibujo procedimental: el modelo mantiene historial y aplica modificaciones sucesivas sobre el lienzo, con una tasa de coincidencia exacta de código del 79,2% en turnos de seguimiento (LCS-F1).
- Laboratorio de investigación sobre modelos pequeños: el checkpoint de 22,3 millones de parámetros y los logs completos (`train_log.jsonl`) permiten reproducir entrenamientos y comparar técnicas de vocabulario compacto y marcadores de posición.
- Evaluación de ajuste fino incremental: como muestra el paso de Tur v1.1 a v1.2 con 139 213 diálogos y 490 000 turnos adicionales, es un caso documentado de cómo ampliar vocabulario y datos sin reentrenar desde cero.
- Generación de ejercicios autoevaluables: el sistema puede producir scripts de `turtle` junto con su descripción y etiquetas, de modo que un evaluador automático compare la salida de la imagen con la instrucción original.
- Prototipado rápido de demostraciones de arquitecturas transformer pequeñas (16 capas, 22 millones de parámetros) sin GPU de centro de datos.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Loss en validación completa (`val_25m`, 2 097 327 tokens de respuesta del asistente) | 0,3020 |
| Perplejidad | 1,35 |
| Precisión por token | 91,80% |
| Mejor loss intermedio de validación (paso 3000, submuestra) | 0,2929 (precisión 91,95%) |
| LCS-F1 en generación libre voraz (100 diálogos, 338 turnos) | 73,2% (precisión 73,2%, recall 73,3%) |
| Exact match en generación libre voraz | 11,2% (15 283 líneas generadas frente a 15 285 de referencia) |
| LCS-F1 primer turno (100 turnos) | 58,9% |
| LCS-F1 turnos de seguimiento (238 turnos) | 79,2% |
| Etiquetas de texto generadas | 151 turnos con etiquetas en 338 turnos; 151 coincidentes; 173 de 173 líneas de etiqueta correctas (precisión y recall del 100%) |

Comparación entre Tur v1.1 y Tur v1.2, según el autor:

| | Tur v1.1 | Tur v1.2 |
|---|---|---|
| Parámetros | 22 127 360 | 22 315 200 |
| Vocabulario | 6618 | 7205 |
| Palabras | 5145 | 5674 |
| Líneas de código | 1467 | 1525 |
| Diálogos de entrenamiento | 560 179 | 699 392 |
| Turnos de entrenamiento | 1,96 millones | 2,45 millones |
| Tokens de entrenamiento | 104 024 820 | 133 738 733 |
| Tamaño de pesos | 88,6 MB | 89,3 MB |
| Loss / precisión de validación completa | 0,3099 / 91,70% | 0,3020 / 91,80% |

No se han publicado resultados de benchmarks genéricos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión de entrenamiento (89,31 MB de pesos y contexto de 1024 tokens con 22 millones de parámetros); con cuantización a 8 bits o 16 bits, el modelo entra con holgura en cualquier GPU consumidora, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; el autor entrenó en una RTX 4060 Laptop de 8 GB y executó la evaluación en CUDA.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con soporte CUDA; la inferencia en CPU es viable por el reducido número de parámetros, aunque no se documentan medidas.
- Opciones de despliegue: el repositorio usa pesos PyTorch (`tur_v1.2.pt`) con scripts propios (`generate.py`, `core/captions.py`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI. El autor no publica versión GGUF.
- Latencia y rendimiento: no disponibles. Los únicos tiempos documentados corresponden al entrenamiento (unos 33 minutos para 10 000 pasos en la etapa 1 y unos 11 minutos para 3000 pasos en la etapa 2 en una RTX 4060 Laptop).

## Comparativa con modelos similares

No se han documentado modelos comparables de la misma categoría (generación de código `turtle` de pequeño tamaño y dominio cerrado) en la información disponible. La única referencia directa es la versión anterior de la propia familia:

| Modelo | Parámetros | Contexto | Loss / precisión de validación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tur v1.2 | 22 315 200 | 1024 tokens | 0,3020 / 91,80% | No disponible | Hugging Face (`DanicProgrammer/Tur-V1.2`) |
| Tur v1.1 | 22 127 360 | 1024 tokens | 0,3099 / 91,70% | No disponible | Referencia del autor |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan evaluaciones de sesgo ni de contenido.
- Riesgo de alucinación: limitado al dominio de código, pero presente. En generación libre voraz, el exact match global es del 11,2%, y en el primer turno el LCS-F1 apenas llega al 58,9%; la estructura de la figura se reproduce mejor que las coordenadas y ángulos exactos.
- Limitaciones de contexto e idioma: la ventana es de 1024 tokens, lo que restringe diálogos largos y scripts extensos. Solo se soportan instrucciones en ruso e inglés, y las palabras fuera del vocabulario con frecuencia inferior a 2 se asignan a `<unk>`.
- Las etiquetas `write("...")` solo se extraen correctamente si el texto aparece entre comillas en la instrucción del usuario o en el historial; una formulación sin comillas puede no recuperar la etiqueta.
- Restricciones de licencia: la licencia no está declarada en la model card ni en la información proporcionada; no se puede asumir uso comercial libre sin consultar al autor.
- Caveats para producción: el repositorio tiene 0 descargas y 0 «likes», no tiene pipeline declarado ni versión GGUF, y la generación depende de scripts propios (`generate.py` con la función envolvente `def write(text)`), no de servidores de inferencia estándar.
- El comportamiento está altamente ajustado a los datos sintéticos de entrenamiento (699 392 diálogos) y a los formatos de referencia; la evaluación en 100 diálogos de validación no garantiza generalización a otras distribuciones de instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/DanicProgrammer/Tur-V1.2
