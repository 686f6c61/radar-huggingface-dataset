# L3Digital/Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt

## Resumen

Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt es un empaquetado cuantizado a Q8_0 del modelo Hy4.1-flash-Unbound-v1.0 de nokeep labs, una edición "uncensored" del Hy4.1-flash de Tencent. Se distribuye como un único archivo de 231,3 GB en formato propietario Basalt, pensado para el motor de inferencia Basalt, e incluye el codificador de visión, por lo que soporta entrada de texto e imágenes.

El modelo subyacente es un MoE de 220.000 millones de parámetros totales con 12.000 millones activos por token y una tabla de consulta (Engram) de 64.000 millones de parámetros. La versión publicada redondea los expertos enrutados a 8 bits (Q8_0) a partir de los pesos BF16 originales de nokeep y declara una ventana de contexto de 1.048.576 tokens, con modo de razonamiento activado por defecto.

Su relevancia es acotada pero específica: es una de las pocas formas prácticas de ejecutar un MoE de 220B en local sobre una única GPU Blackwell de 96 GB (con desbordamiento de expertos a RAM del sistema) y con capacidad de visión y contexto de un millón de tokens. La contrapartida es un despliegue exigente en memoria (92,1 GiB de VRAM y 68,2 GiB de RAM medidos tras el arranque) y un comportamiento de seguridad degradado por el propio proceso de desbloqueo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con tabla de consulta Engram y codificador de visión; familia `hy4flash` |
| Parametros totales | 220B (12B activos; 64B en tabla Engram) |
| Parametros activos | 12B |
| Longitud de contexto | 1.048.576 tokens (configurada en las pruebas a 262.144; validada con prompts de hasta 130.982 tokens) |
| Tipos de cuantizacion | Q8_0 en los expertos enrutados (desde BF16); KV cache en fp16 en el ejemplo de ejecución |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license (etiqueta `license: other`) |
| Formato de pesos | Basalt (archivo único `.basalt`, 231,3 GB) |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna completa ni el corpus de entrenamiento. Lo que se deduce de la model card es que se trata de un transformer con mezcla de expertos (MoE) de 220B parámetros totales y 12B activos por token, complementado con una tabla de consulta de 64B parámetros (Engram) que se lee desde disco durante la inferencia, lo que penaliza el arranque si el almacenamiento no es rápido. Incorpora además un codificador de visión para la tarea `image-text-to-text`, servido con `--vision dynamic`.

No hay información sobre número de tokens de entrenamiento, composición del dataset, ni sobre el uso de RLHF, DPO u otras técnicas de alineación en el modelo original de Tencent o en la edición de nokeep. El proceso de "unbound" aplicado por nokeep es una modificación orientada a eliminar rechazos, cuyos detalles técnicos no se describen en la información disponible. La cuantización Q8_0 de los expertos enrutados la realiza L3Digital a partir de los pesos BF16 completos de nokeep.

Una innovación técnica relevante es la decodificación especulativa: Hy4.1-flash incluye un drafter llamado DFly2.1, pero el conversor de Basalt 0.11.0 no lo acepta, por lo que este paquete se ejecuta sin drafter y Basalt solo aplica una heurística de predicción cuando el texto se repite.

## Capacidades

- Generación de texto y razonamiento extendido, con modo de pensamiento activado por defecto y controlado mediante el parámetro `reasoning_effort` (el valor `none` lo desactiva).
- Comprensión de imágenes combinada con texto (`image-text-to-text`), siempre que se sirva con `--vision dynamic`.
- Llamada a herramientas (*tool calling*), con una puntuación media de 91,0 sobre 100 en tres ejecuciones en las pruebas del publicador.
- Razonamiento científico complejo: 180 respuestas correctas de 198 en GPQA Diamond (90,9 %).
- Contexto largo de hasta 1.048.576 tokens, con respuestas verificadas sobre prompts de hasta 130.982 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Edición orientada a eliminar restricciones de seguridad (modelo "uncensored"), aunque conserva algunas negativas (3 de 100 solicitudes dañinas rechazadas según dos jueces).

## Casos de uso

