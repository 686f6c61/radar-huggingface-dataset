# L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Strata

## Resumen

Qwen4-35B-A3B-Unbound v2.0 es una cuantización GGUF en formato Q6_K publicada por L3Digital, pensada para ejecutarse con el motor Strata en tarjetas gráficas NVIDIA de 16 GB. Deriva del modelo base nokeepai/Qwen4-35B-A3B-Unbound, una edición "uncensored" (sin filtros de rechazo) de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros con 3.000 millones activos que procesa texto e imágenes.

El modelo resuelve el problema de ejecutar un MoE multimodal de 35B en hardware de consumo: el paquete incluye pesos cuantizados, tabla de n-gramas, codificador de visión en BF16 y un borrador especulativo DFlash 2, todo ajustado y medido en una RTX 4080 SUPER de 16 GB con 64 GB de RAM. La ventana de contexto alcanza 262.144 tokens y se han probado prompts de hasta 257.858 tokens.

Es relevante ahora porque demuestra que un MoE multimodal de este tamaño puede servirse localmente con calidad cercana al BF16 (acuerdo de siguiente token del 94,8-98,0 % frente a los pesos originales) y con rendimiento de referencia en GPQA Diamond (86,9 %) y tool calling (93,7/100), todo con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer; 40 capas con 256 expertos por capa; atención lineal y atención dispersa con indexadores |
| Parametros totales | 35B según la model card; 56.376.690.560 parámetros según metadatos del Hub |
| Parametros activos | 3B |
| Longitud de contexto | 262.144 tokens (prompt más largo probado: 257.858 tokens) |
| Tipos de cuantizacion | Q6_K con capas en Q8_0 (expertos enrutados Q6_K/Q8_0, atención y embeddings Q8_0, indexadores BF16, routers/normas FP32, visión BF16, borrador Q4_0) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en dos archivos (50,3 GiB / 54,1 GB) + mmproj BF16 (0,9 GB) + borrador DFlash 2 Q4_0 (0,4 GB) |

## Arquitectura y entrenamiento

El modelo es un mezclador de expertos de 35B parámetros totales con 3B activos, distribuido en 40 capas con 256 expertos por capa. Incorpora mecanismos de atención lineal y atención dispersa con indexadores propios, además de matrices de "hyper-connection". El paquete de cuantización conserva la tabla de n-gramas (embeddings por capa) en Q8_0 y un codificador de visión en BF16, lo que habilita el pipeline image-text-to-text.

Esta publicación es una conversión y cuantización realizada por L3Digital a partir del GGUF Q6_K-Paired de nokeep (edición v2.0, ya "uncensored"), generado con la matriz de importancia (imatrix) de nokeep. Concretamente, se modificó un único tensor respecto al archivo de nokeep: la proyección down de los expertos en la capa 9 pasó de Q6_K a Q8_0 (285.212.672 bytes), redondeada desde los pesos BF16 de nokeep; los otros 910 tensores y los metadatos son idénticos. No se ha medido si ese cambio afecta a velocidad o respuestas. Se añade además un borrador especulativo DFlash 2 (cuantización Q4_0 con selector de tokens en BF16) para decodificación especulativa, que permite "adivinar" varios tokens por adelantado y que el modelo los verifique. Los detalles de datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y modo thinking activable o desactivable.
- Razonamiento y matemáticas (verificado con GPQA Diamond y GSM8K).
- Generación de código (verificado con HumanEval).
- Tool calling / function calling (verificado con tool-eval-bench, 93,7/100).
- Entrada multimodal image-text-to-text mediante codificador de visión BF16 incluido.
- Conversaciones multi-turno con contexto de 262.144 tokens.
- Capacidades multilingües (inglés, chino y multilingüe).
- Decodificación especulativa con borrador DFlash 2.
- Video: no probado según la model card.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con historial extenso gracias a la ventana de 262.144 tokens, útil para hilos de soporte que acumulan mucha información sin truncar.
- Análisis de documentos largos con imágenes: informes, facturas o capturas de pantalla procesados en una sola pasada gracias al contexto de 256K y al codificador de visión BF16.
- Agentes autónomos con herramientas: el soporte de tool calling verificado (93,7/100) permite integrar el modelo en pipelines que invocan APIs, bases de datos o buscadores en varios pasos.
- Generación de código asistida: HumanEval del 92,1 % con thinking desactivado lo hace apto para autocompletado o revisión de código en entornos locales, incluso en entornos con requisitos de privacidad.
- Razonamiento matemático y científico: GPQA Diamond del 86,9 % lo sitúa como candidato para resolución de problemas de dominio científico en estaciones de trabajo con una GPU de 16 GB.
- Despliegue local con privacidad: el conjunto de pesos cabe en una RTX 4080 SUPER de 16 GB con 64 GB de RAM, sirviendo modelos de 35B en entornos sin conexión o con datos sensibles.
- Evaluación y comparación de ediciones "uncensored": reducción de rechazos (2 y 2 en Strata con thinking activado frente a 12 y 11 con thinking desactivado) permite estudiar el impacto de estos ajustes en tareas de instrucción.