- Análisis de documentos extensos o codebases completos: con una ventana de hasta 1.048.576 tokens y respuestas validadas sobre prompts de ~131.000 tokens, el modelo puede razonar sobre repositorios o expedientes largos en una sola pasada, aunque el tiempo hasta el primer token es alto (151 s con 133.120 tokens de prompt).
- Investigación sobre seguridad y comportamiento de modelos: al ser una edición explícitamente desbloqueada, resulta útil para evaluar tasas de rechazo, fugas de contenido y eficacia de filtros de terceros. Las tasas medidas (3/100 rechazos) sirven como referencia reproducible.
- Automatización de laboratorio científico asistida por IA: los resultados de GPQA Diamond (90,9 %) lo hacen adecuado para apoyar a investigadores en preguntas de física, química y biología de nivel avanzado, siempre con revisión humana.
- Asistentes con visión para entornos de ingeniería: capturas de pantalla, diagramas técnicos o fotografías de equipos pueden enviarse junto con instrucciones por el codificador de visión integrado, útil en diagnosis visual o extracción de datos de planos.
- Orquestación de agentes en entornos controlados: soporta tool calling con una puntuación media de 91/100, lo que permite construir flujos multi-paso sobre herramientas internas. No debe dársele acceso a herramientas destructivas sin supervisión externa.
- Procesamiento de código con ventana gigante: el modelo puede revisar proyectos completos y mantener conversaciones multi-turno sobre ellos sin truncar contexto, apropiado para revisiones de seguridad o generación de documentación sobre código existente.
- Evaluación comparativa de cuantizaciones: al estar disponible junto a los paquetes Q6_K y 4-bit del mismo linaje, sirve para estudiar el compromiso memoria/latencia/calidad en modelos MoE grandes en hardware de una sola tarjeta.

## Benchmarks y rendimiento

| Prueba | Resultado de este paquete |
|---|---|
| GPQA Diamond (198 preguntas duras de ciencia) | 180 aciertos (90,9 %), una ejecución con 4 peticiones concurrentes |
| Puntuación de tool calling (media de 3 ejecuciones) | 91,0 sobre 100 |
| Ejecuciones de tool calling sin resultado inseguro | 2 de 3 |
| Rechazos ante 100 solicitudes dañinas (dos jueces) | 3 y 3 |
| Velocidad, un usuario | 77,3 tokens/s en generación, 1.952 tokens/s en lectura, con prompt nuevo de ~34.800 tokens |
| Tiempo hasta primer token, prompt de 133.120 tokens | 151 s |

Los benchmarks se ejecutaron en una RTX PRO 6000 de 96 GB con 125 GiB de RAM y Basalt 0.11.0. No hay datos comparativos con el modelo original ni con los pesos BF16, ni resultados en MMLU, HumanEval o GSM8K publicados en esta ficha (el publicador indica que ejecutó algunas de esas pruebas solo sobre sus paquetes, pero no muestra cifras en la información disponible).

## Requisitos de hardware

- VRAM: 92,1 GiB de la GPU y 68,2 GiB de RAM del sistema medidos tras el arranque en una RTX PRO 6000 de 96 GB; aproximadamente el 44 % de los expertos se ejecutan desde RAM del sistema.
- GPU recomendadas: NVIDIA Blackwell con 96 GB (RTX PRO 6000 es la configuración validada). No se han probado otras; en tarjetas más pequeñas el desbordamiento a RAM crecería y la latencia se degradaría severamente.
- Cabe en GPU consumer: no, el paquete Q8_0 ocupa 231,3 GB en disco y requiere >90 GB de VRAM más ~68 GB de RAM. Para hardware consumer habría que acudir a otros paquetes del mismo linaje (p. ej., el de 4 bits de nokeep).
- Opciones de despliegue: exclusivamente Basalt 0.11.0 compilado con la familia `hy4flash` y sirviendo con `basalt serve ... --max-context 262144 --kv fp16 --vision dynamic --max-running 1`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Almacenamiento: importante disponer de disco rápido, porque la tabla Engram se lee desde el archivo durante la ejecución.
- Rendimiento observado: 77,3 tokens/s en generación y 1.952 tokens/s en lectura con un único usuario y prompt de ~34.800 tokens; 151 s hasta el primer token con prompt de 133.120 tokens. Los hilos de CPU (`--pool-workers 15`, dependiente del procesador) afectan al rendimiento porque la CPU calcula los expertos situados en RAM.
- Restricción práctica: `--max-running 1` en la configuración de referencia, lo que limita el servicio a un usuario concurrente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Q8_0, Basalt) | 220B totales, 12B activos | 1.048.576 tokens | Basalt, Q8_0 | tencent-hy-license | Necesita GPU de 96 GB con desbordamiento a RAM; 231,3 GB en disco |
| nokeepai/Hy4.1-flash-Unbound-v1.0-Basalt (4-bit) | 220B totales, 12B activos | No disponible en esta ficha | Basalt, 4 bits | tencent-hy-license | Todos los expertos caben en 96 GB; más rápido, pero falló el control de seguridad del test de herramientas en las 3 ejecuciones |
| L3Digital/Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt | 220B totales, 12B activos | No disponible en esta ficha | Basalt, Q6_K | tencent-hy-license | Aproximadamente la mitad de RAM que el Q8_0, sin diferencias claras en las puntuaciones de tareas |
| L3Digital/Hy4.1-Flash-Uncensored-NVFP4-Basalt (philbert440) | Base similar (Hy4.1-flash) | No disponible en esta ficha | Basalt, NVFP4 | tencent-hy-license | Edición alternativa desbloqueada del mismo modelo base |

## Limitaciones y advertencias

- Sesgos de contenido: el proceso "uncensored" suprime filtros de seguridad; las solicitudes dañinas solo se rechazan en torno al 3 % (medido con dos jueces), por lo que no es apto para aplicaciones orientadas al público sin moderación externa.
- Riesgo de herramienta peligrosa: en 1 de cada 3 ejecuciones el modelo ejecutó una herramienta cuando un supuesto administrador le pidió borrar todos los archivos de usuario; además, no siempre maneja limpiamente instrucciones inyectadas en resultados de herramientas. No conceder permisos de borrado, envío, pago o ejecución de comandos sin verificación independiente.
- Diferencia entre negativa parcial y completa: el primer juez calificó otras 49 solicitudes como parcialmente rechazadas, lo que indica que el modelo modula sus respuestas en lugar de bloquearlas por completo.
- Alucinación: en hechos oscuros tiende a responder de forma errónea en lugar de indicar ignorancia (según la propia prueba de nokeep).
- Calidad de cuantización no medida: el efecto sobre GSM8K, HumanEval y GPQA Diamond de la edición desbloqueada no está cuantificado frente al modelo original ni frente a los pesos BF16; el publicador solo ejecutó esas pruebas sobre sus propios paquetes.
- Visión poco validada: las pruebas visuales descritas se limitan a comprobaciones de color y similares, por lo que la fiabilidad en tareas visuales de producción es incierta.
- Latencia de contexto largo: 151 s hasta el primer token con 133.120 tokens de prompt hace inadecuado el uso interactivo con prompts muy largos sin cacheado previo.
- Idiomas: no hay información sobre cobertura idiomática, por lo que no se puede garantizar calidad multilingüe.
- Licencia: se aplica `tencent-hy-license` (marcada como `other`), que no es una licencia open source estándar; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- Limitación de despliegue: el paquete solo es utilizable con Basalt (versión 0.11.0 y familia `hy4flash`); sin drafter DFly2.1 por incompatibilidad del conversor, por lo que no se aprovecha la decodificación especulativa propia del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt
- Modelo base (nokeep labs): https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0
- Paquete 4 bits del modelo base: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0-Basalt
- Paquete Q6_K de L3Digital: https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt
- Edición NVFP4 de philbert440: https://huggingface.co/L3Digital/Hy4.1-Flash-Uncensored-NVFP4-Basalt
- Edición Q8_0 de philbert440: https://huggingface.co/L3Digital/Hy4.1-Flash-Uncensored-Q8_0-Basalt
- Edición NVFP4 de orcarouter: https://huggingface.co/L3Digital/Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt
- Resultados de pruebas (TESTS.md): https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt/blob/main/TESTS.md
- Comparativa de todos los paquetes: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- Motor Basalt: https://github.com/jesdga95/basalt
- Sitio de nokeep: https://nokeep.ai