## Benchmarks y rendimiento

Resultados publicados en la model card (una ejecución cada uno salvo tool calling, tres ejecuciones), comparados con Basalt-Ada en la misma máquina:

| Benchmark | Qwen4-35B-A3B-Unbound Q6_K (Strata) | Basalt-Ada (referencia) | Condiciones |
|---|---|---|---|
| GPQA Diamond | 86,9 % | 84,8 % | Una ejecución |
| Tool calling (tool-eval-bench) | 93,7 / 100 | 93,0 / 100 | Media de tres ejecuciones |
| GSM8K (primeros 200) | 96,0 % | 96,0 % | Thinking desactivado |
| HumanEval | 92,1 % | 93,3 % | Thinking desactivado |
| Acuerdo de siguiente token vs. BF16 | 94,8-98,0 % | no aplica | Tres tipos de texto |
| Divergencia KL en llama.cpp | 0,021 (media) | 0,010 (mismo cálculo, otro método) | Desde los mismos pesos |

Rechazos evaluados por dos modelos juez sobre 100 solicitudes: 2 y 2 en Strata, 3 y 0 en Basalt-Ada; con thinking desactivado, 12 y 11, 13 y 11 (sin diferencia medible).

## Requisitos de hardware

- VRAM/Tarjeta: probado en RTX 4080 SUPER de 16 GB con 64 GB de RAM; al menos 796 MiB de la tarjeta libres durante la generación.
- Memoria del sistema: aproximadamente 54 GiB de RAM durante la carga y 39 GiB mientras responde.
- GPU recomendadas: NVIDIA de 16 GB (RTX 4080 SUPER verificada); las tarjetas Blackwell tienen packs específicos (Basalt) fuera de esta publicación.
- Despliegue: motor Strata 0.2.38 o superior; el paquete GGUF es también compatible con llama.cpp según las métricas de divergencia KL reportadas; endpoints compatibles indicados en los tags del Hub.
- Latencia y throughput: no se han publicado cifras concretas de tokens por segundo en la información disponible; la model card menciona secciones de velocidad pero no se incluyen valores numéricos en el material proporcionado.
- Tamaño en disco: 55,4 GB de repositorio (dos GGUF de 54,1 GB, mmproj de 0,9 GB y borrador de 0,4 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Strata (este) | 35B (3B activos) | 262.144 | GPQA 86,9 %, tool calling 93,7, HumanEval 92,1 % | Apache 2.0 | GGUF Q6_K/Strata, 10.500 descargas |
| nokeepai/Qwen4-35B-A3B-Unbound-GGUF (Q6_K-Paired) | 35B (3B activos) | 262.144 | Acuerdo con BF16 94,8-98,0 % | Apache 2.0 | GGUF |
| nokeepai/Qwen4-35B-A3B-Unbound-Strata (hasta Ultra) | 35B (3B activos) | 262.144 | Hasta 6,2 bits por peso de media | Apache 2.0 | Packs Strata |
| nokeepai/Qwen4-35B-A3B-Unbound-Basalt | 35B (3B activos) | 262.144 | no disponible | Apache 2.0 | Packs Basalt para Blackwell |

Las diferencias entre estas variantes residen en el formato y la cuantización, no en la arquitectura ni en la licencia; todas descienden de Qwen4-35B-A3B con la edición v2.0 de nokeep.

## Limitaciones y advertencias

- Al ser una edición "uncensored", los filtros de rechazo son mínimos; requiere supervisión humana y salvaguardas propios en producción.
- Riesgo de alucinación inherente a modelos de lenguaje de esta escala; los benchmarks no eliminan este riesgo.
- El cambio del tensor de la capa 9 no ha sido medido en términos de velocidad ni de calidad de respuestas.
- Las capacidades de video no se han probado.
- El modelo requiere Strata 0.2.38 o versiones superiores para el flujo validado; otras rutas de despliegue no están verificadas.
- Los datos de entrenamiento y la composición del dataset no están disponibles en la información proporcionada, lo que limita el análisis de sesgos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la edición de nokeep deberían revisarse por si añaden condiciones adicionales.
- No es una publicación oficial del equipo Qwen ni de nokeep; es un build independiente.
- Los archivos GGUF pesan más de 54 GB; la carga necesita 64 GB de RAM en el escenario medido, margen inferior en máquinas más pequeñas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Strata
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio de nokeep: https://nokeep.ai
- Motor Strata (GitHub): https://github.com/Niko1221/Strata
- Strata 0.2.38: https://github.com/Niko1221/Strata/releases/tag/v0.2.38
- Perfil del autor: https://huggingface.co/L3Digital
- Q6_K-Paired GGUF de nokeep: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Packs Strata de nokeep: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Packs Basalt de nokeep: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Q8_0 Basalt de L3Digital: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt
